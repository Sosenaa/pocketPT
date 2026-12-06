"""Owned, validated AI proposals and date-limited exercise prescriptions.

The model proposes edits to existing exercise IDs. Only an explicit apply request
activates them; base plans and performed-workout snapshots are never rewritten.
Bounds below are product limits, not validated clinical decision rules.
"""
from datetime import timedelta
import hashlib
import json
import math
import re
import database
import progress_storage
from tracking_dates import TrackingNotFound, positive_id, number, validate_date
from weekly_review import get_weekly_review, review_date

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


class AdjustmentConflict(ValueError):
    pass


class InvalidProposal(ValueError):
    pass


def _hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def _rep_range(value):
    match = re.fullmatch(r"\s*(\d{1,2})\s*(?:[-–—]\s*(\d{1,2}))?\s*", str(value))
    if not match:
        return None
    low, high = int(match[1]), int(match[2] or match[1])
    return (low, high) if 1 <= low <= high <= 30 else None


def _session_logged(con, user_id, workout_id, day):
    return any(con.execute(sql, (user_id, workout_id, day)).fetchone() is not None for sql in (
        "SELECT 1 FROM exercise_completions WHERE user_id=? AND workout_id=? AND entry_date=? LIMIT 1",
        "SELECT 1 FROM completed_workouts WHERE user_id=? AND workout_id=? AND COALESCE(completed_on,date(create_at))=? LIMIT 1",
        "SELECT 1 FROM exercise_logs l JOIN exercises e ON e.id=l.exercise_id WHERE l.user_id=? AND e.workout_id=? AND COALESCE(l.logged_on,date(l.created_at))=? LIMIT 1"))


