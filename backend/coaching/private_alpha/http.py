"""Owner-authorised hypertrophy coaching API and isolated-preview harness."""
from functools import wraps
from contextlib import closing
from datetime import timedelta
from secrets import token_urlsafe,compare_digest
from urllib.parse import urlsplit
import json,time,threading
from collections import deque
from flask import Flask,request,session,jsonify,g
from werkzeug.security import check_password_hash
from coaching.contracts import CoachingError,Owner
from .store import Store
from .service import Service
from training_diary import get_training_diary,set_exercise_sets,SetConflict
from tracking_dates import TrackingNotFound
from .authority import POLICY

EXPERIMENTAL_DDL='''
CREATE TABLE IF NOT EXISTS alpha_state(owner_id INTEGER PRIMARY KEY,revision INTEGER NOT NULL DEFAULT 0,assessment_id INTEGER,screen_id INTEGER,active_candidate INTEGER,paused INTEGER NOT NULL DEFAULT 0,legacy_fallback_plan_id INTEGER);
CREATE TABLE IF NOT EXISTS alpha_assessments(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,body_json TEXT NOT NULL,digest TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS alpha_screens(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,assessment_id INTEGER NOT NULL,body_json TEXT NOT NULL,digest TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS alpha_candidates(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,request_key TEXT NOT NULL,digest TEXT NOT NULL,assessment_id INTEGER NOT NULL,screen_id INTEGER NOT NULL,state_revision INTEGER NOT NULL,roadmap_id INTEGER,plan_id INTEGER,status TEXT NOT NULL,bundle_json TEXT NOT NULL,validation_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,UNIQUE(owner_id,request_key));
CREATE TABLE IF NOT EXISTS alpha_human_reviews(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,candidate_id INTEGER NOT NULL,digest TEXT NOT NULL,body_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS alpha_events(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,kind TEXT NOT NULL,from_candidate INTEGER,to_candidate INTEGER,body_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
'''

