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


def recorded_sets(entry):
    if 'sets' in entry:
        return [item for item in entry['sets'] if item['completed']
                and (not entry.get('alpha_policy') or item.get('set_type') == 'working')]
    if entry.get('sets_completed') is not None:
        return [{'weight': entry['weight'], 'reps': entry['reps'], 'seconds': None, 'completed': True}
                for _ in range(entry['sets_completed'])]
    return []


def recorded_volume(entry):
    # Assistance, band settings and per-hand loads are not total lifted kilograms.
    # Their exact observations remain in the snapshot, never converted implicitly.
    if entry.get('alpha_policy') and entry.get('measurement_unit') not in ('kg_total', 'kg_stack', 'kg_added'):
        return 0
    return sum(item['weight'] * item['reps'] for item in recorded_sets(entry)
               if item.get('weight') is not None and item.get('reps') is not None)


def _totals(entries):
    completed = [entry for entry in entries if entry.get('is_complete', True)]
    volume = sum(recorded_volume(entry) for entry in entries)
    number(volume, "daily training volume")
    return {"completed_exercises": len(completed), "completed_sets": sum(len(recorded_sets(entry)) for entry in entries),
            "logged_seconds": sum(s.get('seconds') or 0 for e in entries for s in recorded_sets(e)),
            "logged_distance_m": sum(s.get('distance_m') or 0 for e in entries for s in recorded_sets(e)),
            "logged_volume_kg": volume,
            "unmeasured_exercises": sum(not recorded_sets(entry) for entry in completed)}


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
                if exercise['prescription_json']:
                    continue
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
    previous_sets = {}
    comparable_sets = {}
    if workout_id is not None:
        by_name = {}
        for row in con.execute('SELECT snapshot_json FROM exercise_completions WHERE user_id=? AND entry_date<? ORDER BY entry_date,exercise_id', (user_id, day)):
            snapshot = json.loads(row['snapshot_json'])
            measured = recorded_sets(snapshot)
            if measured:
                by_name[snapshot['name'].casefold()] = measured
        from training_adjustments import effective_exercise
        prescriptions = {}
        for original in con.execute('SELECT * FROM exercises WHERE workout_id=?', (workout_id,)):
            exercise = effective_exercise(con, user_id, day, original)
            if exercise['prescription_json']:
                prescriptions[exercise['id']] = json.loads(exercise['prescription_json'])
            if exercise['exercise_name'].casefold() in by_name:
                previous_sets[exercise['id']] = by_name[exercise['exercise_name'].casefold()]
        from exercise_history import previous_compatible
        comparable_sets = previous_compatible(con, user_id, day, prescriptions)
    return {"date": day, "workout_id": workout_id, "completions": selected, 'previous_sets': previous_sets,
            'comparable_sets': comparable_sets,
            "workout_totals": _totals(selected), "day_totals": _totals(entries),
            "completed_workout_ids": completed, "latest_logs": latest_logs}


