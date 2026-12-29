"""Weight check-ins and summaries of recorded activity, never inferred adherence."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import json
import database
from nutrition_targets import calculate_nutrition_targets
from tracking_dates import number, validate_date


def current_day():
    return datetime.now(ZoneInfo("Europe/London")).date()


def record_weight(con, user_id, day, weight):
    """Called inside the caller's transaction; one editable measurement per day."""
    calendar_day = validate_date(day)
    if calendar_day > current_day():
        raise ValueError("Choose today or an earlier date for your weigh-in.")
    weight = number(weight, "weight in kilograms", minimum=20)
    if weight > 400:
        raise ValueError("Enter a weight between 20 and 400 kg.")
    con.execute("""INSERT INTO weight_checkins(user_id, entry_date, weight_kg) VALUES (?, ?, ?)
        ON CONFLICT(user_id, entry_date) DO UPDATE SET weight_kg = excluded.weight_kg,
        updated_at = CURRENT_TIMESTAMP""", (user_id, day, weight))
    latest = con.execute("SELECT weight_kg FROM weight_checkins WHERE user_id = ? ORDER BY entry_date DESC LIMIT 1", (user_id,)).fetchone()
    profile = con.execute("SELECT * FROM user_details WHERE user_id = ? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
    # Append a profile revision, preserving earlier details and all diary targets.
    if profile and float(profile["weight"]) != latest["weight_kg"]:
        fields = ("age", "height", "gender", "goal", "trainingEnvironment", "activity")
        con.execute("""INSERT INTO user_details(user_id, weight, age, height, gender, goal, trainingEnvironment, activity)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)""", (user_id, latest["weight_kg"], *(profile[key] for key in fields)))
    return {"date": day, "weight_kg": weight}


def save_weight(user_id, payload):
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            return record_weight(con, user_id, payload.get("date"), payload.get("weight_kg"))
    finally:
        con.close()


def get_progress(user_id, end=None, days=30, *, allow_future=False):
    end_date = validate_date(end) if end is not None else current_day()
    if not allow_future and end_date > current_day():
        raise ValueError("Choose today or an earlier review date.")
    if days not in (7, 30, 90):
        raise ValueError("Choose a 7, 30 or 90 day view.")
    try:
        start_date = end_date - timedelta(days=days - 1)
        previous_week_start = end_date - timedelta(days=13)
    except OverflowError:
        raise ValueError("Choose a later review date.") from None
    start, end = start_date.isoformat(), end_date.isoformat()
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            weights = [dict(row) for row in con.execute("SELECT entry_date AS date, weight_kg FROM weight_checkins WHERE user_id = ? AND entry_date <= ? ORDER BY entry_date", (user_id, end))]
            daily = {(start_date + timedelta(days=i)).isoformat(): {"date": (start_date + timedelta(days=i)).isoformat(),
                     "food_entries": 0, "calories": None, "protein_g": None, "calorie_target": None,
                     "completed_workouts": 0, "completed_exercises": 0, "completed_sets":0, "volume_kg": 0, "logged_seconds": 0, "logged_distance_m": 0, "unmeasured_exercises": 0} for i in range(days)}
            for row in con.execute("SELECT entry_date, snapshot_json FROM food_diary_entries WHERE user_id = ? AND entry_date BETWEEN ? AND ?", (user_id, start, end)):
                day = daily[row["entry_date"]]
                snapshot = json.loads(row["snapshot_json"])
                if not snapshot.get('eaten', True) or snapshot.get('removed'):
                    continue
                totals = snapshot["totals"]
                day["food_entries"] += 1
                day["calories"] = (day["calories"] or 0) + totals["energy_kcal"]
                day["protein_g"] = (day["protein_g"] or 0) + totals["protein_g"]
            for row in con.execute("SELECT entry_date, targets_json FROM daily_nutrition_targets WHERE user_id = ? AND entry_date BETWEEN ? AND ?", (user_id, start, end)):
                daily[row["entry_date"]]["calorie_target"] = json.loads(row["targets_json"])["energy_kcal"]
            for row in con.execute("""SELECT DISTINCT COALESCE(c.completed_on, date(c.create_at)) AS day, c.workout_id
                FROM completed_workouts c JOIN workouts w ON w.id = c.workout_id
                JOIN training_plans p ON p.id = w.plan_id WHERE c.user_id = ? AND p.user_id = ?
                AND COALESCE(c.completed_on, date(c.create_at)) BETWEEN ? AND ?""", (user_id, user_id, start, end)):
                daily[row["day"]]["completed_workouts"] += 1
            exercises = {}
            for row in con.execute("""SELECT c.* FROM exercise_completions c
                JOIN exercises e ON e.id = c.exercise_id JOIN workouts w ON w.id = e.workout_id
                JOIN training_plans p ON p.id = w.plan_id
                WHERE c.user_id = ? AND p.user_id = ? AND c.entry_date BETWEEN ? AND ?
                ORDER BY c.entry_date, c.exercise_id""", (user_id, user_id, start, end)):
                snapshot = json.loads(row["snapshot_json"])
                day = daily[row["entry_date"]]
                from training_diary import recorded_volume, recorded_sets
                day['completed_sets'] += len(recorded_sets(snapshot))
                day['volume_kg'] += recorded_volume(snapshot)
                day['logged_seconds'] += sum(s.get('seconds') or 0 for s in recorded_sets(snapshot))
                day['logged_distance_m'] += sum(s.get('distance_m') or 0 for s in recorded_sets(snapshot))
                if not snapshot.get('is_complete', True):
                    continue
                day["completed_exercises"] += 1
                if snapshot.get("sets_completed") is None:
                    if not recorded_sets(snapshot):
                        day["unmeasured_exercises"] += 1
                    continue
                point = {"date": row["entry_date"], "weight_kg": snapshot["weight"], "reps": snapshot["reps"], "sets": snapshot["sets_completed"]}
                item = exercises.setdefault(row["exercise_id"], {"exercise_id": row["exercise_id"], "name": snapshot["name"], "first": point, "latest": point, "sessions": 0})
                item["latest"] = point
                item["sessions"] += 1
            profile = con.execute("SELECT * FROM user_details WHERE user_id = ? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
            saved = con.execute("SELECT plan_json FROM weekly_diet_plans WHERE user_id = ? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
            plan = json.loads(saved["plan_json"]) if saved else None
            from nutrition_preferences import preferences_row
            preference = preferences_row(con, user_id, end)
            if preference:
                plan = json.loads(preference["preferences_json"])
            suggestion, target_error = None, None
            mode = plan.get("target_calculation", {}).get("mode", "manual") if plan else "automatic"
            try:
                if mode == "automatic":
                    suggestion = calculate_nutrition_targets(dict(profile) if profile else None)["targets"]
            except ValueError as error:
                target_error = str(error)
            def average_window(first, last):
                selected = [w["weight_kg"] for w in weights if first <= w["date"] <= last]
                return {"average_kg": round(sum(selected) / len(selected), 2) if selected else None, "checkins": len(selected)}
            recent = average_window((end_date - timedelta(days=6)).isoformat(), end)
            previous = average_window(previous_week_start.isoformat(), (end_date - timedelta(days=7)).isoformat())
            values = list(daily.values())
            logged = [day for day in values if day["food_entries"]]
            comparable = [day for day in logged if day["calorie_target"] is not None]
            from progress_insights import get_insights
            from tracking_preferences import weigh_in_status
            selected_weights = [w for w in weights if w['date'] >= start]
            return {"start": start, "end": end, "days": days, "daily": values,
                    'insights': get_insights(con, user_id, end_date, days, current_day()),
                    'tracking': weigh_in_status(con, user_id, current_day()),
                    "weight": {"entries": selected_weights, "first": selected_weights[0] if selected_weights else None,
                               "latest": weights[-1] if weights else None,
                               "change_kg": round(selected_weights[-1]["weight_kg"] - selected_weights[0]["weight_kg"], 2) if len(selected_weights) >= 2 else None,
                               "recent_week": recent, "previous_week": previous},
                    "nutrition": {"logged_days": len(logged), "average_calories": sum(d["calories"] for d in logged) / len(logged) if logged else None,
                                  "average_protein_g": sum(d["protein_g"] for d in logged) / len(logged) if logged else None,
                                  "target_days": len(comparable),
                                  "average_calories_with_target": sum(d["calories"] for d in comparable) / len(comparable) if comparable else None,
                                  "average_calorie_target": sum(d["calorie_target"] for d in comparable) / len(comparable) if comparable else None},
                    "training": {"completed_workouts": sum(d["completed_workouts"] for d in values),
                                 "logged_seconds": sum(d['logged_seconds'] for d in values),
                                 "logged_distance_m": sum(d['logged_distance_m'] for d in values),
                                 "completed_exercises": sum(d["completed_exercises"] for d in values),
                                 "volume_kg": sum(d["volume_kg"] for d in values), "exercises": list(exercises.values())},
                    "targets": {"mode": mode, "saved": plan.get("targets") if plan else None, "suggested": suggestion, "error": target_error,
                                "goal_at_generation": plan.get("target_calculation", {}).get("profile", {}).get("goal") if plan else None},
                    "profile_weight_kg": float(profile["weight"]) if profile else None}
    finally:
        con.close()
