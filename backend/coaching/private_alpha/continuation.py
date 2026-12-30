"""Eligibility for normal continuation after an accepted block expires."""
from collections import defaultdict
from datetime import timedelta
import json

from coaching.disciplines.hypertrophy_lifecycle import RULES, fresh_report
from coaching.resistance.observations import number
from tracking_dates import validate_date
from training_review_policy import recent_week
from . import concerns


def required(workout):
    return [e for e in workout['exercises'] if not e['prescription'].get('optional')]


def working(rows):
    return [row for row in rows if row.get('set_type') == 'working']


def diary_targets(exercise):
    """Expand the diary target rows and carry over their separately typed RIR."""
    typed = [t for t in exercise['typed_prescription']['sets'] for _ in range(t['repeat'])]
    targets = [t for t in exercise['targets'] for _ in range(t['repeat'])]
    return [{**target, 'repeat': 1, 'rir': typed[i]['rir']} for i, target in enumerate(targets)]


def workout_evidence(plan, logs, today):
    from .service import completion_recorded

    actual = {(r['date'], r['workout_id'], r['exercise_id']): r for r in logs}
    outcomes = []
    for workout in plan['workouts'] if plan else ():
        exercises = required(workout)
        if not exercises or validate_date(workout['date']) > today:
            continue
        records = [actual.get((workout['date'], workout['id'], e['exercise_id']), {}) for e in exercises]
        if all(measured_session(e['prescription'], r) for e, r in zip(exercises, records)):
            status = 'recorded_complete'
        elif all(r.get('skipped') is True and r.get('is_complete') is False for r in records):
            status = 'confirmed_skipped'
        elif any(completion_recorded(r) or any(s.get('completed') for s in working(r.get('sets', [])))
                 for r in records):
            status = 'recorded_partial'
        else:
            status = 'unknown'
        outcomes.append({'workout_id': workout['id'], 'date': workout['date'], 'status': status})
    return outcomes


def measured_session(prescription, record):
    from .service import completion_recorded
    if not completion_recorded(record):
        return False
    if prescription.get('alpha_policy') or 'typed_prescription' in prescription or 'kind' not in prescription:
        return not any(s.get('completed') and (s.get('rir') is None or s.get('reps') is None)
                       for s in working(record.get('sets', [])))
    rows = record.get('sets', [])
    if not rows or len(rows) != sum(t['repeat'] for t in prescription.get('targets', [])):
        return False
    fields = ('seconds', 'distance_m')
    if prescription['kind'] == 'resistance':
        fields = ('reps',)
    elif prescription['kind'] == 'timed':
        fields = ('seconds',)
    return all(s.get('completed') and any((s.get(field) or 0) > 0 for field in fields) for s in rows)


def _hold(code, message):
    raise ValueError(f'{code}. {message}')


def measured_working_sets(exercise, record):
    p = exercise['prescription']
    actual = working(record.get('sets', []))
    targets = working(p['targets'])
    unit = p['measurement_unit']
    recorded = record.get('prescription', {})
    if (record.get('is_complete') is not True or record.get('exercise_key') != p['exercise_key']
            or record.get('measurement_unit') != unit or recorded.get('exercise_key') != p['exercise_key']
            or working(recorded.get('targets', [])) != targets
            or not targets or len(actual) != len(targets) or unit == 'kg_assistance'):
        return None
    for s in actual:
        if (s.get('completed') is not True or not number(s.get('rir'), 0, 10)
                or type(s.get('reps')) is not int or not 1 <= s['reps'] <= 100):
            return None
        if unit in ('bodyweight', 'band_setup'):
            if s.get('weight') is not None or (unit == 'band_setup' and not s.get('setup_note', '').strip()):
                return None
        elif not number(s.get('weight')):
            return None
    return actual


