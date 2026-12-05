"""User-owned weigh-in schedules; no push notifications or automatic targets."""
import calendar
from datetime import timedelta
import json
import database
from tracking_dates import number


def _read(con, user_id):
    row = con.execute('SELECT preferences_json FROM tracking_preferences WHERE user_id=?', (user_id,)).fetchone()
    return json.loads(row['preferences_json']) if row else {'weigh_in': {'frequency': 'off', 'weekday': 0, 'month_day': 1, 'starts_on': None}}


def weigh_in_status(con, user_id, today):
    from tracking_dates import validate_date
    prefs = _read(con, user_id)
    schedule = prefs['weigh_in']
    if schedule['frequency'] == 'off' or not schedule['starts_on']:
        return {**prefs, 'next_weigh_in': None, 'weigh_in_due': False}
    first = validate_date(schedule['starts_on'])
    latest = con.execute('SELECT MAX(entry_date) AS day FROM weight_checkins WHERE user_id=? AND entry_date<=?', (user_id, today.isoformat())).fetchone()['day']
    if schedule['frequency'] == 'weekly':
        due = first + timedelta(days=(schedule['weekday'] - first.weekday()) % 7)
        if latest and latest >= due.isoformat():
            logged = validate_date(latest)
            due += timedelta(days=((logged - due).days // 7 + 1) * 7)
    else:
        def in_month(year, month):
            return first.replace(year=year, month=month, day=min(schedule['month_day'], calendar.monthrange(year, month)[1]))
        def following(day):
            return in_month(day.year + (day.month == 12), day.month % 12 + 1)
        due = in_month(first.year, first.month)
        if due < first:
            due = following(due)
        if latest and latest >= due.isoformat():
            logged = validate_date(latest)
            candidate = in_month(logged.year, logged.month)
            due = following(candidate) if candidate <= logged else candidate
    return {**prefs, 'next_weigh_in': due.isoformat(), 'weigh_in_due': due <= today}


def get_tracking_preferences(user_id):
    from progress_storage import current_day
    con = database.get_db_connection()
    try:
        return weigh_in_status(con, user_id, current_day())
    finally:
        con.close()


def save_tracking_preferences(user_id, payload):
    from progress_storage import current_day
    raw = payload.get('weigh_in')
    if not isinstance(raw, dict) or raw.get('frequency') not in ('off', 'weekly', 'monthly'):
        raise ValueError('Choose no reminder, weekly or monthly weigh-ins.')
    weekday = number(raw.get('weekday', 0), 'weekday', integer=True)
    month_day = number(raw.get('month_day', 1), 'day of month', minimum=1, integer=True)
    if weekday > 6 or month_day > 31:
        raise ValueError('Choose a valid weekday and day of month.')
    con = database.get_db_connection()
    try:
        with con:
            previous = _read(con, user_id)['weigh_in']
            same = (previous['frequency'], previous['weekday'], previous['month_day']) == (raw['frequency'], weekday, month_day)
            value = {'weigh_in': {'frequency': raw['frequency'], 'weekday': weekday, 'month_day': month_day,
                                 'starts_on': previous['starts_on'] if same else current_day().isoformat()}}
            con.execute('INSERT INTO tracking_preferences(user_id,preferences_json) VALUES(?,?) ON CONFLICT(user_id) DO UPDATE SET preferences_json=excluded.preferences_json', (user_id, json.dumps(value)))
            return weigh_in_status(con, user_id, current_day())
    finally:
        con.close()
