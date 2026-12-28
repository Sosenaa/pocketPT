"""Coaching workflow tests use isolated databases and deterministic provider fixtures."""
from contextlib import closing
from copy import deepcopy
import json
from types import SimpleNamespace
from unittest.mock import patch
import unittest
import sqlite3
import test_plan_workflows as base
import training_coach as coach


def programme(kind='resistance'):
    target = {'repeat': 3 if kind == 'resistance' else 1, 'reps_min': 5 if kind == 'resistance' else None,
              'reps_max': 5 if kind == 'resistance' else None, 'load_kg': None,
              'seconds': None if kind == 'resistance' else 1200, 'distance_m': None,
              'rest_seconds': 120 if kind == 'resistance' else 0, 'effort': 'Leave 3 reps in reserve' if kind == 'resistance' else 'Easy conversational effort'}
    return {'decision': 'programme', 'assessment': 'Introductory block, review actual results before increasing.',
            'questions': [], 'plan_name': 'Goal-aware block', 'weeks': [
                {'week': week, 'intent': 'Repeat manageable training; progress only after recovery review.', 'workouts': [
                    {'day_name': day, 'focus': 'Practice' if day == 'Tuesday' else 'Rest',
                     'duration_minutes': 30 if day == 'Tuesday' else 0,
                     'exercises': [{'name': 'Squat' if kind == 'resistance' else 'Easy run', 'kind': kind,
                                    'instructions': 'Warm up, use a comfortable effort, stop if pain.', 'targets': [deepcopy(target)]}]
                     if day == 'Tuesday' else []} for day in coach.WEEKDAYS]}
                for week in range(1, 5)]}