def replacement_needed(previous, current):
    """Recognise an incompatible accepted prescription after a saved constraint change."""
    profile_fields = ('primary_goal', 'sport', 'equipment', 'limitations', 'available_days',
                      'session_minutes', 'requested_sessions_per_week', 'committed_days',
                      'event_date', 'event_type', 'training_objective', 'body_composition_goal')
    old_profile, new_profile = previous['profile'], current['profile']
    return (any(old_profile.get(field) != new_profile.get(field) for field in profile_fields)
            or previous['body_details']['trainingEnvironment'] != current['body_details']['trainingEnvironment']
            or previous.get('session_time_limits', {}) != current.get('session_time_limits', {}))


def assess(service, con, state, today):
    """Use the caller's write transaction. Return a receipt for a repeat only."""
    identity = state['active_candidate']
    if not identity:
        return None
    candidate = service._row(con, 'alpha_candidates', identity)
    if candidate['status'] != 'accepted' or not candidate['plan_id']:
        _hold('accepted_programme_required', 'Open and review your current programme before continuing.')
    if state['screen_id'] and candidate['screen_id'] != state['screen_id']:
        # A new capability screen cannot silently repeat a prescription built
        # for the old exercise eligibility set, even when the profile is same.
        return None
    assessment_changed = candidate['assessment_id'] != state['assessment_id']
    if assessment_changed:
        before = service._row(con, 'alpha_assessments', candidate['assessment_id'])
        current = service._row(con, 'alpha_assessments', state['assessment_id'])
        if replacement_needed(json.loads(before['body_json']), json.loads(current['body_json'])):
            # Replacing an incompatible plan requires a new reviewed prescription.
            # Readiness and unresolved concerns are checked before this decision.
            return None
    plan = service._plan(con, identity)
    evidence_end = max(today, validate_date(plan['effective_until']))
    owner = service.owner.user_id
    reports = concerns.load_reports(con, owner)
    if concerns.unresolved(con, owner, today, reports):
        raise ValueError(concerns.HOLD_MESSAGE)
    reports = sorted(((identity, report) for identity, report in reports if report['observed_on'] <= today.isoformat()),
                     key=lambda item: (item[1]['observed_on'], item[0]))

    logs = service._logs(con)
    outcomes = workout_evidence(plan, logs, evidence_end)
    gaps = [r for r in outcomes if r['status'] != 'recorded_complete']
    if outcomes and not gaps:
        return None
    if plan.get('provenance', {}).get('generation_contract') == 'activity-block.1':
        _hold('incomplete_activity_results', 'Record the missing intervals and recovery before reviewing progression.')
    if assessment_changed:
        _hold('continuation_assessment_changed', 'Your training details changed and the previous block has gaps. Record completed work or request an individual review before continuing.')
    last_gap = max(gaps, key=lambda r: r['date']) if gaps else None
    later = defaultdict(list)
    for workout in plan['workouts']:
        if required(workout) and last_gap and last_gap['date'] < workout['date'] <= evidence_end.isoformat():
            later[workout['day_name']].append(workout)
    weekdays = {w['day_name'] for w in plan['workouts'] if required(w)}
    count = RULES['progress_exposures']
    if not weekdays or any(len(later[d]) < count for d in weekdays):
        status = last_gap['status'] if last_gap else 'unknown'
        _hold(f'continuation_{status}', 'There are too few comparable sessions after the last training gap. Save any missing results for work you did. If the block ended without those sessions, request an individual training review.')
    selected = [w for d in sorted(weekdays) for w in later[d][-count:]]
    latest_session = max(w['date'] for w in selected)
    report_id, report = reports[-1] if reports else (None, None)
    # The existing specialist weekly review defines freshness. Hard difficulty
    # can coexist with good recovery for a repeat. It cannot earn progression.
    review_date = (today + timedelta(days=1)).isoformat()
    first, _ = recent_week({'effective_from': review_date})
    if (latest_session < first or not fresh_report({'review_report': report, 'effective_from': review_date})
            or report['observed_on'] < latest_session or report['recovery'] != 'good'
            or report['technique'] != 'confident' or report['energy'] != 'good'
            or report['difficulty'] == 'unknown' or report['limitations']['status'] != 'none'
            or report['interruption_days'] or any(e['effort'] == 'too_hard' for e in report['exercise_feedback'])):
        _hold('continuation_recovery_unconfirmed', 'Record a current check-in covering recovery, technique, energy, difficulty and limitations after your recent training.')
    actual = {(r['date'], r['workout_id'], r['exercise_id']): r for r in logs}
    for day in sorted(weekdays):
        series = sorted(later[day], key=lambda w: w['date'])[-count:]
        for earlier, recent in zip(series, series[1:]):
            previous, current = required(earlier), required(recent)
            keys = ('exercise_key','measurement_unit')
            before_slots = [([p[k] for k in keys],working(p['targets'])) for p in (e['prescription'] for e in previous)]
            after_slots = [([p[k] for k in keys],working(p['targets'])) for p in (e['prescription'] for e in current)]
            if before_slots != after_slots:
                _hold('continuation_incomparable', 'Review the changed exercise prescriptions before repeating this block.')
            for p, c in zip(previous, current):
                before = measured_working_sets(p, actual.get((earlier['date'], earlier['id'], p['exercise_id']), {}))
                after = measured_working_sets(c, actual.get((recent['date'], recent['id'], c['exercise_id']), {}))
                if not before or not after or any(x.get('setup_note') != y.get('setup_note') for x, y in zip(before, after)):
                    _hold('continuation_incomparable', 'Review the actual reps, effort, load or equipment setup for the recent matching sessions.')
                targets = working(c['prescription']['targets'])
                if any(y['reps'] < max(x['reps'], t['reps_min']) or y['rir'] < x['rir']
                       or (x['weight'] is not None and y['weight'] < x['weight'])
                       for x, y, t in zip(before, after, targets)):
                    _hold('continuation_performance_declined', 'Recent matching sets show less performance or higher effort. Review the recorded results and training conditions before repeating.')
    return {'policy': 'p01-reviewed-repeat.v1', 'reason_code': 'later_comparable_evidence',
            'candidate_id': identity, 'candidate_digest': candidate['digest'], 'history_complete': False,
            'progression_allowed': False, 'last_gap': last_gap, 'report_id': report_id,
            'sessions': [{'date': w['date'], 'workout_id': w['id']} for w in selected]}


