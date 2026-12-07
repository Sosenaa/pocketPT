"""Offline contract coverage complements live model evaluation, never substitutes for it."""
from copy import deepcopy
import json
from types import SimpleNamespace
import unittest
import training_coach as coach
import training_audit as audit
from evaluate_training_coach import upgrade_scenarios
from test_training_audit import fixture


def provider(value):
    return SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: SimpleNamespace(output_text=json.dumps(value))))


def review_patch(base, **changes):
    return {'decision':'keep', 'assessment':'Continue this established routine because targets and recovery support repeating it.',
            'questions':[], 'phase':'build', 'intent':'Repeat this manageable structure; increase only when results justify it.',
            'progression':base['strategy']['progression'], 'changes':[], **changes}


class TargetReviewTests(unittest.TestCase):
    def test_twenty_profiles_preserve_names_and_order_on_keep(self):
        for name, profile_context in upgrade_scenarios():
            with self.subTest(profile=name):
                context, base = fixture()
                # This is a target-edit contract test, not a claim that the fixture
                # is an appropriate plan for these sports or clinical situations.
                context['profile'] = profile_context['profile']
                saved = audit.attach_metadata(base, context)
                context.update(previous_programme=saved, previous_programme_start=context['effective_from'])
                result = coach.review_existing_targets(provider(review_patch(base, phase='calibration' if name == 'advanced_calibration' else 'build')), context, base, [])
                self.assertEqual(result['decision'], 'keep')
                self.assertEqual(result['weeks'], [])
                self.assertEqual(context['previous_programme'], saved)

    def test_fatigue_reduces_only_targets_preserving_history(self):
        context, base = fixture()
        context['checkins'] = [{'energy':'low','recovery':'poor','technique':'confident','difficulty':'hard'}]
        original = deepcopy(base)
        targets = deepcopy(base['weeks'][0]['workouts'][0]['exercises'][0]['targets']); targets[0]['repeat'] = 1
        value = review_patch(base, decision='adjust', phase='recovery', changes=[{'slot':'Monday:0','targets':targets,'reason':'Reduce one working set during this poor-recovery week.'}])
        result = coach.review_existing_targets(provider(value),context,base,[])
        self.assertEqual(base, original)
        self.assertEqual(result['weeks'][0]['workouts'][0]['exercises'][0]['targets'][0]['repeat'],1)
        self.assertEqual(result['weeks'][0]['workouts'][0]['exercises'][0]['exercise_key'],'barbell_bench')
        self.assertEqual(result['strategy']['phase'],'recovery')
        self.assertEqual(audit.audit_programme(result,context)['weeks'][0]['muscles']['chest']['direct_sets'],3)
        targets[0]['repeat'] = 3
        with self.assertRaisesRegex(ValueError,'cannot trigger increases'):
            coach.review_existing_targets(provider(value),context,base,[])

    def test_unknown_slot_or_hidden_exercise_change_rejected(self):
        context, base = fixture()
        value = review_patch(base, decision='adjust', changes=[{'slot':'Monday:0','targets':base['weeks'][0]['workouts'][0]['exercises'][0]['targets'],'reason':'A measured adjustment.','name':'A different exercise'}])
        with self.assertRaisesRegex(ValueError,'Invalid target review'):
            coach.review_existing_targets(provider(value),context,base,[])

    def test_report_without_complete_results_can_reduce_but_cannot_increase_targets(self):
        context, base = fixture(); context['_review_has_evidence'] = False
        targets = deepcopy(base['weeks'][0]['workouts'][0]['exercises'][0]['targets'])
        targets[0]['repeat'] = 1
        value = review_patch(base, decision='adjust', phase='recovery', changes=[{
            'slot': 'Monday:0', 'targets': targets, 'reason': 'Reduce manageable work after reported difficulty.'}])
        self.assertEqual(coach.review_existing_targets(provider(value), context, base, [])['weeks'][0]['workouts'][0]['exercises'][0]['targets'][0]['repeat'], 1)
        targets[0]['repeat'] = 3
        with self.assertRaisesRegex(ValueError, 'incomplete results cannot trigger increases'):
            coach.review_existing_targets(provider(value), context, base, [])

    def test_goal_or_time_change_requires_review_of_structure(self):
        context, base = fixture(); context['previous_programme'] = audit.attach_metadata(base, context)
        self.assertIsNotNone(coach.existing_review_base(context))
        context['profile'] = {**context['profile'],'session_minutes':30}
        self.assertIsNone(coach.existing_review_base(context))

    def test_pain_clarification_never_changes_existing_routine(self):
        context, base = fixture()
        value = review_patch(base, decision='needs_information', questions=['Has the new pain been assessed?'])
        result = coach.review_existing_targets(provider(value), context, base, [])
        self.assertEqual(result['decision'],'needs_information'); self.assertEqual(result['weeks'],[])
        self.assertEqual(len(base['weeks']),4)

    def test_minimal_wire_keep_does_not_regenerate_intent_or_targets(self):
        context,base=fixture()
        context['previous_programme']=audit.attach_metadata(base,context)
        original=deepcopy(base)
        result=coach.review_existing_targets(provider({'result':{'decision':'keep',
            'assessment':'Your current routine is working; retain the same prescription.'}}),context,base,[])
        self.assertEqual(result['decision'],'keep'); self.assertEqual(result['weeks'],[])
        self.assertEqual(base,original)

    def test_minimal_wire_questions_need_no_invented_progression_fields(self):
        context,base=fixture()
        result=coach.review_existing_targets(provider({'result':{'decision':'needs_information',
            'assessment':'Clarify the new pain before preparing further training.',
            'questions':['Has the new pain been assessed, and which movement triggers it?']}}),context,base,[])
        self.assertEqual(result['decision'],'needs_information'); self.assertEqual(result['weeks'],[])

    def test_endurance_review_retains_each_dated_weeks_existing_activities(self):
        from test_training_coach import programme
        context, _ = fixture(); context['profile'].update(primary_goal='endurance',sport='running',available_days=['Tuesday'])
        previous=programme('running')
        for week in previous['weeks']:
            week['workouts'][1]['exercises'][0]['name']=f"Easy run week {week['week']}"
        context.update(previous_programme=audit.attach_metadata(previous,context),previous_programme_start=context['effective_from'])
        context['effective_from']='2026-12-14'
        base=coach.existing_review_base(context)
        self.assertEqual(base['weeks'][0]['workouts'][1]['exercises'][0]['name'],'Easy run week 2')
        self.assertEqual(base['weeks'][1]['workouts'][1]['exercises'][0]['name'],'Easy run week 3')
        audit.check_other_sport_continuity(base,context)


if __name__ == '__main__': unittest.main()
