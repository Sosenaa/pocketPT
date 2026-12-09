"""Additive opt-in API. No startup migration, default client or paid call."""
from functools import wraps
from datetime import timedelta
from flask import Blueprint, current_app, jsonify, request, session
from ..contracts import CoachingError, Owner
from ..feature import require_new_creation
from ..planning import PlanningService
from .bootstrap import default_registry
from .sqlite_store import SQLiteCoachingRepository
from .lifecycle_store import LifecycleRepository


class ConfiguredProvider:
    def __init__(self): self.instance=None
    @property
    def mode(self): return getattr(self.instance,'mode','not_called')
    def complete(self,task):
        if self.instance is None:
            factory=current_app.config.get('COACHING_V2_PROVIDER_FACTORY')
            if not callable(factory):
                raise CoachingError('provider_unconfigured','Configure an explicitly approved local provider before generating.')
            self.instance=factory()
        return self.instance.complete(task)


def install(app,login_required):
    app.config.setdefault('COACHING_V2_ENABLED',False)
    app.config.setdefault('COACHING_LIFECYCLE_ENABLED',False)
    bp=Blueprint('coaching_v1',__name__,url_prefix='/api/coaching/v1')

    def service():
        import database
        registry=current_app.config.get('COACHING_V2_REGISTRY')
        if registry is None:
            registry=default_registry()
        return PlanningService(registry,LifecycleRepository(database.get_db_connection))

    def endpoint(fn,creation=True):
        @wraps(fn)
        @login_required
        def wrapped(*args,**kwargs):
            try:
                if creation: require_new_creation(current_app.config)
                return fn(*args,**kwargs)
            except CoachingError as error:
                code=404 if error.code=='not_found' else 409 if error.code in ('stale_revision','idempotency_conflict','invalid_state') else 503 if error.code in ('engine_disabled','migration_required','provider_unconfigured') else 422
                return jsonify({'error':str(error),'code':error.code}),code
            except (TypeError,ValueError,KeyError):
                return jsonify({'error':'Check the roadmap request or generated proposal.','code':'invalid_input'}),422
            except Exception:
                current_app.logger.warning('Coaching proposal failed; existing programme retained.')
                return jsonify({'error':'The proposal could not finish. Your active programme is unchanged.','code':'generation_failed'}),502
        return wrapped

    def read_endpoint(fn): return endpoint(fn,creation=False)

    @bp.get('/disciplines')
    @read_endpoint
    def disciplines():
        from dataclasses import asdict
        return jsonify({'schema_version':1,'creation_enabled':current_app.config.get('COACHING_V2_ENABLED') is True,
                        'lifecycle_enabled':current_app.config.get('COACHING_LIFECYCLE_ENABLED') is True,
                        'disciplines':[asdict(m) for m in service().registry.manifests()]})

    @bp.post('/roadmap-proposals')
    @endpoint
    def propose():
        import training_coach
        from app import getUserData
        from progress_storage import current_day
        from tracking_dates import validate_date
        payload=request.get_json(silent=True)
        if not isinstance(payload,dict) or set(payload)-{'discipline_id','goal','request_key','start_date','assessment','assessment_version'}:
            raise CoachingError('invalid_input','Provide discipline, goal and a request key.')
        start=validate_date(payload.get('start_date') or (current_day()+timedelta(days=1)).isoformat())
        if start<=current_day() or start>current_day()+timedelta(days=90):
            raise CoachingError('invalid_input','Choose a future start within the local preview window.')
        body=getUserData()
        if not body: raise CoachingError('invalid_input','Save your athlete assessment first.')
        context=training_coach.build_context(session['id'],body,start)
        context=service().repository.augment_context(Owner(session['id']),context)
        context['_lifecycle_enabled']=current_app.config.get('COACHING_LIFECYCLE_ENABLED') is True
        context.update(discipline_assessment=payload.get('assessment',{}),assessment_version=payload.get('assessment_version',1))
        result=service().propose(Owner(session['id']),payload.get('request_key'),payload.get('discipline_id'),
                                 payload.get('goal'),context,ConfiguredProvider())
        return jsonify(result),201 if result['status']=='proposal' else 200

    @bp.post('/proposals/<int:roadmap_id>/accept')
    @endpoint
    def accept(roadmap_id):
        from progress_storage import current_day
        payload=request.get_json(silent=True)
        if not isinstance(payload,dict) or set(payload)!={'expected_revision'}:
            raise CoachingError('invalid_input','Provide the expected active roadmap revision.')
        return jsonify(service().repository.accept(Owner(session['id']),roadmap_id,payload['expected_revision'],current_day()))

    @bp.get('/roadmaps/current')
    @read_endpoint
    def current():
        repository=service().repository
        result=repository.current(Owner(session['id'])) if repository.installed() else None
        return jsonify({'schema_version':1,'current':result,'legacy_without_roadmap':result is None})

    @bp.post('/reviews/<int:decision_id>/accept')
    @endpoint
    def accept_review(decision_id):
        payload=request.get_json(silent=True)
        if not isinstance(payload,dict) or set(payload)!={'expected_revision'}:
            raise CoachingError('invalid_input','Provide the expected roadmap revision.')
        from progress_storage import current_day
        return jsonify(service().repository.accept_review(Owner(session['id']),decision_id,payload['expected_revision'],current_day(),
            allow_lifecycle=current_app.config.get('COACHING_LIFECYCLE_ENABLED') is True))

    @bp.post('/review-reports')
    @endpoint
    def review_report():
        from progress_storage import current_day
        from ..resistance.assessment import validate_report
        if current_app.config.get('COACHING_LIFECYCLE_ENABLED') is not True:
            raise CoachingError('engine_disabled','Lifecycle development is disabled pending review.')
        payload=request.get_json(silent=True)
        if not isinstance(payload,dict) or set(payload)-{'request_key','report','supersedes_id'}:
            raise CoachingError('invalid_input','Provide a structured report and immutable request key.')
        report=validate_report(payload.get('report'),current_day())
        return jsonify(service().repository.save_report(Owner(session['id']),payload.get('request_key'),report,payload.get('supersedes_id'))),201

    @bp.get('/review-reports/current')
    @read_endpoint
    def current_report():
        from progress_storage import current_day
        return jsonify({'current':service().repository.latest_report(Owner(session['id']),current_day())})

    @bp.get('/decisions')
    @read_endpoint
    def decisions():
        return jsonify({'schema_version':1,'decisions':service().repository.history(Owner(session['id']))})

    @bp.post('/reviews')
    @endpoint
    def review():
        from app import getUserData
        from progress_storage import current_day
        import training_coach
        payload=request.get_json(silent=True)
        if not isinstance(payload,dict) or set(payload)-{'feedback'} or not isinstance(payload.get('feedback',''),str) or len(payload.get('feedback',''))>2000:
            raise CoachingError('invalid_input','Provide concise review feedback.')
        enabled=current_app.config.get('COACHING_LIFECYCLE_ENABLED') is True
        body=getUserData()
        if not body:raise CoachingError('invalid_input','Complete your saved profile before reviewing training.')
        context=training_coach.build_context(session['id'],body,current_day()+timedelta(days=1),payload.get('feedback',''),history_days=56 if enabled else 28)
        context=service().repository.augment_context(Owner(session['id']),context)
        context['_lifecycle_enabled']=enabled
        return jsonify(service().review(Owner(session['id']),context,payload.get('feedback',''),ConfiguredProvider()))

    app.register_blueprint(bp)
