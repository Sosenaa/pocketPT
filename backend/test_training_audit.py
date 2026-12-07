"""Workload arithmetic and continuity contracts, independent of provider wording."""
from copy import deepcopy
from datetime import date
import unittest
from contextlib import closing
import json
from types import SimpleNamespace
from unittest.mock import patch
import training_audit as audit
import training_coach as coach
from exercise_catalogue import BY_KEY, MUSCLES, available, resolve
from evaluate_training_coach import BODY, scenario


def fixture():
    _, context = scenario('fixture', primary_goal='hypertrophy', experience='intermediate',
                          available_days=['Monday', 'Thursday'], session_minutes=60, baseline='Training consistently twice weekly.')
    strategy = {'phase': 'build', 'rationale': 'Continue manageable whole-body practice based on current twice-weekly exposure.',
                'source_ids': ['acsm-2026', 'pelland-2026'],
                'muscle_targets': [{'muscle': m, 'min_sets': 0, 'max_sets': 20, 'rationale': 'Broad fixture range for testing calculated workload.'} for m in MUSCLES],
                'sessions': [], 'progression': {'increase': 'Add a rep after all targets are completed with sound technique and good recovery.',
                'hold': 'Repeat when results or recovery are uncertain; a completion tick does not measure effort.',
                'reduce': 'Reduce working sets or load if recovery deteriorates; seek assessment for new pain.'}}
    def exercise(key):
        return {'name': BY_KEY[key]['name'], 'exercise_key': key, 'kind': 'resistance', 'optional': False,
                'instructions': 'Choose a load leaving three reps in reserve; keep technique consistent.', 'load_reference': None,
                'targets': [{'repeat': 2, 'reps_min': 8, 'reps_max': 10, 'load_kg': None, 'seconds': None,
                             'distance_m': None, 'rest_seconds': 120, 'effort': 'Leave 3 reps in reserve', 'set_type': 'working'}]}
    programme = {'decision': 'programme', 'questions': [], 'assessment': 'Continue current whole-body training with measured progression.',
                 'plan_name': 'Whole-body practice', 'strategy': strategy, 'weeks': []}
    for week in range(1, 5):
        programme['weeks'].append({'week': week, 'intent': 'Increase only when earned; hold or reduce if recovery is poor.', 'workouts': [
            {'day_name': d, 'focus': 'Whole body' if d in context['profile']['available_days'] else 'Rest',
             'optional': False, 'session_type': 'training' if d in context['profile']['available_days'] else 'rest',
             'duration_minutes': 60 if d in context['profile']['available_days'] else 0,
             'exercises': [exercise(k) for k in ('barbell_bench', 'back_squat', 'barbell_row')] if d in context['profile']['available_days'] else []} for d in coach.WEEKDAYS]})
    return context, programme


