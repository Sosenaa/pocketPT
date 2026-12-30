"""Explainable fitness review rules; suggestions never mutate a saved plan.

Four weekly averages, coverage checks and the 10% comparison band are conservative
product rules, not validated medical thresholds. NHS gradual-strength guidance:
https://www.nhs.uk/live-well/exercise/how-to-improve-strength-flexibility/
"""
from datetime import timedelta
import json
import re
import database
import progress_storage
from tracking_dates import validate_date

CHOICES = {
    "hunger": ("low", "manageable", "high"),
    "energy": ("low", "okay", "good"),
    "recovery": ("poor", "okay", "good"),
    "difficulty": ("easy", "manageable", "hard"),
    "food_logging": ("complete", "partial", "none"),
    "plan_following": ("mostly", "partly", "not_yet"),
    "technique": ("confident", "unsure"),
}


def _alpha_future_review_allowed(user_id):
    from coaching.private_alpha import cohort
    if not cohort.training_enabled():
        return False
    con = database.get_db_connection()
    try:
        row = con.execute("""SELECT s.paused FROM alpha_state s
            JOIN alpha_candidates c ON c.id=s.active_candidate AND c.owner_id=s.owner_id
            WHERE s.owner_id=? AND c.status='accepted' AND c.plan_id IS NOT NULL LIMIT 1""", (user_id,)).fetchone()
        return bool(row and not row['paused'])
    except Exception:
        return False
    finally:
        con.close()


def review_date(value, *, allow_future=False):
    day = validate_date(value) if value is not None else progress_storage.current_day()
    if not allow_future and day > progress_storage.current_day():
        raise ValueError("Choose today or an earlier check-in date.")
    try:
        day - timedelta(days=29)
    except OverflowError:
        raise ValueError("Choose a later check-in date.") from None
    return day


def save_weekly_checkin(user_id, payload):
    end = review_date(payload.get("week_end"), allow_future=_alpha_future_review_allowed(user_id))
    if payload.get("week_end") is None:
        raise ValueError("Choose the week-ending date.")
    feedback = {}
    for key, choices in CHOICES.items():
        value = payload.get(key)
        if not isinstance(value, str) or value not in choices:
            raise ValueError(f"Choose a valid {key.replace('_', ' ')} answer.")
        feedback[key] = value
    notes = payload.get("notes", "")
    if not isinstance(notes, str) or len(notes) > 600:
        raise ValueError("Keep check-in notes to 600 characters or fewer.")
    feedback["notes"] = notes.strip()
    con = database.get_db_connection()
    try:
        with con:
            con.execute("""INSERT INTO weekly_checkins(user_id,week_end,feedback_json) VALUES(?,?,?)
                ON CONFLICT(user_id,week_end) DO UPDATE SET feedback_json=excluded.feedback_json,
                updated_at=CURRENT_TIMESTAMP""", (user_id, end.isoformat(), json.dumps(feedback)))
        return {"week_end": end.isoformat(), **feedback}
    finally:
        con.close()


def comparison_prescription(exercise):
    from coaching.private_alpha.continuation import working

    prescription = exercise['prescription']
    return (prescription.get('exercise_key'), prescription.get('measurement_unit'),
            prescription.get('variant'), prescription.get('equipment_setup'),
            working(prescription.get('targets', [])))


