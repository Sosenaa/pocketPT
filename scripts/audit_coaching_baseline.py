"""Offline, synthetic diagnostic baseline; never calls AI or opens a user database.

Run with backend/.venv/Scripts/python.exe -B scripts/audit_coaching_baseline.py
--output docs/baselines/coaching-2026-12-08.json. This measures current software
behaviour, not coaching efficacy, clinical safety or an exact production replay.
"""
from copy import deepcopy
import argparse
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'backend'))

import database
import training_audit
import training_coach
from exercise_catalogue import available
from resistance_policy import count_groups
from resistance_structure import blueprint, construct


def context(**changes):
    body = {'age': 32, 'weight': 90, 'height': 174, 'gender': 'male',
            'goal': 'gain_muscle', 'activity': 'medium_activity',
            'trainingEnvironment': changes.pop('environment', 'full_gym')}
    profile = training_coach.validate_profile({
        **training_coach.default_profile(body), 'primary_goal': 'hypertrophy',
        'experience': 'intermediate',
        'available_days': ['Monday', 'Tuesday', 'Thursday', 'Friday'],
        'session_minutes': 60,
        'baseline': 'Synthetic assumption: regular lifting on four days; no measured working loads.',
        **changes,
    })
    return {'body_details': body, 'profile': profile, 'effective_from': '2026-12-08',
            'recent_results': [], 'checkins': [], 'feedback': '',
            'previous_programme': None, 'replaces_plan_id': None}


def summarise(name, raw, policy):
    ctx = training_audit.planning_context(deepcopy(raw))
    design, questions = blueprint(ctx)
    if questions:
        return {'case': name, 'selection_policy': policy, 'questions': questions}
    selections = {}
    for slot in design['slots']:
        preferred = {'hinge': 'deadlift', 'core_flexion': 'cable_crunch',
                     'knee_flexion': 'lying_leg_curl'}.get(slot['pattern'])
        selections[slot['id']] = (preferred if policy == 'available_deadlift_variant'
                                 and preferred in slot['candidates'] else slot['candidates'][0])
    programme = construct(ctx, design, selections,
                          'Synthetic deterministic selection for diagnostic comparison, not an AI coaching judgement.')
    training_coach.validate_programme(programme, ctx)
    audit = training_audit.audit_programme(programme, ctx)
    week = programme['weeks'][0]
    sessions = []
    for session in week['workouts']:
        if not session['exercises']:
            continue
        timing = next(s for s in audit['weeks'][0]['sessions'] if s['day_name'] == session['day_name'])
        sessions.append({'day': session['day_name'], 'focus': session['focus'],
            'estimated_minutes': timing['estimated_minutes'],
            'declared_minutes': session['duration_minutes'],
            'exercises': [{'key': e.get('exercise_key'), 'name': e['name'],
                           'kind': e['kind'], 'targets': e['targets']} for e in session['exercises']]})
    candidate_gaps = []
    catalogue = available(ctx)
    for pattern in sorted({s['pattern'] for s in design['slots']}):
        offered = {k for s in design['slots'] if s['pattern'] == pattern for k in s['candidates']}
        candidate_gaps.append({'pattern': pattern, 'offered': sorted(offered),
            'available_but_not_offered': sorted(e['key'] for e in catalogue
                                               if e['pattern'] == pattern and e['key'] not in offered)})
    doses = [sum(t['repeat'] for t in e['targets'] if t['set_type'] == 'working')
             for s in week['workouts'] for e in s['exercises'] if e['kind'] == 'resistance']
    return {'case': name, 'selection_policy': policy, 'profile': ctx['profile'],
            'environment': ctx['body_details']['trainingEnvironment'],
            'phase': programme['strategy']['phase'], 'sessions': sessions,
            'weekly_working_sets': sum(doses),
            'two_set_exercises': sum(n == 2 for n in doses), 'exercise_count': len(doses),
            'groups': audit['weeks'][0]['groups'], 'regions': audit['weeks'][0]['muscles'],
            'budget': ctx['workload_budget']['groups'],
            'warnings': audit['weeks'][0]['warnings'], 'hard_issues': audit['issues'],
            'candidate_gaps': candidate_gaps,
            'four_weeks_identical': all(w['workouts'] == week['workouts'] for w in programme['weeks'])}