class CoachingTests(unittest.TestCase):
    connection = base.PlanWorkflowTests.connection
    tearDown = base.PlanWorkflowTests.tearDown
    client_for = base.PlanWorkflowTests.client_for
    setUp = base.PlanWorkflowTests.setUp

    def provider(self, raw):
        def response(**kwargs):
            name = kwargs['text']['format']['name']
            if name == 'training_readiness':
                value = {k: raw[k] for k in ('decision', 'assessment', 'questions')} if raw.get('decision') == 'needs_information' else {'decision': 'ready', 'assessment': 'Enough fixture information.', 'questions': []}
            elif name == 'training_target_review':
                existing = json.loads(kwargs['input'])['existing_week']
                changes = []
                for session in raw['weeks'][0]['workouts']:
                    before = next(s for s in existing['workouts'] if s['day_name'] == session['day_name'])
                    for i, exercise in enumerate(session['exercises']):
                        if i >= len(before['exercises']) or exercise['targets'] != before['exercises'][i]['targets']:
                            changes.append({'slot':f"{session['day_name']}:{i}", 'targets':exercise['targets'], 'reason':'Fixture requests a measured target change.'})
                value = {'decision':'adjust' if changes else 'keep', 'assessment':raw['assessment'], 'questions':[], 'phase':'calibration',
                         'intent':raw['weeks'][0]['intent'], 'progression':{'increase':'Increase only after completed targets and good recovery.',
                         'hold':'Repeat when technique or recovery is uncertain.', 'reduce':'Reduce manageable work when recovery is poor.'},'changes':changes}
            else:
                value = {'decision': 'approve', 'assessment': 'Matches this fixture.', 'questions': [], 'issues': []} if name == 'training_quality_review' else raw
            return SimpleNamespace(output_text=json.dumps(value))
        return patch('app.OpenAI', return_value=SimpleNamespace(responses=SimpleNamespace(
            create=response)))

    def profile(self, **changes):
        p = {**coach.default_profile(base.PROFILE), 'sport': 'other', 'available_days': ['Tuesday'], **changes}
        result = self.client.put('/api/trainingCoach/profile', json=p)
        self.assertEqual(result.status_code, 200, result.get_json())
        return p

    def generate(self, raw=None):
        # Historical imported plans still exercise the dated diary and progress
        # readers. Creation through the retired HTTP generator is covered below.
        self.profile()
        context = coach.build_context(1, base.PROFILE, __import__('datetime').date(2026, 12, 1))
        validated = coach.validate_programme(deepcopy(raw or programme()), context)
        with closing(self.connection()) as con, con:
            return coach.save_programme(con, 1, validated, '2026-12-01')

    def plan(self, day='2026-12-01'):
        response = self.client.get('/api/getTrainingPlan?date='+day)
        self.assertEqual(response.status_code, 200, response.get_json())
        return response.get_json()

    def test_four_weeks_are_dated_and_do_not_repeat_after_block(self):
        raw = programme()
        for week in raw['weeks']:
            for workout in week['workouts']:
                workout.pop('duration_minutes')
        self.generate(raw)
        first, second = self.plan(), self.plan('2026-12-08')
        self.assertGreater(int(first['workouts'][1]['exercise_duration'].split()[0]), 0)
        self.assertEqual(first['coaching']['week'], 1)
        self.assertEqual(second['coaching']['week'], 2)
        self.assertNotEqual(first['workouts'][1]['id'], second['workouts'][1]['id'])
        self.assertEqual(second['workouts'][1]['date'], '2026-12-08')
        expired = self.client.get('/api/getTrainingPlan?date=2026-12-29')
        self.assertEqual(expired.status_code, 409)
        self.assertEqual(expired.json['code'], 'hypertrophy_programme_unavailable')
        self.assertEqual(self.plan('2026-12-08')['plan_id'], first['plan_id'])

    def test_unknown_load_rejected_no_partial_writes_and_questions_preserve_old_plan(self):
        plan_id = self.generate()
        bad = programme()
        bad['weeks'][0]['workouts'][1]['exercises'][0]['targets'][0]['load_kg'] = 90
        context = coach.build_context(1, base.PROFILE, __import__('datetime').date(2026, 12, 2))
        with self.assertRaises(ValueError):
            coach.validate_programme(bad, context)
        questions = {**programme(), 'decision': 'needs_information', 'questions': ['Which contest and date?'], 'weeks': []}
        self.assertEqual(coach.validate_programme(questions, context)['questions'], ['Which contest and date?'])
        with patch('app.OpenAI') as provider:
            self.assertEqual(self.client.post('/api/generateTrainingPlan', json={}).status_code, 422)
            provider.assert_not_called()
        self.assertEqual(self.plan()['plan_id'], plan_id)

    def test_actual_mixed_sets_are_separate_from_targets_and_feed_review(self):
        self.generate()
        exercise = self.plan()['workouts'][1]['exercises'][0]
        self.assertEqual(len(exercise['prescription']['targets']), 3)
        rows = [{'id': str(i), 'weight': w, 'reps': r, 'seconds': None, 'completed': True}
                for i, (w, r) in enumerate([(50, 12), (55, 10), (60, 8)])]
        response = self.client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}', json={
            'date': '2026-12-01', 'expected_revision': 0, 'sets': rows})
        self.assertEqual(response.status_code, 200, response.get_json())
        data = response.get_json()
        self.assertEqual(data['day_totals']['logged_volume_kg'], 1630)
        self.assertEqual(data['completions'][0]['planned_reps'], '5')
        self.assertIsNone(data['completions'][0]['weight'])
        context = coach.build_context(1, base.PROFILE, __import__('datetime').date(2026, 12, 2), 'Hard final set')
        self.assertEqual(context['recent_results'][0]['sets'], rows)
        self.assertEqual(context['feedback'], 'Hard final set')

    def test_endurance_logs_units_and_effort_without_kg_volume(self):
        self.generate(programme('running'))
        exercise = self.plan()['workouts'][1]['exercises'][0]
        row = {'id': 'run', 'weight': None, 'reps': None, 'seconds': 1250, 'distance_m': 3200, 'rpe': 4, 'completed': True}
        path = f'/api/trainingDiary/exercises/{exercise["exercise_id"]}'
        response = self.client.put(path, json={'date': '2026-12-01', 'expected_revision': 0, 'sets': [row]})
        self.assertEqual(response.status_code, 200, response.get_json())
        data = response.get_json()
        self.assertEqual(data['day_totals']['logged_volume_kg'], 0)
        self.assertEqual(data['day_totals']['logged_seconds'], 1250)
        self.assertEqual(data['day_totals']['logged_distance_m'], 3200)
        retry = self.client.put(path, json={'date': '2026-12-01', 'expected_revision': 0, 'sets': [row]})
        self.assertEqual(retry.get_json(), data)
        other_week = self.plan('2026-12-08')['workouts'][1]['exercises'][0]['exercise_id']
        self.assertEqual(self.client.put(f'/api/trainingDiary/exercises/{other_week}', json={'date': '2026-12-01', 'sets': [row], 'expected_revision': 0}).status_code, 422)

    def test_review_is_preview_then_future_apply_with_ownership_and_stale_guards(self):
        first = self.generate()
        with closing(self.connection()) as con, con:
            review_id = con.execute('INSERT INTO coaching_reviews(user_id,programme_json,effective_from,state_token) VALUES(?,?,?,?)',
                                    (1,json.dumps(programme()),'2026-12-02','historical')).lastrowid
        response = self.client.post('/api/trainingCoach/review', json={'feedback': 'Please review whether this routine needs changes.'})
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json['code'], 'checkin_required')
        self.assertEqual(self.plan()['plan_id'], first)
        url = f'/api/trainingCoach/reviews/{review_id}/apply'
        self.assertEqual(self.client.post(url).status_code, 409)
        self.assertEqual(self.client_for(2).post(url).status_code, 409)
        with closing(self.connection()) as con:
            self.assertIsNone(con.execute('SELECT applied_plan_id FROM coaching_reviews WHERE id=?',(review_id,)).fetchone()[0])

    def test_profile_validation_is_isolated_from_nutrition_goal(self):
        self.profile(primary_goal='endurance', sport='triathlon', event_type='Sprint triathlon')
        self.assertEqual(self.client.get('/api/userDetails').get_json()['profile']['goal'], 'lose_weight')
        self.assertEqual(self.client_for(2).get('/api/trainingCoach/profile').get_json()['primary_goal'], 'maintenance')
        for changes in ({'available_days': ['Monday', 'Monday']}, {'session_minutes': True}, {'sport': 'bad'}, {'event_date': 'tomorrow'}):
            self.assertEqual(self.client.put('/api/trainingCoach/profile', json={**coach.default_profile(base.PROFILE), **changes}).status_code, 422)
        self.assertEqual(self.app.test_client().get('/api/trainingCoach/profile').status_code, 401)

    def test_budget_schema_keeps_available_days_independent_and_typed_units(self):
        profile = self.profile(session_minutes=45)
        captured = []
        def provider(**kwargs):
            captured.append(kwargs)
            return SimpleNamespace(output_text=json.dumps(programme()))
        coach.generate(SimpleNamespace(responses=SimpleNamespace(create=provider)), {'profile': profile})
        days = captured[0]['text']['format']['schema']['properties']['weeks']['items']['properties']['workouts']['properties']
        self.assertEqual(days['Tuesday']['anyOf'][0]['properties']['duration_minutes']['maximum'], 45)
        self.assertEqual(days['Monday']['properties']['duration_minutes']['maximum'], 0)
        kinds = days['Tuesday']['anyOf'][0]['properties']['exercises']['items']['anyOf']
        self.assertEqual(kinds[1]['properties']['targets']['items']['properties']['reps_min'], {'type': 'null'})
        self.assertEqual(kinds[0]['properties']['targets']['items']['properties']['seconds'], {'type': 'null'})

    def test_quality_critic_requests_information_or_repairs_without_saving_a_bad_draft(self):
        context = {'profile': self.profile(), 'recent_results': []}
        calls = []
        def provider(**kwargs):
            name = kwargs['text']['format']['name']; calls.append(name)
            if name == 'training_time_budget':
                raw = {d: 30 if d == 'Tuesday' else 0 for d in coach.WEEKDAYS}
            elif name == 'training_quality_review':
                raw = {'decision': 'needs_information', 'assessment': 'Event timeline needs clarification.',
                       'questions': ['Could you choose a later marathon?'], 'issues': []}
            else:
                raw = programme()
            return SimpleNamespace(output_text=json.dumps(raw))
        result = coach.generate_validated(SimpleNamespace(responses=SimpleNamespace(create=provider)), context)
        self.assertEqual(result['decision'], 'needs_information')
        self.assertEqual(result['weeks'], [])
        self.assertIn('training_quality_review', calls)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM coaching_reviews').fetchone()[0], 0)

    def test_programme_storage_rolls_back_and_generation_rejects_concurrent_changes(self):
        self.profile()
        with closing(self.connection()) as con, con:
            con.execute("CREATE TRIGGER fail_coaching BEFORE INSERT ON exercises BEGIN SELECT RAISE(ABORT, 'fixture failure'); END")
            before = con.execute('SELECT COUNT(*) FROM training_plans').fetchone()[0]
        context=coach.build_context(1,base.PROFILE,__import__('datetime').date(2026,12,1))
        validated=coach.validate_programme(programme(),context)
        with self.assertRaises(sqlite3.IntegrityError):
            with closing(self.connection()) as con, con:
                coach.save_programme(con,1,validated,'2026-12-01')
        with closing(self.connection()) as con, con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM training_plans').fetchone()[0], before)
            con.execute('DROP TRIGGER fail_coaching')
        with patch('app.OpenAI') as provider, patch('training_coach.generate_validated') as generated:
            response = self.client.post('/api/generateTrainingPlan', json={})
        generated.assert_not_called(); provider.assert_not_called()
        self.assertEqual(response.status_code, 422)

    def test_completed_endurance_adds_progress_and_rejects_invented_whole_session_completion(self):
        self.generate(programme('running'))
        workout = self.plan()['workouts'][1]
        exercise = workout['exercises'][0]
        self.assertEqual(self.client.put(f'/api/trainingDiary/workouts/{workout["id"]}', json={'date': '2026-12-01'}).status_code, 422)
        self.assertEqual(self.client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}', json={'date': '2026-12-01'}).status_code, 422)
        row = {'id': 'run', 'weight': None, 'reps': None, 'seconds': 1200, 'distance_m': 3000, 'rpe': 4, 'completed': True}
        self.client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}', json={'date': '2026-12-01', 'expected_revision': 0, 'sets': [row]})
        progress = self.client.get('/api/progress?end=2026-12-01&days=7').get_json()
        self.assertEqual(progress['training']['logged_seconds'], 1200)
        self.assertEqual(progress['training']['logged_distance_m'], 3000)
        self.assertEqual(progress['insights']['workout_streak']['current'], 1)
        week_two = self.plan('2026-12-08')['workouts'][1]
        previous = self.client.get(f'/api/trainingDiary?date=2026-12-08&workout_id={week_two["id"]}').get_json()['previous_sets']
        self.assertEqual(previous[str(week_two['exercises'][0]['exercise_id'])], [row])

    def test_preview_becomes_stale_when_actual_performance_changes(self):
        self.generate()
        exercise = self.plan()['workouts'][1]['exercises'][0]
        with closing(self.connection()) as con, con:
            review_id=con.execute('INSERT INTO coaching_reviews(user_id,programme_json,effective_from,state_token) VALUES(?,?,?,?)',
                                  (1,json.dumps(programme()),'2026-12-02','historical')).lastrowid
        rows = [{'id': str(i), 'weight': 50, 'reps': 5, 'seconds': None, 'completed': True} for i in range(3)]
        self.client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}', json={'date': '2026-12-01', 'expected_revision': 0, 'sets': rows})
        self.assertEqual(self.client.post(f'/api/trainingCoach/reviews/{review_id}/apply').status_code, 409)
        self.assertEqual(self.plan()['plan_id'], self.plan('2026-12-01')['plan_id'])

    def test_validator_rejects_nonfinite_units_and_work_exceeding_session_time(self):
        context = {'profile': self.profile(), 'recent_results': []}
        for field, value in (('seconds', float('nan')), ('distance_m', -1), ('repeat', True), ('rest_seconds', 999999)):
            raw = programme('running')
            raw['weeks'][0]['workouts'][1]['exercises'][0]['targets'][0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                coach.validate_programme(raw, context)
        raw = programme('running')
        raw['weeks'][0]['workouts'][1]['exercises'][0]['targets'][0]['seconds'] = 3000
        coach.validate_programme(deepcopy(raw), context)
        context['profile'] = self.profile(session_minutes=45)
        with self.assertRaisesRegex(ValueError, 'session duration'):
            coach.validate_programme(raw, context)
        updated = dict(context['profile'])
        updated.pop('session_minutes')
        response = self.client.put('/api/trainingCoach/profile', json=updated)
        self.assertEqual(response.get_json()['session_minutes'], 45)

    def test_endurance_timing_allows_twenty_percent_but_preserves_requested_duration(self):
        context = {'profile': self.profile(session_minutes=45), 'recent_results': []}
        raw = programme('running')
        target = raw['weeks'][0]['workouts'][1]['exercises'][0]['targets'][0]
        target['seconds'] = 2160  # 36 minutes of work for a 30-minute target.
        coach.validate_programme(raw, context)
        self.assertEqual(raw['weeks'][0]['workouts'][1]['duration_minutes'], 30)
        target['seconds'] = 2161
        with self.assertRaisesRegex(ValueError, '20% tolerance'):
            coach.validate_programme(raw, context)
        target['seconds'] = 2160
        context['session_time_limits'] = {'Tuesday': 25}
        with self.assertRaisesRegex(ValueError, 'day limit|20% tolerance'):
            coach.validate_programme(raw, context)

    def test_optional_work_does_not_block_workout_or_create_unperformed_results(self):
        raw = programme('running')
        for week in raw['weeks']:
            extra = deepcopy(week['workouts'][1]['exercises'][0])
            extra.update(name='Optional extra walk', optional=True)
            extra['targets'][0]['seconds'] = 60
            week['workouts'][1]['exercises'].append(extra)
        self.generate(raw)
        workout = self.plan()['workouts'][1]
        main, optional = workout['exercises']
        row = {'id': 'main', 'weight': None, 'reps': None, 'seconds': 1200, 'completed': True}
        response = self.client.put(f'/api/trainingDiary/exercises/{main["exercise_id"]}', json={'date': '2026-12-01', 'sets': [row], 'expected_revision': 0})
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertIn(workout['id'], response.get_json()['completed_workout_ids'])
        self.assertEqual([c['exercise_id'] for c in response.get_json()['completions']], [main['exercise_id']])
        self.assertNotIn(optional['exercise_id'], [c['exercise_id'] for c in response.get_json()['completions']])

    def test_event_calendar_places_the_event_on_its_exact_date(self):
        profile = self.profile(available_days=['Tuesday', 'Sunday'], event_type='5K', event_date='2026-12-13')
        context = {'profile': profile, 'recent_results': [], 'effective_from': '2026-12-01'}
        self.assertEqual(coach.calendar_context(context)['event_timing']['block_week'], 2)
        raw = programme('running')
        with self.assertRaisesRegex(ValueError, 'event falls within'):
            coach.validate_programme(raw, context)
        event = raw['weeks'][1]['workouts'][6]
        event.update(focus='5K event', session_type='event', duration_minutes=30,
                     exercises=deepcopy(raw['weeks'][1]['workouts'][1]['exercises']))
        coach.validate_programme(raw, context)
        wrong = deepcopy(raw)
        wrong['weeks'][0]['workouts'][6] = deepcopy(event)
        with self.assertRaisesRegex(ValueError, 'event must be on'):
            coach.validate_programme(wrong, context)

    def test_readiness_questions_return_before_budget_or_programme_generation(self):
        calls = []
        def provider(**kwargs):
            calls.append(kwargs['text']['format']['name'])
            return SimpleNamespace(output_text=json.dumps({'decision': 'needs_information',
                'assessment': 'The event timeline is not realistic from this starting point.',
                'questions': ['Would you consider a later marathon or a shorter first event?']}))
        result = coach.generate_validated(SimpleNamespace(responses=SimpleNamespace(create=provider)),
            {'profile': self.profile(), 'effective_from': '2026-12-01', 'recent_results': []})
        self.assertEqual(calls, ['training_readiness'])
        self.assertEqual(result['decision'], 'needs_information')
        self.assertEqual(result['weeks'], [])


if __name__ == '__main__':
    unittest.main()
