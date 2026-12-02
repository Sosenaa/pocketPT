"""Ownership regressions and user-owned, conservative weekly coaching reviews."""
from contextlib import closing
from datetime import date, timedelta
import json
import unittest
import test_progress as progress

FEEDBACK = {"hunger": "manageable", "energy": "good", "recovery": "good", "difficulty": "manageable",
            "food_logging": "complete", "plan_following": "mostly", "technique": "confident", "notes": ""}


class WeeklyReviewTests(unittest.TestCase):
    setUp = progress.ProgressTests.setUp
    tearDown = progress.ProgressTests.tearDown
    connection = progress.ProgressTests.connection
    client_for = progress.ProgressTests.client_for
    save_plan = progress.ProgressTests.save_plan
    weigh = progress.ProgressTests.weigh

    def checkin(self, end="2026-12-01", client=None, **answers):
        return (client or self.client).put("/api/progress/checkin", json={**FEEDBACK, "week_end": end, **answers})

    def review(self, end="2026-12-01", client=None):
        response = (client or self.client).get(f"/api/progress/review?end={end}")
        self.assertEqual(response.status_code, 200)
        return response.get_json()

    def codes(self, **kwargs):
        return [item["id"] for item in self.review(**kwargs)["recommendations"]]

    def test_legacy_routes_reject_cross_account_ids_before_writing(self):
        other = self.client_for(2)
        for client, exercise_id, workout_id in ((other, 11, 1), (self.client, 21, 2), (self.client, 999, 999)):
            self.assertEqual(client.post('/api/createLog',json={'exerciseId':exercise_id,'weight':40,'reps':8}).status_code,404)
            self.assertEqual(client.post('/api/workoutComplete',json={'workout_id':workout_id}).status_code,404)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_logs').fetchone()[0],0)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM completed_workouts').fetchone()[0],0)
        self.assertEqual(self.client.post('/api/createLog',json={'exerciseId':11,'weight':40,'reps':8}).status_code,201)
        self.assertEqual(self.client.post('/api/workoutComplete',json={'workout_id':1}).status_code,201)
        self.assertEqual(self.client.post('/api/workoutComplete',json={'workout_id':1}).status_code,409)
        # Early 404/409 paths must close the connection and release write locks.
        self.assertEqual(other.post('/api/workoutComplete',json={'workout_id':2}).status_code,201)

    def test_legacy_validation_and_new_completion_duplicate_check(self):
        for path, payload in (('/api/createLog', []),('/api/workoutComplete', [])):
            self.assertEqual(self.client.post(path,json=payload).status_code,400)
        for payload in ({'exerciseId':True,'weight':40,'reps':8},{'exerciseId':11,'weight':-1,'reps':8},{'exerciseId':11,'weight':40,'reps':float('inf')}):
            self.assertEqual(self.client.post('/api/createLog',json=payload).status_code,422)
        self.assertEqual(self.client.post('/api/workoutComplete',json={'workout_id':True}).status_code,422)
        with closing(self.connection()) as con,con:
            con.execute("INSERT INTO completed_workouts(user_id,workout_id,completed_on) VALUES(1,1,date('now'))")
        self.assertEqual(self.client.post('/api/workoutComplete',json={'workout_id':1}).status_code,409)
        guest=self.app.test_client()
        self.assertEqual(guest.post('/api/createLog',json={}).status_code,401)
        self.assertEqual(guest.post('/api/workoutComplete',json={}).status_code,401)

    def test_feedback_save_reload_correction_and_account_isolation(self):
        self.assertEqual(self.checkin(notes='  Felt more consistent  ').status_code,200)
        self.assertEqual(self.checkin(notes='Corrected',hunger='high').status_code,200)
        data=self.review()
        self.assertEqual(data['feedback']['hunger'],'high')
        self.assertEqual(data['feedback']['notes'],'Corrected')
        self.assertEqual(len(data['history']),1)
        self.assertIsNone(self.review(client=self.client_for(2))['feedback'])
        self.checkin(client=self.client_for(2),notes='Other account')
        self.assertEqual(self.review()['feedback']['notes'],'Corrected')
        # Old feedback is visible as history but never applied to a different week.
        self.assertIsNone(self.review(end='2026-11-24')['feedback'])
        self.assertEqual(self.review(end='2026-11-24')['status'],'check_in')

    def test_feedback_validation_and_authentication(self):
        guest=self.app.test_client()
        self.assertEqual(guest.get('/api/progress/review').status_code,401)
        self.assertEqual(guest.put('/api/progress/checkin',json={}).status_code,401)
        for answers in ({'hunger':True},{'energy':'excellent'},{'notes':'x'*601},{'notes':[]},{'week_end':'2026-12-02'},{'week_end':None},{'week_end':'0001-01-01'}):
            response=self.checkin(**answers)
            self.assertEqual(response.status_code,422,answers)
        self.assertEqual(self.client.put('/api/progress/checkin',json=[]).status_code,400)
        self.assertEqual(self.client.get('/api/progress/review?end=2026-02-30').status_code,422)

    def measured_sessions(self, second_weight=40, second_reps=8, second_sets=3):
        for day, weight, reps, sets in [('2026-11-24',40,8,3),('2026-12-01',second_weight,second_reps,second_sets)]:
            self.assertEqual(self.client.put('/api/trainingDiary/exercises/11',json={'date':day,'weight':weight,'reps':reps,'sets_completed':sets}).status_code,200)

    def test_recovery_and_hunger_block_load_or_calorie_restriction_suggestions(self):
        self.measured_sessions()
        self.checkin(hunger='high',energy='low',recovery='poor',difficulty='hard',food_logging='partial')
        data=self.review()
        self.assertEqual(data['status'],'recovery')
        codes=[item['id'] for item in data['recommendations']]
        self.assertIn('recovery',codes)
        self.assertIn('hunger',codes)
        self.assertIn('coverage',codes)
        self.assertNotIn('progress_exercise_11',codes)
        self.assertNotIn('target_review',codes)

    def test_progression_requires_two_comparable_recent_sessions_and_feedback(self):
        self.measured_sessions()
        self.checkin()
        self.assertIn('progress_exercise_11',self.codes())
        self.checkin(technique='unsure')
        self.assertIn('technique',self.codes())
        self.assertNotIn('progress_exercise_11',self.codes())
        self.checkin()
        self.client.put('/api/trainingDiary/exercises/11',json={'date':'2026-12-01','weight':45,'reps':8,'sets_completed':3})
        self.assertNotIn('progress_exercise_11',self.codes())
        self.client.put('/api/trainingDiary/exercises/11',json={'date':'2026-12-01','weight':40,'reps':7,'sets_completed':3})
        self.assertNotIn('progress_exercise_11',self.codes())

    def four_weeks(self, mode='automatic', goal='lose_weight'):
        plan_id=self.save_plan()
        with closing(self.connection()) as con,con:
            saved=json.loads(con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=?',(plan_id,)).fetchone()[0])
            saved['target_calculation']={'mode':mode}
            con.execute('UPDATE weekly_diet_plans SET plan_json=? WHERE id=?',(json.dumps(saved),plan_id))
            con.execute('UPDATE user_details SET goal=? WHERE user_id=1',(goal,))
            for offset in range(28):
                day=(date(2026,12,1)-timedelta(days=offset)).isoformat()
                snapshot={'name':'Logged food','totals':progress.TARGETS}
                con.execute('INSERT INTO food_diary_entries(user_id,entry_date,entry_key,snapshot_json) VALUES(1,?,?,?)',(day,'meal',json.dumps(snapshot)))
                con.execute('INSERT INTO daily_nutrition_targets(user_id,entry_date,targets_json) VALUES(1,?,?)',(day,json.dumps(progress.TARGETS)))
        for end in ('2026-11-10','2026-11-17','2026-11-24','2026-12-01'):
            self.weigh(end,85)
            self.checkin(end)
        return plan_id

    def test_target_review_needs_four_consistent_confirmed_weeks_and_never_writes_plans(self):
        plan_id=self.four_weeks()
        with closing(self.connection()) as con:
            before=con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=?',(plan_id,)).fetchone()[0]
            frozen=con.execute('SELECT entry_date,targets_json FROM daily_nutrition_targets ORDER BY entry_date').fetchall()
        self.assertIn('target_review',self.codes())
        self.checkin('2026-11-17',food_logging='partial')
        self.assertNotIn('target_review',self.codes())
        self.assertIn('keep_targets',self.codes())
        self.checkin('2026-11-17')
        with closing(self.connection()) as con,con:
            con.execute('UPDATE daily_nutrition_targets SET targets_json=? WHERE entry_date=?',(json.dumps({**progress.TARGETS,'energy_kcal':1900}),'2026-11-10'))
        self.assertNotIn('target_review',self.codes())
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=?',(plan_id,)).fetchone()[0],before)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM weekly_diet_plans').fetchone()[0],1)
        self.assertEqual(len(frozen),28)

    def test_manual_targets_are_only_reviewed_and_strength_goal_uses_performance(self):
        self.four_weeks(mode='manual')
        self.assertIn('manual_review',self.codes())
        self.assertNotIn('target_review',self.codes())
        with closing(self.connection()) as con,con:
            con.execute("UPDATE user_details SET goal='increase_strength' WHERE user_id=1")
        self.assertIn('performance_goal',self.codes())
        self.assertNotIn('manual_review',self.codes())

    def test_previous_week_feedback_is_not_reused_for_new_week(self):
        self.checkin('2026-11-24')
        data=self.review()
        self.assertIsNone(data['feedback'])
        self.assertEqual(data['history'][0]['week_end'],'2026-11-24')
        self.assertEqual([item['id'] for item in data['recommendations']],['check_in'])

    def test_rep_ranges_and_new_plan_prevent_stale_exercise_progression(self):
        with closing(self.connection()) as con,con:
            con.execute("UPDATE exercises SET reps='8–12' WHERE id=11")
        for day in ('2026-11-24','2026-12-01'):
            self.client.put('/api/trainingDiary/exercises/11',json={'date':day,'weight':40,'reps':12,'sets_completed':3})
        self.checkin()
        self.assertIn('progress_exercise_11',self.codes())
        with closing(self.connection()) as con,con:
            con.execute("INSERT INTO training_plans(user_id,plan_name) VALUES(1,'Replacement')")
        self.assertNotIn('progress_exercise_11',self.codes())

    def test_changed_goal_does_not_trigger_target_review_from_old_goal_history(self):
        plan_id=self.four_weeks()
        with closing(self.connection()) as con,con:
            saved=json.loads(con.execute('SELECT plan_json FROM weekly_diet_plans WHERE id=?',(plan_id,)).fetchone()[0])
            saved['target_calculation']['profile']={'goal':'gain_muscle'}
            con.execute('UPDATE weekly_diet_plans SET plan_json=? WHERE id=?',(json.dumps(saved),plan_id))
        self.assertIn('goal_changed',self.codes())
        self.assertNotIn('target_review',self.codes())


if __name__=='__main__':
    unittest.main()
