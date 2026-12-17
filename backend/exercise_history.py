"""Owner-scoped observations and exact exercise comparison rules."""
from collections import defaultdict
from math import isfinite
import json

UNITS = {'kg_total', 'kg_per_hand', 'kg_stack', 'kg_assistance', 'kg_added', 'bodyweight', 'band_setup'}
SETUP_UNITS = {'kg_stack', 'kg_assistance', 'band_setup'}


def _text(value):
    return ' '.join(value.casefold().split()) if isinstance(value, str) else ''


def identity(entry, item):
    prescription = entry.get('prescription') or {}
    key = entry.get('exercise_key') or prescription.get('exercise_key')
    unit = entry.get('measurement_unit') or prescription.get('measurement_unit')
    setup = _text(item.get('setup_note') or entry.get('equipment_setup') or prescription.get('equipment_setup'))
    if not isinstance(key, str) or not key or unit not in UNITS or (unit in SETUP_UNITS and not setup):
        return None
    return key, _text(entry.get('variant') or prescription.get('variant')), unit, setup


def observations(con, user_id, end, start=None, *, before=None):
    from training_diary import recorded_sets
    sql = '''SELECT entry_date, exercise_id, workout_id, snapshot_json FROM exercise_completions
             WHERE user_id=? AND entry_date<=?'''
    args = [user_id, end]
    if start is not None:
        sql += ' AND entry_date>=?'
        args.append(start)
    if before is not None:
        sql += ' AND entry_date<?'
        args.append(before)
    for row in con.execute(sql + ' ORDER BY entry_date DESC,exercise_id DESC', args):
        entry = json.loads(row['snapshot_json'])
        for item in recorded_sets(entry):
            if item.get('set_type') == 'warmup':
                continue
            reps = item.get('reps')
            load = item.get('weight')
            if type(reps) is not int or reps <= 0:
                continue
            if load is not None and (type(load) not in (float, int) or not isfinite(load) or load < 0):
                continue
            yield row, entry, item


def history(con, user_id, start, end, *, exercise_key=None, limit=20, cursor=None):
    """Reading history preserves observations that cannot support comparisons."""
    groups = {}
    for row, entry, item in observations(con, user_id, end, start):
        prescription = entry.get('prescription') or {}
        known_key = entry.get('exercise_key') or prescription.get('exercise_key')
        key = known_key or 'recorded-' + str(row['exercise_id'])
        if exercise_key is not None and key != exercise_key:
            continue
        position = (row['entry_date'], row['exercise_id'])
        if cursor is not None and position >= cursor:
            continue
        group = groups.setdefault(key, {'key':key,'name':entry['name'],'sessions':{}})
        sessions = group['sessions']
        if position not in sessions and len(sessions) >= limit + 1:
            continue
        saved = sessions.setdefault(position, {'date':position[0],'exercise_id':position[1],
            'workout_id':row['workout_id'],'partial':not entry.get('is_complete', True),
            'unit':entry.get('measurement_unit') or prescription.get('measurement_unit'),'sets':[]})
        saved['sets'].append({name:item.get(name) for name in ('weight','reps','rir','setup_note')})
    if exercise_key is None:
        return {'exercises':[{k:group[k] for k in ('key','name')} for group in list(groups.values())[:100]]}
    group = groups.get(exercise_key)
    if not group:
        return {'sessions':[], 'next_cursor':None}
    sessions = list(group['sessions'].values())
    marker = sessions[limit-1] if len(sessions)>limit else None
    return {'name':group['name'],'sessions':sessions[:limit],
            'next_cursor':f"{marker['date']}:{marker['exercise_id']}" if marker else None}


def comparisons(con, user_id, start, end):
    days = defaultdict(dict)
    prior_best = {}
    labels = {}
    for row, entry, item in observations(con, user_id, end):
        group = identity(entry, item)
        if group is None:
            continue
        key, variant, unit, setup = group
        reps = item['reps']
        weight = item.get('weight')
        metrics = [('reps', None, reps)] if unit in ('bodyweight','band_setup') else []
        if not metrics and weight is not None:
            metrics = [('assistance' if unit == 'kg_assistance' else 'load', reps, weight), ('reps_at_load', weight, reps)]
        for metric, held, value in metrics:
            series = (group, metric, held)
            direction = -1 if metric == 'assistance' else 1
            observed = row['entry_date']
            if observed < start:
                if series not in prior_best or value * direction > prior_best[series] * direction:
                    prior_best[series] = value
                continue
            daily = days[series]
            if observed not in daily or value * direction > daily[observed] * direction:
                daily[observed] = value
            labels.setdefault(series, entry['name'])
    output = []
    for series, daily in days.items():
        if len(daily) < 2:
            continue
        (key, variant, unit, setup), metric, held = series
        first, latest = sorted(daily)[0], max(daily)
        a, b = daily[first], daily[latest]
        delta = round(b - a, 6)
        best = ([prior_best[series]] if series in prior_best else []) + [v for day, v in daily.items() if day < latest]
        direction = ('less_assistance' if delta < 0 else 'more_assistance') if metric == 'assistance' else ('increase' if delta > 0 else 'decrease')
        record = b < min(best) if metric == 'assistance' else b > max(best)
        output.append({'exercise_key': key, 'label': labels[series], 'variant': variant, 'unit': unit,
                       'setup': setup, 'metric': metric, 'reps': held if metric in ('load','assistance') else None,
                       'fixed_load': held if metric == 'reps_at_load' else None,
                       'first': {'date': first, 'value': a}, 'latest': {'date': latest, 'value': b},
                       'delta': delta, 'direction': direction if delta else 'unchanged', 'record': record})
    return sorted(output, key=lambda x: (x['latest']['date'], x['record'], abs(x['delta'])), reverse=True)


def previous_compatible(con, user_id, day, prescriptions):
    wanted = {exercise_id: identity({'prescription': prescription}, {})
              for exercise_id, prescription in prescriptions.items()}
    wanted = {i: value for i, value in wanted.items() if value is not None}
    recent = {}
    if not wanted:
        return recent
    lookup = defaultdict(list)
    for exercise_id, group in wanted.items():
        lookup[group].append(exercise_id)
    for row, entry, item in observations(con, user_id, day, before=day):
        for exercise_id in lookup.get(identity(entry, item), ()):
            session = recent.setdefault(exercise_id, {'date': row['entry_date'], 'sets': [],
                                                       'unit': identity(entry, item)[2]})
            if row['entry_date'] == session['date']:
                session['sets'].append(item)
    return recent