class AuditTests(unittest.TestCase):
    def test_direct_supporting_warmup_optional_and_frequency(self):
        context, programme = fixture()
        monday = programme['weeks'][0]['workouts'][0]
        warmup = deepcopy(monday['exercises'][0]['targets'][0])
        warmup.update(repeat=1, set_type='warmup')
        monday['exercises'][0]['targets'].insert(0, warmup)
        monday['exercises'][1]['optional'] = True
        result = audit.audit_programme(programme, context)['weeks'][0]['muscles']
        self.assertEqual(result['chest']['direct_sets'], 4)
        self.assertEqual(result['triceps']['supporting_sets'], 4)
        self.assertEqual(result['triceps']['equivalent_sets'], 2)
        self.assertEqual(result['chest']['frequency'], 2)
        self.assertEqual(result['quads']['direct_sets'], 2)

    def test_actual_rep_time_and_transitions_cannot_be_hidden_in_label(self):
        context, programme = fixture()
        programme['weeks'][0]['workouts'][0]['duration_minutes'] = 5
        with self.assertRaisesRegex(ValueError, 'calculated work/rest'):
            audit.audit_programme(programme, context)

    def test_timing_overruns_up_to_twenty_percent_are_accepted_with_honest_estimates(self):
        for rest, estimate in ((714, 25.9), (732, 26.2), (960, 30.0)):
            with self.subTest(estimate=estimate):
                context, programme = fixture()
                context['profile']['session_minutes'] = 25
                for week in programme['weeks']:
                    for session in week['workouts']:
                        if session['exercises']: session['duration_minutes'] = 25
                programme['weeks'][0]['workouts'][0]['exercises'][0]['targets'][0]['rest_seconds'] = rest
                result = audit.audit_programme(programme, context)
                monday = result['weeks'][0]['sessions'][0]
                self.assertEqual(monday['estimated_minutes'], estimate)
                self.assertEqual(monday['planned_minutes'], 25)
                self.assertEqual(monday['allowed_minutes'], 30)

    def test_timing_tolerance_is_not_compounded_and_rejects_one_second_above_boundary(self):
        context, programme = fixture()
        monday = programme['weeks'][0]['workouts'][0]
        monday['duration_minutes'] = 25
        monday['exercises'][0]['targets'][0]['rest_seconds'] = 961
        with self.assertRaisesRegex(ValueError, '30 min limit including 20%'):
            audit.audit_programme(programme, context)
        # Inflating the label cannot stack another 20% over the user's limit.
        monday['duration_minutes'] = 30
        context['session_time_limits'] = {'Monday': 25}
        with self.assertRaisesRegex(ValueError, '30 min limit including 20%'):
            audit.audit_programme(programme, context)

    def test_unknown_key_equipment_and_ambiguous_choices_rejected(self):
        context, programme = fixture()
        context['profile']['equipment'] = 'Dumbbells only; no bench, machines or pull-up bar.'
        with self.assertRaisesRegex(ValueError, 'available catalogue'):
            audit.audit_programme(programme, context)
        keys = {e['key'] for e in available(context)}
        self.assertIn('dumbbell_rdl', keys)
        self.assertNotIn('dumbbell_bench', keys)
        self.assertNotIn('barbell_bench', keys)
        self.assertNotIn('pull_up', keys)
        self.assertIsNone(resolve('Barbell/DB Bench Press'))

    def test_successful_review_preserves_exercises_but_allows_target_adjustments(self):
        context, programme = fixture()
        previous = audit.attach_metadata(programme, context, audit.audit_programme(programme, context))
        context.update(previous_programme=previous, previous_programme_start='2026-12-07', effective_from='2026-12-14', feedback='All targets completed, good recovery.')
        changed = deepcopy(programme)
        changed['weeks'][0]['workouts'][0]['exercises'][0]['targets'][0]['reps_min'] = 9
        self.assertTrue(audit.audit_programme(changed, context)['continuity_preserved'])
        changed['weeks'][0]['workouts'][0]['exercises'][0].update(exercise_key='dumbbell_bench', name=BY_KEY['dumbbell_bench']['name'])
        with self.assertRaisesRegex(ValueError, 'preserve the successful'):
            audit.audit_programme(changed, context)
        context['profile'] = {**context['profile'], 'equipment': 'Different full gym equipment available'}
        self.assertIsNone(audit.continuity_reference(context))

    def test_profile_snapshot_and_unknown_legacy_status(self):
        context, programme = fixture()
        self.assertEqual(audit.profile_status(programme, context['profile'], 'full_gym'), 'unknown')
        saved = audit.attach_metadata(programme, context)
        self.assertEqual(audit.profile_status(saved, context['profile'], 'full_gym'), 'current')
        context['profile']['session_minutes'] = 45
        self.assertEqual(audit.profile_status(saved, context['profile'], 'full_gym'), 'changed')
        self.assertEqual(saved['coaching_metadata']['profile']['session_minutes'], 60)

    def test_advanced_baseline_can_be_skipped_and_endurance_not_reclassified(self):
        context, _ = fixture()
        context['profile'].update(experience='advanced', baseline='')
        self.assertTrue(audit.needs_baseline(context))
        context['profile']['baseline'] = 'Not sure, calibration please'
        self.assertFalse(audit.needs_baseline(context))
        context['profile'].update(primary_goal='endurance', sport='cycling')
        self.assertFalse(audit.enabled(context))

    def test_target_ranges_and_progression_must_be_real(self):
        context, programme = fixture()
        next(t for t in programme['strategy']['muscle_targets'] if t['muscle'] == 'chest')['min_sets'] = 10
        with self.assertRaisesRegex(ValueError, 'outside the justified range'):
            audit.audit_programme(programme, context)
        programme['strategy']['progression']['hold'] = ''
        with self.assertRaisesRegex(ValueError, 'increase, hold and reduce'):
            audit.audit_programme(programme, context)

    def test_no_pain_is_not_a_request_for_new_routine(self):
        context, programme = fixture()
        context.update(previous_programme=audit.attach_metadata(programme, context), feedback='Poor sleep; no pain or illness.')
        self.assertIsNotNone(audit.continuity_reference(context))

    def test_declared_weekly_muscle_tolerance_caps_initial_jump_without_using_reps(self):
        context,_=fixture()
        context['profile']['baseline']='12 chest, 10 back and 8 hamstring working sets weekly. Bench 80kg for 8 reps.'
        caps=audit.starting_volume_caps(context)
        self.assertEqual(caps['chest'],15)
        self.assertEqual(caps['lats'],12.5)
        self.assertEqual(caps['hamstrings'],10)
        self.assertEqual(caps['quads'],20)


