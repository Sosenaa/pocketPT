"""Focused regression for assessment synchronisation before readiness and generation.

All provider responses are simulated fixtures; outbound sockets and live keys are blocked.
"""
from contextlib import ExitStack
from copy import deepcopy
from pathlib import Path
import os
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

import database
from coaching.private_alpha import cohort
from coaching.private_alpha.generation import Generation
from mobile_auth import login_mobile
from test_mobile_alpha import MockProvider
from test_private_alpha import FIX, TODAY, PASSWORD


class AssessmentSyncReadinessTests(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        tmp = self.stack.enter_context(tempfile.TemporaryDirectory())
        db_path = Path(tmp) / 'users.db'

        def connect():
            con = sqlite3.connect(db_path, timeout=10)
            con.row_factory = sqlite3.Row
            return con

        self.stack.enter_context(database.connection_scope(connect))
        database.create_tables()
        import app as main
        main.app.testing = True
        from coaching.private_alpha.shared_store import ensure_application_schema
        ensure_application_schema()
        main.app.extensions['sync_stage84_assessment'] = main.sync_stage84_assessment
        self.stack.enter_context(patch.dict(os.environ, {
            'PYTHON_DOTENV_DISABLED': '1',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED': '1',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED': '1',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCEPTANCE_ENABLED': '1',
            'POCKETPT_HYPERTROPHY_SHARED_APPROVAL': '1',
            'POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO),
            'POCKETPT_TRAINING_PROGRAMMES_ENABLED': '1',
            'POCKETPT_TRAINING_GENERATION_ENABLED': '1',
            'POCKETPT_TRAINING_ACCEPTANCE_ENABLED': '1',
            'POCKETPT_TRAINING_SHARED_APPROVAL': '1',
            'POCKETPT_TRAINING_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO),
        }))
        for target in ('openai.OpenAI.__init__', 'socket.socket.connect',
                       'socket.socket.connect_ex', 'socket.getaddrinfo'):
            self.stack.enter_context(patch(target, side_effect=AssertionError('Network forbidden')))
        for target in ('coaching.private_alpha.service.current_day',
                       'progress_storage.current_day', 'app.current_day'):
            self.stack.enter_context(patch(target, return_value=TODAY))
        self.provider = MockProvider()
        original_init = Generation.__init__

        def synchronous(instance, *args, **kwargs):
            original_init(instance, *args, **kwargs)
            instance.background = False

        self.stack.enter_context(patch.object(Generation, '__init__', synchronous))
        self.stack.enter_context(patch('coaching.private_alpha.generation.LiveProvider.send',
                                       side_effect=self.provider.send))
        self.client = main.app.test_client()
        raw = FIX[1]['state']['original']['input']
        self.body = deepcopy(raw['body_details'])
        self.profile = deepcopy(raw['profile'])
        self.readiness = {
            'answers': dict.fromkeys(('symptoms', 'clinician_limits', 'pain_injury_illness',
                                      'other_uncertainty'), 'no'),
            'restrictions': '', 'attested': True, 'observed_on': TODAY.isoformat(),
        }
        username = 'syncuser'
        r = self.client.post('/api/register', json={'username': username, 'name': 'Sync',
            'lastName': 'Fixture', 'email': username + '@example.invalid',
            'password': PASSWORD, 'confirmPassword': PASSWORD})
        self.assertEqual(r.status_code, 201, r.json)
        token = login_mobile({'username': username, 'password': PASSWORD})['token']
        self.headers = {'Authorization': 'Bearer ' + token}

    def get(self, path):
        return self.client.get(path, headers=self.headers)

    def post(self, path, data):
        return self.client.post(path, json=data, headers=self.headers)

    def put(self, path, data):
        return self.client.put(path, json=data, headers=self.headers)

    def save_details(self, experience, days):
        profile = {**self.profile, 'experience': experience, 'available_days': list(days),
                   'session_minutes': 75, 'weekly_minutes': 75 * len(days)}
        r = self.post('/api/userDetails', {**self.body, 'training_profile': profile})
        self.assertEqual(r.status_code, 200, r.json)
        return profile

    def onboard(self, experience='beginner', days=('Monday', 'Wednesday', 'Friday')):
        from test_daily_tracking import TARGETS
        r = self.post('/api/mobile/setup', {'mode': 'macros'})
        self.assertEqual(r.status_code, 200, r.json)
        self.post('/api/userDetails', self.body)
        self.save_details(experience, days)
        r = self.put('/api/nutritionPreferences',
                     {'mode': 'macros', 'target_mode': 'manual', 'targets': TARGETS, 'meals_per_day': 3})
        self.assertEqual(r.status_code, 200, r.json)
        r = self.post('/api/mobile/setup/complete',
                      {'readiness': {k: v for k, v in self.readiness.items() if k != 'observed_on'}})
        self.assertEqual(r.status_code, 200, r.json)

    def test_drifted_existing_account_completes_readiness_once_and_generates(self):
        self.onboard()
        first = self.get('/api/training/programmes/status').json
        self.assertEqual(first['assessment']['profile']['experience'], 'beginner')
        self.assertEqual(first['screening']['status'], 'completed_no_reported_concerns')

        # Owner changes training requirements; readiness must be invalidated.
        self.save_details('advanced', ['Monday', 'Tuesday', 'Thursday', 'Friday'])
        drifted = self.get('/api/training/programmes/status').json
        self.assertIsNone(drifted['screening'])
        self.assertEqual(drifted['assessment']['profile']['experience'], 'beginner')

        # Submit readiness exactly once through the real API sequence.
        screen = self.put('/api/training/programmes/screening', {
            'screening': self.readiness,
            'expected_revision': drifted['state']['revision']})
        self.assertEqual(screen.status_code, 200, screen.json)
        self.assertEqual(screen.json['screening']['status'], 'completed_no_reported_concerns')

        # The same request must now be able to request generation (422 before the fix).
        self.provider.requests.clear()  # simulated provider allows two requests per job
        job = self.post('/api/training/programmes/start-training',
                        {'request_key': 'assessment-sync-regression-01'})
        self.assertEqual(job.status_code, 202, job.json)
        self.assertIn(job.json['status'], ('queued', 'awaiting_review'))
        self.assertGreaterEqual(len(self.provider.requests), 1)

    def test_new_hypertrophy_user_onboards_readiness_and_generates(self):
        self.onboard('intermediate', ('Monday', 'Tuesday', 'Thursday', 'Friday'))
        status = self.get('/api/training/programmes/status').json
        self.assertTrue(status['enabled'])
        self.assertTrue(status['generation_enabled'])
        self.assertEqual(status['screening']['status'], 'completed_no_reported_concerns')
        self.assertEqual(status['assessment']['profile']['primary_goal'], 'hypertrophy')
        self.assertGreaterEqual(len(self.provider.requests), 1)  # simulated setup dispatch
        self.provider.requests.clear()  # simulated provider allows two requests per job
        job = self.post('/api/training/programmes/start-training',
                        {'request_key': 'assessment-sync-new-user-01'})
        self.assertEqual(job.status_code, 202, job.json)

    def test_stale_readiness_is_still_rejected(self):
        self.onboard()
        self.save_details('advanced', ['Monday', 'Tuesday', 'Thursday', 'Friday'])
        status = self.get('/api/training/programmes/status').json
        stale = self.put('/api/training/programmes/screening', {
            'screening': self.readiness, 'expected_revision': status['state']['revision'] - 1})
        self.assertEqual(stale.status_code, 409, stale.json)
        self.assertEqual(stale.json.get('code'), 'stale_revision')
        good = self.put('/api/training/programmes/screening', {
            'screening': self.readiness, 'expected_revision': status['state']['revision']})
        self.assertEqual(good.status_code, 200, good.json)
        # A later real change invalidates readiness; old revision cannot submit it.
        self.save_details('intermediate', ['Monday', 'Wednesday', 'Friday'])
        again = self.put('/api/training/programmes/screening', {
            'screening': self.readiness, 'expected_revision': good.json['state']['revision']})
        self.assertEqual(again.status_code, 409, again.json)
        self.assertEqual(again.json.get('code'), 'stale_revision')


if __name__ == '__main__':
    unittest.main()
