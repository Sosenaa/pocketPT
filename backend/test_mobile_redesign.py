"""Redesign flows exercise real APIs against isolated temporary databases."""
from contextlib import closing
from datetime import date
import json
from unittest.mock import patch
import unittest
import test_daily_tracking as baseline
from test_daily_tracking import TARGETS, FOOD, DAY


class MobileRedesignTests(unittest.TestCase):
    connection = baseline.DailyTrackingTests.connection
    tearDown = baseline.DailyTrackingTests.tearDown
    client_for = baseline.DailyTrackingTests.client_for
    save_plan = baseline.DailyTrackingTests.save_plan
    meal_payload = baseline.DailyTrackingTests.meal_payload

    def setUp(self):
        baseline.DailyTrackingTests.setUp(self)
        self.patches.enter_context(patch('progress_storage.current_day', return_value=date(2026, 12, 5)))
        self.patches.enter_context(patch('app.current_day', return_value=date(2026, 12, 5)))

    def manual(self, day=DAY, occasion='lunch', request_id='first', totals=FOOD):
        return self.client.post('/api/foodDiary/manual', json={'date': day, 'name': 'My food', 'quantity': '1 bowl', 'totals': totals, 'request_id': request_id, 'occasion': occasion})

    def sets(self, exercise=11, rows=None, revision=0, day=DAY):
        return self.client.put(f'/api/trainingDiary/exercises/{exercise}', json={'date': day, 'expected_revision': revision, 'sets': rows or self.rows()})

    def rows(self):
        return [{'id': 'a', 'weight': 60, 'reps': 12, 'completed': True}, {'id': 'b', 'weight': 65, 'reps': 10, 'completed': True}, {'id': 'c', 'weight': 70, 'reps': 8, 'completed': False}]

    def progress(self, end='2026-12-05', days=30):
        response = self.client.get(f'/api/progress?end={end}&days={days}')
        self.assertEqual(response.status_code, 200, response.get_json())
        return response.get_json()

    def test_food_occasion_portion_edit_ownership_and_day_confirmation(self):
        self.save_plan()
        data = self.manual().get_json()
        entry_id = data['entries'][0]['id']
        self.assertEqual(data['entries'][0]['occasion'], 'lunch')
        self.assertEqual(self.client.put('/api/foodDiary/status', json={'date': DAY, 'completed': True}).status_code, 200)
        # Idempotent retries must not reopen a genuinely unchanged diary.
        self.assertTrue(self.manual().get_json()['logging_complete'])
        changed = self.client.put(f'/api/foodDiary/entries/{entry_id}', json={'occasion': 'dinner', 'portion_multiplier': .5}).get_json()
        self.assertEqual(changed['entries'][0]['occasion'], 'dinner')
        self.assertEqual(changed['totals']['energy_kcal'], 200)
        self.assertFalse(changed['logging_complete'])
        self.assertEqual(self.client_for(2).put(f'/api/foodDiary/entries/{entry_id}', json={'occasion': 'lunch'}).status_code, 404)
        self.assertEqual(self.manual(occasion='exercise', request_id='bad').status_code, 422)
        self.assertEqual(self.client.put('/api/foodDiary/status', json={'date': '2026-12-06', 'completed': True}).status_code, 422)

    def test_planned_food_occasion_is_explicit_and_legacy_food_remains_unassigned(self):
        plan = self.save_plan()
        entry = self.client.post('/api/foodDiary/meal', json=self.meal_payload(plan)).get_json()['entries'][0]
        self.assertEqual(entry['occasion'], 'breakfast')
        self.assertIsNone(self.manual(occasion=None).get_json()['entries'][1]['occasion'])

    def test_food_edit_retry_does_not_scale_twice_and_stale_edit_is_rejected(self):
        entry = self.manual().get_json()['entries'][0]
        url = f"/api/foodDiary/entries/{entry['id']}"
        body = {'occasion': 'snacks', 'portion_multiplier': .5, 'expected_revision': 0, 'request_id': 'edit-1'}
        first = self.client.put(url, json=body)
        self.assertEqual(first.status_code, 200)
        self.assertEqual(first.get_json()['totals']['energy_kcal'], 200)
        self.assertEqual(self.client.put(url, json=body).get_json(), first.get_json())
        self.assertEqual(self.client.put(url, json={**body, 'request_id': 'edit-2'}).status_code, 409)
        self.assertEqual(self.client.put(url, json={**body, 'portion_multiplier': 2}).status_code, 422)
        self.assertEqual(self.client.get(f'/api/foodDiary?date={DAY}').get_json()['totals']['energy_kcal'], 200)

    def test_mixed_sets_partial_progress_reload_and_concurrency(self):
        response = self.sets()
        self.assertEqual(response.status_code, 200, response.get_json())
        data = response.get_json()
        self.assertEqual(data['day_totals']['logged_volume_kg'], 1370)
        self.assertEqual(data['day_totals']['completed_sets'], 2)
        self.assertEqual(data['day_totals']['completed_exercises'], 0)
        self.assertEqual(data['completed_workout_ids'], [])
        self.assertEqual(self.sets().status_code, 200)  # Repeated identical request.
        changed = self.rows()
        changed[2]['completed'] = True
        self.assertEqual(self.sets(rows=changed).status_code, 409)
        completed = self.sets(rows=changed, revision=1).get_json()
        self.assertEqual(completed['day_totals']['logged_volume_kg'], 1930)
        self.assertEqual(completed['day_totals']['completed_exercises'], 1)
        reloaded = self.client.get(f'/api/trainingDiary?date={DAY}&workout_id=1').get_json()
        self.assertEqual(reloaded, completed)
        self.assertEqual(self.client.put('/api/trainingDiary/workouts/1', json={'date': DAY}).status_code, 200)
        changed[0]['completed'] = False
        undone = self.sets(rows=changed, revision=2).get_json()
        self.assertEqual(undone['completed_workout_ids'], [])
        self.assertEqual(undone['day_totals']['logged_volume_kg'], 1210)
        self.assertEqual(self.client.put('/api/trainingDiary/workouts/1', json={'date': DAY}).status_code, 422)
        self.assertEqual(self.progress()['training']['volume_kg'], 1210)

    def test_set_limits_timed_work_and_user_ownership(self):
        self.assertEqual(self.sets(exercise=21).status_code, 404)
        self.assertEqual(self.sets(day='2026-12-06').status_code, 422)
        self.assertEqual(self.sets(rows=[self.rows()[0]]).status_code, 422)
        rows = self.rows()
        rows[1]['id'] = 'a'
        self.assertEqual(self.sets(rows=rows).status_code, 422)
        rows = self.rows()
        rows[0]['weight'] = None
        self.assertEqual(self.sets(rows=rows).status_code, 422)
        with closing(self.connection()) as con, con:
            con.execute("UPDATE exercises SET reps='30 seconds' WHERE id=12")
        timed = [{'id': str(i), 'seconds': 30, 'completed': True} for i in range(3)]
        result = self.sets(exercise=12, rows=timed).get_json()
        self.assertEqual(result['day_totals']['logged_volume_kg'], 0)
        self.assertEqual(result['day_totals']['completed_exercises'], 1)

    def test_macro_streak_requires_confirmed_all_four_targets_and_reopens_on_edit(self):
        self.save_plan()
        for day in ('2026-12-03', '2026-12-04', '2026-12-05'):
            self.manual(day=day, totals=TARGETS)
            self.client.put('/api/foodDiary/status', json={'date': day, 'completed': True})
        insights = self.progress()['insights']
        self.assertEqual(insights['macro_streak'], 3)
        self.assertEqual(insights['food_logging_streak'], 3)
        self.manual(day='2026-12-05', request_id='extra')
        self.assertEqual(self.progress()['insights']['macro_streak'], 2)  # Today is open again.
        self.client.put('/api/foodDiary/status', json={'date': '2026-12-05', 'completed': True})
        self.assertEqual(self.progress()['insights']['macro_streak'], 0)
        self.assertEqual(self.client_for(2).get('/api/progress').get_json()['insights']['macro_streak'], 0)

    def test_workout_streak_skips_rest_days_and_waits_until_due_day_ends(self):
        with closing(self.connection()) as con, con:
            con.execute("UPDATE training_plans SET effective_from='2026-11-19' WHERE id=1")
        for day in ('2026-11-19', '2026-11-26'):
            self.client.put('/api/trainingDiary/workouts/1', json={'date': day})
        # Thursday3December missed; Saturday5December sees a broken streak.
        self.assertEqual(self.progress()['insights']['workout_streak']['current'], 0)
        with patch('progress_storage.current_day', return_value=date(2026, 12, 3)):
            self.assertEqual(self.progress(end='2026-12-03')['insights']['workout_streak']['current'], 2)
        self.client.put('/api/trainingDiary/workouts/1', json={'date': '2026-12-03'})
        self.assertEqual(self.progress()['insights']['workout_streak']['current'], 3)

    def test_weight_period_and_strength_compare_matching_reps(self):
        for day, weight in [('2026-10-01', 95), ('2026-11-10', 86), ('2026-12-05', 84.8)]:
            self.client.put('/api/progress/weight', json={'date': day, 'weight_kg': weight})
        self.sets()
        latest = self.rows()
        latest[1]['weight'] = 70
        self.sets(day='2026-12-04', rows=latest)
        data = self.progress()
        self.assertAlmostEqual(data['weight']['change_kg'], -1.2)
        self.assertEqual(data['insights']['strength'], [])
        with closing(self.connection()) as con,con:
            for row in con.execute('SELECT entry_date,exercise_id,snapshot_json FROM exercise_completions WHERE user_id=1').fetchall():
                snapshot=json.loads(row['snapshot_json'])
                snapshot.update(exercise_key='fixture_squat',measurement_unit='kg_total')
                con.execute('UPDATE exercise_completions SET snapshot_json=? WHERE user_id=1 AND entry_date=? AND exercise_id=?',
                            (json.dumps(snapshot),row['entry_date'],row['exercise_id']))
        data = self.progress()
        self.assertEqual(data['insights']['strength'][0]['reps'], 10)
        self.assertEqual(data['insights']['strength'][0]['change_kg'], 5)

    def test_weekly_and_month_end_weigh_in_schedules(self):
        url = '/api/trackingPreferences'
        body = {'weigh_in': {'frequency': 'weekly', 'weekday': 5, 'month_day': 1}}
        value = self.client.put(url, json=body).get_json()
        self.assertTrue(value['weigh_in_due'])
        self.client.put('/api/progress/weight', json={'date': '2026-12-05', 'weight_kg': 84.8})
        value = self.client.get(url).get_json()
        self.assertFalse(value['weigh_in_due'])
        self.assertEqual(value['next_weigh_in'], '2026-12-12')
        with patch('progress_storage.current_day', return_value=date(2027, 2, 1)):
            value = self.client.put(url, json={'weigh_in': {'frequency': 'monthly', 'month_day': 31}}).get_json()
            self.assertEqual(value['next_weigh_in'], '2027-02-28')
        self.assertFalse(self.client_for(2).get(url).get_json()['weigh_in_due'])


if __name__ == '__main__':
    unittest.main()
