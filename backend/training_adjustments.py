"""Read and end historical temporary adjustments without creating new ones."""
from datetime import timedelta
import json

import database
import progress_storage
from tracking_dates import TrackingNotFound, positive_id, validate_date
from weekly_review import review_date

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


class AdjustmentConflict(ValueError):
    pass


def _public(row):
    return {"id": row["id"], "plan_id": row["plan_id"], "review_end": row["review_end"],
            "start_date": row["start_date"], "end_date": row["end_date"],
            "status": row["status"], "stopped_on": row["stopped_on"],
            "proposal": json.loads(row["proposal_json"]), "created_at": row["created_at"]}


def list_proposals(user_id, end):
    reviewed = review_date(end).isoformat()
    con = database.get_db_connection()
    try:
        return [_public(row) for row in con.execute("""SELECT * FROM training_adjustments WHERE user_id=? AND
            (review_end=? OR (status='applied' AND end_date>=? AND plan_id=(SELECT MAX(id) FROM training_plans WHERE user_id=?)))
            ORDER BY id DESC LIMIT 8""", (user_id, reviewed, progress_storage.current_day().isoformat(), user_id))]
    finally:
        con.close()


def stop_proposal(user_id, adjustment_id):
    positive_id(adjustment_id)
    con = database.get_db_connection()
    try:
        with con:
            row = con.execute("SELECT * FROM training_adjustments WHERE id=? AND user_id=?", (adjustment_id, user_id)).fetchone()
            if row is None:
                raise TrackingNotFound("This adjustment was not found.")
            if row["status"] not in ("applied", "stopped"):
                raise AdjustmentConflict("Only an applied adjustment can be ended.")
            if row["status"] == "applied":
                con.execute("UPDATE training_adjustments SET status='stopped',stopped_on=? WHERE id=?",
                            (progress_storage.current_day().isoformat(), adjustment_id))
            return _public(con.execute("SELECT * FROM training_adjustments WHERE id=?", (adjustment_id,)).fetchone())
    finally:
        con.close()


def effective_exercise(con, user_id, day, exercise):
    """Project an already applied historical adjustment onto the dated view."""
    result = dict(exercise)
    row = con.execute("""SELECT a.* FROM training_adjustments a JOIN workouts w ON w.plan_id=a.plan_id
        WHERE a.user_id=? AND w.id=? AND a.status IN ('applied','stopped')
        AND a.start_date<=? AND MIN(a.end_date,COALESCE(a.stopped_on,a.end_date))>=? ORDER BY a.id DESC LIMIT 1""",
        (user_id, result["workout_id"], day, day)).fetchone()
    if row:
        for change in json.loads(row["proposal_json"])["changes"]:
            if change["exercise_id"] == result["id"] and change["date"] == day:
                result.update(sets=change["after"]["sets"], reps=change["after"]["reps"],
                              target_weight_kg=change["after"]["weight_kg"],
                              adjustment={"id": row["id"], "reason": change["reason"], "before": change["before"]})
    from exercise_replacement import effective_replacement
    return effective_replacement(con, user_id, day, result)


def project_plan(user_id, plan, day=None):
    selected = validate_date(day) if day is not None else progress_storage.current_day()
    monday = selected - timedelta(days=selected.weekday())
    if plan.get('coaching'):
        start = validate_date(plan['coaching']['effective_from']) + timedelta(days=(plan['coaching']['week']-1)*7)
        for workout in plan['workouts']:
            workout['date'] = (start+timedelta(days=(WEEKDAYS.index(workout['day_name'])-start.weekday()) % 7)).isoformat()
    con = database.get_db_connection()
    try:
        for workout in plan["workouts"]:
            if workout["day_name"] not in WEEKDAYS:
                continue
            session_day = workout.get('date') or (monday+timedelta(days=WEEKDAYS.index(workout["day_name"]))).isoformat()
            for exercise in workout["exercises"]:
                effective = effective_exercise(con, user_id, session_day,
                    {"id": exercise["exercise_id"], "workout_id": workout["id"], **exercise})
                exercise.update({key: effective[key] for key in
                    ("sets", "reps", "target_weight_kg", "adjustment", "replacement_revision") if key in effective})
                if 'exercise_name' in effective:
                    exercise['name'] = effective['exercise_name']
                if effective.get('prescription_json'):
                    exercise['prescription'] = json.loads(effective['prescription_json'])
            workout["date"] = session_day
        history = con.execute("""SELECT * FROM training_adjustments WHERE user_id=? AND plan_id=?
            AND status IN ('applied','stopped') ORDER BY id DESC LIMIT 1""", (user_id, plan["plan_id"])).fetchone()
        plan["adjustment"] = _public(history) if history else None
        return plan
    finally:
        con.close()
