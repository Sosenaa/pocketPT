"""Dated, user-owned consumed-food snapshots; planned meals are never intake."""
from copy import deepcopy
import json

import database
from nutrition_targets import calculate_nutrition_targets
from diet_storage import weekly_plan_row
from nutrition_preferences import preferences_row
from tracking_dates import TrackingNotFound, validate_date, positive_id, number

NUTRIENTS = ("energy_kcal", "protein_g", "carbohydrates_g", "fat_g")


def _targets(con, user_id, day):
    row = con.execute("SELECT targets_json FROM daily_nutrition_targets WHERE user_id = ? AND entry_date = ?", (user_id, day)).fetchone()
    if row:
        return json.loads(row["targets_json"])
    preference = preferences_row(con, user_id, day)
    if preference:
        return json.loads(preference["preferences_json"])["targets"]
    plan = weekly_plan_row(con, user_id, day)
    if plan:
        return json.loads(plan["plan_json"])["targets"]
    profile = con.execute("SELECT age, weight, height, gender, activity, goal FROM user_details WHERE user_id = ? ORDER BY id DESC LIMIT 1", (user_id,)).fetchone()
    try:
        return calculate_nutrition_targets(dict(profile) if profile else None)["targets"]
    except ValueError:
        return None


def _read(con, user_id, day):
    entries = [{"id": row["id"], **json.loads(row["snapshot_json"])} for row in con.execute(
        "SELECT id, snapshot_json FROM food_diary_entries WHERE user_id = ? AND entry_date = ? ORDER BY id", (user_id, day))]
    totals = {key: sum(entry["totals"][key] for entry in entries) for key in NUTRIENTS}
    for key, value in totals.items():
        number(value, key)
    targets = _targets(con, user_id, day)
    return {"date": day, "entries": entries, "totals": totals, "targets": targets,
            "remaining": {key: targets[key] - totals[key] for key in NUTRIENTS} if targets else None}


def get_food_diary(user_id, day):
    validate_date(day)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN")
            return _read(con, user_id, day)
    finally:
        con.close()


def _freeze_targets(con, user_id, day):
    targets = _targets(con, user_id, day)
    if targets:
        con.execute("INSERT OR IGNORE INTO daily_nutrition_targets (user_id, entry_date, targets_json) VALUES (?, ?, ?)",
                    (user_id, day, json.dumps(targets, allow_nan=False)))


def log_planned_meal(user_id, payload):
    day = payload.get("date")
    calendar_day = validate_date(day)
    plan_id = positive_id(payload.get("plan_id"))
    day_name, slot_id = payload.get("day_name"), payload.get("slot_id")
    if not isinstance(day_name, str) or not isinstance(slot_id, str):
        raise ValueError("Choose a meal and day from your saved plan.")
    if day_name != ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")[calendar_day.weekday()]:
        raise ValueError("The selected meal day must match the food-log date.")
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            saved = con.execute("SELECT plan_json FROM weekly_diet_plans WHERE id = ? AND user_id = ?", (plan_id, user_id)).fetchone()
            if not saved:
                raise TrackingNotFound("This meal plan was not found.")
            plan = json.loads(saved["plan_json"])
            if plan.get("effective_from", "") > day:
                raise ValueError("This meal plan has not started on the selected date.")
            active = weekly_plan_row(con, user_id, day)
            already_logged = con.execute("SELECT 1 FROM food_diary_entries WHERE user_id=? AND entry_date=? AND entry_key=?",
                                         (user_id, day, f"planned:{slot_id}")).fetchone()
            if (active and active["id"] != plan_id and json.loads(active["plan_json"]).get("effective_from")
                    and not already_logged):
                raise ValueError("This date's meal plan changed. Reload before logging another meal.")
            selected_day = next((entry for entry in plan["days"] if entry["day_name"] == day_name), None)
            meal = next((entry for entry in selected_day["meals"] if entry.get("slot_id", entry["meal_type"]) == slot_id), None) if selected_day else None
            if meal is None:
                raise TrackingNotFound("This meal was not found in your plan.")
            snapshot = {"kind": "planned_meal", "name": meal["meal_name"], "quantity": "1 planned serving",
                        "source_plan_id": plan_id, "source_day_name": day_name, "slot_id": slot_id,
                        "catalogue_id": meal["catalogue_id"], "totals": deepcopy(meal["totals"]),
                        "ingredients": deepcopy(meal["ingredients"])}
            # One planned eating occasion per calendar day, across plan refreshes.
            # A duplicate request returns the original snapshot without adding food twice.
            con.execute("INSERT OR IGNORE INTO food_diary_entries (user_id, entry_date, entry_key, snapshot_json) VALUES (?, ?, ?, ?)",
                        (user_id, day, f"planned:{slot_id}", json.dumps(snapshot, allow_nan=False)))
            _freeze_targets(con, user_id, day)
            return _read(con, user_id, day)
    finally:
        con.close()


