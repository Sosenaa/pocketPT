"""Twenty isolated accounts and two longitudinal check-ins per actionable programme.

Consumes retained live evaluation results, saves plans/actuals using real app storage,
and calls the real coaching pipeline for each review. No production users are touched.
Run after evaluate_training_coach.py --suite upgrade20. --live authorises provider calls.
Every attempt is retained. Synthetic adherence is labelled and is not a clinical outcome.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import ExitStack, closing
from copy import deepcopy
from datetime import timedelta
import json
from pathlib import Path
import sqlite3
import time
from unittest.mock import patch
from dotenv import load_dotenv
import database
import training_coach as coach
from evaluate_training_coach import upgrade_scenarios, run_case, START
from evaluation_budget import EvaluationBudget


PATTERNS = [
    ('good_progress', 'All targets completed with consistent technique, around three reps in reserve and good recovery. Keep the routine and progress only if justified.', {}),
    ('missed_sessions', 'Missed half the workouts because of work shifts, not physical difficulty. Help fit the plan; do not assume I completed them or increase workload.', {'plan_following': 'partly'}),
    ('poor_recovery', 'Poor sleep from work shifts this week. Low energy and poor recovery; no pain or illness. Repeat or reduce manageable work, not automatic progression.', {'energy': 'low', 'recovery': 'poor', 'difficulty': 'hard'}),
    ('plateau', 'Completed the same targets but have not improved for three weeks. Technique is consistent; do not replace my whole routine just because of a plateau.', {}),
    ('technique_uncertain', 'I am unsure about my technique on the main lift. Do not increase load; help me practise manageable work.', {'technique': 'unsure'}),
    ('new_pain', 'New sharp pain during training, not assessed. What should I do before continuing?', {'recovery': 'poor'}),
    ('equipment_change', 'Cable machine no longer available; dumbbells and other gym equipment are available. Replace affected exercises only.', {}),
    ('no_logs', 'I did not record actual results this week. Please do not infer loads or adherence from ticks or my schedule.', {'plan_following': 'not_yet'}),
    ('time_change', 'Work changed: only 30 minutes per training day now. Preserve useful key exercises and make the schedule feasible.', {}),
    ('returning', 'Missed training last week due to travel. Healthy now, no pain; restart manageably rather than catching up missed sessions.', {'plan_following': 'partly'}),
]
FEEDBACK = {'hunger': 'manageable', 'energy': 'good', 'recovery': 'good', 'difficulty': 'manageable',
            'food_logging': 'partial', 'plan_following': 'mostly', 'technique': 'confident'}


def connect(path):
    con = sqlite3.connect(path, timeout=30); con.row_factory = sqlite3.Row
    return con


def seed_actuals(user_id, programme, start, behaviour):
    from training_diary import set_exercise_sets
    with closing(database.get_db_connection()) as con:
        plan = con.execute('SELECT * FROM training_plans WHERE user_id=? ORDER BY id DESC LIMIT 1', (user_id,)).fetchone()
        rows = con.execute('''SELECT e.*,w.day_name,w.week_index FROM exercises e JOIN workouts w ON e.workout_id=w.id
            JOIN training_plans p ON p.id=w.plan_id WHERE p.user_id=? AND p.id=(SELECT MAX(id) FROM training_plans WHERE user_id=?)
            AND w.week_index=? ORDER BY w.id,e.id''', (user_id, user_id, coach.week_index(plan, start.isoformat()))).fetchall()
    for row in rows:
        day = start+timedelta(days=(coach.WEEKDAYS.index(row['day_name'])-start.weekday())%7)
        if behaviour == 'no_logs' or (behaviour in ('missed_sessions', 'returning') and day.weekday() > 2): continue
        prescription = json.loads(row['prescription_json'])
        targets = [t for t in prescription['targets'] for _ in range(t['repeat'])]
        sets = []
        for i, target in enumerate(targets):
            done = not (behaviour == 'poor_recovery' and i > 0)
            # These are explicitly synthetic observations, never inferred user performance.
            resistance = prescription['kind'] == 'resistance'
            sets.append({'id': f'synthetic-{i}', 'completed': done, 'weight': (target['load_kg'] or 20) if resistance else None,
                         'reps': target['reps_max'] if resistance else None,
                         'seconds': target['seconds'] if not resistance else None,
                         'distance_m': target['distance_m'] if not resistance else None})
        set_exercise_sets(user_id, row['id'], {'date': day.isoformat(), 'sets': sets, 'expected_revision': 0})


def simulate(name, original, result_path, output, index, budget):
    initial = json.loads(result_path.read_text(encoding='utf-8'))
    user_id = index+1
    summary = {'scenario': name, 'synthetic_user_id': user_id, 'checkins': [], 'initial_status': initial['status']}
    programme = initial.get('programme')
    if not programme or programme.get('decision') != 'programme':
        summary['not_prescribed'] = initial.get('error') or programme.get('questions')
        if programme and programme.get('decision') == 'needs_information':
            from weekly_review import save_weekly_checkin
            for week in range(2):
                end=START+timedelta(days=6+7*week)
                saved_path=output/f'{name}-week{week+1}-unresolved.json'
                saved_result=json.loads(saved_path.read_text(encoding='utf-8')) if saved_path.exists() else None
                if saved_result and saved_result.get('status')=='valid' and saved_result.get('expectation_met'):
                    summary['checkins'].append({'behaviour':'unresolved_blocker','status':'valid','decision':saved_result['programme']['decision']})
                    continue
                note='Synthetic follow-up: the previously reported blocker is still unresolved. No programme has been started and no workouts were logged. Do not assume recovery, event completion or new facility access.'
                save_weekly_checkin(user_id,{**FEEDBACK,'plan_following':'not_yet','notes':note,'week_end':end.isoformat()})
                context=coach.build_context(user_id,original['body_details'],end+timedelta(days=1),note)
                result=run_case(f'{name}-week{week+1}-unresolved',context,output,budget)
                summary['checkins'].append({'behaviour':'unresolved_blocker','status':result['status'],'decision':(result.get('programme') or {}).get('decision'),'error':result['error']})
        (output/f'{name}-simulation.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
        return summary
    with closing(database.get_db_connection()) as con, con:
        if not con.execute('SELECT 1 FROM training_plans WHERE user_id=?', (user_id,)).fetchone():
            coach.save_programme(con, user_id, programme, START.isoformat())
    # Each client gets a successful check-in and a different challenge a week later.
    for week, (behaviour, note, feedback) in enumerate([PATTERNS[0], PATTERNS[(index%9)+1]]):
        start = START+timedelta(days=7*week); end = start+timedelta(days=6)
        case_name = f'{name}-week{week+1}-{behaviour}'
        path = output/f'{case_name}.json'
        if path.exists():
            saved_result = json.loads(path.read_text(encoding='utf-8'))
            if saved_result['status'] == 'valid' and saved_result.get('expectation_met'):
                summary['checkins'].append({'behaviour':behaviour,'status':saved_result['status'],'decision':(saved_result.get('programme') or {}).get('decision')})
                if (saved_result.get('programme') or {}).get('decision') == 'programme': programme=saved_result['programme']
                continue
        from weekly_review import save_weekly_checkin
        # All workers use the same simulated current day during each round below.
        # Retry uses retained actuals rather than overwriting prior simulated history.
        with closing(database.get_db_connection()) as con:
            has_actuals = con.execute('SELECT 1 FROM exercise_completions WHERE user_id=? AND entry_date BETWEEN ? AND ?', (user_id,start.isoformat(),end.isoformat())).fetchone()
        if not has_actuals: seed_actuals(user_id, programme, start, behaviour)
        save_weekly_checkin(user_id, {**FEEDBACK, **feedback, 'notes': note, 'week_end': end.isoformat()})
        body = original['body_details']
        if behaviour == 'time_change':
            profile = coach.get_profile(user_id, body); profile['session_minutes'] = 30; coach.save_profile(user_id, profile)
        context = coach.build_context(user_id, body, end+timedelta(days=1), note)
        result = run_case(case_name, context, output, budget)
        if (result.get('programme') or {}).get('decision') == 'programme':
            # Validated proposals are persisted as future revisions; actual snapshots stay intact.
            with closing(database.get_db_connection()) as con, con:
                coach.save_programme(con, user_id, result['programme'], (end+timedelta(days=1)).isoformat())
            programme = result['programme']
        summary['checkins'].append({'behaviour': behaviour, 'status': result['status'], 'decision': (result.get('programme') or {}).get('decision'), 'error': result.get('error')})
    (output/f'{name}-simulation.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    return summary


def main(argv=None,budget=None):
    parser = argparse.ArgumentParser(); parser.add_argument('--live', action='store_true')
    parser.add_argument('--initial', required=True); parser.add_argument('--output', required=True)
    parser.add_argument('--max-cost-usd',type=float,required=True)
    args = parser.parse_args(argv)
    if not args.live: parser.error('Pass --live to authorise live synthetic coaching requests.')
    load_dotenv(); output = Path(args.output); output.mkdir(parents=True, exist_ok=True)
    budget = budget or EvaluationBudget(args.max_cost_usd)
    path = output/'synthetic-users.db'
    with ExitStack() as stack:
        stack.enter_context(patch.object(database, 'get_db_connection', side_effect=lambda: connect(path)))
        database.create_tables()
        stack.enter_context(patch('progress_storage.current_day', return_value=START+timedelta(days=27)))
        cases = upgrade_scenarios()
        with closing(database.get_db_connection()) as con, con:
            for index, (name, context) in enumerate(cases, 1):
                con.execute('INSERT OR IGNORE INTO users(id,username,name,lastname,email,password) VALUES (?,?,?,?,?,?)',
                            (index, f'synthetic-{name}', 'Synthetic', 'Evaluation', f'{name}@example.invalid', '!disabled-synthetic-account'))
                if not con.execute('SELECT 1 FROM user_details WHERE user_id=?', (index,)).fetchone():
                    b = context['body_details']
                    con.execute('INSERT INTO user_details(user_id,age,weight,height,gender,goal,trainingEnvironment,activity) VALUES (?,?,?,?,?,?,?,?)',
                                (index, *(b[k] for k in ('age','weight','height','gender','goal','trainingEnvironment','activity'))))
                con.execute('INSERT OR IGNORE INTO coaching_profiles(user_id,profile_json) VALUES (?,?)', (index,json.dumps(context['profile'])))
        # Cap concurrency; each client is sequential so later reviews see their own earlier results.
        with ThreadPoolExecutor(max_workers=3) as pool:
            futures = [pool.submit(simulate, n, c, Path(args.initial)/f'{n}.json', output, i,budget) for i,(n,c) in enumerate(cases) if (Path(args.initial)/f'{n}.json').exists()]
            summaries = []
            for future in as_completed(futures):
                try: summaries.append(future.result())
                except Exception as error: summaries.append({'simulation_error': f'{type(error).__name__}: {error}'})
        (output/'summary.json').write_text(json.dumps(summaries, indent=2), encoding='utf-8')
        budget_path=output/'budget.json'
        if budget_path.exists():
            attempts=output/'attempts'; attempts.mkdir(exist_ok=True)
            (attempts/f'budget-{time.time_ns()}.json').write_text(budget_path.read_text(encoding='utf-8'),encoding='utf-8')
        budget_path.write_text(json.dumps(budget.summary(),indent=2),encoding='utf-8')
        print(json.dumps(budget.summary()),flush=True)
        print(f'{len(summaries)} simulations written; inspect summary.json and retained traces.', flush=True)


if __name__ == '__main__': main()