def get_training_diary(user_id, day, workout_id=None, *, progression_service=None):
    selected_date = validate_date(day)
    if workout_id is not None:
        positive_id(workout_id)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            diary = _read(con, user_id, day, workout_id)
            if progression_service is not None and workout_id is not None:
                from progress_storage import current_day
                from weekly_review import workout_recommendations
                diary['recommendations'] = workout_recommendations(
                    con, progression_service, selected_date, workout_id, current_day())
            return diary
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
    if 'sets' in payload:
        return set_exercise_sets(user_id, exercise_id, payload)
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
            from training_adjustments import effective_exercise
            from exercise_replacement import assert_revision
            exercise = effective_exercise(con, user_id, day, _exercise(con, user_id, exercise_id))
            assert_revision(exercise, payload)
            if exercise['prescription_json']:
                raise ValueError('Record the actual sets or intervals in the Training tab before completing this exercise.')
            if performance is not None and re.search(r"\b(sec(?:ond)?s?|min(?:ute)?s?)\b|\d\s*s\b", exercise["reps"], re.I):
                raise ValueError("Mark timed exercises complete without weight/rep volume.")
            existing = con.execute("SELECT snapshot_json FROM exercise_completions WHERE user_id = ? AND entry_date = ? AND exercise_id = ?", (user_id, day, exercise_id)).fetchone()
            if existing and 'sets' in json.loads(existing['snapshot_json']):
                raise ValueError('This exercise uses individual-set logging. Use the updated mobile Training tab to edit it.')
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
            partial = any(not json.loads(row['snapshot_json']).get('is_complete', True) for row in con.execute('SELECT snapshot_json FROM exercise_completions WHERE user_id=? AND entry_date=? AND workout_id=?', (user_id, day, exercise['workout_id'])))
            if missing is None and not partial:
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
            if any(e['prescription_json'] for e in exercises):
                raise ValueError('Complete your actual sets or intervals in the Training tab.')
            if not exercises:
                raise ValueError("There are no exercises to complete on this day.")
            if any('sets' in json.loads(row['snapshot_json']) and not json.loads(row['snapshot_json']).get('is_complete', True)
                   for row in con.execute('SELECT snapshot_json FROM exercise_completions WHERE user_id=? AND workout_id=? AND entry_date=?', (user_id, workout_id, day))):
                raise ValueError('Your partial sets are saved. Complete the remaining sets before marking this workout complete.')
            for exercise in exercises:
                existing = con.execute("SELECT 1 FROM exercise_completions WHERE user_id = ? AND entry_date = ? AND exercise_id = ?", (user_id, day, exercise["id"])).fetchone()
                if existing is None:
                    _save_completion(con, user_id, day, exercise, _completion_snapshot(con, user_id, day, exercise))
            _record_workout(con, user_id, day, workout_id)
            return _read(con, user_id, day, workout_id)
    finally:
        con.close()


class SetConflict(ValueError):
    pass


