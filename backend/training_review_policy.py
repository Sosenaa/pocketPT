"""Product policy: repeat an existing prescription until an adjustment is justified.

Coverage permits a review; it does not establish that progression has been earned.
These are software evidence requirements, not physiological thresholds.
"""
from datetime import date, timedelta
import re


def recent_week(context):
    end = date.fromisoformat(context['effective_from'])
    return (end - timedelta(days=7)).isoformat(), end.isoformat()


def latest_checkin(context):
    first, end = recent_week(context)
    return next((c for c in sorted(context.get('checkins', []), key=lambda c: c.get('week_end', ''), reverse=True)
                 if first <= c.get('week_end', '') < end), {})


def sufficient_results(context):
    """Require actual measurements for every required exercise in the recent week.

    A schedule or a whole-workout tick alone supplies no performance evidence.
    Optional sessions/exercises do not create missing-data requirements.
    """
    first, end = recent_week(context)
    sessions = [s for s in context.get('scheduled_history', [])
                if first <= s['date'] < end and not s.get('optional')]
    checkin = latest_checkin(context)
    if not sessions or any(not checkin.get(k) for k in ('energy', 'recovery', 'difficulty', 'technique')):
        return False
    records = {(r['date'], r.get('exercise_id')): r for r in context.get('recent_results', [])
               if first <= r.get('date', '') < end}
    for session in sessions:
        if not session.get('completed') or not session.get('required_exercise_ids'):
            return False
        for exercise_id in session['required_exercise_ids']:
            record = records.get((session['date'], exercise_id), {})
            rows = record.get('sets', [])
            if not rows or not record.get('is_complete') or any(not row.get('completed') for row in rows):
                return False
            kind = record.get('prescription', {}).get('kind')
            for row in rows:
                if kind == 'resistance':
                    if row.get('weight') is None or not row.get('reps'):
                        return False
                elif not (row.get('seconds') or row.get('distance_m')):
                    return False
    return True


def exercise_preferences_changed(context):
    current=context.get('exercise_preferences')
    if current is None:return False
    before=(context.get('previous_programme') or {}).get('coaching_metadata',{}).get('exercise_preferences') or {}
    return any(set(current.get(k,[]))!=set(before.get(k,[])) for k in ('avoid','prefer'))


def constraints_changed(context):
    previous = context.get('previous_programme') or {}
    metadata = previous.get('coaching_metadata', {})
    snapshot = metadata.get('profile')
    # Legacy plans without a snapshot may still be repeated; do not invent changes.
    return exercise_preferences_changed(context) or bool(snapshot and (snapshot != context['profile'] or
                metadata.get('training_environment') != context.get('body_details', {}).get('trainingEnvironment')))


def reported_need(context):
    # A previously reported concern does not become resolved merely because its
    # check-in is now older than the performance-coverage window.
    checkin = max(context.get('checkins', []), key=lambda c: c.get('week_end', ''), default={})
    if (checkin.get('energy') == 'low' or checkin.get('recovery') == 'poor'
            or checkin.get('difficulty') == 'hard' or checkin.get('technique') == 'unsure'):
        return True
    # Unknown free-text feedback deserves interpretation. Only clearly routine
    # acknowledgements / missing-log reports take the no-AI path; never try to
    # diagnose pain or dismiss an unfamiliar report with keyword matching.
    benign = r'(?:okay|ok|fine|good|good recovery|all good|no changes?|no feedback|no logs?|nothing logged|' \
             r'no (?:training )?(?:data|results)|i (?:did not|didn\'t|haven\'t) (?:log|record)(?: (?:anything|my workouts|actual results|results))?(?: this week)?)'
    for text in (context.get('feedback', ''), checkin.get('notes', '')):
        clauses = [c.strip() for c in re.split(r'[.!;]+', text.replace('’',"'")) if c.strip()]
        observation = r'(?:loads?|weights?|adherence|completion|progress)'
        source = r'(?:ticks?|schedule|plan)'
        no_assumptions = r'(?:please )?(?:do not|don\'t) (?:infer|assume) '+observation+r'(?: (?:or|and) '+observation+r')*(?: from (?:my )?'+source+r'(?: (?:or|and) (?:my )?'+source+r')*)?'
        for clause in clauses:
            if not re.fullmatch(benign, clause, re.I) and not re.fullmatch(no_assumptions, clause, re.I):
                return True
    return False


def hold_without_evidence(context):
    """Return a no-write, no-AI outcome; never create a substitute prescription."""
    previous = context.get('previous_programme')
    if (context.get('_new_programme_requested') or not previous or not previous.get('weeks')
            or constraints_changed(context) or reported_need(context) or sufficient_results(context)):
        return None
    return {'decision': 'keep', 'plan_name': 'Keep your current plan',
            'assessment': 'Your current prescription is unchanged. There are not enough recent logged results to justify progression. You can keep following your plan; log your results when you want your coach to review progress.',
            'questions': [], 'weeks': []}
