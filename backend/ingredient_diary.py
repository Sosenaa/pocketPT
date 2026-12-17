"""Individual planned ingredients and reversible intake, preserving frozen history."""
from copy import deepcopy
import json
import re
import database
from diet_storage import weekly_plan_row
from food_diary import NUTRIENTS, _read, _freeze_targets, _reopen, meal_occasion, FoodEditConflict
from tracking_dates import TrackingNotFound, validate_date, number

WEEKDAYS = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')


def _occasion(meal):
    kind = meal.get('meal_type', meal.get('slot_id'))
    return 'snacks' if kind == 'snack' else meal_occasion(kind)


def _ingredients(meal, parent=None):
    ingredients = meal.get('ingredients', [])
    if not ingredients:
        return []
    sums = {key: sum(i['portion'][key] for i in ingredients) for key in NUTRIENTS}
    totals = meal['totals']
    # Older edited meal snapshots may have scaled totals. Preserve those exact
    # totals instead of looking up today's catalogue or inventing a food.
    if any(sums[key] == 0 and totals[key] != 0 for key in NUTRIENTS):
        return []
    result = []
    allocated = dict.fromkeys(NUTRIENTS, 0)
    for index, ingredient in enumerate(ingredients):
        values = {}
        for key in NUTRIENTS:
            value = (totals[key] - allocated[key] if index == len(ingredients) - 1 else
                     ingredient['portion'][key] * totals[key] / sums[key] if sums[key] else 0)
            values[key] = max(0, value)
            allocated[key] += values[key]
        snapshot = {
            'kind': 'planned_ingredient', 'name': ingredient.get('name', ingredient['food_key']),
            'quantity': f"{ingredient['portion']['portion_grams']:g} g",
            'occasion': meal.get('occasion') or _occasion(meal), 'totals': values,
            'slot_id': meal.get('slot_id', meal.get('meal_type')), 'ingredients': [],
            'food_key': ingredient['food_key'], 'ingredient_index': index,
            'source_plan_id': meal.get('source_plan_id'), 'catalogue_id': meal.get('catalogue_id'),
            'measurement_state': ingredient.get('measurement_state', ''),
            'amount': ingredient['portion']['portion_grams'], 'unit': 'g',
            'eaten': meal.get('eaten', True) if parent is not None else False,
            'revision': meal.get('revision', 0) if parent is not None else 0,
        }
        result.append(snapshot)
    return result


def _stored(con, user_id, day):
    return [(row, json.loads(row['snapshot_json'])) for row in con.execute(
        'SELECT * FROM food_diary_entries WHERE user_id=? AND entry_date=? ORDER BY id', (user_id, day))]


def _view(con, user_id, day):
    diary = _read(con, user_id, day)
    rows, occupied = [], set()
    for stored, snapshot in _stored(con, user_id, day):
        if snapshot.get('slot_id'):
            occupied.add(snapshot['slot_id'])
        if snapshot.get('removed'):
            continue
        split = _ingredients(snapshot, stored['id']) if snapshot['kind'] == 'planned_meal' else []
        if split:
            rows.extend({'id': stored['id'], **item, 'reference': f"legacy:{stored['id']}:{index}"} for index, item in enumerate(split))
        else:
            rows.append({'id': stored['id'], **snapshot, 'eaten': snapshot.get('eaten', True),
                         'occasion': snapshot.get('occasion') or ('snacks' if (snapshot.get('slot_id') or '').startswith('snack') else snapshot.get('slot_id')),
                         'revision': snapshot.get('revision', 0), 'reference': f"entry:{stored['id']}"})
    active = weekly_plan_row(con, user_id, day)
    if active:
        plan = json.loads(active['plan_json'])
        name = WEEKDAYS[validate_date(day).weekday()]
        selected = next((value for value in plan['days'] if value['day_name'] == name), None)
        for meal in selected['meals'] if selected else []:
            slot = meal.get('slot_id', meal['meal_type'])
            if slot in occupied:
                continue
            for index, item in enumerate(_ingredients({**meal, 'source_plan_id': active['id']})):
                rows.append({'id': 0, **item, 'reference': f"plan:{active['id']}:{slot}:{index}"})
    return {**diary, 'rows': rows}


def get_ingredient_diary(user_id, day):
    validate_date(day)
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN')
            return _view(con, user_id, day)
    finally:
        con.close()