def report():
    # The original screenshot establishes only these keys/counts, not its full
    # week, profile, reps, recovery, persisted plan ID or generator version.
    observed = [('back_squat', 3), ('deadlift', 4), ('leg_extension', 2),
                ('lying_leg_curl', 2), ('standing_calf_raise', 2), ('cable_crunch', 2)]
    session = {'exercises': [{'exercise_key': key, 'kind': 'resistance',
                 'targets': [{'repeat': n, 'set_type': 'working'}]} for key, n in observed]}
    scenarios = [
        ('intermediate_4x60', context()),
        ('advanced_chest_4x60', context(experience='advanced', specific_focus='Chest',
             baseline='Synthetic assumption: four lifting days, 12 chest sets per week, good recovery.')),
        ('beginner_3x45', context(experience='beginner', session_minutes=45,
             available_days=['Monday', 'Wednesday', 'Friday'], baseline='No lifting experience.')),
        ('short_2x25', context(session_minutes=25, available_days=['Monday', 'Thursday'])),
        ('dumbbells_only', context(environment='home', equipment='Dumbbells only; no bench, rack or machines.')),
        ('powerlifting', context(primary_goal='strength', experience='advanced',
             specific_focus='Powerlifting: squat bench deadlift',
             baseline='Synthetic assumption: four years lifting squat bench deadlift regularly.')),
        ('poor_recovery', {**context(), 'checkins': [{'energy': 'low', 'recovery': 'poor'}]}),
        ('hybrid_two_runs', context(available_days=['Monday','Tuesday','Wednesday','Thursday','Friday'],
             secondary_goal='Two easy runs')),
    ]
    source_files = ['resistance_structure.py', 'resistance_policy.py', 'exercise_catalogue.py',
                    'training_audit.py', 'training_coach.py', 'endurance_generation.py']
    # Fail closed if a future helper introduces I/O; diagnostics must remain free
    # of paid requests and independent of actual accounts.
    with (patch.object(database, 'get_db_connection', side_effect=AssertionError('Database access forbidden')),
          patch('sqlite3.connect', side_effect=AssertionError('Database access forbidden')),
          patch('socket.create_connection', side_effect=AssertionError('Network access forbidden')),
          patch('socket.socket.connect', side_effect=AssertionError('Network access forbidden')),
          patch('socket.socket.connect_ex', side_effect=AssertionError('Network access forbidden'))):
        results = [summarise(name, ctx, policy) for name, ctx in scenarios
                   for policy in ('first_allowed', 'available_deadlift_variant')]
    return {'date': '2026-12-08', 'source_revision': '5076419',
        'source_sha256': {p: hashlib.sha256((ROOT/'backend'/p).read_text(encoding='utf-8').encode('utf-8')).hexdigest() for p in source_files},
        'hash_convention': 'SHA-256 of UTF-8 source with normalised LF line endings',
        'method': 'Offline deterministic diagnostic construction and validation. No AI review, provider, user database or network. Candidate selections are controlled inputs, not representative model samples.',
        'original_reproduction': {'status': 'not_reproduced',
            'reason': 'Exact saved client profile, full week, plan ID and deployed generation version unavailable for this audit. No production account records accessed.',
            'reported_session': [{'key': k, 'working_sets': n} for k,n in observed],
            'total_working_sets': sum(n for _,n in observed),
            'single_session_group_credits': count_groups([session]),
            'timing': 'Unknown: screenshot does not establish reps/rest. No timing invented.'},
        'results': results,
        'limitations': ['Synthetic assumptions are explicit; this is not a reproduction of the reported user.',
            'All success signals concern current code contracts, not specialist professional quality.',
            'Fatigue, optimal dose, physical adaptations and safety outcomes are not measured.',
            'No corrective engine change is included; this baseline is for future before/after comparison.']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', type=Path, help='Compare this checkout with a retained baseline')
    args = parser.parse_args()
    data = report()
    if args.check:
        expected = json.loads(args.check.read_text(encoding='utf-8'))
        if data != expected:
            raise SystemExit('Baseline differs; inspect the behavioural/source changes before updating it.')
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    print(json.dumps({'cases': len(data['results']), 'hard_issues': sum(len(r.get('hard_issues',[])) for r in data['results']),
                      'ai_requests': 0, 'original_reproduction': data['original_reproduction']['status']}))


if __name__ == '__main__':
    main()
