"""Fresh adversarial lifecycle review, not independent coach certification."""
from copy import deepcopy
import unittest
from unittest.mock import patch
from test_hypertrophy_lifecycle import lifecycle_context
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_lifecycle import HypertrophyLifecycle
from coaching.resistance.observations import exposures
from coaching.resistance.prescriptions import change_working_set


class Stage6ReviewTests(unittest.TestCase):
    def test_explicit_alternative_preference_can_change_an_otherwise_stable_routine(self):
        module,ctx,current=lifecycle_context()
        ctx['exercise_preferences']={'avoid':['barbell_overhead_press'],'prefer':[]}
        result=HypertrophyLifecycle(module).review(Request('hypertrophy',ctx),current)
        self.assertEqual(result['action'],'substitute')
        for s in result['proposed_block']['weeks'][0]['workouts']:
            self.assertNotIn('barbell_overhead_press',[e['exercise_key'] for e in s['exercises']])

    def test_reviewed_plateau_at_existing_envelope_returns_a_coaching_decision(self):
        module,ctx,current=lifecycle_context('plateau')
        ctx['previous_programme']['coaching_metadata']['effective_from']='2026-12-01'
        # A reviewed plateau does not create permission to breach independent caps.
        for f in ctx['review_report']['exercise_feedback']:f['plateau_reviewed']=True
        original=module.constraints
        def at_cap(request):
            constraints=original(request)
            counts=ctx['previous_programme']['strategy']['workload_budget']['achieved_groups']
            for g,spec in constraints['workload_budget']['groups'].items():
                spec['max_sets']=counts[g]['equivalent_sets'];spec['target_sets']=min(spec['target_sets'],spec['max_sets'])
            return constraints
        with patch.object(module,'constraints',side_effect=at_cap) as constraints:
            result=HypertrophyLifecycle(module).review(Request('hypertrophy',ctx),current)
        self.assertEqual(result['status'],'needs_information')
        self.assertEqual(result['action'],'assess_plateau')
        self.assertTrue(constraints.called)

    def test_repeated_below_target_decline_is_explained_not_described_as_success(self):
        module,ctx,current=lifecycle_context('plateau')
        ctx['previous_programme']['coaching_metadata']['effective_from']='2026-12-01'
        key=ctx['recent_results'][0]['prescription']['exercise_key']
        rows=[r for r in ctx['recent_results'] if r['prescription']['exercise_key']==key]
        for ordinal,row in enumerate(sorted(rows,key=lambda r:r['date'])):
            for s,t in zip(row['sets'],[t for t in row['prescription']['targets'] for _ in range(t['repeat'])]):
                s['reps']=max(1,t['reps_min']-ordinal-1)
        result=HypertrophyLifecycle(module).review(Request('hypertrophy',ctx),current)
        self.assertNotEqual(result.get('action'),'progress')
        self.assertEqual(result.get('action'),'assess_performance')
        self.assertTrue(result['questions'])

    def test_phase_completion_requires_results_matching_the_current_prescription(self):
        module,ctx,current=lifecycle_context()
        current['roadmap']['lifecycle']['current_kind']='calibration'
        block=deepcopy(ctx['previous_programme'])
        for s in block['weeks'][0]['workouts']:
            for e in s['exercises']:change_working_set(e,-1)
        by_key={}
        for row in exposures(ctx):by_key.setdefault(row.exercise_key,[]).append(row)
        self.assertFalse(HypertrophyLifecycle(module).phase_ready(ctx,current['roadmap'],block,by_key,ctx['review_report'],None))


if __name__=='__main__':unittest.main()