def _insert(con, user_id, day, key, snapshot):
    con.execute('INSERT OR IGNORE INTO food_diary_entries(user_id,entry_date,entry_key,snapshot_json) VALUES(?,?,?,?)',
                (user_id, day, key, json.dumps(snapshot, allow_nan=False)))
    return con.execute('SELECT * FROM food_diary_entries WHERE user_id=? AND entry_date=? AND entry_key=?', (user_id, day, key)).fetchone()


def _split_legacy(con, user_id, day, parent_id, index):
    parent = con.execute('SELECT * FROM food_diary_entries WHERE id=? AND user_id=? AND entry_date=?', (parent_id, user_id, day)).fetchone()
    if parent:
        snapshot = json.loads(parent['snapshot_json'])
        pieces = _ingredients(snapshot, parent_id) if snapshot['kind'] == 'planned_meal' else []
        if not pieces or index >= len(pieces):
            raise TrackingNotFound('This ingredient was not found. Reload your food diary.')
        for i, piece in enumerate(pieces):
            _insert(con, user_id, day, f'split:{parent_id}:{i}', piece)
        con.execute('DELETE FROM food_diary_entries WHERE id=? AND user_id=?', (parent_id, user_id))
    row = con.execute('SELECT * FROM food_diary_entries WHERE user_id=? AND entry_date=? AND entry_key=?', (user_id, day, f'split:{parent_id}:{index}')).fetchone()
    if not row:
        raise TrackingNotFound('This ingredient was not found. Reload your food diary.')
    return row


def _resolve(con, user_id, day, reference):
    if not isinstance(reference, str) or len(reference) > 150:
        raise ValueError('Choose a food row.')
    match = re.fullmatch(r'entry:([1-9]\d*)', reference)
    if match:
        return con.execute('SELECT * FROM food_diary_entries WHERE user_id=? AND entry_date=? AND id=?', (user_id, day, int(match[1]))).fetchone()
    match = re.fullmatch(r'legacy:([1-9]\d*):(\d+)', reference)
    if match:
        return _split_legacy(con, user_id, day, int(match[1]), int(match[2]))
    match = re.fullmatch(r'plan:([1-9]\d*):([a-z_0-9]+):(\d+)', reference)
    if not match:
        raise ValueError('Choose a valid food row.')
    plan_id, slot, index = int(match[1]), match[2], int(match[3])
    captured = [(row, value) for row, value in _stored(con, user_id, day) if value.get('slot_id') == slot]
    if captured:
        if any(value.get('source_plan_id') != plan_id for _, value in captured):
            raise FoodEditConflict('This meal changed. Reload your food diary.')
        for row, value in captured:
            if value['kind'] == 'planned_meal':
                return _split_legacy(con, user_id, day, row['id'], index)
            if value.get('ingredient_index') == index:
                return row
        raise TrackingNotFound('This ingredient is no longer in this meal.')
    active = weekly_plan_row(con, user_id, day)
    if active is None or active['id'] != plan_id:
        raise FoodEditConflict('Your meal plan changed. Reload before logging an ingredient.')
    name = WEEKDAYS[validate_date(day).weekday()]
    selected = next((d for d in json.loads(active['plan_json'])['days'] if d['day_name'] == name), None)
    meal = next((m for m in selected['meals'] if m.get('slot_id', m['meal_type']) == slot), None) if selected else None
    pieces = _ingredients({**meal, 'source_plan_id': plan_id}) if meal else []
    if not pieces or index >= len(pieces):
        raise TrackingNotFound('This ingredient was not found.')
    # Freeze the whole proposed occasion at its first edit/tick so later swaps
    # never replace the other ingredients around an already recorded item.
    rows = [_insert(con, user_id, day, f'planned:{slot}:ingredient:{i}', piece) for i, piece in enumerate(pieces)]
    return rows[index]


