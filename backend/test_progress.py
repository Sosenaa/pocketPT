"""Progress integration: isolated DBs, dated snapshots and profile revisions."""
from contextlib import closing
from datetime import date
import json
from types import SimpleNamespace
from unittest.mock import patch
import unittest
import test_daily_tracking as tracking
from test_daily_tracking import DAY, FOOD, TARGETS


class ProgressTests(unittest.TestCase):
    connection = tracking.DailyTrackingTests.connection
    tearDown = tracking.DailyTrackingTests.tearDown
    client_for = tracking.DailyTrackingTests.client_for
    save_plan = tracking.DailyTrackingTests.save_plan
    meal_payload = tracking.DailyTrackingTests.meal_payload
    # Reuse isolated setup and helpers without repeating the inherited scenarios.
    def setUp(self):
        tracking.DailyTrackingTests.setUp(self)
        self.patches.enter_context(patch("progress_storage.current_day", return_value=date(2026, 12, 1)))
        self.patches.enter_context(patch("app.current_day", return_value=date(2026, 12, 1)))
        with closing(self.connection()) as con, con:
            con.execute("""INSERT INTO user_details(user_id,age,weight,height,gender,goal,trainingEnvironment,activity)
                VALUES(1,30,85,178,'male','lose_weight','full_gym','medium_activity')""")

    def progress(self, days=30, end="2026-12-01", client=None):
        response = (client or self.client).get(f"/api/progress?days={days}&end={end}")
        self.assertEqual(response.status_code, 200)
        return response.get_json()

    def weigh(self, day, weight, client=None):
        return (client or self.client).put("/api/progress/weight", json={"date":day,"weight_kg":weight})

    def test_empty_history_does_not_invent_weights_or_zero_food_intake(self):
        data = self.progress()
        self.assertEqual(data["weight"]["entries"], [])
        self.assertIsNone(data["weight"]["latest"])
        self.assertEqual(data["profile_weight_kg"],85)
        self.assertIsNone(data["nutrition"]["average_calories"])
        self.assertTrue(all(day["calories"] is None for day in data["daily"]))
        self.assertEqual(data["training"]["completed_workouts"],0)

    def test_weights_correct_same_date_backdate_and_update_current_profile(self):
        initial = self.client.get('/api/nutritionTargets').get_json()["targets"]
        self.assertEqual(self.weigh('2026-11-29',83).status_code,200)
        self.weigh('2026-11-10',84)
        self.weigh('2026-11-29',82.5)
        data = self.progress()
        self.assertEqual(len(data['weight']['entries']),2)
        self.assertEqual(data['weight']['change_kg'],-1.5)
        self.assertEqual(data['profile_weight_kg'],82.5)
        self.assertEqual(self.client.get('/api/dashboardProfile').get_json()['weight'],82.5)
        self.assertLess(self.client.get('/api/nutritionTargets').get_json()['targets']['energy_kcal'],initial['energy_kcal'])
        with self.app.test_request_context():
            from flask import session
            from app import getUserData
            session['id']=1
            self.assertEqual(getUserData()['weight'],82.5)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT weight FROM user_details ORDER BY id LIMIT 1').fetchone()['weight'],85)
        self.assertEqual(self.client_for(2).get('/api/progress').get_json()['weight']['entries'],[])

    def test_weekly_averages_use_only_actual_dates_and_range_is_inclusive(self):
        for day,weight in [('2026-11-18',90),('2026-11-25',84),('2026-12-01',82)]:
            self.weigh(day,weight)
        data=self.progress(7)
        self.assertEqual(len(data['daily']),7)
        self.assertEqual(data['start'],'2026-11-25')
        self.assertEqual(data['weight']['recent_week'],{'average_kg':83,'checkins':2})
        self.assertEqual(data['weight']['previous_week'],{'average_kg':90,'checkins':1})
        earlier=self.progress(7,'2026-11-25')
        self.assertEqual(earlier['weight']['latest']['date'],'2026-11-25')

    def test_logging_is_not_adherence_and_preserves_frozen_targets_and_manual_mode(self):
        plan=self.save_plan()
        self.client.post('/api/foodDiary/meal',json=self.meal_payload(plan))
        before=self.client.get(f'/api/foodDiary?date={DAY}').get_json()
        self.weigh('2026-12-01',80)
        self.assertEqual(self.client.get(f'/api/foodDiary?date={DAY}').get_json(),before)
        data=self.progress()
        self.assertEqual(data['nutrition']['logged_days'],1)
        self.assertEqual(data['nutrition']['average_calories'],FOOD['energy_kcal'])
        self.assertEqual(data['nutrition']['average_calorie_target'],TARGETS['energy_kcal'])
        self.assertEqual(data['nutrition']['target_days'],1)
        self.assertEqual(data['targets']['mode'],'manual')
        self.assertIsNone(data['targets']['suggested'])
        recorded=next(day for day in data['daily'] if day['date']==DAY)
        self.assertEqual(recorded['calorie_target'],TARGETS['energy_kcal'])
        self.assertEqual(self.progress(client=self.client_for(2))['nutrition']['logged_days'],0)

    def test_automatic_suggestion_does_not_rewrite_saved_plan(self):
        plan=self.save_plan()
        with closing(self.connection()) as con,con:
            saved=json.loads(con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=?',(plan,)).fetchone()[0])
            saved['target_calculation']={'mode':'automatic'}
            con.execute('UPDATE weekly_diet_plans SET plan_json=? WHERE id=?',(json.dumps(saved),plan))
        self.weigh('2026-12-01',80)
        data=self.progress()
        self.assertEqual(data['targets']['saved'],TARGETS)
        self.assertIsNotNone(data['targets']['suggested'])
        with closing(self.connection()) as con:
            self.assertEqual(json.loads(con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=?',(plan,)).fetchone()[0]),saved)

    def test_training_counts_recorded_performance_and_deduplicates_workouts(self):
        for day,weight in [('2026-11-19',40),('2026-11-26',45)]:
            self.client.put('/api/trainingDiary/exercises/11',json={'date':day,'weight':weight,'reps':8,'sets_completed':3})
            self.client.put('/api/trainingDiary/exercises/12',json={'date':day})
        with closing(self.connection()) as con,con:
            con.execute("INSERT INTO completed_workouts(user_id,workout_id,completed_on) VALUES(1,1,?)",(DAY,))
            # A corrupt legacy record must not include another user's workout.
            con.execute("INSERT INTO completed_workouts(user_id,workout_id,completed_on) VALUES(1,2,?)",(DAY,))
        data=self.progress()
        self.assertEqual(data['training']['completed_workouts'],2)
        self.assertEqual(data['training']['completed_exercises'],4)
        self.assertEqual(data['training']['volume_kg'],2040)
        performance=data['training']['exercises'][0]
        self.assertEqual(performance['first']['weight_kg'],40)
        self.assertEqual(performance['latest']['weight_kg'],45)
        self.assertEqual(performance['sessions'],2)
        self.assertEqual(self.progress(client=self.client_for(2))['training']['completed_workouts'],0)

    def test_validation_and_authentication(self):
        guest=self.app.test_client()
        self.assertEqual(guest.get('/api/progress').status_code,401)
        self.assertEqual(guest.put('/api/progress/weight',json={}).status_code,401)
        for day,weight in [('2026-02-30',85),('2026-12-02',85),('2026-11-30',True),('2026-11-30',19),('2026-11-30',401),('2026-11-30','85'),('2026-11-30',float('inf'))]:
            self.assertEqual(self.weigh(day,weight).status_code,422,(day,weight))
        for query in ('days=0','days=100000','days=abc','end=2026-12-02','end=2026-02-30','end=0001-01-01'):
            self.assertEqual(self.client.get('/api/progress?'+query).status_code,422)
        self.assertEqual(self.client.put('/api/progress/weight',json=[]).status_code,400)

    def test_invalid_profile_weight_rolls_back_profile_and_checkin(self):
        payload={'age':'30','weight':'nan','height':'178','gender':'male','goal':'lose_weight','trainingEnvironment':'home_gym','activity':'medium_activity'}
        self.assertEqual(self.client.post('/api/userDetails',json=payload).status_code,422)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM user_details WHERE user_id=1').fetchone()[0],1)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM weight_checkins WHERE user_id=1').fetchone()[0],0)

    def test_profile_save_records_baseline_and_regeneration_uses_updated_profile(self):
        from training_coach import default_profile
        payload={'age':'30','weight':'83','height':'178','gender':'male','goal':'lose_weight','trainingEnvironment':'home_gym','activity':'medium_activity'}
        payload['training_profile'] = {**default_profile(payload), 'sport':'other'}
        self.assertEqual(self.client.post('/api/userDetails',json=payload).status_code,200)
        self.assertEqual(self.progress()['weight']['latest'],{'date':'2026-12-01','weight_kg':83})
        from training_coach import get_profile
        self.assertEqual(get_profile(1,payload)['sport'],'other')
        with patch('app.OpenAI') as old_provider, patch('coaching.private_alpha.normal.begin_training',return_value={'id':'fixture-job','status':'queued'}) as shared:
            response=self.client.post('/api/regenerateWorkout',json={})
        self.assertEqual(response.status_code,202,response.json)
        shared.assert_called_once()
        old_provider.assert_not_called()
        self.assertEqual(self.client.get('/api/userDetails').json['profile']['trainingEnvironment'],'home_gym')


if __name__ == "__main__":
    unittest.main()
