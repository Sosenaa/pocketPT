"""Daily exercise completion and recorded external-load training volume."""
import json
import re
import database
from tracking_dates import TrackingNotFound, validate_date, positive_id, number


def _exercise(con, user_id, exercise_id):
    row = con.execute("""SELECT e.*, w.id AS owned_workout_id FROM exercises e
        JOIN workouts w ON w.id = e.workout_id JOIN training_plans p ON p.id = w.plan_id
        WHERE e.id = ? AND p.user_id = ?""", (exercise_id, user_id)).fetchone()
    if row is None:
        raise TrackingNotFound("This exercise was not found.")
    return row


def _workout(con, user_id, workout_id):
    row = con.execute("""SELECT w.* FROM workouts w JOIN training_plans p ON p.id = w.plan_id
        WHERE w.id = ? AND p.user_id = ?""", (workout_id, user_id)).fetchone()
    if row is None:
        raise TrackingNotFound("This workout was not found.")
    return row


def _totals(entries):
    measured = [entry for entry in entries if entry.get("sets_completed") is not None]
    volume = sum(entry["weight"] * entry["reps"] * entry["sets_completed"] for entry in measured)
    number(volume, "daily training volume")
    return {"completed_exercises": len(entries), "completed_sets": sum(entry["sets_completed"] for entry in measured),
            "logged_volume_kg": volume,
            "unmeasured_exercises": len(entries) - len(measured)}


def _read(con, user_id, day, workout_id=None):
    if workout_id is not None:
        _workout(con, user_id, workout_id)
    entries = [{"exercise_id": row["exercise_id"], "workout_id": row["workout_id"], **json.loads(row["snapshot_json"])} for row in con.execute(
        "SELECT exercise_id, workout_id, snapshot_json FROM exercise_completions WHERE user_id = ? AND entry_date = ? ORDER BY exercise_id", (user_id, day))]
    completed = [row["workout_id"] for row in con.execute(
        """SELECT DISTINCT cw.workout_id FROM completed_workouts cw JOIN workouts w ON w.id = cw.workout_id
        JOIN training_plans p ON p.id = w.plan_id WHERE cw.user_id = ? AND p.user_id = ?
        AND COALESCE(cw.completed_on, date(cw.create_at)) = ?""", (user_id, user_id, day))]
    # Older workout-complete records did not store per-exercise details. Honour
    # their completion flag while keeping unknown performance values unknown.
    recorded_ids = {entry["exercise_id"] for entry in entries}
    for completed_id in completed:
        owned = con.execute("SELECT 1 FROM workouts w JOIN training_plans p ON p.id = w.plan_id WHERE w.id = ? AND p.user_id = ?", (completed_id, user_id)).fetchone()
        if owned:
            for exercise in con.execute("SELECT * FROM exercises WHERE workout_id = ?", (completed_id,)).fetchall():
                if exercise["id"] not in recorded_ids:
                    entries.append({"exercise_id": exercise["id"], "workout_id": completed_id,
                                    **_completion_snapshot(con, user_id, day, exercise)})
    selected = [entry for entry in entries if workout_id is None or entry["workout_id"] == workout_id]
    latest_logs = {}
    if workout_id is not None:
        rows = con.execute("""SELECT el.* FROM exercise_logs el JOIN exercises e ON e.id = el.exercise_id
            WHERE el.user_id = ? AND e.workout_id = ? AND el.id = (
                SELECT MAX(other.id) FROM exercise_logs other WHERE other.exercise_id = el.exercise_id AND other.user_id = ?)
            """, (user_id, workout_id, user_id))
        latest_logs = {row["exercise_id"]: {"weight": row["weight"], "reps": row["reps"], "sets_completed": row["sets_completed"],
                        "logged_on": row["logged_on"] or row["created_at"][:10], "created_at": row["created_at"]} for row in rows}
    return {"date": day, "workout_id": workout_id, "completions": selected,
            "workout_totals": _totals(selected), "day_totals": _totals(entries),
            "completed_workout_ids": completed, "latest_logs": latest_logs}


def get_training_diary(user_id, day, workout_id=None):
    validate_date(day)
    if workout_id is not None:
        positive_id(workout_id)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            return _read(con, user_id, day, workout_id)
    finally:
        con.close()


def _completion_snapshot(con, user_id, day, exercise, performance=None):
    from training_adjustments import effective_exercise
    exercise = effective_exercise(con, user_id, day, exercise)
    if performance is None:
        log = con.execute("""SELECT weight, reps, sets_completed FROM exercise_logs
            WHERE user_id = ? AND exercise_id = ? AND COALESCE(logged_on, date(created_at)) = ?
            AND sets_completed IS NOT NULL ORDER BY id DESC LIMIT 1""", (user_id, exercise["id"], day)).fetchone()
        performance = dict(log) if log else {"weight": None, "reps": None, "sets_completed": None}
    return {"name": exercise["exercise_name"], "planned_sets": exercise["sets"], "planned_reps": exercise["reps"], **performance}


def _save_completion(con, user_id, day, exercise, snapshot):
    con.execute("""INSERT INTO exercise_completions (user_id, entry_date, exercise_id, workout_id, snapshot_json)
        VALUES (?, ?, ?, ?, ?) ON CONFLICT(user_id, entry_date, exercise_id)
        DO UPDATE SET snapshot_json = excluded.snapshot_json""",
        (user_id, day, exercise["id"], exercise["workout_id"], json.dumps(snapshot, allow_nan=False)))


