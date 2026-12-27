"""Authenticated issue reporting, using disposable SQLite fixtures."""
from contextlib import closing
import sqlite3
import unittest
from unittest.mock import patch

import database
import test_mobile_api as mobile


REPORTS = '/api/issue-reports'
EXPORT = REPORTS + '/export'
SNAPSHOT = {
    'screen': 'Workout', 'captured_at': '2026-12-27T12:00:00.000Z',
    'app_version': '0.5.7', 'date': '2026-12-27', 'programme_id': 1,
    'workouts': [{
        'workout_id': 1, 'exercises': [{
            'exercise_id': 11, 'name': 'Squat',
            'targets': [{'repeat': 1, 'reps_min': 8, 'reps_max': 10, 'rir': 2}],
            'actuals': [{'weight': 60, 'reps': 8, 'completed': True}],
            'recommendations': ['Repeat the same load.'],
        }],
    }],
    'errors': ['workout_save'],
}


class IssueReportTests(unittest.TestCase):
    setUp = mobile.MobileAPITests.setUp
    tearDown = mobile.MobileAPITests.tearDown
    connection = mobile.MobileAPITests.connection
    client_for = mobile.MobileAPITests.client_for
    login = mobile.MobileAPITests.login

    def submit(self, client=None, **changes):
        return (client or self.client).post(REPORTS, json={
            'category': 'coaching', 'comment': '  The load differs from the last set.\n',
            'include_diagnostics': True, 'diagnostics': SNAPSHOT, **changes,
        })

    def test_mobile_submission_and_owner_export_keep_snapshot_unchanged(self):
        guest = self.app.test_client()
        self.assertEqual(guest.post(REPORTS, json={}).status_code, 401)
        self.assertEqual(guest.get(EXPORT).status_code, 401)
        headers = {'Authorization': f'Bearer {self.login()}'}
        posted = guest.post(REPORTS, headers=headers, json={
            'category': 'coaching', 'comment': '  The load differs from the last set.\n',
            'include_diagnostics': True, 'diagnostics': SNAPSHOT,
        })
        self.assertEqual(posted.status_code, 201)
        self.assertNotIn('Set-Cookie', posted.headers)
        with closing(self.connection()) as con, con:
            con.execute("UPDATE exercises SET reps='15' WHERE id=11")
        response = guest.get(EXPORT, headers=headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers['Cache-Control'], 'no-store')
        report, = response.get_json()['reports']
        self.assertEqual(report['id'], posted.get_json()['id'])
        self.assertTrue(report['include_diagnostics'])
        self.assertEqual(report['diagnostics'], SNAPSHOT)
        self.assertEqual(report['comment'], '  The load differs from the last set.\n')
        self.assertEqual(self.client_for(2).get(EXPORT + '?user_id=1').get_json()['reports'], [])
        self.assertEqual(guest.get(EXPORT, headers={'Authorization': f'Bearer {self.login("u2")}'}).get_json()['reports'], [])
        self.assertEqual(self.client.get(EXPORT, headers={'Authorization': 'Bearer invalid'}).status_code, 401)

    def test_opt_out_and_invalid_fields(self):
        self.assertEqual(self.submit(include_diagnostics=False, diagnostics={'token': 'never store'}).status_code, 201)
        report, = self.client.get(EXPORT).get_json()['reports']
        self.assertIsNone(report['diagnostics'])
        self.assertFalse(report['include_diagnostics'])
        for changes in (
            {'user_id': 2}, {'category': []}, {'comment': '  '}, {'comment': 'a' * 2001},
            {'comment': 'Authorization: Bearer fixture-token'},
            {'include_diagnostics': 'false'}, {'diagnostics': {**SNAPSHOT, 'password': 'sample'}},
            {'diagnostics': {**SNAPSHOT, 'errors': ['Bearer fake-token']}},
            {'diagnostics': {**SNAPSHOT, 'recommendations': ['Contact athlete@example.invalid']}},
            {'diagnostics': {**SNAPSHOT, 'captured_at': '2026-02-31T12:00:00.000Z'}},
            {'diagnostics': {**SNAPSHOT, 'workouts': [{'exercises': [{'name': 'Squat', 'actuals': [{'setup_note': 'private note'}]}]}]}},
        ):
            with self.subTest(keys=changes.keys()):
                self.assertEqual(self.submit(**changes).status_code, 422)
        self.assertEqual(len(self.client.get(EXPORT).get_json()['reports']), 1)

    def test_bad_payload_and_storage_failure_return_clear_feedback(self):
        self.assertEqual(self.client.post(REPORTS, data='not JSON').status_code, 415)
        self.assertEqual(self.client.post(REPORTS, data='{', content_type='application/json').status_code, 400)
        self.assertEqual(self.submit(comment='a' * (256 * 1024)).status_code, 413)
        with patch('issue_reports.create_report', side_effect=sqlite3.OperationalError('internal detail')):
            response = self.submit()
        self.assertEqual(response.status_code, 503)
        self.assertIn('could not save', response.get_json()['error'])
        self.assertNotIn('internal detail', response.get_data(as_text=True))

    def test_retry_reuses_only_the_same_owners_unchanged_submission(self):
        request_id = '11111111-2222-4333-8444-555555555555'
        first = self.submit(request_id=request_id)
        self.assertEqual(first.status_code, 201)
        self.assertEqual(self.submit(request_id=request_id).get_json(), first.get_json())
        self.assertEqual(self.submit(request_id=request_id, comment='Different report').status_code, 422)
        other = self.submit(client=self.client_for(2), request_id=request_id)
        self.assertEqual(other.status_code, 201)
        self.assertNotEqual(other.get_json(), first.get_json())
        self.assertEqual(len(self.client.get(EXPORT).get_json()['reports']), 1)

    def test_additive_migration_preserves_existing_rows_and_is_repeatable(self):
        with closing(self.connection()) as con, con:
            before = con.execute('SELECT * FROM exercises ORDER BY id').fetchall()
            con.execute('DROP TABLE issue_reports')
            con.execute('DELETE FROM pocketpt_schema_migrations WHERE version=5')
        database.create_tables()
        self.assertEqual(self.submit().status_code, 201)
        database.create_tables()
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT * FROM exercises ORDER BY id').fetchall(), before)
            self.assertEqual(con.execute('PRAGMA integrity_check').fetchone()[0], 'ok')
            self.assertEqual(con.execute('PRAGMA foreign_key_check').fetchall(), [])
        self.assertEqual(len(self.client.get(EXPORT).get_json()['reports']), 1)
