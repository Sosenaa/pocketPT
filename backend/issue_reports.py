"""Append-only issue reports in the existing account database."""
import json
import math
import re
from contextlib import closing
from datetime import date, datetime, timezone

import database


MAX_BODY = 256 * 1024
CATEGORIES = {'coaching', 'data', 'functionality', 'other'}
CREDENTIAL = re.compile(
    r'\b(?:bearer\s+\S+|(?:password|passwd|api[_ -]?key|(?:access|refresh|auth)[_ -]?token|secret)\s*[:=]|'
    r'(?:sk|ghp|gho|github_pat)[_-][a-z0-9_-]{12,}|eyJ[\w-]+\.[\w-]+\.[\w-]+)',
    re.IGNORECASE,
)
CONTACT_OR_URL = re.compile(r'[\w.+-]+@[\w.-]+\.[a-z]{2,}|https?://', re.IGNORECASE)
SCREENS = {
    'Home', 'Food', 'Meal plan', 'Train', 'Progress', 'More', 'Coaching',
    'Programme', 'Workout', 'Training history', 'Readiness', 'Athlete assessment',
    'Recovery & technique', 'Log exercise', 'Weekly review', 'Your coach',
    'Training adjustments', 'Replace exercise',
}


def migrate(con):
    con.execute('''CREATE TABLE IF NOT EXISTS issue_reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        category TEXT NOT NULL,
        comment TEXT NOT NULL,
        diagnostics_json TEXT,
        created_at TEXT NOT NULL,
        request_id TEXT,
        UNIQUE(user_id, request_id)
    )''')
    con.execute('CREATE INDEX IF NOT EXISTS issue_reports_owner ON issue_reports(user_id, id)')


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds')


def bounded_text(value, limit):
    return isinstance(value, str) and len(value) <= limit and not any(
        ord(char) < 32 and char not in '\n\r\t' for char in value
    )


def diagnostic_text(value):
    return bounded_text(value, 3000) and not CREDENTIAL.search(value) and not CONTACT_OR_URL.search(value)


def number(value):
    return type(value) in (int, float) and abs(value) <= 1e12 and math.isfinite(value)


def identifier(value):
    return type(value) is int and 0 < value <= 2**53 - 1


def boolean(value):
    return type(value) is bool


def nullable(check):
    return lambda value: value is None or check(value)


def matching(pattern):
    return lambda value: isinstance(value, str) and re.fullmatch(pattern, value) is not None


def one_of(*options):
    return lambda value: value in options


def rows(check, limit):
    return lambda value: isinstance(value, list) and len(value) <= limit and all(map(check, value))


def fields(schema, *required):
    return lambda value: (
        isinstance(value, dict) and set(required) <= value.keys() <= schema.keys()
        and all(schema[key](item) for key, item in value.items())
    )