def build_context(user_id, end, clarification="", clarification_for=None):
    if not isinstance(clarification, str) or len(clarification)>600:
        raise ValueError("Keep additional answers to 600 characters or fewer.")
    reviewed = review_date(end)
    today = progress_storage.current_day()
    if (today - reviewed).days > 7:
        raise AdjustmentConflict("Save a check-in for the last seven days before requesting an adjustment.")
    review = get_weekly_review(user_id, reviewed.isoformat())
    if review["feedback"] is None:
        raise AdjustmentConflict("Save this week's check-in before requesting an adjustment.")
    start, finish = today + timedelta(days=1), today + timedelta(days=7)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            questions = []
            if clarification_for is not None:
                positive_id(clarification_for)
                source = con.execute("SELECT proposal_json FROM training_adjustments WHERE id=? AND user_id=? AND review_end=?", (clarification_for, user_id, reviewed.isoformat())).fetchone()
                if source is None:
                    raise TrackingNotFound("The questions for this check-in were not found.")
                previous_question = json.loads(source["proposal_json"])
                if previous_question["decision"] != "needs_information":
                    raise ValueError("Choose a proposal that asked for more information.")
                questions = previous_question["questions"]
            plan = con.execute("SELECT id,plan_name,coaching_json FROM training_plans WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
            if plan is None:
                raise AdjustmentConflict("Create a training plan before requesting an adjustment.")
            if plan['coaching_json']:
                raise AdjustmentConflict('Use Review my programme in the Training tab for goal-aware coaching across all sports.')
            profile = con.execute("SELECT age,weight,height,gender,goal,trainingEnvironment,activity FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
            if profile is None:
                raise AdjustmentConflict("Save your body details and training preferences first.")
            records = [{"exercise_id": row["exercise_id"], "date": row["entry_date"], **json.loads(row["snapshot_json"])} for row in con.execute(
                """SELECT c.exercise_id,c.entry_date,c.snapshot_json FROM exercise_completions c
                JOIN workouts w ON w.id=c.workout_id WHERE c.user_id=? AND w.plan_id=?
                AND c.entry_date BETWEEN ? AND ? ORDER BY c.entry_date,c.exercise_id""",
                (user_id, plan["id"], (reviewed-timedelta(days=27)).isoformat(), reviewed.isoformat()))]
            loads = {}
            for row in records:
                if row.get("sets_completed") is not None and row.get('is_complete', True):
                    loads[row["exercise_id"]] = row["weight"]
            workouts = []
            for workout in con.execute("SELECT * FROM workouts WHERE plan_id=? ORDER BY id", (plan["id"],)).fetchall():
                if workout["day_name"] not in WEEKDAYS:
                    continue
                day = start + timedelta(days=(WEEKDAYS.index(workout["day_name"]) - start.weekday()) % 7)
                logged = _session_logged(con, user_id, workout["id"], day.isoformat())
                exercises = []
                for row in con.execute("SELECT * FROM exercises WHERE workout_id=? ORDER BY id", (workout["id"],)).fetchall():
                    sets = str(row["sets"]).strip()
                    supported = sets.isdigit() and 1 <= int(sets) <= 10 and _rep_range(row["reps"]) is not None
                    exercises.append({"exercise_id": row["id"], "name": row["exercise_name"], "sets": row["sets"],
                                      "reps": row["reps"], "last_recorded_weight_kg": loads.get(row["id"]), "adjustable": supported and not logged})
                workouts.append({"workout_id": workout["id"], "day_name": workout["day_name"], "date": day.isoformat(),
                                 "focus": workout["focus"], "already_logged": logged, "exercises": exercises})
            previous = [dict(row) for row in con.execute("""SELECT id,start_date,end_date,status,stopped_on,proposal_json
                FROM training_adjustments WHERE user_id=? AND status IN ('applied','stopped') ORDER BY id DESC LIMIT 4""", (user_id,))]
            for item in previous:
                item["proposal"] = json.loads(item.pop("proposal_json"))
            progress = progress_storage.get_progress(user_id, reviewed.isoformat(), 30)
            allow = [int(card["id"].removeprefix("progress_exercise_")) for card in review["recommendations"] if card["id"].startswith("progress_exercise_")]
            return {"review_end": reviewed.isoformat(), "start_date": start.isoformat(), "end_date": finish.isoformat(), "clarification": clarification.strip(),
                    "clarification_for": clarification_for, "questions_to_answer": questions,
                    "plan_id": plan["id"], "plan_name": plan["plan_name"], "profile": dict(profile), "workouts": workouts,
                    "recent_sessions": records, "weekly_feedback": review["feedback"], "previous_checkins": review["history"],
                    "weight_trend": progress["weight"], "nutrition_logging": progress["nutrition"], "previous_adjustments": previous,
                    "limits": {"load_increase_eligible_exercise_ids": allow, "duration_days": 7,
                               "sets_or_reps_increases_allowed": False, "maximum_load_increase_fraction": .1,
                               "maximum_load_reduction_fraction": .2, "minimum_relative_workload": .5}}
    finally:
        con.close()


def validate_proposal(raw, context):
    def reject():
        raise InvalidProposal("The AI proposal did not pass validation. Your training plan has not changed. Try requesting another proposal.")
    if not isinstance(raw, dict) or set(raw) != {"decision", "title", "reason", "follow_up", "questions", "changes"}:
        reject()
    for key, maximum in (("title", 120), ("reason", 1000), ("follow_up", 700)):
        if not isinstance(raw[key], str) or not raw[key].strip() or len(raw[key]) > maximum:
            reject()
    if raw["decision"] not in ("adjust", "keep", "needs_information"):
        reject()
    questions, changes = raw["questions"], raw["changes"]
    if (not isinstance(questions, list) or len(questions) > 3 or any(not isinstance(q, str) or not q.strip() or len(q)>250 for q in questions)
            or not isinstance(changes, list) or len(changes)>30):
        reject()
    if raw["decision"] != "adjust":
        if changes or (raw["decision"] == "needs_information" and not questions) or (raw["decision"] == "keep" and questions):
            reject()
        return {**raw, "changes": []}
    if not changes or questions:
        reject()
    indexed = {exercise["exercise_id"]: (exercise, workout) for workout in context["workouts"] for exercise in workout["exercises"]}
    seen, validated = set(), []
    for change in changes:
        if not isinstance(change, dict) or set(change) != {"exercise_id", "sets", "reps", "weight_kg", "reason"}:
            reject()
        exercise_id = change["exercise_id"]
        if isinstance(exercise_id, bool) or not isinstance(exercise_id, int) or exercise_id not in indexed or exercise_id in seen:
            reject()
        seen.add(exercise_id)
        before, workout = indexed[exercise_id]
        sets, reps, weight = change["sets"], change["reps"], change["weight_kg"]
        base_reps, after_reps = _rep_range(before["reps"]), _rep_range(reps) if isinstance(reps, str) else None
        if (not before["adjustable"] or isinstance(sets, bool) or not isinstance(sets, int) or after_reps is None
                or not 1 <= sets <= int(before["sets"]) or any(a>b for a,b in zip(after_reps, base_reps))
                or not isinstance(change["reason"], str) or not change["reason"].strip() or len(change["reason"])>700):
            reject()
        load = before["last_recorded_weight_kg"]
        ratio = 1
        if weight is not None:
            try:
                weight = number(weight, "suggested added weight")
            except ValueError:
                reject()
            if load is None or load <= 0 or not load*.8 <= weight <= load*1.1:
                reject()
            feedback = context["weekly_feedback"]
            if weight > load and (exercise_id not in context["limits"]["load_increase_eligible_exercise_ids"]
                    or feedback["energy"] != "good" or feedback["recovery"] != "good" or feedback["difficulty"] == "hard"
                    or feedback["technique"] != "confident" or feedback["hunger"] == "high"):
                reject()
            ratio = weight/load
        effort = sets/int(before["sets"]) * after_reps[1]/base_reps[1] * ratio
        if not math.isfinite(effort) or not .5 <= effort <= 1.100001:
            reject()
        if sets == int(before["sets"]) and after_reps == base_reps and (weight is None or weight == load):
            reject()
        validated.append({"exercise_id": exercise_id, "workout_id": workout["workout_id"], "date": workout["date"], "name": before["name"],
                          "before": {"sets": str(before["sets"]), "reps": before["reps"], "weight_kg": load},
                          "after": {"sets": str(sets), "reps": f"{after_reps[0]}–{after_reps[1]}" if after_reps[0]!=after_reps[1] else str(after_reps[0]), "weight_kg": weight},
                          "reason": change["reason"]})
    return {**raw, "changes": sorted(validated, key=lambda item: (item["date"], item["exercise_id"]))}


def _public(row):
    return {"id": row["id"], "plan_id": row["plan_id"], "review_end": row["review_end"], "start_date": row["start_date"],
            "end_date": row["end_date"], "status": row["status"], "stopped_on": row["stopped_on"],
            "proposal": json.loads(row["proposal_json"]), "created_at": row["created_at"]}


def _overlap(con, user_id, plan_id, start, finish):
    return con.execute("""SELECT 1 FROM training_adjustments WHERE user_id=? AND plan_id=? AND status IN ('applied','stopped')
        AND start_date<=? AND MIN(end_date,COALESCE(stopped_on,end_date))>=? LIMIT 1""", (user_id, plan_id, finish, start)).fetchone()


def generate_proposal(user_id, end, provider, clarification="", clarification_for=None):
    context = build_context(user_id, end, clarification, clarification_for)
    con = database.get_db_connection()
    try:
        if _overlap(con, user_id, context["plan_id"], context["start_date"], context["end_date"]):
            raise AdjustmentConflict("An adjustment already covers upcoming sessions. Review or end it before creating another.")
    finally:
        con.close()
    # No transaction/SQLite read cursor stays open during the external request.
    raw = provider(context)
    try:
        proposal = validate_proposal(json.loads(raw), context)
    except (json.JSONDecodeError, TypeError):
        raise InvalidProposal("The AI response could not be validated. Your plan has not changed. Try again.") from None
    current = build_context(user_id, end, clarification, clarification_for)
    if _hash(current) != _hash(context):
        raise AdjustmentConflict("Your records changed while the proposal was generated. Request a fresh proposal.")
    con = database.get_db_connection()
    try:
        with con:
            cursor = con.execute("""INSERT INTO training_adjustments(user_id,plan_id,review_end,start_date,end_date,context_hash,context_json,proposal_json)
                VALUES(?,?,?,?,?,?,?,?)""", (user_id, context["plan_id"], context["review_end"], context["start_date"], context["end_date"], _hash(context), json.dumps(context), json.dumps(proposal)))
            return _public(con.execute("SELECT * FROM training_adjustments WHERE id=?", (cursor.lastrowid,)).fetchone())
    finally:
        con.close()


def list_proposals(user_id, end):
    reviewed = review_date(end).isoformat()
    con = database.get_db_connection()
    try:
        # Keep the active adjustment reachable when a client reviews a new week.
        return [_public(row) for row in con.execute("""SELECT * FROM training_adjustments WHERE user_id=? AND
            (review_end=? OR (status='applied' AND end_date>=? AND plan_id=(SELECT MAX(id) FROM training_plans WHERE user_id=?)))
            ORDER BY id DESC LIMIT 8""", (user_id, reviewed, progress_storage.current_day().isoformat(), user_id))]
    finally:
        con.close()


def apply_proposal(user_id, adjustment_id):
    positive_id(adjustment_id)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            saved = con.execute("SELECT * FROM training_adjustments WHERE id=? AND user_id=?", (adjustment_id, user_id)).fetchone()
            if saved is None:
                raise TrackingNotFound("This adjustment was not found.")
            if saved["status"] == "applied":
                return _public(saved)
            # No provider call here. The reserved write lock prevents concurrent
            # profile/check-in/log/plan writes while the fresh context is checked.
            original_context = json.loads(saved["context_json"])
            context = build_context(user_id, saved["review_end"], original_context.get("clarification", ""), original_context.get("clarification_for"))
            if saved["status"] != "proposed" or saved["start_date"] <= progress_storage.current_day().isoformat() or _hash(context) != saved["context_hash"]:
                raise AdjustmentConflict("This proposal is out of date. Request a fresh proposal from your current records.")
            # Lock-time checks detect writes made since build_context's snapshot.
            latest_plan = con.execute("SELECT MAX(id) FROM training_plans WHERE user_id=?", (user_id,)).fetchone()[0]
            if latest_plan != saved["plan_id"] or _overlap(con, user_id, saved["plan_id"], saved["start_date"], saved["end_date"]):
                raise AdjustmentConflict("Your active plan or adjustment changed. Request a fresh proposal.")
            proposal = json.loads(saved["proposal_json"])
            if proposal["decision"] != "adjust":
                raise AdjustmentConflict("There are no workout changes to apply in this proposal.")
            for change in proposal["changes"]:
                if _session_logged(con, user_id, change["workout_id"], change["date"]):
                    raise AdjustmentConflict("An affected workout has already been logged. Completed or recorded sessions cannot be adjusted.")
            con.execute("UPDATE training_adjustments SET status='applied',applied_at=CURRENT_TIMESTAMP WHERE id=?", (adjustment_id,))
            return _public(con.execute("SELECT * FROM training_adjustments WHERE id=?", (adjustment_id,)).fetchone())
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
                con.execute("UPDATE training_adjustments SET status='stopped',stopped_on=? WHERE id=?", (progress_storage.current_day().isoformat(), adjustment_id))
            return _public(con.execute("SELECT * FROM training_adjustments WHERE id=?", (adjustment_id,)).fetchone())
    finally:
        con.close()


def effective_exercise(con, user_id, day, exercise):
    """Resolve dated prescription, retaining IDs and all performed snapshots."""
    result = dict(exercise)
    row = con.execute("""SELECT a.* FROM training_adjustments a JOIN workouts w ON w.plan_id=a.plan_id
        WHERE a.user_id=? AND w.id=? AND a.status IN ('applied','stopped')
        AND a.start_date<=? AND MIN(a.end_date,COALESCE(a.stopped_on,a.end_date))>=? ORDER BY a.id DESC LIMIT 1""",
        (user_id, result["workout_id"], day, day)).fetchone()
    if row:
        for change in json.loads(row["proposal_json"])["changes"]:
            if change["exercise_id"] == result["id"] and change["date"] == day:
                result.update(sets=change["after"]["sets"], reps=change["after"]["reps"], target_weight_kg=change["after"]["weight_kg"],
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
                effective = effective_exercise(con, user_id, session_day, {"id": exercise["exercise_id"], "workout_id": workout["id"], **exercise})
                exercise.update({key: effective[key] for key in ("sets", "reps", "target_weight_kg", "adjustment", "replacement_revision") if key in effective})
                if 'exercise_name' in effective:
                    exercise['name'] = effective['exercise_name']
                if effective.get('prescription_json'):
                    exercise['prescription'] = json.loads(effective['prescription_json'])
            workout["date"] = session_day
        history = con.execute("SELECT * FROM training_adjustments WHERE user_id=? AND plan_id=? AND status IN ('applied','stopped') ORDER BY id DESC LIMIT 1", (user_id, plan["plan_id"])).fetchone()
        plan["adjustment"] = _public(history) if history else None
        return plan
    finally:
        con.close()
