"""Dated macros-only or meal-plan preferences, without replacing diary history."""
import json
from datetime import timedelta
import database
import progress_storage
from catalog_loader import validate_targets, get_meal_slots
from nutrition_targets import calculate_nutrition_targets


def preferences_row(con, user_id, day=None):
    if day is None:
        return con.execute("SELECT * FROM nutrition_preferences WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
    return con.execute("SELECT * FROM nutrition_preferences WHERE user_id=? AND effective_from<=? ORDER BY id DESC LIMIT 1", (user_id, day)).fetchone()


def get_preferences(user_id):
    con = database.get_db_connection()
    try:
        row = preferences_row(con, user_id)
        if row:
            return {"id": row["id"], "effective_from": row["effective_from"], **json.loads(row["preferences_json"])}
        plan = con.execute("SELECT plan_json FROM weekly_diet_plans WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
        if plan:
            value = json.loads(plan["plan_json"])
            calculation = value.get('target_calculation')
            if calculation is None:
                profile = con.execute("SELECT * FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
                try:
                    calculation = calculate_nutrition_targets(dict(profile) if profile else None)
                except ValueError:
                    calculation = {'mode': 'automatic', 'targets': None}
            return {"id": None, "mode": "meal_plan", "target_calculation": calculation,
                    "targets": calculation['targets'], "meals_per_day": value.get("meals_per_day", 3), "effective_from": value.get("effective_from")}
        profile = con.execute("SELECT * FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
        try:
            calculation = calculate_nutrition_targets(dict(profile) if profile else None)
        except ValueError:
            calculation = {"mode": "automatic", "targets": None}
        return {"id": None, "mode": "macros", "target_calculation": calculation, "targets": calculation["targets"], "meals_per_day": 3, "effective_from": None}
    finally:
        con.close()


def activate_meal_preferences(con, user_id, plan):
    """An explicit meal-plan generation/review also activates its dated targets."""
    if preferences_row(con, user_id) is not None:
        calculation = plan.get("target_calculation", {"mode": "manual", "targets": plan["targets"]})
        value = {"mode": "meal_plan", "targets": plan["targets"], "target_calculation": calculation, "meals_per_day": plan.get("meals_per_day", 3)}
        con.execute("INSERT INTO nutrition_preferences(user_id,effective_from,preferences_json) VALUES(?,?,?)",
                    (user_id, plan.get("effective_from", progress_storage.current_day().isoformat()), json.dumps(value, allow_nan=False)))


def save_preferences(user_id, payload):
    mode, target_mode = payload.get("mode"), payload.get("target_mode")
    if mode not in ("macros", "meal_plan") or target_mode not in ("manual", "automatic"):
        raise ValueError("Choose how to track nutrition and how to set your targets.")
    count = payload.get("meals_per_day", 3)
    get_meal_slots(count)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            if target_mode == "manual":
                validate_targets(payload.get("targets"))
                calculation = {"mode": "manual", "targets": dict(payload["targets"])}
            else:
                profile = con.execute("SELECT * FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
                calculation = calculate_nutrition_targets(dict(profile) if profile else None)
            value = {"mode": mode, "targets": calculation["targets"], "target_calculation": calculation, "meals_per_day": count}
            latest = preferences_row(con, user_id)
            existing = latest is not None or con.execute("SELECT 1 FROM weekly_diet_plans WHERE user_id=? LIMIT 1", (user_id,)).fetchone() is not None
            effective = (progress_storage.current_day() + timedelta(days=1 if existing else 0)).isoformat()
            encoded = json.dumps(value, sort_keys=True, allow_nan=False)
            if latest and json.loads(latest["preferences_json"]) == value:
                return {"id": latest["id"], "effective_from": latest["effective_from"], **value}
            cursor = con.execute("INSERT INTO nutrition_preferences(user_id,effective_from,preferences_json) VALUES(?,?,?)", (user_id, effective, encoded))
            return {"id": cursor.lastrowid, "effective_from": effective, **value}
    finally:
        con.close()


def refresh_calculated_preferences(con, user_id, profile):
    """Version current calculated targets with a changed profile, without touching food logs."""
    latest = preferences_row(con, user_id)
    if not latest:
        return
    previous = json.loads(latest['preferences_json'])
    if previous.get('target_calculation', {}).get('mode') != 'automatic':
        return
    calculation = calculate_nutrition_targets(profile)
    updated = {**previous, 'targets': calculation['targets'], 'target_calculation': calculation}
    if updated != previous:
        day = max(progress_storage.current_day().isoformat(), latest['effective_from'])
        con.execute('INSERT INTO nutrition_preferences(user_id,effective_from,preferences_json) VALUES(?,?,?)',
                    (user_id, day, json.dumps(updated, sort_keys=True, allow_nan=False)))
