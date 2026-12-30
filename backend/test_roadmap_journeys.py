"""Targeted regression tests for goal-specific roadmaps and all-sport journeys.

Reuses CohortTests setup and uses deterministic provider fixtures only (zero paid calls).
"""
from contextlib import closing
from copy import deepcopy
from datetime import date, timedelta
import json
import os
import unittest
from unittest.mock import patch

import database
from coaching.private_alpha import cohort, continuation
from coaching.private_alpha.generation import Generation, storage_roadmap
from coaching.private_alpha.normal import service_for
import test_hypertrophy_cohort as cohort_tests
from test_mobile_alpha import MockProvider
from test_private_alpha import FIX, TODAY
import training_coach as coach


def _activity_programme(sport, label, kind, seconds=1800, distance_m=None, event_date=None, start_date=None):
    """Build a valid 4-week activity block fixture keyed by weekday for activity-block.1."""
    start = date.fromisoformat(start_date) if start_date else TODAY + timedelta(days=1)
    event = date.fromisoformat(event_date) if event_date else None
    event_week = ((event - start).days // 7 + 1) if event and 0 <= (event - start).days < 28 else None
    event_day = coach.WEEKDAYS[event.weekday()] if event_week else None
    target = {
        'repeat': 1, 'reps_min': None, 'reps_max': None, 'load_kg': None,
        'seconds': seconds, 'distance_m': distance_m, 'rest_seconds': 0,
        'effort': 'Easy conversational effort (RPE 4); stop if sharp pain.',
    }
    weeks = []
    for week in range(1, 5):
        workouts = {}
        for day in coach.WEEKDAYS:
            if sport == 'triathlon' and day == 'Monday':
                exercises = [{'name': 'Pool aerobic swim', 'kind': 'swimming',
                              'instructions': 'Pool only, easy steady laps with recovery between lengths.',
                              'optional': False, 'load_reference': None,
                              'targets': [{**deepcopy(target), 'seconds': 900, 'distance_m': 400}]}]
                workouts[day] = {'focus': 'Swim base', 'optional': False, 'session_type': 'training',
                                 'duration_minutes': 20, 'exercises': exercises}
            elif sport == 'triathlon' and day == 'Wednesday':
                exercises = [{'name': 'Easy endurance ride', 'kind': 'cycling',
                              'instructions': 'Steady aerobic spin with no assumed FTP.',
                              'optional': False, 'load_reference': None,
                              'targets': [{**deepcopy(target), 'seconds': 1500, 'distance_m': 10000}]}]
                workouts[day] = {'focus': 'Bike base', 'optional': False, 'session_type': 'training',
                                 'duration_minutes': 30, 'exercises': exercises}
            elif day == 'Friday':
                is_event = event_week == week and event_day == 'Friday'
                exercises = [{'name': label, 'kind': kind,
                              'instructions': 'Controlled repeatable effort with explicit recovery.',
                              'optional': False, 'load_reference': None,
                              'targets': [deepcopy(target)]}]
                workouts[day] = {'focus': 'Scheduled event' if is_event else 'Main session',
                                 'optional': False, 'session_type': 'event' if is_event else 'training',
                                 'duration_minutes': max(15, seconds // 60), 'exercises': exercises}
            elif event_week == week and event_day == day:
                workouts[day] = {'focus': 'Scheduled event', 'optional': False, 'session_type': 'event',
                                 'duration_minutes': max(15, seconds // 60),
                                 'exercises': [{'name': label, 'kind': kind,
                                                'instructions': 'Pace conservatively and record outcome and recovery.',
                                                'optional': False, 'load_reference': None,
                                                'targets': [deepcopy(target)]}]}
            else:
                workouts[day] = {'focus': 'Rest', 'optional': False, 'session_type': 'rest',
                                 'duration_minutes': 0, 'exercises': []}
        weeks.append({'week': week, 'intent': f'Week {week}: build {label.lower()} consistency; progress only after review.',
                      'workouts': workouts})
    return {'decision': 'programme', 'assessment': f'{sport.capitalize()} block aligned to baseline and review cadence.',
            'questions': [], 'plan_name': f'{sport.capitalize()} block', 'weeks': weeks}


class RoadmapPlanningTests(unittest.TestCase):
    def _assert_contiguous_phases(self, roadmap):
        phases = roadmap['phases']
        for idx, phase in enumerate(phases):
            start = date.fromisoformat(phase['start_date'])
            end = date.fromisoformat(phase['end_date'])
            self.assertLessEqual(start, end)
            expected_weeks = ((end - start).days + 1 + 6) // 7
            self.assertEqual(phase['horizon_weeks'], expected_weeks, phase)
            if idx > 0:
                prev_end = date.fromisoformat(phases[idx - 1]['end_date'])
                self.assertEqual(start, prev_end + timedelta(days=1), (phases[idx - 1], phase))

    def test_storage_roadmap_covers_all_supported_goal_sport_combinations(self):
        from coaching.private_alpha.authority import programme_supported
        supported = [
            (goal, sport)
            for sport in coach.SPORTS
            for goal in coach.GOALS
            if programme_supported({'primary_goal': goal, 'sport': sport})
        ]
        # 4 resistance goals + 5 non-resistance sports * 3 compatible goals = 19.
        self.assertEqual(len(supported), 19, supported)
        for bad in ({'primary_goal': 'strength', 'sport': 'running'},
                    {'primary_goal': 'hypertrophy', 'sport': 'cycling'},
                    {'primary_goal': 'endurance', 'sport': 'resistance'}):
            self.assertFalse(programme_supported(bad), bad)
        for goal, sport in supported:
            with self.subTest(goal=goal, sport=sport):
                roadmap = storage_roadmap(goal, sport, start_date='2026-12-01')
                self.assertIn(f'Develop {goal.replace("_", " ")} through {sport} training', roadmap['assessment'])
                self.assertEqual(roadmap['review_cadence_weeks'], 4)
                self.assertEqual(roadmap['goal'], goal)
                self.assertEqual(roadmap['sport'], sport)
                self.assertGreaterEqual(len(roadmap['phases']), 2)
                self._assert_contiguous_phases(roadmap)
                first = roadmap['phases'][0]
                self.assertNotEqual(first['id'], 'current_block')
                self.assertEqual(first['horizon_weeks'], 4)
                self.assertFalse(first['provisional'])
                self.assertTrue(first['milestones'])
                self.assertTrue(first['measurements'])
                self.assertTrue(first['entry_criteria'])
                self.assertTrue(first['exit_criteria'])
                self.assertTrue(all(p['provisional'] for p in roadmap['phases'][1:]))
        # Non-resistance goals must produce distinct roadmap intent for the same sport.
        endurance_bike = storage_roadmap('endurance', 'cycling', start_date='2026-12-01')
        maint_bike = storage_roadmap('maintenance', 'cycling', start_date='2026-12-01')
        mixed_bike = storage_roadmap('mixed', 'cycling', start_date='2026-12-01')
        self.assertEqual(len({endurance_bike['phases'][0]['purpose'],
                              maint_bike['phases'][0]['purpose'],
                              mixed_bike['phases'][0]['purpose']}), 3)

    def test_event_date_shapes_phases_and_ignores_past_dates(self):
        start = '2026-12-01'
        near = storage_roadmap('endurance', 'cycling',
                               {'event_date': '2026-12-20', 'event_type': 'Sportive'}, start)
        self._assert_contiguous_phases(near)
        self.assertEqual([p['id'] for p in near['phases']],
                         ['cycling_event_preparation', 'post_event_recovery'])
        self.assertEqual(near['phases'][0]['start_date'], '2026-12-01')
        self.assertEqual(near['phases'][0]['end_date'], '2026-12-20')
        self.assertEqual(near['phases'][0]['horizon_weeks'], 3)
        self.assertEqual(near['phases'][1]['start_date'], '2026-12-21')
        self.assertEqual(near['event_timing']['block_week'], 3)
        self.assertIn('2026-12-20', near['assessment'])

        distant = storage_roadmap('endurance', 'triathlon',
                                  {'event_date': '2027-04-20', 'event_type': 'Sprint triathlon'}, start)
        self._assert_contiguous_phases(distant)
        self.assertEqual([p['id'] for p in distant['phases']],
                         ['triathlon_base', 'triathlon_build', 'taper_and_event', 'post_event_recovery'])
        self.assertIsNone(distant['event_timing']['block_week'])
        # No arbitrary 6-week cap on distant development phases.
        self.assertEqual(distant['phases'][1]['start_date'], '2026-12-29')
        self.assertEqual(distant['phases'][1]['end_date'], '2027-04-06')
        self.assertGreater(distant['phases'][1]['horizon_weeks'], 6)
        self.assertEqual(distant['phases'][2]['start_date'], '2027-04-07')
        self.assertEqual(distant['phases'][2]['end_date'], '2027-04-20')
        self.assertEqual(distant['phases'][3]['start_date'], '2027-04-21')

        # Resistance meet date also anchors phases cleanly.
        meet = storage_roadmap('strength', 'resistance',
                               {'event_date': '2026-12-18', 'event_type': 'Powerlifting meet'}, start)
        self._assert_contiguous_phases(meet)
        self.assertEqual(meet['phases'][0]['end_date'], '2026-12-18')
        self.assertEqual(meet['phases'][1]['start_date'], '2026-12-19')

        # Past event dates must not influence new roadmap scheduling.
        past = storage_roadmap('endurance', 'running', {'event_date': '2026-11-01'}, start)
        self._assert_contiguous_phases(past)
        self.assertNotIn('event_timing', past)
        self.assertNotIn('2026-11-01', past['assessment'])
        self.assertEqual([p['id'] for p in past['phases']], ['aerobic_base', 'endurance_development'])
        self.assertEqual(past['phases'][0]['start_date'], start)

    def test_replacement_needed_detects_event_date_and_type_changes(self):
        base = {'profile': {'primary_goal': 'endurance', 'sport': 'cycling', 'equipment': '', 'limitations': '',
                            'available_days': ['Friday'], 'session_minutes': 60, 'event_date': None, 'event_type': ''},
                'body_details': {'trainingEnvironment': 'home'}, 'session_time_limits': {}}
        self.assertFalse(continuation.replacement_needed(base, deepcopy(base)))
        changed_date = deepcopy(base)
        changed_date['profile']['event_date'] = '2027-01-15'
        self.assertTrue(continuation.replacement_needed(base, changed_date))
        changed_type = deepcopy(base)
        changed_type['profile']['event_type'] = '100km sportive'
        self.assertTrue(continuation.replacement_needed(base, changed_type))


class ActivityJourneyTests(unittest.TestCase):
    call = cohort_tests.CohortTests.call
    setup_details = cohort_tests.CohortTests.setup_details
    sample_exercise = staticmethod(cohort_tests.CohortTests.sample_exercise)

    def setUp(self):
        cohort_tests.CohortTests.setUp(self)
        self.stack.enter_context(cohort_tests.dormant_generation())

    def _run_journey(self, *, goal, sport, label, kind, days, seconds, distance_m=None, event_date=None, event_type=''):
        from app import app
        client = app.test_client()
        headers = self.headers[0]
        prefix = '/api/training/programmes/'
        raw = FIX[1]['state']['original']['input']
        profile = {
            **raw['profile'],
            'primary_goal': goal,
            'sport': sport,
            'available_days': days,
            'session_minutes': 60,
            'event_date': event_date,
            'event_type': event_type,
            'baseline': f'Regular {sport} training within current capacity.',
        }
        readiness = {
            'answers': dict.fromkeys(('symptoms', 'clinician_limits', 'pain_injury_illness', 'other_uncertainty'), 'no'),
            'restrictions': '', 'attested': True, 'observed_on': TODAY.isoformat(),
        }
        saved = client.post('/api/userDetails', headers=headers, json={**raw['body_details'], 'training_profile': profile})
        self.assertEqual(saved.status_code, 200, saved.json)
        access = client.get(prefix + 'access', headers=headers)
        self.assertEqual(access.status_code, 200, access.json)
        self.assertTrue(access.json['programme_required'])
        status = client.get(prefix + 'status', headers=headers).json
        self.assertIsNone(status['screening'])
        screened = client.put(prefix + 'screening', headers=headers,
                              json={'screening': readiness, 'expected_revision': status['state']['revision']})
        self.assertEqual(screened.status_code, 200, screened.json)

        provider = MockProvider()
        original_init = Generation.__init__

        def synchronous(instance, *args, **kwargs):
            original_init(instance, *args, **kwargs)
            instance.background = False

        sent_payloads = []

        def send_fixture(options):
            sent_payloads.append(json.loads(options['input']))
            reply = provider.send(options)
            start_day = sent_payloads[-1]['calendar'][0]['days']
            # Pick the earliest calendar date as effective start for event week alignment.
            start_iso = min(start_day.values())
            block = _activity_programme(sport, label, kind, seconds=seconds, distance_m=distance_m,
                                        event_date=event_date, start_date=start_iso)
            reply['output'][0]['content'][0]['text'] = json.dumps(block)
            return reply

        env = {
            'POCKETPT_TRAINING_GENERATION_ENABLED': '1',
            'POCKETPT_TRAINING_ACCEPTANCE_ENABLED': '1',
            'POCKETPT_TRAINING_SHARED_APPROVAL': '1',
            'POCKETPT_TRAINING_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO),
        }
        with patch.dict(os.environ, env), patch.object(Generation, '__init__', synchronous), \
             patch('coaching.private_alpha.generation.LiveProvider.send', side_effect=send_fixture):
            job = client.post(prefix + 'start-training', headers=headers,
                              json={'request_key': f'{sport}-initial-journey'})
            self.assertEqual(job.status_code, 202, job.json)
            self.assertEqual(job.json['status'], 'awaiting_review', job.json)
            self.assertEqual(len(sent_payloads), 1)
            self.assertEqual(sent_payloads[0]['profile']['sport'], sport)
            self.assertNotEqual(sent_payloads[0]['roadmap']['phases'][0]['id'], 'current_block')
            self.assertTrue(sent_payloads[0]['roadmap']['phases'][0]['milestones'])
            if event_date:
                self.assertEqual(sent_payloads[0]['roadmap']['event_timing']['date'], event_date)

            candidate = client.get(prefix + f"candidates/{job.json['candidate_id']}", headers=headers).json
            # Ownership check: second account cannot read candidate.
            self.assertEqual(client.get(prefix + f"candidates/{candidate['id']}", headers=self.headers[1]).status_code, 404)
            # Active plan is not written before explicit acceptance.
            self.assertIsNone(client.get(prefix + 'plan', headers=headers).json['plan'])

            accepted = client.post(prefix + 'accept-programme', headers=headers, json={
                'candidate_id': candidate['id'], 'digest': candidate['digest'],
                'expected_revision': candidate['state_revision'], 'confirm_acceptance': True,
            })
            self.assertEqual(accepted.status_code, 200, accepted.json)

        first_plan = client.get(prefix + 'plan', headers=headers).json['plan']
        self.assertEqual(first_plan['training_goal'], goal)
        self.assertEqual(first_plan['roadmap']['phases'][0]['milestones'],
                         sent_payloads[0]['roadmap']['phases'][0]['milestones'])

        # Log every session except the last one first, then verify incomplete-evidence hold.
        required_exercises = [
            (w, e) for w in first_plan['workouts']
            for e in w['exercises'] if not e['prescription'].get('optional')
        ]
        self.assertGreaterEqual(len(required_exercises), 4)
        for workout, exercise in required_exercises[:-1]:
            day = date.fromisoformat(workout['date'])
            target = exercise['prescription']['targets'][0]
            with patch('progress_storage.current_day', return_value=day):
                logged = client.put(prefix + f"exercises/{exercise['exercise_id']}/sets", headers=headers, json={
                    'date': workout['date'], 'expected_revision': 0,
                    'sets': [{'id': 's1', 'weight': None, 'reps': None,
                              'seconds': target.get('seconds') or seconds,
                              'distance_m': target.get('distance_m'),
                              'rpe': 4, 'completed': True}],
                })
                self.assertEqual(logged.status_code, 200, logged.json)

        review_day = date.fromisoformat(first_plan['effective_until']) + timedelta(days=1)
        with patch('progress_storage.current_day', return_value=review_day), \
             patch('coaching.private_alpha.service.current_day', return_value=review_day), \
             patch.dict(os.environ, env), \
             patch('coaching.private_alpha.generation.LiveProvider.send',
                   side_effect=AssertionError('Incomplete evidence must not call provider')) as blocked_sender:
            held = client.post(prefix + 'start-training', headers=headers,
                               json={'request_key': f'{sport}-incomplete-hold'})
        self.assertEqual(held.status_code, 422, held.json)
        self.assertIn('incomplete_activity_results', held.json['error'])
        blocked_sender.assert_not_called()

        # Log the final required session so all evidence is complete.
        last_workout, last_exercise = required_exercises[-1]
        last_target = last_exercise['prescription']['targets'][0]
        with patch('progress_storage.current_day', return_value=date.fromisoformat(last_workout['date'])):
            logged = client.put(prefix + f"exercises/{last_exercise['exercise_id']}/sets", headers=headers, json={
                'date': last_workout['date'], 'expected_revision': 0,
                'sets': [{'id': 's1', 'weight': None, 'reps': None,
                          'seconds': last_target.get('seconds') or seconds,
                          'distance_m': last_target.get('distance_m'),
                          'rpe': 4, 'completed': True}],
            })
            self.assertEqual(logged.status_code, 200, logged.json)

        # Complete-evidence continuation generates a replacement candidate while keeping old plan active.
        with patch('progress_storage.current_day', return_value=review_day), \
             patch('coaching.private_alpha.service.current_day', return_value=review_day), \
             patch.dict(os.environ, env), patch.object(Generation, '__init__', synchronous), \
             patch('coaching.private_alpha.generation.LiveProvider.send', side_effect=send_fixture):
            cont_job = client.post(prefix + 'start-training', headers=headers,
                                   json={'request_key': f'{sport}-continuation-next'})
            self.assertEqual(cont_job.status_code, 202, cont_job.json)
            self.assertEqual(cont_job.json['status'], 'awaiting_review', cont_job.json)
            self.assertEqual(len(sent_payloads), 2)
            self.assertIsNotNone(sent_payloads[1]['previous_programme'])
            self.assertTrue(sent_payloads[1]['recent_results'])
            # Old plan remains active until explicit acceptance.
            self.assertEqual(client.get(prefix + 'plan', headers=headers).json['plan']['plan_id'],
                             first_plan['plan_id'])
            cont_candidate = client.get(prefix + f"candidates/{cont_job.json['candidate_id']}", headers=headers).json
            accepted = client.post(prefix + 'accept-programme', headers=headers, json={
                'candidate_id': cont_candidate['id'], 'digest': cont_candidate['digest'],
                'expected_revision': cont_candidate['state_revision'], 'confirm_acceptance': True,
            })
            self.assertEqual(accepted.status_code, 200, accepted.json)

        second_plan = client.get(prefix + 'plan', headers=headers).json['plan']
        self.assertNotEqual(second_plan['plan_id'], first_plan['plan_id'])
        historic = client.get(prefix + f"plan?candidate_id={first_plan['candidate_id']}", headers=headers).json['plan']
        self.assertFalse(historic['active'])
        self.assertEqual(historic['plan_id'], first_plan['plan_id'])
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM training_plans WHERE user_id=1').fetchone()[0], 2)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_completions WHERE user_id=1').fetchone()[0],
                             len(required_exercises))

    def _next_friday_in_block(self):
        start = TODAY + timedelta(days=1)
        # Land on Friday of week 2 (available day for both cycling and triathlon).
        days_to_friday = (4 - start.weekday()) % 7
        return (start + timedelta(days=days_to_friday + 7)).isoformat()

    def test_cycling_complete_journey_with_event_and_no_ftp(self):
        self._run_journey(goal='endurance', sport='cycling', label='Easy endurance ride', kind='cycling',
                          days=['Friday'], seconds=1800, distance_m=12000,
                          event_date=self._next_friday_in_block(), event_type='Sportive')

    def test_swimming_complete_journey_with_pool_intervals(self):
        self._run_journey(goal='endurance', sport='swimming', label='Pool interval swim', kind='swimming',
                          days=['Friday'], seconds=1200, distance_m=600)

    def test_triathlon_complete_journey_with_all_disciplines_and_event(self):
        self._run_journey(goal='endurance', sport='triathlon', label='Easy transition run', kind='running',
                          days=['Monday', 'Wednesday', 'Friday'], seconds=1200, distance_m=3000,
                          event_date=self._next_friday_in_block(), event_type='Sprint triathlon')

    def test_general_fitness_complete_journey(self):
        self._run_journey(goal='maintenance', sport='other', label='Mobility and aerobic circuit', kind='timed',
                          days=['Friday'], seconds=1200)

    def test_event_change_invalidates_pending_candidate_and_preserves_history(self):
        from app import app
        client = app.test_client()
        headers = self.headers[0]
        prefix = '/api/training/programmes/'
        raw = FIX[1]['state']['original']['input']
        base_profile = {
            **raw['profile'],
            'primary_goal': 'endurance',
            'sport': 'cycling',
            'available_days': ['Friday'],
            'session_minutes': 60,
            'event_date': None,
            'event_type': '',
            'baseline': 'Regular cycling rides.',
        }
        readiness = {
            'answers': dict.fromkeys(('symptoms', 'clinician_limits', 'pain_injury_illness', 'other_uncertainty'), 'no'),
            'restrictions': '', 'attested': True, 'observed_on': TODAY.isoformat(),
        }
        env = {
            'POCKETPT_TRAINING_GENERATION_ENABLED': '1',
            'POCKETPT_TRAINING_ACCEPTANCE_ENABLED': '1',
            'POCKETPT_TRAINING_SHARED_APPROVAL': '1',
            'POCKETPT_TRAINING_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO),
        }
        provider = MockProvider()
        original_init = Generation.__init__

        def synchronous(instance, *args, **kwargs):
            original_init(instance, *args, **kwargs)
            instance.background = False

        sent = []

        def make_sender(event_date):
            local_provider = MockProvider()
            def send_fixture(options):
                payload = json.loads(options['input'])
                sent.append(payload)
                reply = local_provider.send(options)
                start_iso = min(payload['calendar'][0]['days'].values())
                block = _activity_programme('cycling', 'Easy endurance ride', 'cycling',
                                            seconds=1800, distance_m=12000,
                                            event_date=event_date, start_date=start_iso)
                reply['output'][0]['content'][0]['text'] = json.dumps(block)
                return reply
            return send_fixture

        # 1. Save profile without event, screen, generate and accept initial plan.
        self.assertEqual(client.post('/api/userDetails', headers=headers,
                                     json={**raw['body_details'], 'training_profile': base_profile}).status_code, 200)
        self.assertEqual(client.get(prefix + 'access', headers=headers).status_code, 200)
        status = client.get(prefix + 'status', headers=headers).json
        self.assertEqual(client.put(prefix + 'screening', headers=headers,
                                    json={'screening': readiness, 'expected_revision': status['state']['revision']}).status_code, 200)

        with patch.dict(os.environ, env), patch.object(Generation, '__init__', synchronous), \
             patch('coaching.private_alpha.generation.LiveProvider.send', side_effect=make_sender(None)):
            first_job = client.post(prefix + 'start-training', headers=headers,
                                    json={'request_key': 'event-change-initial'}).json
            first_cand = client.get(prefix + f"candidates/{first_job['candidate_id']}", headers=headers).json
            self.assertEqual(client.post(prefix + 'accept-programme', headers=headers, json={
                'candidate_id': first_cand['id'], 'digest': first_cand['digest'],
                'expected_revision': first_cand['state_revision'], 'confirm_acceptance': True,
            }).status_code, 200)

        first_plan = client.get(prefix + 'plan', headers=headers).json['plan']
        workout, exercise = self.sample_exercise(first_plan)
        with patch('progress_storage.current_day', return_value=date.fromisoformat(workout['date'])):
            logged = client.put(prefix + f"exercises/{exercise['exercise_id']}/sets", headers=headers, json={
                'date': workout['date'], 'expected_revision': 0,
                'sets': [{'id': 's1', 'weight': None, 'reps': None, 'seconds': 1800,
                          'distance_m': 12000, 'rpe': 4, 'completed': True}],
            })
            self.assertEqual(logged.status_code, 200, logged.json)

        # 2. Generate a pending replacement candidate (unaccepted) by changing session_minutes.
        updated_minutes = {**base_profile, 'session_minutes': 45}
        self.assertEqual(client.put('/api/trainingCoach/profile', headers=headers, json=updated_minutes).status_code, 200)
        self.assertEqual(client.get(prefix + 'access', headers=headers).status_code, 200)
        status = client.get(prefix + 'status', headers=headers).json
        self.assertEqual(client.put(prefix + 'screening', headers=headers,
                                    json={'screening': readiness, 'expected_revision': status['state']['revision']}).status_code, 200)
        with patch.dict(os.environ, env), patch.object(Generation, '__init__', synchronous), \
             patch('coaching.private_alpha.generation.LiveProvider.send', side_effect=make_sender(None)):
            pending_resp = client.post(prefix + 'start-training', headers=headers,
                                       json={'request_key': 'event-change-pending'})
            self.assertEqual(pending_resp.status_code, 202, pending_resp.json)
            pending_job = pending_resp.json
            self.assertEqual(pending_job['status'], 'awaiting_review', pending_job)
            pending_cand = client.get(prefix + f"candidates/{pending_job['candidate_id']}", headers=headers).json

        # 3. Athlete adds/updates event date -> clears readiness, flags replacement_needed, invalidates pending candidate.
        new_event = self._next_friday_in_block()
        with_event = {**updated_minutes, 'event_date': new_event, 'event_type': 'Sportive'}
        self.assertEqual(client.put('/api/trainingCoach/profile', headers=headers, json=with_event).status_code, 200)
        self.assertEqual(client.get(prefix + 'access', headers=headers).status_code, 200)
        after_event = client.get(prefix + 'status', headers=headers).json
        self.assertIsNone(after_event['screening'])
        self.assertTrue(after_event['replacement_needed'])
        # Pending candidate cannot be accepted against the updated revision/event.
        stale = client.post(prefix + 'accept-programme', headers=headers, json={
            'candidate_id': pending_cand['id'], 'digest': pending_cand['digest'],
            'expected_revision': after_event['state']['revision'], 'confirm_acceptance': True,
        })
        self.assertNotEqual(stale.status_code, 200)
        # Accepted plan and historical log remain intact.
        self.assertEqual(client.get(prefix + 'plan', headers=headers).json['plan']['plan_id'], first_plan['plan_id'])
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_completions WHERE user_id=1').fetchone()[0], 1)

        # 4. Complete fresh readiness and accept the new event-aligned replacement.
        self.assertEqual(client.put(prefix + 'screening', headers=headers,
                                    json={'screening': readiness, 'expected_revision': after_event['state']['revision']}).status_code, 200)
        with patch.dict(os.environ, env), patch.object(Generation, '__init__', synchronous), \
             patch('coaching.private_alpha.generation.LiveProvider.send', side_effect=make_sender(new_event)):
            replacement_resp = client.post(prefix + 'start-training', headers=headers,
                                           json={'request_key': 'event-change-replacement'})
            self.assertEqual(replacement_resp.status_code, 202, replacement_resp.json)
            replacement_job = replacement_resp.json
            self.assertEqual(replacement_job['status'], 'awaiting_review', replacement_job)
            self.assertEqual(sent[-1]['roadmap']['event_timing']['date'], new_event)
            self.assertEqual(sent[-1]['roadmap']['phases'][0]['end_date'], new_event)
            self.assertEqual(sent[-1]['roadmap']['phases'][1]['start_date'],
                             (date.fromisoformat(new_event) + timedelta(days=1)).isoformat())
            rep_cand = client.get(prefix + f"candidates/{replacement_job['candidate_id']}", headers=headers).json
            accepted = client.post(prefix + 'accept-programme', headers=headers, json={
                'candidate_id': rep_cand['id'], 'digest': rep_cand['digest'],
                'expected_revision': rep_cand['state_revision'], 'confirm_acceptance': True,
            })
            self.assertEqual(accepted.status_code, 200, accepted.json)

        current_plan = client.get(prefix + 'plan', headers=headers).json['plan']
        self.assertNotEqual(current_plan['plan_id'], first_plan['plan_id'])
        self.assertEqual(current_plan['roadmap']['event_timing']['date'], new_event)
        historic = client.get(prefix + f"plan?candidate_id={first_plan['candidate_id']}", headers=headers).json['plan']
        self.assertFalse(historic['active'])
        self.assertEqual(historic['plan_id'], first_plan['plan_id'])
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_completions WHERE user_id=1').fetchone()[0], 1)


if __name__ == '__main__':
    unittest.main()
