"""Evidence-based progress comparisons and explicitly defined habit streaks."""
from collections import defaultdict
from datetime import date, timedelta
import json
import re
from training_diary import recorded_sets
from food_diary import NUTRIENTS, _targets

MACRO_TOLERANCE = .10
WEEKDAYS = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')


def _daily_streak(successful, end, today, open_today=True):
    anchor = end
    if end == today and open_today and end.isoformat() not in successful:
        anchor -= timedelta(days=1)
    count = 0
    while anchor.isoformat() in successful:
        count += 1
        anchor -= timedelta(days=1)
    return count


def _workout_streak(con, user_id, end, today):
    plans = []
    for row in con.execute('SELECT * FROM training_plans WHERE user_id=? ORDER BY id', (user_id,)):
        start = row['effective_from'] or (row['created_at'] or '')[:10]
        try:
            first = date.fromisoformat(start)
        except ValueError:
            continue
        workouts = {(w['week_index'], w['day_name']): w['id'] for w in con.execute('SELECT w.id,w.day_name,w.week_index FROM workouts w WHERE w.plan_id=? AND w.optional=0 AND EXISTS (SELECT 1 FROM exercises e WHERE e.workout_id=w.id)', (row['id'],))}
        repeat = bool(row['coaching_json'] and json.loads(row['coaching_json']).get('coaching_metadata',{}).get('repeat_stable_template'))
        plans.append((first, workouts, bool(row['coaching_json']), repeat))
    if not plans:
        return {'current': 0, 'unit': 'scheduled workouts', 'tracked_from': None}
    earliest = max(min(p[0] for p in plans), end - timedelta(days=3650))
    completions = {(row['day'], row['workout_id']) for row in con.execute('SELECT workout_id,COALESCE(completed_on,date(create_at)) AS day FROM completed_workouts WHERE user_id=? AND COALESCE(completed_on,date(create_at)) BETWEEN ? AND ?', (user_id, earliest.isoformat(), end.isoformat()))}
    count, cursor = 0, end
    while cursor >= earliest:
        active = next((p for p in reversed(plans) if p[0] <= cursor), None)
        week = (cursor-active[0]).days // 7 + 1 if active and active[2] else 1
        if active and active[3]: week = min(4,week)
        workout = active[1].get((week, WEEKDAYS[cursor.weekday()])) if active else None
        if workout:
            if (cursor.isoformat(), workout) in completions:
                count += 1
            elif cursor != today:
                break
        cursor -= timedelta(days=1)
    return {'current': count, 'unit': 'scheduled workouts', 'tracked_from': earliest.isoformat()}


def get_insights(con, user_id, end, days, today):
    start = end - timedelta(days=days - 1)
    # Streak history is independent of the selected chart window.
    food = defaultdict(lambda: {'entries': 0, 'totals': {key: 0 for key in NUTRIENTS}})
    for row in con.execute('SELECT entry_date,snapshot_json FROM food_diary_entries WHERE user_id=? AND entry_date<=?', (user_id, end.isoformat())):
        snapshot = json.loads(row['snapshot_json'])
        if not snapshot.get('eaten', True) or snapshot.get('removed'):
            continue
        value = food[row['entry_date']]
        value['entries'] += 1
        totals = snapshot['totals']
        for key in NUTRIENTS:
            value['totals'][key] += totals[key]
    confirmed = {row['entry_date'] for row in con.execute('SELECT entry_date FROM food_day_status WHERE user_id=? AND completed=1 AND entry_date<=?', (user_id, end.isoformat()))}
    successful = set()
    for day in confirmed:
        if day not in food:
            continue
        targets = _targets(con, user_id, day)
        if targets and all(abs(food[day]['totals'][key] - targets[key]) <= targets[key] * MACRO_TOLERANCE + 1e-6 for key in NUTRIENTS):
            successful.add(day)
    macro_days = []
    for i in range(days):
        day = (start + timedelta(days=i)).isoformat()
        macro_days.append({'date': day, 'logged': day in food, 'confirmed': day in confirmed, 'on_target': day in successful})
    performances = defaultdict(dict)
    for row in con.execute('SELECT exercise_id,entry_date,snapshot_json FROM exercise_completions WHERE user_id=? AND entry_date BETWEEN ? AND ? ORDER BY entry_date', (user_id, start.isoformat(), end.isoformat())):
        snapshot = json.loads(row['snapshot_json'])
        name = snapshot['name']
        identity = re.sub(r'\s+', ' ', name.strip().casefold())
        for item in recorded_sets(snapshot):
            if item.get('reps') is None or item.get('weight') is None:
                continue
            key = (identity, item['reps'])
            before = performances[key].get(row['entry_date'])
            if before is None or item['weight'] > before['weight_kg']:
                performances[key][row['entry_date']] = {'date': row['entry_date'], 'weight_kg': item['weight'], 'reps': item['reps'], 'name': name}
    comparable = {}
    for (identity, reps), history in performances.items():
        points = sorted(history.values(), key=lambda p: p['date'])
        if len(points) < 2:
            continue
        first, latest = points[0], points[-1]
        comparison = {'name': latest['name'], 'reps': reps, 'first': first, 'latest': latest, 'change_kg': round(latest['weight_kg'] - first['weight_kg'], 3)}
        previous = comparable.get(identity)
        rank = (latest['date'], len(points), abs(comparison['change_kg']))
        if previous is None or rank > previous[0]:
            comparable[identity] = (rank, comparison)
    strength = [value[1] for value in sorted(comparable.values(), key=lambda v: v[0], reverse=True)]
    return {'macro_tolerance': MACRO_TOLERANCE, 'macro_days': macro_days,
            'macro_on_target_days': sum(day['on_target'] for day in macro_days),
            'macro_streak': _daily_streak(successful, end, today, end.isoformat() not in confirmed),
            'food_logging_streak': _daily_streak(set(food), end, today),
            'workout_streak': _workout_streak(con, user_id, end, today), 'strength': strength[:6]}
