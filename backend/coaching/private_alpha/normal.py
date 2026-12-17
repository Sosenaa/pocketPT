"""Normal PocketPT onboarding and programme actions over the frozen engine."""
from contextlib import closing
from datetime import timedelta
import os
import time
import uuid

from . import cohort
from .generation import Generation
from .service import Service
from .shared_store import SharedDatabaseStore
from .accounting import RESERVE


def service_for(user_id):
    cohort.ensure_user(user_id)
    return Service(SharedDatabaseStore(user_id))


def save_readiness(user_id, answers):
    from progress_storage import current_day
    service = service_for(user_id)
    state = service.status()['state']
    if state['screen_id']:
        return service.status()
    return service.save_screen({**answers, 'observed_on': current_day().isoformat()}, state['revision'])


def begin_training(user_id):
    """Start once under the operator-approved shared budget. Never retry a dispatch."""
    if (os.environ.get('POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED') != '1' or
        os.environ.get('POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED') != '1' or
        not cohort.spending_enabled()):
        raise ValueError('Training generation is temporarily unavailable. Your details are saved.')
    from progress_storage import current_day
    service = service_for(user_id)
    engine = Generation(service, enabled=True, cohort_budget=True)
    with closing(service.store.connect()) as con:
        active = con.execute('''SELECT 1 FROM alpha_state s JOIN alpha_candidates c
            ON c.id=s.active_candidate AND c.owner_id=s.owner_id
            WHERE s.owner_id=? AND c.assessment_id=s.assessment_id''', (user_id,)).fetchone()
        if active:
            raise ValueError('Your current programme is already active.')
        token = service.repo._state_token(con, user_id)
        existing = con.execute("SELECT id FROM alpha_generation_jobs WHERE owner_id=? AND context_token=? AND status IN ('awaiting_authorisation','queued','running','awaiting_review') ORDER BY rowid DESC LIMIT 1", (user_id,token)).fetchone()
    if existing:
        return engine.job(existing['id'])
    job = engine.prepare(uuid.uuid4().hex, (current_day() + timedelta(days=1)).isoformat())
    engine.approve(job['id'], 'shared-' + uuid.uuid4().hex, 3 * RESERVE,
        int(time.time() + 3600), 'Owner-approved application-wide testing budget')
    return engine.start(job['id'])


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