import test_plan_workflows as base


class AuditWorkflowTests(unittest.TestCase):
    connection = base.PlanWorkflowTests.connection
    setUp = base.PlanWorkflowTests.setUp
    tearDown = base.PlanWorkflowTests.tearDown
    client_for = base.PlanWorkflowTests.client_for

    def seed(self):
        context, programme = fixture()
        context['effective_from'] = '2026-12-01'
        self.assertEqual(self.client.put('/api/trainingCoach/profile', json=context['profile']).status_code, 200)
        saved = audit.attach_metadata(programme, context, audit.audit_programme(programme, context))
        with closing(self.connection()) as con, con:
            coach.save_programme(con, 1, saved, context['effective_from'])
        return context, saved

    def test_visible_audit_and_changed_preferences_preserve_saved_programme(self):
        context, saved = self.seed()
        response = self.client.get('/api/getTrainingPlan?date=2026-12-07')
        self.assertEqual(response.status_code, 200, response.get_json())
        result = response.get_json()
        self.assertEqual(result['coaching']['profile_status'], 'current')
        self.assertEqual(result['coaching']['audit']['weeks'][0]['muscles']['chest']['direct_sets'], 4)
        self.client.put('/api/trainingCoach/profile', json={**context['profile'], 'session_minutes': 45})
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-07').get_json()['coaching']['profile_status'], 'changed')
        with closing(self.connection()) as con:
            stored = json.loads(con.execute('SELECT coaching_json FROM training_plans WHERE user_id=1 ORDER BY id DESC').fetchone()[0])
            self.assertEqual(stored, saved)

    def test_canonical_swap_updates_ledger_and_next_review_identity(self):
        context, _ = self.seed()
        result = self.client.get('/api/getTrainingPlan?date=2026-12-07').get_json()
        exercise = next(w for w in result['workouts'] if w['day_name'] == 'Monday')['exercises'][0]
        value = {'name': 'Dumbbell Bench Press', 'exercise_key': 'dumbbell_bench', 'instructions': 'Choose a manageable dumbbell load leaving three reps in reserve.'}
        with patch('app.OpenAI', return_value=SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: SimpleNamespace(output_text=json.dumps(value))))):
            response = self.client.post(f"/api/trainingDiary/exercises/{exercise['exercise_id']}/replace", json={'date': '2026-12-07', 'replacement_revision': 0, 'request_id': 'canonical-test'})
        self.assertEqual(response.status_code, 200, response.get_json())
        result = self.client.get('/api/getTrainingPlan?date=2026-12-07').get_json()
        changed = next(w for w in result['workouts'] if w['day_name'] == 'Monday')['exercises'][0]
        self.assertEqual(changed['prescription']['exercise_key'], 'dumbbell_bench')
        future = coach.build_context(1, base.PROFILE, date(2026,12,8), 'Good recovery')
        self.assertEqual(audit.continuity_reference(future)['Monday'][0], 'dumbbell_bench')


if __name__ == '__main__':
    unittest.main()