def iso_date(value):
    if not matching(r'\d{4}-\d{2}-\d{2}')(value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def iso_timestamp(value):
    if not matching(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z')(value):
        return False
    try:
        datetime.fromisoformat(value[:-1] + '+00:00')
        return True
    except ValueError:
        return False


target = fields({
    **dict.fromkeys(('repeat', 'reps_min', 'reps_max', 'load_kg', 'seconds', 'distance_m',
                     'rest_seconds', 'rir'), nullable(number)),
    'set_type': one_of('working', 'warmup'),
    'effort': diagnostic_text,
})
actual = fields({
    **dict.fromkeys(('weight', 'reps', 'seconds', 'rir', 'distance_m', 'rpe', 'heart_rate',
                     'power_watts', 'cadence'), nullable(number)),
    'completed': boolean, 'set_type': one_of('working', 'warmup'),
})
exercise = fields({
    'exercise_id': identifier, 'exercise_key': matching(r'[a-z0-9_\-]{1,100}'),
    'name': diagnostic_text, 'sets': diagnostic_text, 'reps': diagnostic_text,
    'load_kg': nullable(number), 'measurement_unit': matching(r'[A-Za-z_]{1,50}'),
    'targets': rows(target, 100), 'actuals': rows(actual, 100),
    'logged_summary': fields({
        **dict.fromkeys(('weight', 'reps', 'sets_completed'), nullable(number)),
        'completed': boolean,
    }),
    'suggested_load_kg': nullable(number),
    'recommendations': rows(diagnostic_text, 10),
}, 'name')
workout = fields({
    'workout_id': identifier, 'focus': diagnostic_text, 'date': iso_date,
    'exercises': rows(exercise, 100), 'planned_sets': number, 'logged_sets': number,
    'completed': boolean,
})
snapshot = fields({
    'screen': lambda value: isinstance(value, str) and value in SCREENS,
    'captured_at': iso_timestamp,
    'app_version': matching(r'[0-9A-Za-z.+\-]{1,40}'),
    'date': iso_date, 'days': identifier, 'programme_id': identifier,
    'candidate_id': identifier, 'meal_plan_id': identifier, 'exercise_id': identifier,
    'workouts': rows(workout, 36), 'recommendations': rows(diagnostic_text, 36),
    'errors': rows(one_of('training_load', 'food_load', 'progress_load', 'plan_load',
                          'settings_load', 'coaching_access', 'coaching_action',
                          'workout_save', 'food_action', 'review_load', 'review_action'), 12),
}, 'screen', 'captured_at', 'app_version')


def create_report(user_id, body):
    required = {'category', 'comment', 'include_diagnostics'}
    if not isinstance(body, dict) or not required <= body.keys() <= required | {'diagnostics', 'request_id'}:
        raise ValueError('Check the issue report fields and try again.')
    category, comment, include = (body[key] for key in ('category', 'comment', 'include_diagnostics'))
    if not isinstance(category, str) or category not in CATEGORIES:
        raise ValueError('Choose an issue category.')
    if not bounded_text(comment, 2000) or not comment.strip():
        raise ValueError('Enter a comment of 1 to 2,000 characters.')
    if CREDENTIAL.search(comment):
        raise ValueError('Remove any passwords, tokens or keys from the comment and try again.')
    if not boolean(include):
        raise ValueError('Choose whether to include screen diagnostics.')
    request_id = body.get('request_id')
    if request_id is not None and not matching(r'[0-9a-fA-F-]{36}')(request_id):
        raise ValueError('Invalid issue report reference.')
    diagnostics = body.get('diagnostics')
    if include and not snapshot(diagnostics):
        raise ValueError('Screen diagnostics could not be included. You can send the report with diagnostics off.')
    encoded = json.dumps(diagnostics, ensure_ascii=False, allow_nan=False, sort_keys=True) if include else None
    with closing(database.get_db_connection()) as con, con:
        inserted = con.execute('''INSERT INTO issue_reports
            (user_id, category, comment, diagnostics_json, created_at, request_id) VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id, request_id) DO NOTHING''',
            (user_id, category, comment, encoded, timestamp(), request_id),
        )
        if inserted.rowcount:
            return inserted.lastrowid
        previous = con.execute('''SELECT id, category, comment, diagnostics_json FROM issue_reports
                                  WHERE user_id=? AND request_id=?''', (user_id, request_id)).fetchone()
        if (previous['category'], previous['comment'], previous['diagnostics_json']) != (category, comment, encoded):
            raise ValueError('This report reference was used for different content. Reopen the form and try again.')
        return previous['id']


def export_reports(user_id):
    with closing(database.get_db_connection()) as con:
        rows = con.execute('''SELECT id, category, comment, diagnostics_json, created_at
                             FROM issue_reports WHERE user_id=? ORDER BY id''', (user_id,))
        reports = []
        for row in rows:
            report = dict(row)
            encoded = report.pop('diagnostics_json')
            report['include_diagnostics'] = encoded is not None
            report['diagnostics'] = json.loads(encoded) if encoded is not None else None
            reports.append(report)
    return {'schema_version': 1, 'reports': reports}
