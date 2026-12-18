"""Normal PocketPT onboarding and programme actions over the frozen engine."""
from datetime import timedelta
import os
from coaching.contracts import CoachingError

from . import cohort
from .generation import Generation
from .service import Service
from .shared_store import SharedDatabaseStore


def service_for(user_id):
    cohort.ensure_user(user_id)
    return Service(SharedDatabaseStore(user_id))


def save_readiness(user_id, answers, *, setup_attempt=None, replay_only=False):
    from progress_storage import current_day
    service = service_for(user_id)
    if not isinstance(answers,dict) or set(answers)!={'answers','restrictions','attested'}:
        raise CoachingError('invalid_input','Complete and attest the readiness questions.')
    current=service.status()
    observed=(current['screening'] or {}).get('observed_on') if replay_only else None
    return service.save_screen({**answers,'observed_on':observed or current_day().isoformat()},
        current['state']['revision'],setup_attempt=setup_attempt,replay=True,replay_only=replay_only)


def begin_training(user_id, *, setup_attempt=None):
    """Start once under the operator-approved shared budget. Never retry a dispatch."""
    if (os.environ.get('POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED') != '1' or
        os.environ.get('POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED') != '1' or
        not cohort.spending_enabled()):
        raise ValueError('Training generation is temporarily unavailable. Your details are saved.')
    from progress_storage import current_day
    service = service_for(user_id)
    engine = Generation(service, enabled=True, cohort_budget=True)
    return engine.start_shared((current_day()+timedelta(days=1)).isoformat(),setup_attempt=setup_attempt)


def accept_training(user_id, candidate_id, digest, revision, confirmed):
    if confirmed is not True:
        raise ValueError('Review the complete programme before accepting it.')
    service = service_for(user_id)
    candidate = service.candidate(candidate_id)
    if candidate['digest'] != digest:
        raise ValueError('The programme changed. Review it again.')
    if candidate['status']=='accepted':
        status=service.status()
        if status['state']['active_candidate']==candidate_id:
            return status
        raise ValueError('A different programme is active. Open your current programme.')
    if candidate['status'] == 'validated_pending_human_review':
        service.review(candidate_id, {'candidate_digest': digest, 'reviewer_name': 'Account owner',
            'reviewer_role': 'Account owner self-review', 'source_reference': 'In-app programme acceptance',
            'notes': 'Account owner explicitly accepted the displayed programme.',
            'whole_programme_reviewed': True, 'matches_current_athlete': True})
    return service.accept(candidate_id, revision, True)
