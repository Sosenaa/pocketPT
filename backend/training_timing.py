"""Temporary owner-approved tolerance for calculated workout duration.

Requested minutes remain the target. Apply tolerance once to the smallest
applicable duration; workload and progression requirements remain independent.
"""
OVERRUN_FRACTION = 0.20
TIMING_POLICY = '''Use time limits only where explicitly supplied. Otherwise session durations are
informational estimates. Choose a goal-driven workload and recommend rest the athlete can adjust.
For explicitly limited sessions, include preparation, work and recovery. Calculated duration may exceed the smaller of the labelled session duration
and available day time by up to 20%. This is a temporary product tolerance for timing estimates,
not extra training capacity to fill. Do not reject solely for an overrun within that tolerance.
Never apply the tolerance twice or relax workload, recovery or progression requirements.'''


def estimated_limit_minutes(planned_minutes, available_minutes, allocated_minutes=None):
    limits = [limit for limit in (available_minutes, allocated_minutes) if limit is not None]
    if not limits:
        return None
    if planned_minutes is not None:
        limits.append(planned_minutes)
    return min(limits) * (1 + OVERRUN_FRACTION)