def compare_hypertrophy_sets(before, old, after, new):
    from coaching.private_alpha.continuation import measured_working_sets
    from exercise_history import identity

    _, unit, _, _, targets = comparison_prescription(after)
    weighted = unit in ('kg_total', 'kg_per_hand', 'kg_stack', 'kg_added')
    if not (weighted or unit in ('bodyweight', 'band_setup')) or (
            comparison_prescription(before) != comparison_prescription(after)):
        return None, [], False
    if any(not record.get('prescription') or comparison_prescription(
            {'prescription': record['prescription']}) != comparison_prescription(exercise)
           for exercise, record in ((before, old), (after, new))):
        return None, [], False
    previous = measured_working_sets(before, old)
    latest = measured_working_sets(after, new)
    if not previous or not latest:
        return None, [], False
    pairs = list(zip(previous, latest))
    if any(a.get('setup_note', '') != b.get('setup_note', '') or not identity(old, a)
           or identity(old, a) != identity(new, b) or (weighted and (not a['weight'] or not b['weight']))
           for a, b in pairs):
        return None, [], False
    metrics = ('weight', 'reps', 'rir') if weighted else ('reps', 'rir')
    load_ready = weighted and all(
        a['weight'] == b['weight'] and min(a['reps'], b['reps']) >= t['reps_max']
        and min(a['rir'], b['rir']) >= t['rir'] for (a, b), t in zip(pairs, targets)
    )
    if all(all(a[k] == b[k] for k in metrics) for a, b in pairs):
        return 'steady', latest, load_ready
    if (all(all(b[k] >= a[k] for k in metrics) for a, b in pairs)
            and any((weighted and b['weight'] > a['weight']) or b['reps'] > a['reps'] for a, b in pairs)):
        return 'improved', latest, load_ready
    if all(all(b[k] <= a[k] for k in metrics) for a, b in pairs):
        return 'declining', latest, load_ready
    if weighted and any(b['weight'] > a['weight'] for a, b in pairs) and all(
        b['weight'] >= a['weight'] and a['reps'] >= t['reps_max']
        and t['reps_min'] <= b['reps'] <= t['reps_max']
        and min(a['rir'], b['rir']) >= t['rir'] for (a, b), t in zip(pairs, targets)
    ):
        return 'higher_load_in_range', latest, load_ready
    return None, latest, load_ready


def hypertrophy_performance(con, user_id, end_date):
    from coaching.private_alpha import concerns, continuation
    from coaching.private_alpha.integrated import active_plan_id
    from coaching.private_alpha.service import Service
    from coaching.private_alpha.shared_store import SharedDatabaseStore

    end = end_date.isoformat()
    if not active_plan_id(user_id, end, con):
        return None
    service = Service(SharedDatabaseStore(user_id))
    plan = service._plan(con)
    state = service.state(con)
    candidate = service._row(con, 'alpha_candidates', state['active_candidate'])
    if (state['paused'] or not state['screen_id'] or candidate['assessment_id'] != state['assessment_id']
            or json.loads(service._row(con, 'alpha_screens', state['screen_id'])['body_json'])['status'] != 'completed_no_reported_concerns'):
        return 'readiness', []
    logs = service._logs(con)
    first = (end_date - timedelta(days=6)).isoformat()
    history_start = (end_date - timedelta(days=27)).isoformat()
    outcomes = [workout for workout in continuation.workout_evidence(plan, logs, end_date)
                if workout['date'] >= first]
    if concerns.unresolved(con, user_id, end_date):
        return 'concern', []
    if not outcomes or any(workout['status'] != 'recorded_complete' for workout in outcomes):
        return 'incomplete', []

    records = {(log['date'], log['workout_id'], log['exercise_id']): log for log in logs}
    series = {}
    for workout in sorted(plan['workouts'], key=lambda item: item['date']):
        if history_start <= workout['date'] <= end:
            for exercise in continuation.required(workout):
                key = exercise['prescription']['exercise_key']
                actual = records.get((workout['date'], workout['id'], exercise['exercise_id']), {})
                series.setdefault(key, []).append((workout['date'], exercise, actual))

    findings = []
    for key, sessions in series.items():
        if len(sessions) < 2:
            continue
        (before_date, before, old), (after_date, after, new) = sessions[-2:]
        if before_date == after_date or after_date < first:
            continue
        if after['prescription']['measurement_unit'] not in ('kg_total', 'kg_per_hand', 'kg_stack', 'kg_added'):
            continue
        finding, _, load_ready = compare_hypertrophy_sets(before, old, after, new)
        if load_ready and plan.get('training_goal') != 'maintenance':
            finding = 'ready'
        if finding in ('ready', 'improved', 'steady'):
            findings.append((finding, key, after, before_date, after_date))
    return 'review', findings


