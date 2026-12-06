"""Substitution lifecycle: dated plans, actual results, concurrency and retries."""
from contextlib import closing
import json
from types import SimpleNamespace
from unittest.mock import patch, Mock
import unittest
import test_training_coach as base
import training_coach as coach


class ExerciseReplacementTests(unittest.TestCase):
    connection = base.CoachingTests.connection
    setUp = base.CoachingTests.setUp
    tearDown = base.CoachingTests.tearDown
    client_for = base.CoachingTests.client_for
    profile = base.CoachingTests.profile
    generate = base.CoachingTests.generate
    provider = base.CoachingTests.provider
    plan = base.CoachingTests.plan

    def exercise(self):
        self.generate()
        return self.plan()['workouts'][1]['exercises'][0]

    def alternative(self, name='Goblet squat', callback=None):
        def create(**kwargs):
            if callback:
                callback()
            return SimpleNamespace(output_text=json.dumps({'name': name, 'instructions': 'Keep technique controlled, choose a load leaving 3 reps in reserve.'}))
        return patch('app.OpenAI', return_value=SimpleNamespace(responses=SimpleNamespace(create=Mock(side_effect=create))))

    def replace(self, exercise, **changes):
        payload = {'date': '2026-12-01', 'request_id': 'test-request-1', 'replacement_revision': 0, **changes}
        return self.client.post(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}/replace', json=payload)

    def rows(self):
        return [{'id': str(i), 'weight': 12, 'reps': 5, 'completed': True} for i in range(3)]

    def test_replacement_is_dated_persists_and_retries_without_duplicates(self):
        exercise = self.exercise()
        with self.alternative() as provider:
            self.assertEqual(self.replace(exercise).status_code, 200)
            self.assertEqual(self.replace(exercise).status_code, 200)
            self.assertEqual(provider.return_value.responses.create.call_count, 1)
        current = self.plan()['workouts'][1]['exercises'][0]
        self.assertEqual(current['name'], 'Goblet squat')
        self.assertEqual(current['replacement_revision'], 1)
        self.assertEqual(current['prescription']['targets'], exercise['prescription']['targets'])
        self.assertTrue(all(t['load_kg'] is None for t in current['prescription']['targets']))
        self.assertEqual(self.plan('2026-12-08')['workouts'][1]['exercises'][0]['name'], 'Squat')
        self.assertEqual(self.replace(exercise, request_id='stale').status_code, 409)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_replacements').fetchone()[0], 1)
        with self.alternative('Split squat'):
            self.assertEqual(self.replace(exercise, request_id='test-request-2', replacement_revision=1).status_code, 200)
        self.assertEqual(self.plan()['workouts'][1]['exercises'][0]['name'], 'Split squat')

    def test_logging_uses_new_name_and_rejects_stale_source_or_overwriting_results(self):
        exercise = self.exercise()
        with self.alternative():
            self.assertEqual(self.replace(exercise).status_code, 200)
        path = f'/api/trainingDiary/exercises/{exercise["exercise_id"]}'
        data = {'date': '2026-12-01', 'expected_revision': 0, 'sets': self.rows()}
        self.assertEqual(self.client.put(path, json=data).status_code, 409)
        saved = self.client.put(path, json={**data, 'replacement_revision': 1})
        self.assertEqual(saved.status_code, 200, saved.get_json())
        self.assertEqual(saved.get_json()['completions'][0]['name'], 'Goblet squat')
        self.assertEqual(saved.get_json()['day_totals']['logged_volume_kg'], 180)
        self.assertEqual(self.replace(exercise, request_id='another', replacement_revision=1).status_code, 409)
        self.assertEqual(self.plan()['workouts'][1]['exercises'][0]['name'], 'Goblet squat')

    def test_invalid_duplicate_past_owner_and_wrong_day_leave_plan_unchanged(self):
        exercise = self.exercise()
        self.assertEqual(self.replace(exercise, date='2026-11-24').status_code, 422)
        self.assertEqual(self.replace(exercise, date='2026-12-02').status_code, 409)
        path = f'/api/trainingDiary/exercises/{exercise["exercise_id"]}/replace'
        self.assertEqual(self.client_for(2).post(path, json={'date': '2026-12-01', 'request_id': 'other'}).status_code, 404)
        self.assertEqual(self.app.test_client().post(path, json={}).status_code, 401)
        with self.alternative('Squat'):
            self.assertEqual(self.replace(exercise).status_code, 422)
        self.assertEqual(self.plan()['workouts'][1]['exercises'][0]['name'], 'Squat')
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_replacements').fetchone()[0], 0)

    def test_results_saved_during_provider_call_cannot_be_overwritten(self):
        exercise = self.exercise()
        def log():
            result = self.client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}', json={
                'date': '2026-12-01', 'expected_revision': 0, 'sets': self.rows()})
            self.assertEqual(result.status_code, 200)
        with self.alternative(callback=log):
            self.assertEqual(self.replace(exercise).status_code, 409)
        self.assertEqual(self.plan()['workouts'][1]['exercises'][0]['name'], 'Squat')

    def test_session_time_and_selected_days_are_the_only_user_budget(self):
        p = self.profile(session_minutes=60, weekly_minutes=20)
        stored = self.client.get('/api/trainingCoach/profile').get_json()
        self.assertEqual(stored['weekly_minutes'], 60)
        p.pop('weekly_minutes')
        p['session_minutes'] = 10
        self.assertEqual(self.client.put('/api/trainingCoach/profile', json=p).status_code, 200)
        self.assertEqual(self.client.get('/api/trainingCoach/profile').get_json()['weekly_minutes'], 10)
        # Old saved profiles with an independent weekly cap are normalised on read.
        with closing(self.connection()) as con, con:
            con.execute('UPDATE coaching_profiles SET profile_json=? WHERE user_id=1', (json.dumps({**p, 'session_minutes': 90, 'weekly_minutes': 20}),))
        self.assertEqual(self.client.get('/api/trainingCoach/profile').get_json()['weekly_minutes'], 90)
        self.assertEqual(coach.build_context(1, {}, __import__('datetime').date(2026, 12, 1))['profile']['weekly_minutes'], 90)

    def test_substitute_does_not_inherit_other_exercise_load_or_change_previous_results(self):
        original = self.exercise()
        path = f'/api/trainingDiary/exercises/{original["exercise_id"]}'
        self.assertEqual(self.client.put(path, json={'date': '2026-12-01', 'sets': self.rows(), 'expected_revision': 0}).status_code, 200)
        later = self.plan('2026-12-08')['workouts'][1]['exercises'][0]
        with closing(self.connection()) as con, con:
            prescription = later['prescription']
            for t in prescription['targets']:
                t['load_kg'] = 40
            con.execute('UPDATE exercises SET prescription_json=? WHERE id=?', (json.dumps(prescription), later['exercise_id']))
        with self.alternative():
            self.assertEqual(self.replace(later, date='2026-12-08').status_code, 200)
        plan = self.plan('2026-12-08')['workouts'][1]['exercises'][0]
        self.assertTrue(all(t['load_kg'] is None for t in plan['prescription']['targets']))
        diary = self.client.get(f'/api/trainingDiary?date=2026-12-08&workout_id={self.plan("2026-12-08")["workouts"][1]["id"]}').get_json()
        self.assertNotIn(str(later['exercise_id']), diary['previous_sets'])
        historical = self.client.get('/api/trainingDiary?date=2026-12-01').get_json()
        self.assertEqual(historical['completions'][0]['name'], 'Squat')
        self.assertEqual(historical['day_totals']['logged_volume_kg'], 180)
