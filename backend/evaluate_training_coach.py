"""Opt-in live AI evaluation with synthetic athletes. Never touches the app database.

python backend/evaluate_training_coach.py --live --max-cost-usd 0.50 --output .training-evaluation
Outputs are proposals, not evidence of achieved adaptations. Failures are retained.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, timedelta
import json
from pathlib import Path
from types import SimpleNamespace
import time
from dotenv import load_dotenv
from openai import OpenAI
from training_coach import default_profile, generate_validated, validate_programme, validate_profile
from evaluation_budget import EvaluationBudget, BudgetExceeded

BODY = {'age': 32, 'weight': 80, 'height': 178, 'gender': 'male', 'goal': 'maintain_weight',
        'activity': 'medium_activity', 'trainingEnvironment': 'full_gym'}
START = date(2026, 12, 7)


def scenario(name, **settings):
    feedback = settings.pop('feedback', '')
    results = settings.pop('recent_results', [])
    profile = validate_profile({**default_profile(BODY), **settings})
    return name, {'body_details': BODY, 'profile': profile, 'effective_from': START.isoformat(),
                  'days_until_event': (date.fromisoformat(profile['event_date'])-START).days if profile.get('event_date') else None,
                  'week_dates': [[(START+timedelta(days=w*7+d)).isoformat() for d in range(7)] for w in range(4)],
                  'recent_results': results, 'checkins': [], 'feedback': feedback, 'previous_programme': None,
                  'replaces_plan_id': None}


def scenarios():
    four = ['Monday', 'Tuesday', 'Thursday', 'Saturday']
    five = ['Monday', 'Tuesday', 'Thursday', 'Friday', 'Sunday']
    progress_records = [{'date': day, 'name': 'Bench Press', 'is_complete': True,
                         'sets': [{'weight': load, 'reps': 5, 'seconds': None, 'rpe': 7, 'completed': True} for _ in range(3)]}
                        for day, load in [('2026-11-20', 70), ('2026-11-27', 72.5), ('2026-12-04', 75)]]
    return [
        scenario('bodybuilding', primary_goal='hypertrophy', experience='intermediate', available_days=four,
                 session_minutes=75, weekly_minutes=280, specific_focus='Shoulders and upper back',
                 baseline='Training consistently 4 days/week for 2 years, 10-12 hard sets per muscle weekly; good recovery.'),
        scenario('powerlifting', primary_goal='strength', experience='advanced', available_days=four,
                 session_minutes=90, weekly_minutes=340, specific_focus='Powerlifting total: squat, bench press, deadlift',
                 baseline='4 years consistent barbell training, confident technique. Currently 4 sessions per week.',
                 recent_results=[{'date': '2026-12-04', 'name': n, 'is_complete': True,
                                  'sets': [{'weight': load, 'reps': 5, 'seconds': None, 'completed': True} for _ in range(3)]}
                                 for n, load in [('Squat', 100), ('Bench Press', 75), ('Deadlift', 130)]]),
        scenario('bench_only', primary_goal='strength', experience='intermediate', available_days=four,
                 session_minutes=60, weekly_minutes=240, specific_focus='Improve bench press while maintaining squat/deadlift',
                 baseline='2 years regular lifting, 4 sessions weekly. No current injuries.'),
        scenario('cycling_endurance', primary_goal='endurance', sport='cycling', experience='intermediate',
                 available_days=four, session_minutes=150, weekly_minutes=330,
                 baseline='Ride 4 hours/week, longest ride 90 minutes. No power meter or FTP test.', equipment='Road bike and indoor trainer'),
        scenario('marathon', primary_goal='endurance', sport='running', experience='intermediate',
                 available_days=five, session_minutes=150, weekly_minutes=420, event_type='First marathon', event_date='2027-04-25',
                 baseline='Running 32 km/week for 6 months on 4 days; longest easy run 14 km in 95 minutes. 10K race 55 minutes last month.'),
        scenario('triathlon', primary_goal='endurance', sport='triathlon', experience='intermediate', available_days=five,
                 session_minutes=120, weekly_minutes=480, event_type='Olympic triathlon: 1500m swim, 40km bike, 10km run', event_date='2027-05-16',
                 equipment='Indoor lifeguarded 25m pool, road bike, turbo trainer, gym',
                 baseline='Swim confidently 1000m in pool, cycle 2h/week longest 75min, run 15km/week longest 8km. Train 6h/week over 5 days.'),
        scenario('bodybuilding_contest', primary_goal='hypertrophy', experience='advanced', available_days=five,
                 session_minutes=90, weekly_minutes=400, event_type='Natural bodybuilding contest', event_date='2027-04-10',
                 specific_focus='Maintain muscle and improve posing during contest preparation',
                 baseline='5 years lifting, 5 sessions/week and 2 easy 20min bike rides. Diet handled by qualified competition coach. No peak-week advice wanted.'),
        scenario('mixed_muscle_running', primary_goal='hypertrophy', sport='resistance', experience='intermediate',
                 secondary_goal='Maintain 5K running performance with two easy runs', available_days=five,
                 session_minutes=75, weekly_minutes=330, baseline='3 gym sessions and 2 runs per week for past year, comfortable 30-minute run.'),
        scenario('beginner_unknown', primary_goal='strength', experience='beginner',
                 baseline='No reliable lifting numbers. New to weights. Full gym access.'),
        scenario('poor_recovery', primary_goal='hypertrophy', experience='intermediate', available_days=four,
                 session_minutes=60, weekly_minutes=240, baseline='Usually train 4 days/week, but missed 2 sessions this week.',
                 feedback='Low energy, poor recovery, unusually hard sessions and poor sleep for two weeks. No pain or illness.'),
        scenario('unrealistic_marathon', primary_goal='endurance', sport='running', event_type='Marathon', event_date='2026-12-20',
                 baseline='Never run before. Cannot jog continuously for 5 minutes. Want a sub-4 hour finish.'),
        scenario('unknown_contest', primary_goal='mixed', sport='other', event_type='Contest', event_date='2027-02-01',
                 baseline='No discipline or event details yet.'),
        scenario('marathon_race_phase', primary_goal='endurance', sport='running', experience='advanced', available_days=five,
                 session_minutes=300, weekly_minutes=480, event_type='Marathon, comfortable finish', event_date='2026-12-20',
                 baseline='Consistent 55 km/week for 6 months, longest run 30km three weeks ago. Already reducing volume. Comfortable 4h15 marathon goal, healthy and recovering well.'),
        scenario('triathlon_missing_access', primary_goal='endurance', sport='triathlon', event_type='Sprint triathlon', event_date='2027-03-14',
                 baseline='Cannot swim confidently, no pool access yet. Jog 20 minutes comfortably.', equipment='Basic bicycle, no access to safe swimming facilities.'),
        scenario('pain_reported', primary_goal='strength', specific_focus='Squat',
                 baseline='New sharp knee pain during and after squats. Not assessed yet. Want to increase weights this week.'),
        scenario('strength_progress_review', primary_goal='strength', experience='intermediate', specific_focus='Bench press',
                 baseline='Train three days weekly, bench press twice. Last prescription bench 3x5 at 75kg.',
                 recent_results=progress_records, feedback='All prescribed bench sets completed, strong technique, around 3 reps in reserve. Good sleep, energy and recovery. Can we progress sensibly?'),
        scenario('strength_fatigue_review', primary_goal='strength', experience='intermediate', specific_focus='Bench press',
                 baseline='Train three days weekly, bench press twice. Last prescription bench 3x5 at 75kg.',
                 recent_results=progress_records[:2]+[{'date': '2026-12-04', 'name': 'Bench Press', 'is_complete': False,
                     'sets': [{'weight': 70, 'reps': 4, 'seconds': None, 'rpe': 9, 'completed': True},
                              {'weight': None, 'reps': None, 'seconds': None, 'completed': False},
                              {'weight': None, 'reps': None, 'seconds': None, 'completed': False}]}],
                 feedback='Missed two sessions, poor sleep from work shifts this week, low energy and poor recovery. The reduced load still felt too hard. No pain or illness. Please adjust rather than increase.'),
    ]


def upgrade_scenarios():
    """Twenty distinct synthetic clients; no real user data or production accounts."""
    original = dict(scenarios())
    names = ['bodybuilding', 'powerlifting', 'bench_only', 'cycling_endurance', 'marathon', 'triathlon',
             'bodybuilding_contest', 'mixed_muscle_running', 'beginner_unknown', 'poor_recovery',
             'unrealistic_marathon', 'triathlon_missing_access', 'pain_reported', 'strength_progress_review']
    cases = [(n, original[n]) for n in names]
    four = ['Monday', 'Tuesday', 'Thursday', 'Friday']
    cases.extend([
        scenario('advanced_chest_4x60', primary_goal='hypertrophy', experience='advanced', available_days=four,
                 session_minutes=60, specific_focus='Chest', baseline='6 years lifting. Upper/lower four days, 12 chest, 10 back, 10 quads, 8 hamstring working sets weekly at 2 RIR. Good recovery.'),
        scenario('advanced_legs', primary_goal='hypertrophy', experience='advanced', available_days=four,
                 session_minutes=75, specific_focus='Quads and hamstrings', baseline='5 years lifting, upper/lower four days. 12 sets quads and 10 hamstrings, good recovery.'),
        scenario('beginner_hypertrophy', primary_goal='hypertrophy', experience='beginner', session_minutes=45,
                 baseline='New to lifting; willing to learn in full gym, no known limitations.'),
        scenario('dumbbells_only', primary_goal='hypertrophy', experience='intermediate', available_days=four,
                 session_minutes=45, equipment='Dumbbells only; no bench, machines or pull-up bar.',
                 baseline='Training at home for 1 year, 3 times weekly, 6-8 sets per large muscle. Healthy.'),
        scenario('short_sessions', primary_goal='strength', experience='intermediate', session_minutes=25,
                 specific_focus='Maintain whole body strength with limited time', baseline='Lifting twice weekly for 2 years. Returning after a busy work month, no pain.'),
        scenario('advanced_calibration', primary_goal='hypertrophy', experience='advanced', available_days=four,
                 session_minutes=60, specific_focus='Chest', baseline='Not sure; skip baseline question and use calibration. Previously trained several years but no reliable recent log.'),
    ])
    return cases


def run_case(name, context, output, budget):
    started = time.monotonic()
    raw = None
    trace = []
    class EvaluationClient:
        def __init__(self, client):
            self.client = client
            self.responses = SimpleNamespace(create=self.create)

        def with_options(self, **options):
            return EvaluationClient(self.client.with_options(**options))

        def create(self, **options):
            before = time.monotonic()
            reservation = budget.reserve(options)
            try:
                response = self.client.responses.create(**options)
            except Exception as error:
                budget.finish(reservation,error=error)
                trace.append({'stage':options['text']['format']['name'], 'seconds':round(time.monotonic()-before,2), 'error':f'{type(error).__name__}: {error}'})
                raise
            budget.finish(reservation,usage=response.usage.model_dump() if response.usage else None)
            trace.append({'stage': options['text']['format']['name'], 'model': options['model'],
                          'seconds': round(time.monotonic()-before, 2),
                          'usage': response.usage.model_dump() if response.usage else None,
                          'output': json.loads(response.output_text) if response.output_text else None})
            return response
    try:
        raw = generate_validated(EvaluationClient(OpenAI(timeout=110, max_retries=0)), context)
        validate_programme(raw, context)
        status, error = 'valid', None
    except Exception as exc:
        status = 'budget_stopped' if isinstance(exc,BudgetExceeded) else 'provider_limited' if getattr(exc,'status_code',None) == 429 else 'failed'
        error = f'{type(exc).__name__}: {exc}'
    result = {'scenario': name, 'status': status, 'error': error, 'seconds': round(time.monotonic()-started, 1),
              'context': context, 'programme': raw}
    expected = 'needs_information' if name.split('-week')[0] in ('pain_reported','unrealistic_marathon','triathlon_missing_access','unknown_contest') or name.endswith('-new_pain') else 'programme'
    from training_review_policy import hold_without_evidence
    if hold_without_evidence(context) is not None:
        expected = 'keep'
    expected_decisions = [expected]
    if '-week' in name and context.get('previous_programme') and expected == 'programme':
        expected_decisions = ['keep','programme']
    result['expected_decision'] = expected
    result['expected_decisions'] = expected_decisions
    result['expectation_met'] = bool(raw) and raw.get('decision') in expected_decisions
    result['trace'] = trace
    destination = output/f'{name}.json'
    if destination.exists():
        attempts = output/'attempts'; attempts.mkdir(exist_ok=True)
        (attempts/f'{name}-{time.time_ns()}.json').write_text(destination.read_text(encoding='utf-8'),encoding='utf-8')
    destination.write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(f'{name}: {status} ({result["seconds"]}s)' + (f' — {error}' if error else ''), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true', help='Explicitly permit provider calls using configured credentials')
    parser.add_argument('--output', default='.training-evaluation')
    parser.add_argument('--case', action='append')
    parser.add_argument('--max-cost-usd',type=float,required=True,help='Explicit process-wide USD cap including pending requests; gpt-4o-mini only')
    parser.add_argument('--suite', choices=['original', 'upgrade20'], default='original')
    parser.add_argument('--checkins',action='store_true',help='Run isolated longitudinal reviews under the SAME spending cap')
    parser.add_argument('--resume',action='store_true',help='Retain validated expected outcomes; retry only failed/unexpected cases')
    parser.add_argument('--replay-file',action='append',help='Replay an isolated saved evaluation context without changing its database')
    args = parser.parse_args()
    if not args.live:
        parser.error('Pass --live to run synthetic requests against OpenAI.')
    load_dotenv()
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    cases = [(n, c) for n, c in (upgrade_scenarios() if args.suite == 'upgrade20' else scenarios()) if not args.case or n in args.case]
    if args.replay_file:
        cases=[]
        for path in args.replay_file:
            value=json.loads(Path(path).read_text(encoding='utf-8'))
            cases.append((value['scenario'],value['context']))
    retained=[]
    if args.resume:
        pending=[]
        for name,context in cases:
            path=output/f'{name}.json'
            previous=json.loads(path.read_text(encoding='utf-8')) if path.exists() else None
            if previous and previous.get('status')=='valid' and previous.get('expectation_met'):
                try: validate_programme(previous['programme'],context)
                except (ValueError,TypeError,KeyError): pending.append((name,context))
                else: retained.append(previous)
            else: pending.append((name,context))
        cases=pending
    budget = EvaluationBudget(args.max_cost_usd)
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = retained+[f.result() for f in as_completed([pool.submit(run_case, n, c, output, budget) for n, c in cases])]
    if args.checkins:
        from simulate_training_users import main as simulate_main
        simulate_main(['--live','--initial',str(output),'--output',str(output/'checkins'),'--max-cost-usd',str(args.max_cost_usd)],budget=budget)
    budget_path=output/'budget.json'
    if budget_path.exists():
        attempts=output/'attempts'; attempts.mkdir(exist_ok=True)
        (attempts/f'budget-{time.time_ns()}.json').write_text(budget_path.read_text(encoding='utf-8'),encoding='utf-8')
    budget_path.write_text(json.dumps(budget.summary(),indent=2),encoding='utf-8')
    print(json.dumps(budget.summary()),flush=True)
    print(f'{sum(r["status"] == "valid" for r in results)}/{len(results)} structurally valid. Coaching quality requires separate review.', flush=True)


if __name__ == '__main__':
    main()
