"""New-account plan preparation is resumable and never replaces saved plans."""
from contextlib import closing
from types import SimpleNamespace
from unittest.mock import patch
import unittest
from openai import OpenAIError
import test_daily_tracking as baseline
from month_simulation import PROFILE, workout_fixture
from test_daily_tracking import TARGETS


class MobileSetupTests(unittest.TestCase):
    connection = baseline.DailyTrackingTests.connection
    tearDown = baseline.DailyTrackingTests.tearDown
    client_for = baseline.DailyTrackingTests.client_for

    def setUp(self):
        baseline.DailyTrackingTests.setUp(self)
        self.patches.enter_context(patch('diet_storage.get_db_connection', side_effect=self.connection))
        with closing(self.connection()) as con, con:
            con.execute('DELETE FROM exercises WHERE workout_id=1')
            con.execute('DELETE FROM workouts WHERE plan_id=1')
            con.execute('DELETE FROM training_plans WHERE user_id=1')
        import json
        self.provider = self.patches.enter_context(patch('app.OpenAI', return_value=SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: SimpleNamespace(output_text=json.dumps(workout_fixture()))))))

    def details(self, mode='macros'):
        self.assertEqual(self.client.post('/api/mobile/setup', json={'mode': mode}).status_code, 200)
        self.assertEqual(self.client.post('/api/userDetails', json=PROFILE).status_code, 200)
        self.assertEqual(self.client.put('/api/nutritionPreferences', json={'mode': mode, 'target_mode': 'manual', 'targets': TARGETS, 'meals_per_day': 3}).status_code, 200)

    def counts(self):
        with closing(self.connection()) as con:
            return tuple(con.execute(f'SELECT COUNT(*) FROM {table} WHERE user_id=1').fetchone()[0] for table in ('training_plans', 'weekly_diet_plans'))

    def test_macros_mode_generates_training_once_and_survives_retries(self):
        self.details()
        self.assertTrue(self.client.get('/api/mobile/me').get_json()['setup_pending'])
        first = self.client.post('/api/mobile/setup/complete', json={})
        self.assertEqual(first.status_code, 200, first.get_json())
        self.assertEqual(first.get_json()['status'], 'complete')
        self.assertEqual(self.counts(), (1, 0))
        self.client.post('/api/mobile/setup/complete', json={})
        self.assertEqual(self.counts(), (1, 0))
        self.assertFalse(self.client_for(1).get('/api/mobile/me').get_json()['setup_pending'])

    def test_meal_failure_keeps_training_and_retry_only_builds_missing_meals(self):
        self.details('meal_plan')
        import app
        original = app.generate_catalogue_week
        with patch('app.generate_catalogue_week', side_effect=RuntimeError('fixture unavailable')):
            self.assertEqual(self.client.post('/api/mobile/setup/complete', json={}).status_code, 502)
        self.assertEqual(self.counts(), (1, 0))
        self.assertTrue(self.client_for(1).get('/api/mobile/me').get_json()['setup_pending'])
        with patch('app.generate_catalogue_week', wraps=original) as meals:
            completed = self.client.post('/api/mobile/setup/complete', json={})
        self.assertEqual(completed.status_code, 200, completed.get_json())
        self.assertEqual(self.counts(), (1, 1))
        meals.assert_called_once()
        self.assertEqual(self.provider.call_count, 1)

    def test_provider_failure_stays_pending_and_existing_plan_is_preserved(self):
        self.details()
        self.provider.side_effect = OpenAIError('fixture unavailable')
        self.assertEqual(self.client.post('/api/mobile/setup/complete', json={}).status_code, 502)
        self.assertEqual(self.counts(), (0, 0))
        self.assertEqual(self.client.get('/api/mobile/setup').get_json()['status'], 'pending')
        self.provider.side_effect = None
        self.client.post('/api/mobile/setup/complete', json={})
        self.assertEqual(self.counts(), (1, 0))

    def test_busy_lease_and_incomplete_details_cannot_start_another_generation(self):
        self.assertEqual(self.client.post('/api/mobile/setup/complete', json={}).status_code, 502)
        self.details()
        import mobile_setup
        self.assertTrue(mobile_setup.claim(1))
        self.assertEqual(self.client.post('/api/mobile/setup/complete', json={}).status_code, 409)
        self.assertEqual(self.client.post('/api/mobile/setup', json={'mode': 'macros'}).status_code, 409)
        self.assertEqual(self.counts(), (0, 0))
        with closing(self.connection()) as con, con:
            con.execute('UPDATE mobile_setup SET lease_until=0 WHERE user_id=1')
        self.assertEqual(self.client.post('/api/mobile/setup/complete', json={}).status_code, 200)
        self.assertEqual(self.app.test_client().post('/api/mobile/setup/complete', json={}).status_code, 401)
