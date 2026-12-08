"""Application opt-in; no environment variable silently enables new semantics."""
from .contracts import CoachingError


def require_new_creation(settings):
    if settings.get('COACHING_V2_ENABLED') is not True:
        raise CoachingError('engine_disabled', 'The new coaching engine is awaiting review.')