def change_ingredient_row(user_id, payload):
    from progress_storage import current_day
    day = payload.get('date')
    future = validate_date(day) > current_day()
    if future and payload.get('eaten'):
        raise ValueError('Record food for today or an earlier date.')
    if not any(key in payload for key in ('eaten', 'remove', 'portion_multiplier', 'occasion', 'amount')):
        raise ValueError('Choose a food action before saving.')
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            row = _resolve(con, user_id, day, payload.get('reference'))
            if not row:
                raise TrackingNotFound('This food entry was not found.')
            snapshot = json.loads(row['snapshot_json'])
            if 'eaten' in payload and not isinstance(payload['eaten'], bool):
                raise ValueError('Choose ticked or unticked for this food.')
            remove = payload.get('remove', False)
            if not isinstance(remove, bool):
                raise ValueError('Choose a valid food action.')
            editing = 'portion_multiplier' in payload or 'occasion' in payload or 'amount' in payload
            wanted = False if future else payload.get('eaten', snapshot.get('eaten', True))
            if not editing and (snapshot.get('removed') == remove and snapshot.get('eaten', True) == wanted):
                return _view(con, user_id, day)
            request_id = payload.get('request_id')
            fingerprint = json.dumps({k: payload[k] for k in ('portion_multiplier', 'occasion', 'eaten', 'remove', 'amount', 'unit') if k in payload}, sort_keys=True)
            if request_id is not None and (not isinstance(request_id, str) or not 1 <= len(request_id) <= 80):
                raise ValueError('Provide a valid edit request ID.')
            if request_id and snapshot.get('last_edit_request') == request_id:
                if fingerprint != snapshot.get('last_edit_values'):
                    raise FoodEditConflict('This edit was already used. Reload before editing again.')
                return _view(con, user_id, day)
            revision = payload.get('expected_revision')
            if isinstance(revision, bool) or not isinstance(revision, int) or revision != snapshot.get('revision', 0):
                raise FoodEditConflict('This food changed on another screen. Reopen it before editing.')
            if snapshot.get('removed') and not remove:
                raise TrackingNotFound('This food was removed. Reload your diary.')
            if editing:
                snapshot['occasion'] = meal_occasion(payload.get('occasion', snapshot.get('occasion')))
                from food_diary import resize_food
                resize_food(snapshot, payload)
            snapshot.update(eaten=wanted and not remove, removed=remove, revision=snapshot.get('revision', 0) + 1,
                            last_edit_request=request_id, last_edit_values=fingerprint)
            con.execute('UPDATE food_diary_entries SET snapshot_json=? WHERE user_id=? AND id=?', (json.dumps(snapshot, allow_nan=False), user_id, row['id']))
            _reopen(con, user_id, day)
            if snapshot['eaten']:
                _freeze_targets(con, user_id, day)
            return _view(con, user_id, day)
    finally:
        con.close()


def _ingredient_swap(con,user_id,day,reference,revision):
    from food_swaps import choose_swap
    from nutrition_preferences import preferences_row
    pref=preferences_row(con,user_id,day)
    settings=json.loads(pref['preferences_json']) if pref else {}
    if any(settings.get(key) for key in ('exclusions','allergies','dietary_restrictions')):
        raise ValueError('Automatic swaps cannot verify your restrictions.')
    rows=_view(con,user_id,day)['rows']
    old=next((row for row in rows if row['reference']==reference),None)
    if not old:
        raise TrackingNotFound('This food was not found.')
    if type(revision) is not int or old.get('revision',0)!=revision:
        raise FoodEditConflict('This food changed. Reload your diary.')
    candidate=choose_swap(old,[row for row in rows if row['reference']!=reference])
    import hashlib
    digest=hashlib.sha256(json.dumps([user_id,day,pref['id'] if pref else None,old,candidate,rows],
                                    sort_keys=True,allow_nan=False).encode()).hexdigest()
    return old,candidate,digest


def preview_ingredient_swap(user_id,payload,secret):
    from itsdangerous import URLSafeTimedSerializer
    day=payload.get('date')
    validate_date(day)
    con=database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN')
            old,candidate,digest=_ingredient_swap(con,user_id,day,payload.get('reference'),payload.get('expected_revision'))
    finally:
        con.close()
    signer=URLSafeTimedSerializer(secret,salt='ingredient-swap-v1')
    return {'before':old,'after':candidate,'preview':signer.dumps(digest)}


