"""Dated, user-owned consumed-food snapshots; planned meals are never intake."""
from copy import deepcopy
import json
import re

import database
from nutrition_targets import calculate_nutrition_targets
from diet_storage import weekly_plan_row
from nutrition_preferences import preferences_row
from tracking_dates import TrackingNotFound, validate_date, positive_id, number

NUTRIENTS = ("energy_kcal", "protein_g", "carbohydrates_g", "fat_g")
OCCASIONS = ('breakfast', 'lunch', 'dinner', 'snacks')


def meal_occasion(value):
    if value is not None and value not in OCCASIONS:
        raise ValueError('Choose Breakfast, Lunch, Dinner or Snacks.')
    return value


def _reopen(con, user_id, day):
    con.execute('UPDATE food_day_status SET completed=0 WHERE user_id=? AND entry_date=?', (user_id, day))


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
    ingredient_slots = sorted({entry['slot_id'] for entry in entries if entry['kind'] == 'planned_ingredient' and entry.get('slot_id')})
    entries = [entry for entry in entries if entry.get('eaten', True) and not entry.get('removed')]
    for entry in entries:
        if not entry.get('occasion'):
            slot = entry.get('slot_id') or ''
            entry['occasion'] = 'snacks' if slot.startswith('snack') else slot if slot in OCCASIONS else None
    totals = {key: sum(entry["totals"][key] for entry in entries) for key in NUTRIENTS}
    for key, value in totals.items():
        number(value, key)
    targets = _targets(con, user_id, day)
    status = con.execute('SELECT completed FROM food_day_status WHERE user_id=? AND entry_date=?', (user_id, day)).fetchone()
    return {"date": day, "entries": entries, "ingredient_slots": ingredient_slots, "totals": totals, "targets": targets, 'logging_complete': bool(status and status['completed']),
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
            category = meal.get('meal_type', slot_id)
            if any((value := json.loads(row['snapshot_json'])).get('slot_id') == slot_id and (value['kind'] == 'planned_ingredient' or 'ingredient_index' in value)
                   for row in con.execute('SELECT snapshot_json FROM food_diary_entries WHERE user_id=? AND entry_date=?', (user_id, day))):
                return _read(con, user_id, day)
            occasion = meal_occasion(payload.get('occasion', 'snacks' if category == 'snack' else category))
            snapshot = {"kind": "planned_meal", "name": meal["meal_name"], "quantity": "1 planned serving", 'occasion': occasion,
                        "source_plan_id": plan_id, "source_day_name": day_name, "slot_id": slot_id,
                        "catalogue_id": meal["catalogue_id"], "totals": deepcopy(meal["totals"]),
                        "ingredients": deepcopy(meal["ingredients"])}
            # One planned eating occasion per calendar day, across plan refreshes.
            # A duplicate request returns the original snapshot without adding food twice.
            inserted = con.execute("INSERT OR IGNORE INTO food_diary_entries (user_id, entry_date, entry_key, snapshot_json) VALUES (?, ?, ?, ?)",
                        (user_id, day, f"planned:{slot_id}", json.dumps(snapshot, allow_nan=False)))
            if inserted.rowcount:
                _reopen(con, user_id, day)
            _freeze_targets(con, user_id, day)
            return _read(con, user_id, day)
    finally:
        con.close()


def manual_food_data(user_id, payload):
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
    snapshot = {"kind": "manual", "name": name.strip(), "quantity": quantity.strip(), "source": "user_entered", 'occasion': meal_occasion(payload.get('occasion')),
                "source_food_id": None, "slot_id": None, "totals": totals, "ingredients": []}
    return day, request_id, snapshot


def log_manual_food(user_id, payload):
    day, request_id, snapshot = manual_food_data(user_id, payload)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            inserted = con.execute("INSERT OR IGNORE INTO food_diary_entries (user_id, entry_date, entry_key, snapshot_json) VALUES (?, ?, ?, ?)",
                        (user_id, day, f"manual:{request_id}", json.dumps(snapshot, allow_nan=False)))
            if inserted.rowcount:
                _reopen(con, user_id, day)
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
            _reopen(con, user_id, row['entry_date'])
            return _read(con, user_id, row["entry_date"])
    finally:
        con.close()


def searched_food_data(user_id, payload):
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
                "amount": amount, "unit": unit, "slot_id": None, "totals": totals, "ingredients": [], 'occasion': meal_occasion(payload.get('occasion'))}
    if food["source"] == "cofid":
        snapshot.update(source_food_code=food["source_food_code"], source_notes=food["notes"], trace_nutrients=food["trace_nutrients"])
    return day, request_id, snapshot


def log_searched_food(user_id, payload):
    day, request_id, snapshot = searched_food_data(user_id, payload)
    con = database.get_db_connection()
    try:
        with con:
            con.execute("BEGIN IMMEDIATE")
            inserted = con.execute("INSERT OR IGNORE INTO food_diary_entries (user_id, entry_date, entry_key, snapshot_json) VALUES (?, ?, ?, ?)",
                        (user_id, day, f"searched:{request_id}", json.dumps(snapshot, allow_nan=False)))
            if inserted.rowcount:
                _reopen(con, user_id, day)
            _freeze_targets(con, user_id, day)
            return _read(con, user_id, day)
    finally:
        con.close()