def workout_recommendations(con, service, day, workout_id, today):
    """Exercise guidance uses preceding confirmed sessions, independently of weekly review."""
    from coaching.disciplines.hypertrophy_lifecycle import fresh_report, good_report
    from coaching.private_alpha import concerns, continuation
    from exercise_history import identity
    from training_diary import recorded_sets

    if day < today:
        return {}
    state = service.state(con)
    if state['paused'] or not state['active_candidate']:
        return {}
    candidate = service._row(con, 'alpha_candidates', state['active_candidate'])
    if candidate['status'] != 'accepted':
        return {}
    plan = service._plan(con, state['active_candidate'])
    date_key = day.isoformat()
    selected = next((w for w in plan['workouts'] if w['id'] == workout_id and w['date'] == date_key), None)
    if not selected:
        return {}
    screen = (service._row(con, 'alpha_screens', state['screen_id']) if state['screen_id'] else None)
    ready = (screen and candidate['assessment_id'] == state['assessment_id'] == screen['assessment_id']
             and json.loads(screen['body_json'])['status'] == 'completed_no_reported_concerns')

    user_id = service.owner.user_id
    end = day - timedelta(days=1)
    first = (end - timedelta(days=6)).isoformat()
    start = (end - timedelta(days=27)).isoformat()
    logs = [{**json.loads(row['snapshot_json']), 'date': row['entry_date'],
             'workout_id': row['workout_id'], 'exercise_id': row['exercise_id']} for row in con.execute(
        """SELECT c.* FROM exercise_completions c JOIN workouts w ON w.id=c.workout_id
           WHERE c.user_id=? AND w.plan_id=? AND c.entry_date BETWEEN ? AND ?""",
        (user_id, plan['plan_id'], start, date_key))]
    records = {(r['date'], r['workout_id'], r['exercise_id']): r for r in logs}
    reports = concerns.load_reports(con, user_id)
    current = today.isoformat()
    report = max(((report['observed_on'], i, report) for i, report in reports
                  if report['observed_on'] <= current), default=('', 0, None))[2]
    report = fresh_report({'review_report': report, 'effective_from': (today + timedelta(days=1)).isoformat()})
    checkin = con.execute("""SELECT feedback_json FROM weekly_checkins WHERE user_id=?
        AND week_end BETWEEN ? AND ? ORDER BY week_end DESC LIMIT 1""",
        (user_id, (today - timedelta(days=6)).isoformat(), current)).fetchone()
    feedback = json.loads(checkin['feedback_json']) if checkin else None
    concern = (concerns.unresolved(con, user_id, today, reports)
               or report and (report['interruption_days'] or any(
                   item['effort'] == 'too_hard' for item in report['exercise_feedback'])))
    positive = bool(report or feedback) and (not report or good_report(report)) and (
        not feedback or (feedback['recovery'] == 'good' and feedback['energy'] == 'good'
                         and feedback['difficulty'] in ('easy', 'manageable')
                         and feedback['technique'] == 'confident' and feedback['hunger'] != 'high'))

    opportunities = [(w['date'], w['id'], e) for w in plan['workouts']
                     for e in continuation.required(w) if start <= w['date'] <= date_key]
    recommendations = {}
    for exercise in continuation.required(selected):
        _, unit, _, _, targets = signature = comparison_prescription(exercise)
        exercise_id = exercise['exercise_id']
        matching = sorted(((d, w, e['exercise_id'], e) for d, w, e in opportunities
                           if comparison_prescription(e) == signature),
                          key=lambda row: row[:3])
        if (date_key, workout_id, exercise_id) in records:
            continue
        history = [row for row in matching if row[0] <= end.isoformat() and row[:3] in records][-2:]
        result = {'status': 'insufficient', 'message': 'Keep the planned targets and record comparable working sets.',
                  'suggested_load_kg': None, 'previous': None}
        if history:
            latest = history[-1]
            prior_record = records[latest[:3]]
            expected_identity = identity({'prescription': exercise['prescription']}, {})
            measured = [item for item in recorded_sets(prior_record)
                        if item.get('set_type') != 'warmup'
                        and identity(prior_record, item) == expected_identity]
            if measured:
                result['previous'] = {'date': latest[0], 'unit': unit, 'sets': measured}
        if not ready:
            result.update(status='recovery_hold', message='Hold progression until your current training details and readiness are reviewed.')
        elif concern or ((report or feedback) and not positive):
            result.update(status='recovery_hold', message='Hold progression and review your training feedback before increasing demand.')
        elif len(history) == 2 and history[0][0] < history[1][0] and history[1][0] >= first:
            older, latest = history
            latest_record = records.get(latest[:3], {})
            finding, sets, load_ready = compare_hypertrophy_sets(
                older[3], records.get(older[:3], {}), latest[3], latest_record)
            if sets:
                result['previous'] = {'date': latest[0], 'unit': unit, 'sets': sets}
            if finding == 'declining':
                result.update(status=finding, message='Recent matching sets show less performance or higher effort. Avoid an increase and review how the next session feels.')
            elif finding or load_ready:
                observation = {'improved': 'You recorded more reps or load at comparable effort.',
                               'steady': 'Recent load and reps held steady.',
                               'higher_load_in_range': 'You used more resistance within the prescribed rep range and effort.'}.get(finding, '')
                objective = 'Repeat manageable work within the planned targets.'
                expected = identity({'prescription': exercise['prescription']}, {})
                load = sets[0]['weight']
                within_effort = positive and expected and all(
                    identity(latest_record, s) == expected and s['rir'] >= t['rir']
                    for s, t in zip(sets, targets)
                )
                within_range = all(t['reps_min'] <= s['reps'] <= t['reps_max']
                                   for s, t in zip(sets, targets))
                if within_effort and load_ready and plan.get('training_goal') == 'strength':
                    objective = ('The recorded load was manageable across two comparable sessions. '
                                 'Keep the planned reps and effort. Consider a small load increase only if technique stays consistent.')
                elif within_effort and load_ready and plan.get('training_goal') != 'maintenance':
                    objective = ('You reached the top of the rep range at the prescribed effort in two comparable sessions. '
                                 'Consider the smallest practical load increase if you can stay within the prescribed rep range and effort.')
                elif within_effort and within_range:
                    if plan.get('training_goal') not in ('strength', 'maintenance') and finding != 'higher_load_in_range' and any(
                        s['reps'] < t['reps_max'] for s, t in zip(sets, targets)
                    ):
                        objective = ('Keep the same resistance. Try one more rep on a working set below its upper target '
                                     'if you can keep the prescribed effort.')
                    else:
                        objective = 'Aim to match your last reps at the same resistance and prescribed effort.'
                    if load is not None and all(s['weight'] == load for s in sets):
                        result['suggested_load_kg'] = load
                result.update(status=finding or 'steady', message=f'{observation} {objective}'.strip())
        recommendations[exercise_id] = result
    return recommendations