def set_exercise_sets(user_id, exercise_id, payload):
    from progress_storage import current_day
    from training_adjustments import effective_exercise
    positive_id(exercise_id)
    day = payload.get('date')
    future_day = validate_date(day) > current_day()
    raw = payload.get('sets')
    if not isinstance(raw, list) or not 1 <= len(raw) <= 30:
        raise ValueError('Provide between 1 and 30 individual sets.')
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            from exercise_replacement import assert_revision
            exercise = effective_exercise(con, user_id, day, _exercise(con, user_id, exercise_id))
            assert_revision(exercise, payload)
            prescription = json.loads(exercise['prescription_json']) if exercise['prescription_json'] else None
            alpha = bool(prescription and prescription.get('alpha_policy') == 'pocketpt.private-alpha.stage84.v1')
            if future_day and not alpha:
                raise ValueError('Log exercise results for today or an earlier day.')
            if 'skipped' in payload and (not alpha or type(payload['skipped']) is not bool):
                raise ValueError('An explicit skip is only supported for reviewed exercise sets.')
            if alpha and con.execute('SELECT paused FROM alpha_state WHERE owner_id=?',(user_id,)).fetchone()['paused']:
                raise ValueError('Private alpha is paused; saved history remains readable.')
            if prescription:
                from training_coach import week_index, WEEKDAYS
                scheduled = con.execute('SELECT p.*,w.week_index,w.day_name FROM training_plans p JOIN workouts w ON w.plan_id=p.id WHERE w.id=?', (exercise['workout_id'],)).fetchone()
                active = con.execute('SELECT id FROM training_plans WHERE user_id=? AND (effective_from IS NULL OR effective_from<=?) ORDER BY id DESC LIMIT 1', (user_id, day)).fetchone()
                if alpha:
                    # Experimental routing is explicit and rollback-safe. Never
                    # infer it from the numerically newest historical plan ID.
                    active = con.execute('''SELECT c.plan_id AS id FROM alpha_state s JOIN alpha_candidates c ON c.id=s.active_candidate
                        JOIN training_plans p ON p.id=c.plan_id WHERE s.owner_id=? AND c.owner_id=? AND c.status='accepted' AND p.user_id=? AND p.effective_from<=?''',
                        (user_id,user_id,user_id,day)).fetchone()
                if active is None or active['id'] != scheduled['id'] or week_index(scheduled, day) != scheduled['week_index'] or WEEKDAYS[validate_date(day).weekday()] != scheduled['day_name']:
                    raise ValueError('This session is not scheduled for that date. Reload your Training tab.')
            old = con.execute('SELECT snapshot_json FROM exercise_completions WHERE user_id=? AND exercise_id=? AND entry_date=?', (user_id, exercise_id, day)).fetchone()
            previous = json.loads(old['snapshot_json']) if old else {}
            effective = effective_exercise(con, user_id, day, exercise)
            planned = previous.get('planned_sets', effective['sets'])
            count = int(planned) if str(planned).isdigit() else 1
            if len(raw) < count:
                raise ValueError('Keep the prescribed sets. Unfinished sets can remain unchecked.')
            if alpha and len(raw) != len(prescription['targets']):
                raise ValueError('Keep the exact reviewed warmup and working-set rows.')
            timed = bool(re.search(r'\b(sec(?:ond)?s?|min(?:ute)?s?)\b|\d\s*s\b', effective['reps'], re.I))
            endurance = prescription is not None and prescription['kind'] != 'resistance'
            timed = endurance if prescription else timed
            sets, identifiers = [], set()
            for index,item in enumerate(raw):
                if not isinstance(item, dict) or not isinstance(item.get('completed'), bool):
                    raise ValueError('Provide a completion state for each set.')
                key = item.get('id')
                if not isinstance(key, str) or not 1 <= len(key) <= 80 or key in identifiers:
                    raise ValueError('Each set needs a unique ID.')
                identifiers.add(key)
                if alpha and key != f'set-{index+1}':
                    raise ValueError('Keep the reviewed set identities and order.')
                completed = item['completed']
                values = {}
                for field in ('weight', 'reps', 'seconds'):
                    value = item.get(field)
                    values[field] = None if value is None else number(value, field, minimum=0 if field == 'weight' else 1, integer=field != 'weight')
                if endurance:
                    values['distance_m'] = None if item.get('distance_m') is None else number(item['distance_m'], 'distance in metres', minimum=0.1)
                    values['rpe'] = None if item.get('rpe') is None else number(item['rpe'], 'effort out of ten', minimum=1)
                    if (values['distance_m'] or 0) > 250000 or (values['rpe'] or 0) > 10:
                        raise ValueError('Check distance or effort.')
                elif item.get('rpe') is not None:
                    values['rpe'] = number(item['rpe'], 'effort out of ten', minimum=1)
                    if values['rpe'] > 10:
                        raise ValueError('Rate effort between 1 and 10.')
                if alpha:
                    if item.get('rpe') is not None:
                        raise ValueError('Record optional actual RIR here; no RPE conversion is inferred.')
                    values['rir'] = None if item.get('rir') is None else number(item['rir'], 'actual RIR', minimum=0)
                    if values['rir'] is not None and values['rir'] > 10:
                        raise ValueError('Actual RIR must be between0and10, or unknown.')
                    values['set_type'] = prescription['targets'][index]['set_type']
                    values['setup_note'] = item.get('setup_note', '')
                    if not isinstance(values['setup_note'], str) or len(values['setup_note']) > 250:
                        raise ValueError('Keep the actual equipment setup concise.')
                if ((values['weight'] is not None and values['weight'] > 2000)
                        or (values['reps'] is not None and values['reps'] > 1000)
                        or (values['seconds'] is not None and values['seconds'] > 86400)):
                    raise ValueError('Check the entered load, reps or duration.')
                unweighted = alpha and prescription['measurement_unit'] in ('bodyweight', 'band_setup')
                if unweighted and values['weight'] is not None:
                    raise ValueError('Log bodyweight or band setup explicitly; do not enter invented kilograms.')
                if completed and unweighted and prescription['measurement_unit'] == 'band_setup' and not values['setup_note'].strip():
                    raise ValueError('Record the actual band/setup so this variant remains interpretable.')
                if completed and (values['seconds'] is None and values.get('distance_m') is None if endurance else values['seconds'] is None if timed else values['reps'] is None or (values['weight'] is None and not unweighted)):
                    raise ValueError('Enter seconds for timed work, or load and reps, before completing a set.')
                if timed:
                    values.update(weight=None, reps=None)
                else:
                    values['seconds'] = None
                sets.append({'id': key, **values, 'completed': completed})
            same_sets = previous.get('sets') == sets
            skipped = payload.get('skipped', same_sets and previous.get('skipped') is True)
            if skipped and any(s.get('completed') or any(s.get(k) is not None for k in ('weight','reps','rir'))
                               for s in sets + previous.get('sets', [])):
                raise ValueError('A skipped exercise cannot replace recorded training or contain actuals.')
            if same_sets and skipped == (previous.get('skipped') is True):
                return _read(con, user_id, day, exercise['workout_id'])
            expected = payload.get('expected_revision')
            if isinstance(expected, bool) or not isinstance(expected, int) or expected != previous.get('revision', 0):
                raise SetConflict('This exercise changed on another screen or device. Reload your sets before saving.')
            done = [item for item in sets if item['completed']]
            # Legacy coaching receives a uniform prescription only when that is
            # what was actually recorded; mixed loads/reps are never averaged.
            uniform = done and not timed and len({(item['weight'], item['reps']) for item in done}) == 1
            snapshot = {'name': exercise['exercise_name'], 'planned_sets': planned,
                        'planned_reps': previous.get('planned_reps', effective['reps']), 'sets': sets,
                        'revision': previous.get('revision', 0) + 1, 'is_complete': all(item['completed'] for item in sets),
                        'weight': done[0]['weight'] if uniform else None, 'reps': done[0]['reps'] if uniform else None,
                        'sets_completed': len(done) if uniform else None}
            if alpha:
                working = [s for s in sets if s['set_type'] == 'working']
                snapshot.update(alpha_policy=prescription['alpha_policy'], exercise_key=prescription['exercise_key'],
                    measurement_unit=prescription['measurement_unit'],is_complete=all(s['completed'] for s in working),
                    weight=None,reps=None,sets_completed=None)
                if skipped:
                    snapshot['skipped'] = True
            if prescription:
                snapshot['prescription'] = previous.get('prescription', prescription)
            if alpha:
                # Retain the full dated prescription with both versions of actuals.
                con.execute('INSERT INTO alpha_events(owner_id,kind,from_candidate,to_candidate,body_json) VALUES (?, ?, NULL, NULL, ?)',
                    (user_id,'actual_sets_saved',json.dumps({'date':day,'exercise_id':exercise_id,'before':previous,'after':snapshot})))
            _save_completion(con, user_id, day, exercise, snapshot)
            con.execute('DELETE FROM completed_workouts WHERE user_id=? AND workout_id=? AND COALESCE(completed_on,date(create_at))=?', (user_id, exercise['workout_id'], day))
            remaining = []
            for planned_exercise in con.execute('SELECT id,prescription_json FROM exercises WHERE workout_id=?', (exercise['workout_id'],)):
                if planned_exercise['prescription_json'] and json.loads(planned_exercise['prescription_json']).get('optional'):
                    continue
                saved = con.execute('SELECT snapshot_json FROM exercise_completions WHERE user_id=? AND exercise_id=? AND entry_date=?', (user_id, planned_exercise['id'], day)).fetchone()
                remaining.append(saved is None or not json.loads(saved['snapshot_json']).get('is_complete', True))
            if not any(remaining):
                _record_workout(con, user_id, day, exercise['workout_id'])
            return _read(con, user_id, day, exercise['workout_id'])
    finally:
        con.close()


def undo_exercise_complete(user_id, exercise_id, day):
    validate_date(day)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            exercise = _exercise(con, user_id, exercise_id)
            if exercise['prescription_json']:
                raise ValueError('Edit the actual sets or intervals in the Training tab to change completion.')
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
