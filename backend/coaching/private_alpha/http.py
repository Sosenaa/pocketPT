"""Separate loopback preview; no import of app.py or paid-generation endpoints."""
from functools import wraps
from contextlib import closing
from datetime import timedelta
from secrets import token_urlsafe,compare_digest
from urllib.parse import urlsplit
import json
from flask import Flask,request,session,jsonify,g
from werkzeug.security import check_password_hash
from coaching.contracts import CoachingError,Owner
from .store import Store
from .service import Service
from training_diary import get_training_diary,set_exercise_sets,SetConflict
from tracking_dates import TrackingNotFound
from .authority import POLICY

def create_preview(store_path,*,secret,root=None,enabled=False,acceptance_allowed=False,owner_ids=None):
    if not isinstance(secret,str) or len(secret)<32:raise ValueError('Use a dedicated preview session secret of at least32characters.')
    store=Store(store_path,**({'root':root} if root is not None else {}))
    allow=frozenset(owner_ids if owner_ids is not None else (store.owner_id,))
    if allow!=frozenset((store.owner_id,)):raise ValueError('Server owner allowlist must match this isolated store.')
    app=Flask('pocketpt_private_alpha');app.secret_key=secret
    app.config.update(ALPHA_ENABLED=enabled is True,ALPHA_ACCEPTANCE_ALLOWED=acceptance_allowed is True,
        MAX_CONTENT_LENGTH=2*1024*1024,SESSION_COOKIE_NAME='pocketpt_private_alpha',SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE='Strict',SESSION_COOKIE_SECURE=False,PERMANENT_SESSION_LIFETIME=timedelta(hours=8))
    service=Service(store);app.extensions['alpha_service']=service;app.extensions['alpha_store']=store
    @app.before_request
    def context():
        g.alpha_scope=store.scope();g.alpha_scope.__enter__()
        origin=request.headers.get('Origin')
        if origin and origin.rstrip('/')!=request.host_url.rstrip('/'):
            return jsonify(error='Use the isolated same-origin preview.',code='forbidden'),403
    @app.teardown_request
    def cleanup(error):
        if hasattr(g,'alpha_scope'):g.alpha_scope.__exit__(None,None,None)
    @app.after_request
    def headers(response):
        response.headers['Cache-Control']='no-store';response.headers['X-Content-Type-Options']='nosniff'
        response.headers['Content-Security-Policy']="default-src 'none'; frame-ancestors 'none'"
        return response
    def owned(write=False,activation=False):
        def decorate(fn):
            @wraps(fn)
            def wrapper(*args,**kwargs):
                identity=session.get('id')
                if type(identity) is not int or identity not in allow:return jsonify(error='Owner-only preview.',code='unauthorized'),401
                Owner(identity)
                if write:
                    if not compare_digest(request.headers.get('X-Alpha-CSRF',''),session.get('alpha_csrf','not-a-token')):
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
    @app.get('/api/private-alpha/health')
    def health():return {'service':'isolated_private_alpha','public_gate':'CLOSED','generation_enabled':False}
    @app.post('/api/private-alpha/login')
    def login():
        data=payload()
        if set(data)!={'username','password'}:raise ValueError('Provide preview credentials only.')
        if not all(isinstance(data[k],str) and len(data[k])<=500 for k in data):raise ValueError('Check preview credentials.')
        with closing(store.connect()) as con:row=con.execute('SELECT id,password FROM users WHERE username=?',(data['username'],)).fetchone()
        if not row or row['id'] not in allow or not check_password_hash(row['password'],data['password']):
            return jsonify(error='Invalid preview credentials.',code='unauthorized'),401
        session.clear();session['id']=row['id'];session['alpha_csrf']=token_urlsafe(32);session.permanent=True
        return {'authenticated':True,'csrf':session['alpha_csrf']}
    @app.post('/api/private-alpha/logout')
    @owned()
    def logout():
        if not compare_digest(request.headers.get('X-Alpha-CSRF',''),session.get('alpha_csrf','not-a-token')):return jsonify(error='CSRF token required.'),403
        session.clear();return {'authenticated':False}
    @app.get('/api/private-alpha/status')
    @owned()
    def status():
        from progress_storage import current_day
        return {**service.status(),'csrf':session['alpha_csrf'],'enabled':app.config['ALPHA_ENABLED'] and not service.paused(),
            'acceptance_allowed':app.config['ALPHA_ACCEPTANCE_ALLOWED'],'generation_enabled':False,'today':current_day().isoformat()}
    @app.put('/api/private-alpha/assessment')
    @owned(write=True)
    def assessment():
        data=payload();return service.save_assessment(data.get('assessment'),data.get('expected_revision'))
    @app.put('/api/private-alpha/screening')
    @owned(write=True)
    def screening():
        data=payload();return service.save_screen(data.get('screening'),data.get('expected_revision'))
    @app.post('/api/private-alpha/authority')
    @owned(write=True)
    def authority():
        data=payload();a,token,state=service.authority(data.get('roadmap'),data.get('start_date'))
        return {**a.export(),'assessment_token':token,'state_revision':state['revision'],
            'import_version':'alpha.reviewed-import.v1','human_review_required':True}
    @app.post('/api/private-alpha/import')
    @owned(write=True)
    def import_reviewed():
        data=payload();return service.import_programme(data.get('request_key'),data.get('raw_bundle')),201
    @app.get('/api/private-alpha/candidates/<int:identity>')
    @owned()
    def candidate(identity):return service.candidate(identity)
    @app.post('/api/private-alpha/candidates/<int:identity>/review')
    @owned(write=True)
    def review(identity):return service.review(identity,payload())
    @app.post('/api/private-alpha/candidates/<int:identity>/accept')
    @owned(write=True,activation=True)
    def accept(identity):
        data=payload();return service.accept(identity,data.get('expected_revision'),data.get('confirm_acceptance'))
    @app.get('/api/private-alpha/plan')
    @owned()
    def plan():return {'plan':service.plan(request.args.get('candidate_id',type=int))}
    @app.get('/api/private-alpha/diary')
    @owned()
    def diary():return get_training_diary(store.owner_id,request.args.get('date'),request.args.get('workout_id',type=int))
    @app.put('/api/private-alpha/exercises/<int:identity>/sets')
    @owned(write=True)
    def actuals(identity):return set_exercise_sets(store.owner_id,identity,payload())
    @app.post('/api/private-alpha/observations')
    @owned(write=True)
    def observations():
        data=payload();return service.save_observation(data.get('report'),data.get('request_key'))
    @app.get('/api/private-alpha/manual-review')
    @owned()
    def manual_review():return service.manual_review()
    @app.post('/api/private-alpha/rollback')
    @owned(write=True,activation=True)
    def rollback():
        data=payload();return service.rollback(data.get('expected_revision'),data.get('candidate_id'))
    @app.post('/api/private-alpha/pause')
    @owned(write=True)
    def pause():
        service.pause()
        app.config['ALPHA_ENABLED']=False;app.config['ALPHA_ACCEPTANCE_ALLOWED']=False
        return {'enabled':False,'history_readable':True,'reenable_requires_server_operator':True}
    @app.post('/api/private-alpha/generate')
    @owned(write=True)
    def generation_disabled():return jsonify(error='Autonomous paid generation is disabled in this alpha.',code='generation_disabled'),403
    return app