def set_exercise_complete(user_id, exercise_id, payload):
    positive_id(exercise_id)
    day = payload.get("date")
    validate_date(day)
    keys = ("weight", "reps", "sets_completed")
    performance = None
    if any(key in payload for key in keys):
        performance = {"weight": number(payload.get("weight"), "weight"),
                       "reps": number(payload.get("reps"), "reps", minimum=1, integer=True),
                       "sets_completed": number(payload.get("sets_completed"), "completed sets", minimum=1, integer=True)}
        number(performance["weight"] * performance["reps"] * performance["sets_completed"], "training volume")
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            exercise = _exercise(con, user_id, exercise_id)
            if performance is not None and re.search(r"\b(sec(?:ond)?s?|min(?:ute)?s?)\b|\d\s*s\b", exercise["reps"], re.I):
                raise ValueError("Mark timed exercises complete without weight/rep volume.")
            existing = con.execute("SELECT snapshot_json FROM exercise_completions WHERE user_id = ? AND entry_date = ? AND exercise_id = ?", (user_id, day, exercise_id)).fetchone()
            if performance is not None:
                # Repeated saves of the same values are idempotent for daily totals.
                snapshot = _completion_snapshot(con, user_id, day, exercise, performance)
                if existing is None or json.loads(existing["snapshot_json"]) != snapshot:
                    con.execute("INSERT INTO exercise_logs (exercise_id, user_id, weight, reps, logged_on, sets_completed) VALUES (?, ?, ?, ?, ?, ?)",
                                (exercise_id, user_id, performance["weight"], performance["reps"], day, performance["sets_completed"]))
            else:
                snapshot = json.loads(existing["snapshot_json"]) if existing else _completion_snapshot(con, user_id, day, exercise)
            _save_completion(con, user_id, day, exercise, snapshot)
            # Completing the last exercise also completes the workout for this date.
            missing = con.execute("""SELECT 1 FROM exercises e WHERE e.workout_id = ? AND NOT EXISTS (
                SELECT 1 FROM exercise_completions c WHERE c.exercise_id = e.id AND c.user_id = ? AND c.entry_date = ?) LIMIT 1""",
                (exercise["workout_id"], user_id, day)).fetchone()
            if missing is None:
                _record_workout(con, user_id, day, exercise["workout_id"])
            return _read(con, user_id, day, exercise["workout_id"])
    finally:
        con.close()


def _record_workout(con, user_id, day, workout_id):
    existing = con.execute("SELECT 1 FROM completed_workouts WHERE user_id = ? AND workout_id = ? AND COALESCE(completed_on, date(create_at)) = ?", (user_id, workout_id, day)).fetchone()
    if existing is None:
        con.execute("INSERT INTO completed_workouts (workout_id, user_id, completed_on) VALUES (?, ?, ?)", (workout_id, user_id, day))


def complete_workout(user_id, workout_id, day):
    positive_id(workout_id)
    validate_date(day)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            _workout(con, user_id, workout_id)
            exercises = con.execute("SELECT * FROM exercises WHERE workout_id = ?", (workout_id,)).fetchall()
            if not exercises:
                raise ValueError("There are no exercises to complete on this day.")
            for exercise in exercises:
                existing = con.execute("SELECT 1 FROM exercise_completions WHERE user_id = ? AND entry_date = ? AND exercise_id = ?", (user_id, day, exercise["id"])).fetchone()
                if existing is None:
                    _save_completion(con, user_id, day, exercise, _completion_snapshot(con, user_id, day, exercise))
            _record_workout(con, user_id, day, workout_id)
            return _read(con, user_id, day, workout_id)
    finally:
        con.close()


def undo_exercise_complete(user_id, exercise_id, day):
    validate_date(day)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            exercise = _exercise(con, user_id, exercise_id)
            # Materialise other exercises from an older whole-workout record
            # before undoing a single exercise, preserving their completion.
            old = con.execute("SELECT 1 FROM completed_workouts WHERE user_id = ? AND workout_id = ? AND COALESCE(completed_on, date(create_at)) = ?", (user_id, exercise["workout_id"], day)).fetchone()
            if old:
                for other in con.execute("SELECT * FROM exercises WHERE workout_id = ?", (exercise["workout_id"],)).fetchall():
                    recorded = con.execute("SELECT 1 FROM exercise_completions WHERE user_id = ? AND entry_date = ? AND exercise_id = ?", (user_id, day, other["id"])).fetchone()
                    if recorded is None:
                        _save_completion(con, user_id, day, other, _completion_snapshot(con, user_id, day, other))
            con.execute("DELETE FROM exercise_completions WHERE user_id = ? AND entry_date = ? AND exercise_id = ?", (user_id, day, exercise_id))
            con.execute("DELETE FROM completed_workouts WHERE user_id = ? AND workout_id = ? AND COALESCE(completed_on, date(create_at)) = ?", (user_id, exercise["workout_id"], day))
            return _read(con, user_id, day, exercise["workout_id"])
    finally:
        con.close()
