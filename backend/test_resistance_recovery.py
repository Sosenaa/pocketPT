"""Preset recovery changes preserve identity/history and cannot progress the dose."""
from copy import deepcopy
import json
from types import SimpleNamespace
import unittest
from resistance_recovery import review
from resistance_structure import blueprint, construct
from evaluate_training_coach import upgrade_scenarios
import training_audit as audit
import training_coach as coach


class RecoveryTests(unittest.TestCase):
    def fixture(self):
        context=deepcopy(dict(upgrade_scenarios())['advanced_chest_4x60'])
        design,_=blueprint(context)
        base=construct(context,design,{s['id']:s['candidates'][0] for s in design['slots']},'Preserve a manageable starting routine based on the current tolerance.')
        context['previous_programme']=audit.attach_metadata(base,context)
        context['feedback']='Poor recovery and sleep from work shifts; no pain or illness.'
        context['checkins']=[{'energy':'low','recovery':'poor','difficulty':'hard'}]
        context=audit.planning_context(context)
        return context,base

    def provider(self,raw):
        return SimpleNamespace(responses=SimpleNamespace(create=lambda **kw:SimpleNamespace(output_text=json.dumps({'result':raw}))))

    def test_reduction_preserves_exercises_and_never_increases_sets_load_or_reps(self):
        context,base=self.fixture(); before=deepcopy(base)
        changed=review(self.provider({'decision':'reduce','assessment':'Temporarily reduce working volume while keeping familiar movements and review after one week.'}),context,base)
        coach.validate_programme(changed,context); audit.audit_programme(changed,context)
        self.assertEqual(base,before)
        for a,b in zip(base['weeks'][0]['workouts'],changed['weeks'][0]['workouts']):
            self.assertEqual([e['name'] for e in a['exercises']],[e['name'] for e in b['exercises']])
            for first,second in zip(a['exercises'],b['exercises']):
                self.assertEqual(sum(t['repeat'] for t in second['targets']),max(1,sum(t['repeat'] for t in first['targets'])-1))
                self.assertEqual(first['targets'][0]['load_kg'],second['targets'][0]['load_kg'])
                self.assertEqual(first['targets'][0]['reps_max'],second['targets'][0]['reps_max'])
                self.assertIn('3 reps in reserve',second['targets'][0]['effort'])

    def test_single_set_and_warmups_are_not_removed(self):
        context,base=self.fixture()
        targets=base['weeks'][0]['workouts'][0]['exercises'][0]['targets']
        targets[0]['repeat']=1
        warmup=deepcopy(targets[0]);warmup.update(set_type='warmup',repeat=2,effort='Easy rehearsal')
        targets.insert(0,warmup)
        changed=review(self.provider({'decision':'reduce','assessment':'Use manageable reduced training stress while recovery improves, then review actual results.'}),context,base)
        after=changed['weeks'][0]['workouts'][0]['exercises'][0]['targets']
        self.assertEqual(after[0],warmup);self.assertEqual(after[1]['repeat'],1)

    def test_essential_questions_and_repeat_never_construct_a_replacement(self):
        context,base=self.fixture()
        for wire,expected in [({'decision':'repeat','assessment':'The current routine remains manageable; repeat it while monitoring recovery.'},'keep'),
            ({'decision':'needs_information','assessment':'Clarify this newly reported pain before preparing more training.','questions':['Has the new pain been assessed?']},'needs_information')]:
            value=review(self.provider(wire),context,base)
            self.assertEqual(value['decision'],expected);self.assertEqual(value['weeks'],[])

    def test_a_future_suggested_load_cannot_exceed_latest_measured_load_during_recovery(self):
        context,base=self.fixture()
        exercise=base['weeks'][0]['workouts'][0]['exercises'][0]
        exercise['targets'][0]['load_kg']=75
        exercise['load_reference']='Bench Press'
        context['recent_results']=[{'date':'2026-12-06','name':exercise['name'],'prescription':{'exercise_key':exercise['exercise_key']},
            'sets':[{'completed':True,'weight':70,'reps':exercise['targets'][0]['reps_max']}]}]
        changed=review(self.provider({'decision':'reduce','assessment':'Reduce working volume and avoid raising load during this recovery period.'}),context,base)
        self.assertEqual(changed['weeks'][0]['workouts'][0]['exercises'][0]['targets'][0]['load_kg'],70)
        context['recent_results'][0]['sets'][0]['reps']=1
        changed=review(self.provider({'decision':'reduce','assessment':'Use an easier effort with an individually manageable load during this recovery period.'}),context,base)
        self.assertIsNone(changed['weeks'][0]['workouts'][0]['exercises'][0]['targets'][0]['load_kg'])

    def test_older_exact_exercise_names_can_be_reviewed_without_replacing_the_routine(self):
        from test_training_audit import fixture
        context,base=fixture(); base.pop('strategy')
        for week in base['weeks']:
            for session in week['workouts']:
                for exercise in session['exercises']:
                    exercise.pop('exercise_key')
                    for target in exercise['targets']: target.pop('set_type')
        context['previous_programme']=audit.attach_metadata(base,context)
        context['feedback']='Low energy and poor recovery after work shifts, no pain or illness.'
        original=deepcopy(base)
        result=coach.generate_validated(self.provider({'decision':'reduce',
            'assessment':'Use familiar exercises with reduced working volume and an easier effort, then review recovery after one week.'}),context)
        self.assertEqual(result['decision'],'programme')
        self.assertEqual(base,original)
        self.assertEqual([e['name'] for e in result['weeks'][0]['workouts'][0]['exercises']],
                         [e['name'] for e in base['weeks'][0]['workouts'][0]['exercises']])

    def test_ambiguous_older_exercise_choice_asks_one_question_before_any_provider_call(self):
        from test_training_audit import fixture
        from unittest.mock import Mock
        context,base=fixture(); base.pop('strategy')
        base['weeks'][0]['workouts'][0]['exercises'][0].pop('exercise_key')
        base['weeks'][0]['workouts'][0]['exercises'][0]['name']='Barbell or dumbbell bench press'
        context['previous_programme']=audit.attach_metadata(base,context)
        context['feedback']='Poor recovery after work shifts; no pain or illness.'
        provider=Mock()
        result=coach.generate_validated(provider,context)
        self.assertEqual(result['decision'],'needs_information'); self.assertEqual(len(result['questions']),1)
        self.assertEqual(provider.mock_calls,[])
        from resistance_structure import prepare_existing_strategy
        context['feedback']='I use Barbell Bench Press.'
        resolved,questions=prepare_existing_strategy(base,audit.planning_context(context))
        self.assertEqual(questions,[])
        self.assertEqual(resolved['weeks'][0]['workouts'][0]['exercises'][0]['exercise_key'],'barbell_bench')


if __name__=='__main__': unittest.main()
