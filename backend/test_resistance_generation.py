"""Offline structural/coaching guards, not live AI or physical outcome evidence."""
from copy import deepcopy
from datetime import date, timedelta
import json
import random
from types import SimpleNamespace
import unittest
from resistance_generation import generate_week
from resistance_structure import blueprint, construct, session_seconds
from resistance_policy import make_budget, reported_baseline, count_groups
from evaluate_training_coach import upgrade_scenarios
from test_training_audit import fixture
import training_coach as coach
import training_audit as audit


def construct_default(context, seed=None):
    design, questions = blueprint(context)
    if questions: raise ValueError(questions)
    rng = random.Random(seed)
    selections = {s['id']: rng.choice(s['candidates']) if seed is not None else s['candidates'][0] for s in design['slots']}
    return construct(context, design, selections, 'A manageable starting routine based on your current training and goal.')


class BoundedPrescriptionTests(unittest.TestCase):
    def test_ai_selects_only_exercises_and_code_expands_four_stable_weeks(self):
        context, _ = fixture(); calls=[]
        def create(**options):
            calls.append(options)
            properties = options['text']['format']['schema']['properties']['result']['anyOf'][0]['properties']['selections']['properties']
            raw = {'result': {'decision':'select','assessment':'A manageable starting routine using your available equipment.',
                             'selections':{k:v['enum'][0] for k,v in properties.items()}}}
            return SimpleNamespace(output_text=json.dumps(raw))
        programme = generate_week(SimpleNamespace(responses=SimpleNamespace(create=create)), context)
        coach.validate_programme(programme,context); audit.audit_programme(programme,context)
        self.assertEqual(programme['weeks'][0]['workouts'], programme['weeks'][3]['workouts'])
        self.assertEqual(programme['strategy']['target_origin'],'preselected_goal_specific_budget')
        self.assertEqual(calls[0]['model'],'gpt-4o-mini')
        self.assertLessEqual(calls[0]['max_output_tokens'],1600)
        payload = json.loads(calls[0]['input'])
        self.assertIn('workload_budget',payload)
        self.assertNotIn('targets',calls[0]['text']['format']['schema']['properties']['result']['anyOf'][0]['properties'])

    def test_qualitative_review_uses_groups_without_regional_ten_set_warnings(self):
        context = deepcopy(dict(upgrade_scenarios())['advanced_chest_4x60'])
        programme = construct_default(context); calls=[]
        def create(**options):
            calls.append(options)
            return SimpleNamespace(output_text=json.dumps({'result':{'decision':'approve','assessment':'The selected workload matches the individual baseline.', 'issues':[],'questions':[]}}))
        coach.review_quality(SimpleNamespace(responses=SimpleNamespace(create=create)),context,programme)
        wire = json.loads(calls[0]['input'])
        self.assertNotIn('muscles',wire['proposed_programme']['calculated_workload'])
        self.assertIn('groups',wire['proposed_programme']['calculated_workload'])
        self.assertFalse(any('below the broad hypertrophy benchmark' in w for w in wire['proposed_programme']['calculated_workload']['warnings']))
        self.assertNotIn('exercise_catalogue',wire['context'])

    def test_all_resistance_profiles_fit_with_varied_allowed_exercise_choices(self):
        for name, original in upgrade_scenarios():
            if not audit.enabled(original) or name == 'pain_reported': continue
            for seed in (None,3,7):
                with self.subTest(name=name,seed=seed):
                    context = audit.planning_context(deepcopy(original))
                    programme = construct_default(context,seed)
                    coach.validate_programme(programme,context)
                    ledger = audit.audit_programme(programme,context)
                    self.assertEqual(ledger['issues'],[])
                    for session in programme['weeks'][0]['workouts']:
                        keys = [e['exercise_key'] for e in session['exercises'] if e['kind']=='resistance']
                        self.assertEqual(len(keys),len(set(keys)))
                        if keys and 'session_minutes' in context['profile']:
                            self.assertLessEqual(session_seconds(session),context['profile']['session_minutes']*60)
                        elif keys:
                            self.assertGreaterEqual(session['duration_minutes']*60,session_seconds(session))

    def test_chest_baseline_is_preserved_and_thirty_one_sets_cannot_pass(self):
        context = audit.planning_context(dict(upgrade_scenarios())['advanced_chest_4x60'])
        programme = construct_default(context)
        self.assertEqual(programme['strategy']['workload_budget']['achieved_groups']['chest']['equivalent_sets'],12)
        self.assertEqual(context['workload_budget']['groups']['chest']['max_sets'],14.4)
        bad = deepcopy(programme)
        for session in bad['weeks'][0]['workouts']:
            for exercise in session['exercises']:
                if exercise['kind']=='resistance' and exercise['exercise_key']=='barbell_bench': exercise['targets'][0]['repeat']=16
        with self.assertRaisesRegex(ValueError,'preselected.*workload budget'):
            audit.audit_programme(bad,context)
        bad = deepcopy(programme); bad['strategy']['workload_budget']['groups']['chest']['max_sets']=40
        with self.assertRaisesRegex(ValueError,'cannot change its preselected'):
            audit.audit_programme(bad,context)

    def test_goal_specific_rep_ranges_and_short_session_fit(self):
        cases = dict(upgrade_scenarios())
        strength = construct_default(cases['powerlifting'])
        keys = {e.get('exercise_key') for s in strength['weeks'][0]['workouts'] for e in s['exercises']}
        self.assertTrue({'back_squat','barbell_bench','deadlift'} <= keys)
        for session in strength['weeks'][0]['workouts']:
            for exercise in session['exercises']:
                if exercise.get('exercise_key') in ('back_squat','barbell_bench','deadlift'):
                    self.assertLessEqual(exercise['targets'][0]['reps_max'],5)
                    self.assertGreaterEqual(exercise['targets'][0]['rest_seconds'],180)
        short = construct_default(cases['short_sessions'])
        self.assertTrue(all(s['duration_minutes']<=25 for s in short['weeks'][0]['workouts']))

    def test_recovery_and_calibration_do_not_force_ten_sets_per_muscle(self):
        cases = dict(upgrade_scenarios())
        for name in ('beginner_hypertrophy','advanced_calibration','poor_recovery'):
            programme = construct_default(cases[name])
            self.assertIn(programme['strategy']['phase'],('calibration','recovery'))
            self.assertLess(programme['strategy']['workload_budget']['achieved_groups']['chest']['equivalent_sets'],10)
        context = deepcopy(cases['poor_recovery']); context['feedback']='Good recovery.'
        normal = construct_default(context); reduced = construct_default(cases['poor_recovery'])
        def sets_count(plan): return sum(t['repeat'] for s in plan['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'])
        self.assertLess(sets_count(reduced),sets_count(normal))

    def test_broad_estimates_do_not_become_precise_overlap_limits(self):
        context = dict(upgrade_scenarios())['dumbbells_only']
        budget = make_budget(context)
        self.assertEqual(budget['groups']['glutes']['source'],'general_reported_volume_estimate')
        self.assertEqual(budget['groups']['glutes']['max_sets'],20)
        programme = construct_default(context)
        self.assertGreaterEqual(programme['strategy']['workload_budget']['achieved_groups']['hamstrings']['direct_sets'],6)
        self.assertGreaterEqual(programme['strategy']['workload_budget']['achieved_groups']['quads']['direct_sets'],6)

    def test_group_accounting_does_not_double_count_back_regions(self):
        context, _ = fixture(); programme=construct_default(context)
        rows=[e for s in programme['weeks'][0]['workouts'] for e in s['exercises'] if e.get('exercise_key') in ('cable_row','lat_pulldown')]
        actual=count_groups([{'exercises':rows}])
        expected=sum(t['repeat'] for e in rows for t in e['targets'])
        self.assertEqual(actual['back']['equivalent_sets'],expected)
        self.assertEqual(actual['biceps']['equivalent_sets'],expected*.5)

    def test_unknown_loads_are_not_inferred_from_bodyweight(self):
        context,_=fixture(); context['body_details']['weight']=150
        programme=construct_default(context)
        self.assertTrue(all(t['load_kg'] is None for s in programme['weeks'][0]['workouts'] for e in s['exercises'] if e['kind']=='resistance' for t in e['targets']))

    def test_weekly_reviews_cannot_compound_volume_allowance_inside_four_week_anchor(self):
        context = deepcopy(dict(upgrade_scenarios())['advanced_chest_4x60'])
        programme = construct_default(context)
        saved = audit.attach_metadata(programme,context)
        context.update(previous_programme=saved, effective_from='2026-12-14', _review_has_evidence=True,
                       scheduled_history=[], recent_results=[])
        for session in programme['weeks'][0]['workouts']:
            if not session['exercises']: continue
            day = date(2026,12,7)+timedelta(days=coach.WEEKDAYS.index(session['day_name']))
            context['scheduled_history'].append({'date':day.isoformat(),'optional':False})
            for exercise in session['exercises']:
                if exercise['kind']!='resistance': continue
                rows=[{'completed':True,'weight':20,'reps':t['reps_max']} for t in exercise['targets'] for _ in range(t['repeat'])]
                context['recent_results'].append({'date':day.isoformat(),'is_complete':True,'prescription':deepcopy(exercise),'sets':rows})
        first = make_budget(context)
        self.assertEqual(first['anchor_from'],'2026-12-07')
        self.assertLessEqual(first['groups']['chest']['max_sets'],14.4)
        # Even if the later complete week contains more work, its cap remains
        # anchored to the block rather than multiplying another 20% each review.
        later = deepcopy(context); later['effective_from']='2026-12-21'
        for record in later['recent_results']:
            record['date']=(date.fromisoformat(record['date'])+timedelta(days=7)).isoformat()
            if record['prescription'].get('exercise_key')=='barbell_bench':
                record['sets'].append({'completed':True,'weight':20,'reps':10})
                record['prescription']['targets'][0]['repeat'] += 1
        for session in later['scheduled_history']:
            session['date']=(date.fromisoformat(session['date'])+timedelta(days=7)).isoformat()
        second = make_budget(later)
        self.assertLessEqual(second['groups']['chest']['max_sets'],14.4)
        self.assertEqual(second['anchor_from'],first['anchor_from'])

    def test_baseline_parser_rejects_rep_counts_and_recognises_explicit_weekly_sets(self):
        p={'baseline':'12 chest, 10 back, 8 hamstring working sets weekly. Bench 80kg for 8 reps.'}
        self.assertEqual(reported_baseline(p)['chest'],(12,12))
        self.assertNotIn('chest',reported_baseline({'baseline':'Chest press 3 sets of 12 reps weekly, 60kg.'}))
        self.assertEqual(reported_baseline({'baseline':'12 sets quads and 10 hamstrings working sets per week.'})['quads'],(12,12))


if __name__=='__main__': unittest.main()
