"""Shared HTTP contracts for training plans, actuals and coaching review."""
from contextlib import closing
from functools import wraps

from flask import Blueprint, g, jsonify, request, session
from werkzeug.local import LocalProxy

from tracking_dates import TrackingNotFound
from training_diary import SetConflict, get_training_diary, set_exercise_sets


def install(app, login_required):
    """Mount account-owned training routes directly in the PocketPT app."""
    from coaching.private_alpha.generation import Generation, recover_interrupted
    from coaching.private_alpha.integrated import PREFIX, access_snapshot, register_access_endpoint
    from coaching.private_alpha.service import Service
    from coaching.private_alpha.shared_store import SharedDatabaseStore

    routes = Blueprint('training_programmes', __name__)
    service = LocalProxy(lambda: g.training_service)
    store = LocalProxy(lambda: g.training_service.store)
    engine = LocalProxy(lambda: Generation(g.training_service, enabled=g.training_access['generation_enabled'], cohort_budget=True))

    def enabled():
        return g.training_access['enabled']

    def owned(write=False, activation=False, browser=False):
        def decorate(fn):
            @login_required
            @wraps(fn)
            def view(*args, **kwargs):
                access = access_snapshot(session['id'])
                if not access['allowed'] or access['code'] in ('schema_missing', 'backend_unavailable'):
                    return jsonify(error='Training could not be loaded. Check your connection or contact support.',
                                   code=access['code']), 503
                if write and not browser and not getattr(g, 'mobile_authenticated', False):
                    return jsonify(error='Open the PocketPT app to update training.', code='mobile_required'), 403
                if browser and not access.get('programme_required'):
                    return jsonify(error='Review your current training preferences.', code='training_goal_changed'), 409
                if write and not access['enabled']:
                    return jsonify(error='Programme changes are paused.', code='engine_disabled'), 503
                if activation and not access['acceptance_allowed']:
                    return jsonify(error='Programme acceptance is temporarily unavailable.', code='activation_locked'), 403
                g.training_access = access
                g.training_service = Service(SharedDatabaseStore(session['id']))
                return fn(*args, **kwargs)
            return view
        return decorate

    def payload():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            raise ValueError('Provide a JSON object.')
        return data

    @routes.errorhandler(ValueError)
    def bad_input(error):
        code = getattr(error, 'code', 'invalid_input')
        if isinstance(error, TrackingNotFound) or code == 'not_found':
            status = 404
        elif isinstance(error, SetConflict) or code in ('stale_revision', 'idempotency_conflict', 'invalid_state'):
            status = 409
        elif code == 'engine_disabled':
            status = 503
        else:
            status = 422
        return jsonify(error=str(error), code=code), status

    @routes.after_request
    def private_response(response):
        response.headers['Cache-Control'] = 'private, no-store'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        return response

    @routes.get('/status')
    @owned()
    def status():
        from progress_storage import current_day
        return {**service.status(), 'enabled': enabled(), 'today': current_day().isoformat(),
                'generation_enabled': g.training_access['generation_enabled'],
                'acceptance_allowed': g.training_access['acceptance_allowed']}

    @routes.post('/pause')
    @owned(write=True)
    def pause():
        service.pause()
        return {'enabled': False, 'history_readable': True, 'reenable_requires_server_operator': True}

    register_training_routes(routes, '', store, service, engine, owned, payload, enabled,
                             screening_auth=owned(write=True, browser=True))
    app.register_blueprint(routes, url_prefix='/api/training/programmes')
    app.register_blueprint(routes, url_prefix=PREFIX, name='training_programmes_compatibility')
    register_access_endpoint(app)
    app.add_url_rule('/api/training/programmes/access', 'training_programme_access',
                     app.view_functions['pocketpt_hypertrophy_access'])

    from coaching.private_alpha.cohort import generation_enabled
    if generation_enabled():
        recover_interrupted(SharedDatabaseStore(1))


def register_training_routes(app, route_prefix, store, service, engine, owned, payload, enabled, *, screening_auth=None):
    @app.put(route_prefix+'/screening')
    @(screening_auth or owned(write=True))
    def screening():
        data=payload();return service.save_screen(data.get('screening'),data.get('expected_revision'))
    @app.get(route_prefix+'/candidates/<int:identity>')
    @owned()
    def candidate(identity):return service.candidate(identity)
    @app.post(route_prefix+'/candidates/<int:identity>/units')
    @owned(write=True)
    def candidate_units(identity):return service.select_units(identity,payload()),201
    @app.post(route_prefix+'/candidates/<int:identity>/discard')
    @owned(write=True)
    def discard_candidate(identity):return service.discard(identity)
    @app.post(route_prefix+'/generations/<identity>/cancel')
    @owned(write=True)
    def cancel_generation(identity):
        if engine is None:raise ValueError('Generation is not configured.')
        return engine.cancel(identity)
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
                                  progression_service=service if enabled() else None)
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