def final_week_workouts(plan):
    end = validate_date(plan['effective_until'])
    return [w for w in plan['workouts'] if end - timedelta(days=6) <= validate_date(w['date']) <= end]


def verify_repeat(plan, block, units):
    """Reject changes to the accepted working prescription, including inferred load."""
    final_week = final_week_workouts(plan)

    def dose(exercise, unit, targets):
        return (exercise['exercise_key'], unit, exercise.get('optional', False),
                [(t['reps_min'], t['reps_max'], t['rest_seconds'], t['rir'], t['load_kg'])
                 for t in working(targets) for _ in range(t['repeat'])])

    baseline = {w['day_name']: [dose(e['prescription'], e['prescription']['measurement_unit'],
                e['prescription']['targets']) for e in w['exercises']] for w in final_week if w['exercises']}
    proposed = {w['day_name']: [dose(e, units[e['exercise_key']], e['typed_prescription']['sets'])
                for e in w['exercises']] for w in block['weeks'][0]['workouts'] if w['exercises']}
    saved = {w['day_name']: [dose(e, units[e['exercise_key']], diary_targets(e))
             for e in w['exercises']] for w in block['weeks'][0]['workouts'] if w['exercises']}
    if not baseline or proposed != baseline or saved != baseline:
        _hold('continuation_prescription_changed', 'The reviewed work could not be repeated under current validation. Review the current prescription before continuing.')