def build_guidance(progress, end_date, profile, feedback, history, measurements, hypertrophy=None):
    end = end_date.isoformat()
    recent = progress["daily"][-7:]
    logged_days = sum(bool(day["food_entries"]) for day in recent)
    workouts = sum(day["completed_workouts"] for day in recent)
    cards = []
    def add(code, title, reason, next_step, destination=None):
        cards.append({"id": code, "title": title, "reason": reason, "next_step": next_step, "destination": destination})
    weeks = []
    for offset in (21, 14, 7, 0):
        last = end_date - timedelta(days=offset)
        first = last - timedelta(days=6)
        values = [row["weight_kg"] for row in progress["weight"]["entries"] if first.isoformat() <= row["date"] <= last.isoformat()]
        weeks.append({"start": first.isoformat(), "end": last.isoformat(), "checkins": len(values),
                      "average_kg": round(sum(values) / len(values), 2) if values else None})
    enough_weights = all(week["checkins"] for week in weeks)
    goal = profile["goal"] if profile else None
    trend = None
    if enough_weights:
        difference = weeks[-1]["average_kg"] - weeks[0]["average_kg"]
        # A display classification only: no weight change is converted to calories.
        band = weeks[0]["average_kg"] * .002
        trend = "up" if difference > band else "down" if difference < -band else "similar"
    evidence = {"food_logged_days": logged_days, "completed_workouts": workouts, "goal": goal,
                "weight_weeks": weeks, "weight_direction": trend}
    if feedback is None:
        add("check_in", "Tell us how the week felt", f"There are {logged_days}/7 days with food logged and {workouts} completed workouts in this week.",
            "Save the weekly check-in so your next steps can account for hunger, energy and recovery.")
        return {"status": "check_in", "summary": "Your records are ready. Add your feedback to complete the review.", "recommendations": cards, "evidence": evidence}

    needs_recovery = feedback["energy"] == "low" or feedback["recovery"] == "poor" or feedback["difficulty"] == "hard"
    if needs_recovery:
        add("recovery", "Make the next training week manageable", "Your check-in reports " + ", ".join(
            label for match, label in ((feedback["energy"] == "low", "low energy"), (feedback["recovery"] == "poor", "poor recovery"),
                                      (feedback["difficulty"] == "hard", "a hard-to-manage plan")) if match) + ".",
            "Pause increases in weight or sets. Review your rest days and repeat a manageable session before progressing.", "/Plan")
    if feedback["hunger"] == "high":
        add("hunger", "Review how your meals fit your day", "You reported high hunger this week.",
            "Review meal timing, food choices and portions before making the plan more restrictive. Keep your own targets under your control.", "/DietPlan?view=settings")
    if logged_days < 7 or feedback["food_logging"] != "complete":
        add("coverage", "Build a clearer food diary first", f"{logged_days}/7 days have food entries; your check-in describes logging as {feedback['food_logging']}.",
            "Record the food you eat, including extras, for the next week. Partial entries cannot establish a calorie shortfall or a plateau.", "/DietPlan?view=log")
    if feedback["plan_following"] != "mostly":
        add("fit", "Make the plan easier to follow", "You reported following the plan " + ("partly." if feedback["plan_following"] == "partly" else "not yet."),
            "Identify one barrier for next week. Adjust your meal rhythm or workout schedule before increasing the demands of the plan.", "/UserForm")
    if not enough_weights:
        add("weight_history", "Give your weight trend more context", f"There are weigh-ins in {sum(bool(w['checkins']) for w in weeks)}/4 review weeks.",
            "Continue consistent weekly weigh-ins. We won't label a plateau from a single reading or fill missing weeks.")

    confirmations = {row["week_end"]: row for row in history}
    confirmed = all(confirmations.get(w["end"], {}).get("food_logging") == "complete"
                    and confirmations.get(w["end"], {}).get("plan_following") == "mostly" for w in weeks)
    comparable = progress["daily"][-28:]
    full_diary = all(d["food_entries"] and d["calorie_target"] is not None for d in comparable)
    stable_targets = full_diary and len({d["calorie_target"] for d in comparable}) == 1
    intake_near_targets = stable_targets and abs(sum(d["calories"] - d["calorie_target"] for d in comparable)) <= sum(d["calorie_target"] for d in comparable) * .1
    evidence["complete_confirmed_weeks"] = sum(confirmations.get(w["end"], {}).get("food_logging") == "complete" for w in weeks)
    previous_goal = progress["targets"].get("goal_at_generation")
    goal_changed = previous_goal is not None and previous_goal != goal
    if goal_changed:
        add("goal_changed", "Review the plan for your new goal", "Your current goal differs from the goal used to create your saved meal plan.",
            "Review targets and training for the new goal before judging earlier weight changes against it.", "/DietPlan?view=settings")
    mismatch = enough_weights and not goal_changed and ((goal == "lose_weight" and trend != "down") or (goal == "gain_muscle" and trend != "up")
                                    or (goal == "maintain_weight" and trend != "similar"))
    if mismatch and confirmed and intake_near_targets and not needs_recovery and feedback["hunger"] != "high":
        if progress["targets"]["mode"] == "manual":
            add("manual_review", "Review your chosen targets", f"Your four weekly weight averages moved {trend} against your saved {goal.replace('_', ' ')} goal, with complete diaries reported each week.",
                "Compare your chosen targets with your activity and goal. Make any change deliberately; your manual targets are not overwritten.", "/DietPlan?view=settings")
        else:
            add("target_review", "Review targets for your next meal plan", f"Four weekly weight averages moved {trend}; your complete diary reports and recorded intake support a closer review of your {goal.replace('_', ' ')} goal.",
                "Review your current body details and activity, then compare the recalculated estimate with your saved targets before generating a new week.", "/DietPlan?view=settings")
    elif mismatch:
        add("keep_targets", "Check the context before changing calories", f"The recorded weight direction is {trend}, but there isn't enough consistent, complete evidence for a target-change recommendation.",
            "Keep collecting weekly feedback and check whether your current plan, diary coverage or activity changed. Your targets stay unchanged.")
    elif enough_weights and not goal_changed and goal in ("lose_weight", "gain_muscle", "maintain_weight"):
        add("weight_direction", "Keep watching the trend", f"Your four weekly averages moved {trend}, which matches the direction of your saved {goal.replace('_', ' ')} goal.",
            "Continue reviewing this alongside energy, recovery and exercise performance. Weight direction alone does not establish the quality or rate of progress.")
    elif goal in ("increase_strength", "improve_endurance"):
        add("performance_goal", "Judge this goal by performance too", f"Your saved goal is {goal.replace('_', ' ')}.",
            "Compare like-for-like exercise sessions and how manageable they feel. A changing scale reading is not required to demonstrate performance progress.", "/Plan")

    if feedback["technique"] == "unsure":
        add("technique", "Build confidence in technique", "Your check-in says you are unsure about exercise technique.",
            "Practise controlled repetitions and review exercise demonstrations or ask a qualified trainer before adding load.", "/Plan")
    elif hypertrophy is None and not needs_recovery and feedback["hunger"] != "high" and feedback["energy"] == "good" and feedback["recovery"] == "good":
        candidates = []
        for exercise_id, points in measurements.items():
            if len(points) < 2:
                continue
            before, latest = points[-2:]
            rep_range = re.fullmatch(r"\s*(\d+)\s*(?:[-–—]\s*(\d+))?\s*", latest.get("planned_reps", ""))
            sets = re.fullmatch(r"\s*(\d+)\s*", latest.get("planned_sets", ""))
            if not rep_range or not sets or latest["date"] < (end_date - timedelta(days=6)).isoformat():
                continue
            upper = int(rep_range[2] or rep_range[1])
            if (latest["weight"] > 0 and before["weight"] == latest["weight"]
                    and before["sets_completed"] == latest["sets_completed"] == int(sets[1])
                    and before.get("planned_reps") == latest.get("planned_reps")
                    and before.get("planned_sets") == latest.get("planned_sets")
                    and before["reps"] >= upper and latest["reps"] >= upper):
                candidates.append((exercise_id, before, latest))
        for exercise_id, before, latest in candidates[:2]:
            add(f"progress_exercise_{exercise_id}", f"Consider a small progression for {latest['name']}",
                f"You recorded {latest['weight']:g} kg for at least {min(before['reps'], latest['reps'])} reps and {latest['sets_completed']} sets in your latest two measured sessions, and reported good energy, recovery and confident technique.",
                "If those repetitions were controlled, consider the smallest practical increase in added weight next time while keeping the prescribed sets and rep range. Review this during your workout; no load is changed automatically.", "/Plan")
    if hypertrophy is not None:
        status, findings = hypertrophy
        if status == 'concern':
            add('training_concern', 'Review your reported training concern',
                'A saved training concern still needs individual review.',
                'Hold progression and review the concern in your coaching history.', '/Plan')
        elif status == 'readiness':
            add('training_evidence_readiness', 'Review readiness before increasing training',
                'This review needs readiness for your current training details.',
                'Open Train to review your current programme and readiness.', '/Plan')
        elif status == 'incomplete' and not needs_recovery:
            add('training_evidence_incomplete', 'Hold progression while training evidence is incomplete',
                'Recent scheduled work is missing or only partly recorded.',
                'Record the sets you actually performed and review any barriers to completing your sessions.', '/Plan')
        elif (not needs_recovery and feedback['hunger'] != 'high' and feedback['energy'] == 'good'
              and feedback['recovery'] == 'good' and feedback['technique'] == 'confident'):
            for kind, key, exercise, before, after in sorted(
                    findings, key=lambda item: ('ready', 'improved', 'steady').index(item[0]))[:2]:
                name = exercise['name']
                dates = f'Your comparable sessions on {before} and {after}'
                if kind == 'ready':
                    add(f"progress_exercise_{exercise['exercise_id']}", f'Consider a small progression for {name}',
                        f'{dates} reached the top of the prescribed rep ranges at the same load and within the prescribed effort.',
                        'If those repetitions were controlled, consider the smallest practical load increase while keeping the prescribed sets and rep range.', '/Plan')
                elif kind == 'improved':
                    add(f'performance_improved_{key}', f'You recorded improvement in {name}',
                        f'{dates} show more reps or load at comparable effort.',
                        'Keep logging this prescription and confirm the result before considering another load increase.', '/Plan')
                else:
                    add(f'performance_steady_{key}', f'Your recorded performance held steady for {name}',
                        f'{dates} show the same load, reps and effort.',
                        'Repeat a manageable load and review your results before increasing training demand.', '/Plan')
    training_card = ('progress_exercise_', 'performance_', 'training_evidence_', 'training_concern')
    if not any(card["id"].startswith(training_card) for card in cards) and not needs_recovery:
        add("repeat_training", "Build on your recorded sessions", f"You completed {workouts} workouts in the review week.",
            "Record actual sets, reps and added weight next time. Repeat manageable loads until you can compare consistent performances.", "/Plan")
    return {"status": "recovery" if needs_recovery else "review", "summary": "Next steps based on your saved goal, recorded activity and this week's feedback.",
            "recommendations": cards, "evidence": evidence}