def food_amount(snapshot):
    if isinstance(snapshot.get('amount'), (int, float)) and not isinstance(snapshot['amount'], bool) and snapshot['amount'] > 0 and snapshot.get('unit') in ('g', 'ml', 'serving'):
        return snapshot['amount'], snapshot['unit']
    match = re.match(r'^\s*(\d+(?:[.,]\d+)?)\s*(kg|g|ml|l)\b', snapshot.get('quantity', ''), re.I)
    if match:
        amount, unit = float(match[1].replace(',', '.')), match[2].lower()
        if amount > 0:
            return amount * (1000 if unit in ('kg', 'l') else 1), 'ml' if unit in ('ml', 'l') else 'g'
    return 1, 'serving'


def resize_food(snapshot, payload):
    """Use saved nutrition and measured units; never fetch a new food reference."""
    base, unit = food_amount(snapshot)
    if 'amount' in payload:
        if 'portion_multiplier' in payload or payload.get('unit') != unit:
            raise ValueError('Use the saved food measurement unit.')
        amount = number(payload['amount'], 'food amount', minimum=.001)
        if amount > 1000000:
            raise ValueError('Enter an amount no greater than 1,000,000.')
        scale = amount / base
    else:
        scale = number(payload.get('portion_multiplier', 1), 'portion multiplier', minimum=.001)
        if scale > 1000:
            raise ValueError('Choose a portion multiplier no greater than 1,000.')
        amount = base * scale
    snapshot['totals'] = {key: number(value * scale, key) for key, value in snapshot['totals'].items()}
    if scale != 1 or 'amount' in payload:
        snapshot.update(amount=amount, unit=unit)
        snapshot['quantity'] = (f"{amount:g} {unit}" if unit != 'serving' else f"{amount:g} portions") + (f" · {snapshot['measurement_state']}" if unit in ('g', 'ml') and snapshot.get('measurement_state') else '')
        for ingredient in snapshot.get('ingredients', []):
            for key in ('portion_grams', *NUTRIENTS):
                if key in ingredient.get('portion', {}):
                    ingredient['portion'][key] = number(ingredient['portion'][key] * scale, key)


def update_food_entry(user_id, entry_id, payload):
    positive_id(entry_id)
    occasion = meal_occasion(payload.get('occasion'))
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            row = con.execute('SELECT * FROM food_diary_entries WHERE user_id=? AND id=?', (user_id, entry_id)).fetchone()
            if row is None:
                raise TrackingNotFound('This food entry was not found.')
            snapshot = json.loads(row['snapshot_json'])
            request_id = payload.get('request_id')
            fingerprint = json.dumps({key: payload[key] for key in ('occasion', 'amount', 'unit', 'portion_multiplier') if key in payload}, sort_keys=True)
            if request_id is not None and (not isinstance(request_id, str) or not 1 <= len(request_id) <= 80):
                raise ValueError('Provide a valid edit request ID.')
            if request_id and snapshot.get('last_edit_request') == request_id:
                if snapshot.get('last_edit_values') != fingerprint:
                    raise ValueError('This edit request was already used. Reload before editing again.')
                return _read(con, user_id, row['entry_date'])
            revision = payload.get('expected_revision', 0)
            if isinstance(revision, bool) or not isinstance(revision, int) or revision != snapshot.get('revision', 0):
                raise FoodEditConflict('This food entry changed. Reopen it from your diary before saving again.')
            snapshot.update(revision=snapshot.get('revision', 0) + 1, last_edit_request=request_id, last_edit_values=fingerprint)
            snapshot['occasion'] = occasion
            resize_food(snapshot, payload)
            con.execute('UPDATE food_diary_entries SET snapshot_json=? WHERE user_id=? AND id=?', (json.dumps(snapshot, allow_nan=False), user_id, entry_id))
            _reopen(con, user_id, row['entry_date'])
            return _read(con, user_id, row['entry_date'])
    finally:
        con.close()


class FoodEditConflict(ValueError):
    pass


def set_food_day_complete(user_id, payload):
    from progress_storage import current_day
    day, completed = payload.get('date'), payload.get('completed')
    if validate_date(day) > current_day() or not isinstance(completed, bool):
        raise ValueError('Confirm food logging for today or an earlier date.')
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            diary = _read(con, user_id, day)
            if completed and not diary['entries']:
                raise ValueError('Log your food before finishing the day.')
            con.execute('INSERT INTO food_day_status(user_id,entry_date,completed) VALUES(?,?,?) ON CONFLICT(user_id,entry_date) DO UPDATE SET completed=excluded.completed', (user_id, day, int(completed)))
            return _read(con, user_id, day)
    finally:
        con.close()