def create_preview(store_path=None,*,store_instance=None,route_prefix='/api/private-alpha',secret,root=None,enabled=False,acceptance_allowed=False,owner_ids=None,native=False,require_https=False,generation_options=None,operator_secret=None):
    if not isinstance(secret,str) or len(secret)<32:raise ValueError('Use a dedicated preview session secret of at least32characters.')
    if (store_instance is None)==(store_path is None):raise ValueError('Provide exactly one preview or shared PocketPT store.')
    store=store_instance or Store(store_path,**({'root':root} if root is not None else {}))
    allow=frozenset(owner_ids if owner_ids is not None else (store.owner_id,))
    if allow!=frozenset((store.owner_id,)):raise ValueError('Server owner allowlist must match this isolated store.')
    app=Flask('pocketpt_private_alpha');app.secret_key=secret
    app.config.update(ALPHA_ENABLED=enabled is True,ALPHA_ACCEPTANCE_ALLOWED=acceptance_allowed is True,
        MAX_CONTENT_LENGTH=2*1024*1024,SESSION_COOKIE_NAME='pocketpt_private_alpha',SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE='Strict',SESSION_COOKIE_SECURE=False,PERMANENT_SESSION_LIFETIME=timedelta(hours=8))
    service=Service(store);app.extensions['alpha_service']=service;app.extensions['alpha_store']=store
    engine=None
    if generation_options is not None:
        from .generation import Generation
        engine=Generation(service,**generation_options)
    app.extensions['alpha_generation']=engine
    # One-owner preview: bounded process-wide failed-login window. A single
    # Gunicorn worker is required; do not trust client-controlled forwarded IPs.
    login_failures=deque(maxlen=10);login_lock=threading.Lock()
    login_paths=(route_prefix+'/login',route_prefix+'/mobile/login')
    if require_https:
        from werkzeug.middleware.proxy_fix import ProxyFix
        app.wsgi_app=ProxyFix(app.wsgi_app,x_proto=1)
        app.config['SESSION_COOKIE_SECURE']=True
    @app.before_request
    def context():
        g.alpha_scope=store.scope();g.alpha_scope.__enter__()
        if require_https and not request.is_secure and request.path!=route_prefix+'/health':
            return jsonify(error='Use the secure isolated preview endpoint.',code='https_required'),403
        origin=request.headers.get('Origin')
        if origin and origin.rstrip('/')!=request.host_url.rstrip('/'):
            return jsonify(error='Use the isolated same-origin preview.',code='forbidden'),403
        if request.path in login_paths and request.method=='POST':
            with login_lock:
                while login_failures and login_failures[0]<=time.monotonic()-300:login_failures.popleft()
                if len(login_failures)>=10:
                    return jsonify(error='Too many failed preview logins. Wait five minutes before trying again.',code='rate_limited'),429
    @app.teardown_request
    def cleanup(error):
        if hasattr(g,'alpha_scope'):g.alpha_scope.__exit__(None,None,None)
    @app.after_request
    def headers(response):
        if request.path in login_paths and response.status_code==401:
            with login_lock:login_failures.append(time.monotonic())
        response.headers['Cache-Control']='no-store';response.headers['X-Content-Type-Options']='nosniff'
        response.headers['Content-Security-Policy']="default-src 'none'; frame-ancestors 'none'"
        return response
    def owned(write=False,activation=False):
        def decorate(fn):
            @wraps(fn)
            def wrapper(*args,**kwargs):
                bearer=bool(native and request.headers.get('Authorization'))
                if bearer:
                    from mobile_auth import mobile_identity
                    member=mobile_identity(request.headers.get('Authorization'))
                    identity=member['id'] if member else None
                else:identity=session.get('id')
                if type(identity) is not int or identity not in allow:return jsonify(error='Owner-only preview.',code='unauthorized'),401
                Owner(identity)
                if write:
                    if not bearer and not compare_digest(request.headers.get('X-Alpha-CSRF',''),session.get('alpha_csrf','not-a-token')):
                        return jsonify(error='Reload your preview session.',code='csrf'),403
                    if app.config['ALPHA_ENABLED'] is not True or service.paused():return jsonify(error='Private alpha is paused. History remains readable.',code='engine_disabled'),503
                    if activation and app.config['ALPHA_ACCEPTANCE_ALLOWED'] is not True:
                        return jsonify(error='Programme activation requires separate approval after screening, individual review and environment verification.',code='activation_locked'),403
                return fn(*args,**kwargs)
            return wrapper
        return decorate
    def payload():
        value=request.get_json(silent=True)
        if not isinstance(value,dict):raise ValueError('Provide a JSON object.')
        return value
    @app.errorhandler(CoachingError)
    def coaching_error(e):
        code=503 if e.code=='engine_disabled' else 409 if e.code in ('stale_revision','idempotency_conflict','invalid_state') else 404 if e.code=='not_found' else 422
        return jsonify(error=str(e),code=e.code),code
    @app.errorhandler(ValueError)
    def bad_input(e):return jsonify(error=str(e),code='invalid_input'),422
    @app.errorhandler(TypeError)
    @app.errorhandler(KeyError)
    def malformed(e):return jsonify(error='Check the declared alpha request fields.',code='invalid_input'),422
    @app.errorhandler(TrackingNotFound)
    def not_found(e):return jsonify(error=str(e),code='not_found'),404
    @app.errorhandler(SetConflict)
    def conflict(e):return jsonify(error=str(e),code='stale_revision'),409
    @app.get(route_prefix+'/health')
    def health():return {'service':'pocketpt_hypertrophy_coaching','public_gate':'CLOSED','generation_enabled':bool(engine and engine.enabled),
        'native_auth':native,'policy_version':POLICY,'automatic_progression':False}
    if native:
        @app.get(route_prefix+'/access')
        def native_access():
            from mobile_auth import mobile_identity
            member=mobile_identity(request.headers.get('Authorization'))
            account_allowed=bool(member and member['id'] in allow)
            enabled=bool(account_allowed and app.config['ALPHA_ENABLED'] and not service.paused())
            return {'allowed':account_allowed,'enabled':enabled}
        @app.post(route_prefix+'/mobile/login')
        def native_login():
            from mobile_auth import login_mobile,logout_mobile
            try:result=login_mobile(payload())
            except ValueError:return jsonify(error='Invalid preview username or password.',code='unauthorized'),401
            if result['user']['id'] not in allow:
                logout_mobile('Bearer '+result['token']);return jsonify(error='Owner-only preview.'),403
            return {'token':result['token'],'expires_at':result['expires_at'],'user':result['user'],'synthetic':store.synthetic}
        @app.get(route_prefix+'/mobile/me')
        @owned()
        def native_me():return {'owner_id':store.owner_id,'synthetic':store.synthetic,'public_gate':'CLOSED'}
        @app.post(route_prefix+'/mobile/logout')
        @owned()
        def native_logout():
            from mobile_auth import logout_mobile
            logout_mobile(request.headers.get('Authorization'));return {'revoked':True}
    @app.post(route_prefix+'/login')
    def login():
        data=payload()
        if set(data)!={'username','password'}:raise ValueError('Provide preview credentials only.')
        if not all(isinstance(data[k],str) and len(data[k])<=500 for k in data):raise ValueError('Check preview credentials.')
        with closing(store.connect()) as con:row=con.execute('SELECT id,password FROM users WHERE username=?',(data['username'],)).fetchone()
        if not row or row['id'] not in allow or not check_password_hash(row['password'],data['password']):
            return jsonify(error='Invalid preview credentials.',code='unauthorized'),401
        session.clear();session['id']=row['id'];session['alpha_csrf']=token_urlsafe(32);session.permanent=True
        return {'authenticated':True,'csrf':session['alpha_csrf']}
    @app.post(route_prefix+'/logout')
    @owned()
    def logout():
        if not compare_digest(request.headers.get('X-Alpha-CSRF',''),session.get('alpha_csrf','not-a-token')):return jsonify(error='CSRF token required.'),403
        session.clear();return {'authenticated':False}
    @app.get(route_prefix+'/status')
    @owned()
    def status():
        from progress_storage import current_day
        return {**service.status(),'csrf':session.get('alpha_csrf',''),'enabled':app.config['ALPHA_ENABLED'] and not service.paused(),
            'acceptance_allowed':app.config['ALPHA_ACCEPTANCE_ALLOWED'],'generation_enabled':bool(engine and engine.enabled),'today':current_day().isoformat()}
    @app.get(route_prefix+'/onboarding-defaults')
    @owned()
    def onboarding_defaults():
        # Reuse the existing PocketPT assessment/profile where it already
        # supplies these facts. The owner can review and correct them in-app.
        import training_coach as coach
        with closing(store.connect()) as con:
            row=con.execute('SELECT age,weight,height,gender,goal,trainingEnvironment,activity FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1',(store.owner_id,)).fetchone()
        if not row:return {'body_details':None,'profile':None}
        body=dict(row)
        from .integrated import coaching_body
        return {'body_details':coaching_body(body),'profile':coach.get_profile(store.owner_id,body)}
    @app.put(route_prefix+'/assessment')
    @owned(write=True)
    def assessment():
        data=payload();return service.save_assessment(data.get('assessment'),data.get('expected_revision'))
    @app.put(route_prefix+'/screening')
    @owned(write=True)
    def screening():
        data=payload();return service.save_screen(data.get('screening'),data.get('expected_revision'))
    @app.post(route_prefix+'/authority')
    @owned(write=True)
    def authority():
        data=payload();a,token,state=service.authority(data.get('roadmap'),data.get('start_date'))
        return {**a.export(),'assessment_token':token,'state_revision':state['revision'],
            'import_version':'alpha.reviewed-import.v1','human_review_required':True}
    @app.post(route_prefix+'/import')
    @owned(write=True)
    def import_reviewed():
        data=payload();return service.import_programme(data.get('request_key'),data.get('raw_bundle')),201
    @app.get(route_prefix+'/candidates/<int:identity>')
    @owned()
    def candidate(identity):return service.candidate(identity)
    @app.post(route_prefix+'/candidates/<int:identity>/units')
    @owned(write=True)
    def candidate_units(identity):return service.select_units(identity,payload()),201
    @app.post(route_prefix+'/candidates/<int:identity>/review')
    @owned(write=True)
    def review(identity):return service.review(identity,payload())
    @app.post(route_prefix+'/candidates/<int:identity>/accept')
    @owned(write=True,activation=True)
    def accept(identity):
        data=payload();return service.accept(identity,data.get('expected_revision'),data.get('confirm_acceptance'))
    @app.get(route_prefix+'/plan')
    @owned()
    def plan():return {'plan':service.plan(request.args.get('candidate_id',type=int))}
    @app.get(route_prefix+'/diary')
    @owned()
    def diary():
        day=request.args.get('date')
        workout_id=request.args.get('workout_id',type=int)
        if 'workout_id' in request.args and (workout_id is None or workout_id<1):
            raise ValueError('Choose a valid workout.')
        if workout_id is not None:
            from training_diary import _workout
            from training_coach import WEEKDAYS,week_index
            from tracking_dates import validate_date
            selected=validate_date(day)
            with closing(store.connect()) as con:
                workout=_workout(con,store.owner_id,workout_id)
                plan=con.execute('SELECT * FROM training_plans WHERE id=? AND user_id=?',(workout['plan_id'],store.owner_id)).fetchone()
            if (not plan['effective_from'] or day<plan['effective_from'] or
                WEEKDAYS[selected.weekday()]!=workout['day_name'] or week_index(plan,day)!=workout['week_index']):
                raise TrackingNotFound('This workout is not scheduled for that date.')
        return get_training_diary(store.owner_id,day,workout_id,
                                  progression_service=service if app.config['ALPHA_ENABLED'] else None)
    @app.put(route_prefix+'/exercises/<int:identity>/sets')
    @owned(write=True)
    def actuals(identity):return set_exercise_sets(store.owner_id,identity,payload())
    @app.post(route_prefix+'/observations')
    @owned(write=True)
    def observations():
        data=payload();return service.save_observation(data.get('report'),data.get('request_key'))
    @app.get(route_prefix+'/manual-review')
    @owned()
    def manual_review():return service.manual_review()
    @app.post(route_prefix+'/concerns/<int:identity>/resolve')
    @owned(write=True)
    def resolve_concern(identity):return service.resolve_concern(identity,payload())
    @app.post(route_prefix+'/manual-proposals')
    @owned(write=True)
    def manual_proposal():return service.propose_adjustment(payload()),201
    @app.post(route_prefix+'/rollback')
    @owned(write=True,activation=True)
    def rollback():
        data=payload();return service.rollback(data.get('expected_revision'),data.get('candidate_id'))
    @app.post(route_prefix+'/pause')
    @owned(write=True)
    def pause():
        service.pause()
        app.config['ALPHA_ENABLED']=False;app.config['ALPHA_ACCEPTANCE_ALLOWED']=False
        return {'enabled':False,'history_readable':True,'reenable_requires_server_operator':True}
    @app.post(route_prefix+'/generate')
    @owned(write=True)
    def generation_disabled():
        if engine is None:return jsonify(error='Autonomous paid generation is disabled in this alpha.',code='generation_disabled'),403
        data=payload();return engine.prepare(data.get('request_key'),data.get('start_date')),201
    @app.get(route_prefix+'/generations')
    @owned()
    def generations():
        if engine is None:return {'jobs':[]}
        with closing(store.connect()) as con:
            identities=[r[0] for r in con.execute('SELECT id FROM alpha_generation_jobs WHERE owner_id=? ORDER BY created_at DESC,rowid DESC LIMIT 20',(store.owner_id,))]
        return {'jobs':[engine.job(i) for i in identities]}
    @app.get(route_prefix+'/generations/<identity>')
    @owned()
    def generation_status(identity):
        if engine is None:raise ValueError('Generation is not configured.')
        return engine.job(identity)
    @app.post(route_prefix+'/generations/<identity>/start')
    @owned(write=True)
    def generation_start(identity):
        if engine is None:raise ValueError('Generation is not configured.')
        if payload().get('confirm_paid_generation') is not True:raise ValueError('Explicit generation confirmation required.')
        return engine.start(identity),202
    @app.post(route_prefix+'/generations/<identity>/authorize')
    @owned(write=True)
    def generation_authorize(identity):
        if engine is None:raise ValueError('Generation is not configured.')
        if payload().get('confirm_spending_authorisation') is not True:
            raise ValueError('Explicit owner spending authorisation required.')
        return engine.owner_authorize(identity),201
    if operator_secret is not None:
        if not isinstance(operator_secret,str) or len(operator_secret)<48:raise ValueError('Use a separate strong backend-only operator secret.')
        def operator_only(fn):
            @wraps(fn)
            def check(*args,**kwargs):
                if not compare_digest(request.headers.get('X-Alpha-Operator',''),operator_secret):return jsonify(error='Operator authorisation required.'),401
                return fn(*args,**kwargs)
            return check
        @app.get(route_prefix+'/operator/jobs')
        @operator_only
        def operator_jobs():
            if engine is None:return {'jobs':[]}
            with closing(store.connect()) as con:
                rows=[dict(r) for r in con.execute('SELECT id,input_digest,status,phase,created_at FROM alpha_generation_jobs WHERE owner_id=? ORDER BY rowid DESC LIMIT 20',(store.owner_id,))]
            return {'jobs':rows,'max_requests':2,'reservation_nano':598125000,'public_gate':'CLOSED'}
        @app.post(route_prefix+'/operator/approve')
        @operator_only
        def operator_approve():
            if engine is None:raise ValueError('Generation is not configured.')
            data=payload()
            return engine.approve(data['job_id'],data['approval_id'],data['cap_nano'],data['expires_at'],data['owner_authorisation_reference'])
    return app