def get_weekly_review(user_id, end=None):
    allow_future = _alpha_future_review_allowed(user_id)
    end_date = review_date(end, allow_future=allow_future)
    progress = progress_storage.get_progress(user_id, end_date.isoformat(), 30, allow_future=allow_future)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            history = [{"week_end": row["week_end"], **json.loads(row["feedback_json"])} for row in con.execute(
                "SELECT week_end, feedback_json FROM weekly_checkins WHERE user_id=? AND week_end<=? ORDER BY week_end DESC LIMIT 30", (user_id, end_date.isoformat()))]
            feedback = next((row for row in history if row["week_end"] == end_date.isoformat()), None)
            profile = con.execute("SELECT * FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
            measurements = {}
            for row in con.execute("""SELECT c.exercise_id, c.entry_date, c.snapshot_json FROM exercise_completions c
                JOIN exercises e ON e.id=c.exercise_id JOIN workouts w ON w.id=e.workout_id
                JOIN training_plans p ON p.id=w.plan_id WHERE c.user_id=? AND p.user_id=?
                AND p.id=(SELECT MAX(id) FROM training_plans WHERE user_id=c.user_id)
                AND c.entry_date BETWEEN ? AND ? ORDER BY c.entry_date""", (user_id, user_id, (end_date-timedelta(days=27)).isoformat(), end_date.isoformat())):
                snapshot = json.loads(row["snapshot_json"])
                if snapshot.get("sets_completed") is not None and snapshot.get('is_complete', True):
                    measurements.setdefault(row["exercise_id"], []).append({"date": row["entry_date"], **snapshot})
            hypertrophy = hypertrophy_performance(con, user_id, end_date) if feedback else None
            guidance = build_guidance(progress, end_date, profile, feedback, history, measurements, hypertrophy)
            return {"start": (end_date-timedelta(days=6)).isoformat(), "end": end_date.isoformat(),
                    "feedback": feedback, "history": history[:6], **guidance}
    finally:
        con.close()
