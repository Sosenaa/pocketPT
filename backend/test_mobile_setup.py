"""New-account plan preparation is resumable and never replaces saved plans."""
from contextlib import closing
from types import SimpleNamespace
from unittest.mock import patch
import json
import os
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
        self.patches.enter_context(patch.dict(os.environ, {'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID':''}))
        from coaching.private_alpha.shared_store import install_cohort_schema
        install_cohort_schema()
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

    def test_expired_worker_cannot_publish_a_second_meal_plan(self):
        self.details('meal_plan')
        from app import generate_catalogue_week
        clock=[1000]
        started=False
        def prepare(*args,**kwargs):
            nonlocal started
            if not started:
                started=True
                clock[0]=1180
                replacement=self.client_for(1).post('/api/mobile/setup/complete',json={})
                self.assertEqual(replacement.status_code,200,replacement.get_json())
            return generate_catalogue_week(*args,**kwargs)
        with patch('mobile_setup.time',SimpleNamespace(time=lambda:clock[0])), \
             patch('app.generate_catalogue_week',side_effect=prepare):
            response=self.client.post('/api/mobile/setup/complete',json={})
        self.assertEqual(response.status_code,200,response.get_json())
        self.assertEqual(self.counts(),(1,1))
        self.assertEqual(self.client.get('/api/mobile/setup').get_json()['status'],'complete')

    def test_expired_worker_cannot_finish_replacement_claim_in_either_order(self):
        import mobile_setup
        self.details()
        clock=SimpleNamespace(time=lambda:1000)
        with patch('mobile_setup.time',clock):
            initial=mobile_setup.claim(1)
            with self.assertRaises(mobile_setup.SetupBusy):
                mobile_setup.claim(1)
            clock.time=lambda:1180
            replacement=mobile_setup.claim(1)
            self.assertGreater(replacement,initial)
            self.assertFalse(mobile_setup.finish(1,initial,True))
            self.assertEqual(mobile_setup.state(1)['status'],'running')
            self.assertTrue(mobile_setup.finish(1,replacement,True))
            self.assertFalse(mobile_setup.finish(1,initial,False))
            self.assertEqual(mobile_setup.state(1)['status'],'complete')

    def test_late_setup_failure_returns_the_new_workers_completed_status(self):
        self.details('meal_plan')
        from app import generate_catalogue_week
        clock=SimpleNamespace(time=lambda:1000)
        def prepare(*args,**kwargs):
            if clock.time()==1000:
                clock.time=lambda:1180
                replacement=self.client_for(1).post('/api/mobile/setup/complete',json={})
                self.assertEqual(replacement.status_code,200,replacement.get_json())
                raise RuntimeError('fixture late failure')
            return generate_catalogue_week(*args,**kwargs)
        with patch('mobile_setup.time',clock),patch('app.generate_catalogue_week',side_effect=prepare):
            response=self.client.post('/api/mobile/setup/complete',json={})
        self.assertEqual(response.status_code,200,response.get_json())
        self.assertEqual(response.get_json()['status'],'complete')
        self.assertEqual(self.counts(),(1,1))

    def test_hypertrophy_onboarding_finishes_without_calling_legacy_generator(self):
        self.details()
        with closing(self.connection()) as con, con:
            con.execute("UPDATE user_details SET goal='gain_muscle' WHERE user_id=1")
            from training_coach import default_profile
            con.execute("INSERT INTO coaching_profiles(user_id,profile_json) VALUES(1,?)", (json.dumps(default_profile({'goal':'gain_muscle'})),))
        with patch('app.trainingPlanGen', side_effect=AssertionError('legacy training generator was called')) as legacy:
            completed = self.client.post('/api/mobile/setup/complete', json={})
        self.assertEqual(completed.status_code, 200, completed.get_json())
        self.assertEqual(completed.get_json()['status'], 'complete')
        legacy.assert_not_called()
        self.assertEqual(self.counts(), (0, 0))
        self.assertFalse(self.client_for(1).get('/api/mobile/me').get_json()['setup_pending'])
        access = self.client.get('/api/coaching/hypertrophy/access')
        self.assertEqual(access.status_code, 200)
        self.assertTrue(access.get_json()['hypertrophy_required'])
        self.assertTrue(access.get_json()['allowed'])

    def test_hypertrophy_legacy_entry_points_fail_closed_without_provider_calls(self):
        self.details()
        with closing(self.connection()) as con, con:
            con.execute("UPDATE user_details SET goal='gain_muscle' WHERE user_id=1")
            con.execute("INSERT INTO coaching_profiles(user_id,profile_json) VALUES(1,?)", (json.dumps({'primary_goal':'hypertrophy','sport':'resistance'}),))
        for method, path, payload in (
            ('post', '/api/generateTrainingPlan', {}),
            ('post', '/api/regenerateWorkout', {}),
            ('post', '/api/trainingCoach/review', {'feedback':'please review'}),
            ('post', '/api/trainingCoach/reviews/1/apply', {}),
            ('post', '/api/trainingAdjustments', {'review_end':'2026-11-26'}),
        ):
            response = getattr(self.client, method)(path, json=payload)
            self.assertEqual(response.status_code, 409, (path, response.get_json()))
            self.assertEqual(response.get_json()['code'], 'coaching_temporarily_disabled', path)
        replacement = self.client.post('/api/trainingDiary/exercises/11/replace', json={'date':'2026-11-26'})
        self.assertEqual(replacement.status_code, 409, replacement.get_json())
        self.assertEqual(replacement.get_json()['code'], 'stage84_replacement_unavailable')
        with self.app.test_request_context('/api/generateTrainingPlan'):
            from flask import session
            session['id'] = 1
            with patch('app._generate_training_plan', side_effect=AssertionError('legacy generator was called')) as legacy:
                from app import trainingPlanGen
                result = trainingPlanGen()
            self.assertEqual(result[1], 409)
            legacy.assert_not_called()
            with patch('app.OpenAI') as provider:
                from app import _generate_training_plan
                result = _generate_training_plan({'goal':'gain_muscle'})
            self.assertEqual(result[1], 409)
            provider.assert_not_called()
        with patch('app.trainingPlanGen', side_effect=AssertionError('legacy training generator was called')) as legacy:
            diet = self.client.post('/api/generateFullPlan', json={'target_mode':'manual','targets':TARGETS,'meals_per_day':3})
        self.assertEqual(diet.status_code, 201, diet.get_json())
        legacy.assert_not_called()
        self.provider.assert_not_called()

    def test_hypertrophy_current_plan_does_not_fall_back_but_past_plan_is_readable(self):
        from datetime import date
        self.patches.enter_context(patch('app.current_day', return_value=date(2026, 12, 14)))
        self.details()
        with closing(self.connection()) as con, con:
            con.execute("UPDATE user_details SET goal='gain_muscle' WHERE user_id=1")
            con.execute("INSERT INTO coaching_profiles(user_id,profile_json) VALUES(1,?)", (json.dumps({'primary_goal':'hypertrophy','sport':'resistance'}),))
            plan_id = con.execute("INSERT INTO training_plans(user_id,plan_name) VALUES(1,'Old programme')").lastrowid
            workout_id = con.execute("INSERT INTO workouts(plan_id,day_name,focus,exercise_duration) VALUES(?,'Thursday','Old session','45 Min')", (plan_id,)).lastrowid
            con.execute("INSERT INTO exercises(workout_id,exercise_name,sets,reps) VALUES(?,'Historical squat','3','8')", (workout_id,))
        current = self.client.get('/api/getTrainingPlan?date=2026-12-14')
        self.assertEqual(current.status_code, 409)
        self.assertEqual(current.get_json()['code'], 'hypertrophy_programme_unavailable')
        historical = self.client.get('/api/getTrainingPlan?date=2026-11-26')
        self.assertEqual(historical.status_code, 200, historical.get_json())
        self.assertEqual(historical.get_json()['programme_source'], {'origin':'legacy_historical','read_only_history':True})