def refresh_ingredient_row(user_id, payload, *, preview_secret=None):
    from food_swaps import choose_swap
    day = payload.get('date')
    validate_date(day)
    request_id = payload.get('request_id')
    if not isinstance(request_id, str) or not 1 <= len(request_id) <= 80:
        raise ValueError('Provide a refresh request ID.')
    fields=('date','reference','expected_revision','preview') if preview_secret is not None else ('date','reference','expected_revision')
    fingerprint = json.dumps({k: payload.get(k) for k in fields}, sort_keys=True)
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            trusted = None
            if preview_secret is not None:
                from itsdangerous import URLSafeTimedSerializer,BadData
                from hmac import compare_digest
                for _,value in _stored(con,user_id,day):
                    if value.get('last_auto_request')==request_id:
                        if value.get('last_auto_values')!=fingerprint:
                            raise FoodEditConflict('This refresh request was already used.')
                        return _view(con,user_id,day)
                try:
                    signature=URLSafeTimedSerializer(preview_secret,salt='ingredient-swap-v1').loads(payload.get('preview',''),max_age=900)
                except (BadData,TypeError):
                    raise FoodEditConflict('This swap preview expired. Open a new preview.') from None
                _,trusted,digest=_ingredient_swap(con,user_id,day,payload.get('reference'),payload.get('expected_revision'))
                if not isinstance(signature,str) or not compare_digest(signature,digest):
                    raise FoodEditConflict('Your food diary changed. Open a new preview.')
            row = _resolve(con, user_id, day, payload.get('reference'))
            if row is None:
                raise TrackingNotFound('This food was not found.')
            old = json.loads(row['snapshot_json'])
            if old.get('last_auto_request') == request_id:
                if old.get('last_auto_values') != fingerprint:
                    raise FoodEditConflict('This refresh request was already used. Reload your diary.')
                return _view(con, user_id, day)
            revision = payload.get('expected_revision')
            if isinstance(revision, bool) or not isinstance(revision, int) or revision != old.get('revision', 0):
                raise FoodEditConflict('This food changed. Reload your diary before refreshing it.')
            if old.get('removed'):
                raise TrackingNotFound('This food was removed.')
            neighbours = [r for r in _view(con, user_id, day)['rows'] if r['id'] != row['id']]
            candidate = trusted if trusted is not None else choose_swap(old, neighbours)
            from progress_storage import current_day
            eaten = old.get('eaten', True) and validate_date(day) <= current_day()
            snapshot = {**candidate, **{k: old[k] for k in ('slot_id', 'source_plan_id', 'catalogue_id', 'ingredient_index') if k in old},
                        'eaten': eaten, 'revision': old.get('revision', 0) + 1,
                        'last_auto_request': request_id, 'last_auto_values': fingerprint}
            con.execute('UPDATE food_diary_entries SET snapshot_json=? WHERE id=? AND user_id=?', (json.dumps(snapshot, allow_nan=False), row['id'], user_id))
            _reopen(con, user_id, day)
            if eaten:
                _freeze_targets(con, user_id, day)
            return _view(con, user_id, day)
    finally:
        con.close()


def replace_ingredient_row(user_id, payload):
    """Save the new food and replace the original in one transaction, including virtual proposals."""
    from food_diary import manual_food_data, searched_food_data
    from progress_storage import current_day
    import hashlib
    replacement = payload.get('replacement')
    if not isinstance(replacement, dict):
        raise ValueError('Choose the food you want to replace.')
    builder = searched_food_data if 'selection_token' in payload else manual_food_data
    day, request_id, new_food = builder(user_id, payload)
    future = validate_date(day) > current_day()
    fingerprint = hashlib.sha256(json.dumps({k: v for k, v in payload.items() if k != 'request_id'}, sort_keys=True, allow_nan=False).encode()).hexdigest()
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            row = _resolve(con, user_id, day, replacement.get('reference'))
            if row is None:
                raise TrackingNotFound('This food was not found. Reload your diary.')
            old = json.loads(row['snapshot_json'])
            if old.get('last_replace_request') == request_id:
                if old.get('last_replace_values') != fingerprint:
                    raise FoodEditConflict('This replacement request was already used. Reload your diary.')
                return _view(con, user_id, day)
            revision = replacement.get('expected_revision')
            if isinstance(revision, bool) or not isinstance(revision, int) or revision != old.get('revision', 0):
                raise FoodEditConflict('This food changed while you were choosing a replacement. Reload your diary.')
            if old.get('removed'):
                raise TrackingNotFound('This food was removed. Reload your diary.')
            # Retain the captured proposal's identity, so it cannot reappear on
            # refresh or be logged again by a legacy whole-meal client.
            origin = {key: old[key] for key in ('slot_id', 'source_plan_id', 'catalogue_id', 'ingredient_index') if key in old}
            snapshot = {**new_food, **origin, 'eaten': not future, 'removed': False,
                        'revision': old.get('revision', 0) + 1,
                        'last_replace_request': request_id, 'last_replace_values': fingerprint}
            con.execute('UPDATE food_diary_entries SET snapshot_json=? WHERE user_id=? AND id=?',
                        (json.dumps(snapshot, allow_nan=False), user_id, row['id']))
            _reopen(con, user_id, day)
            if not future:
                _freeze_targets(con, user_id, day)
            return _view(con, user_id, day)
    finally:
        con.close()