def log_manual_food(user_id, payload):
    day = payload.get("date")
    validate_date(day)
    name, quantity = payload.get("name"), payload.get("quantity", "")
    if not isinstance(name, str) or not name.strip() or len(name.strip()) > 120:
        raise ValueError("Enter a food name between 1 and 120 characters.")
    if not isinstance(quantity, str) or len(quantity.strip()) > 60:
        raise ValueError("Keep the amount description to 60 characters or fewer.")
    nutrition = payload.get("totals")
    if not isinstance(nutrition, dict) or set(nutrition) != set(NUTRIENTS):
        raise ValueError("Enter calories and all three macros for the amount eaten.")
    totals = {key: number(nutrition[key], key) for key in NUTRIENTS}
    request_id = payload.get("request_id")
    if not isinstance(request_id, str) or not 1 <= len(request_id) <= 80:
        raise ValueError("Provide a food-entry request ID.")
    snapshot = {"kind": "manual", "name": name.strip(), "quantity": quantity.strip(), "source": "user_entered",
                "source_food_id": None, "slot_id": None, "totals": totals, "ingredients": []}
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            con.execute("INSERT OR IGNORE INTO food_diary_entries (user_id, entry_date, entry_key, snapshot_json) VALUES (?, ?, ?, ?)",
                        (user_id, day, f"manual:{request_id}", json.dumps(snapshot, allow_nan=False)))
            _freeze_targets(con, user_id, day)
            return _read(con, user_id, day)
    finally:
        con.close()


def delete_food_entry(user_id, entry_id):
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            row = con.execute("SELECT entry_date FROM food_diary_entries WHERE id = ? AND user_id = ?", (entry_id, user_id)).fetchone()
            if row is None:
                raise TrackingNotFound("This food entry was not found.")
            con.execute("DELETE FROM food_diary_entries WHERE id = ? AND user_id = ?", (entry_id, user_id))
            return _read(con, user_id, row["entry_date"])
    finally:
        con.close()


def log_searched_food(user_id, payload):
    from open_food_facts import read_selection
    day = payload.get("date")
    validate_date(day)
    food = read_selection(payload.get("selection_token"), user_id)
    if not food["can_log"]:
        raise ValueError("This product has incomplete nutrition or units. Please enter it manually from the label.")
    amount = number(payload.get("amount"), "amount eaten", minimum=0.001)
    if amount > 1000000:
        raise ValueError("Enter an amount no greater than 1,000,000.")
    unit = payload.get("unit")
    if unit == food["basis"]["unit"]:
        measured = amount
    elif unit == "serving" and food["serving"] and food["serving"]["unit"] == food["basis"]["unit"]:
        measured = amount * food["serving"]["amount"]
    else:
        raise ValueError("Choose a supported portion unit for this food.")
    totals = {key: number(value * measured / 100, key) for key, value in food["nutrition"].items()}
    request_id = payload.get("request_id")
    if not isinstance(request_id, str) or not 1 <= len(request_id) <= 80:
        raise ValueError("Provide a food-entry request ID.")
    quantity = f"{amount:g} {unit}" if unit != "serving" else f"{amount:g} × {food['serving']['label']}"
    snapshot = {"kind": "searched_food", "name": food["name"], "brand": food["brand"], "quantity": quantity,
                "source": food["source"], "source_food_id": food["id"], "source_url": food["source_url"], "licence": food["licence"],
                "nutrition_basis": food["basis"], "nutrition_per_100": food["nutrition"],
                "amount": amount, "unit": unit, "slot_id": None, "totals": totals, "ingredients": []}
    if food["source"] == "cofid":
        snapshot.update(source_food_code=food["source_food_code"], source_notes=food["notes"], trace_nutrients=food["trace_nutrients"])
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            con.execute("INSERT OR IGNORE INTO food_diary_entries (user_id, entry_date, entry_key, snapshot_json) VALUES (?, ?, ?, ?)",
                        (user_id, day, f"searched:{request_id}", json.dumps(snapshot, allow_nan=False)))
            _freeze_targets(con, user_id, day)
            return _read(con, user_id, day)
    finally:
        con.close()
