"""Bounded semantics, constraints, preparation and omission adversaries; no solve."""
import unittest,json
from copy import deepcopy
from contextlib import ExitStack
from unittest.mock import patch
from .evidence import ROOT,OUT,read,verify
from .catalogue import enrich,pool
from .coverage import intent,review,add_preferences
from .engine import named_model,ordered_preparation,order_key,reorder
from experiments.stage6c import optimizer as base
from experiments.stage6c2 import engine as frozen
from experiments.stage6c2.strategy import default
from experiments.stage6e1.fixtures import contexts
from coaching.disciplines.hypertrophy_catalogue import candidates as old_candidates
from coaching.disciplines.hypertrophy_programming import materialise
from exercise_catalogue import BY_KEY

class ExperimentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guard=ExitStack()
        def forbidden(*a,**k):raise AssertionError('No SDK/network/DB or solver in unit tests')
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.getaddrinfo','sqlite3.connect','experiments.stage6c1.solver.solve','experiments.stage6c.optimizer.Model.solve'):cls.guard.enter_context(patch(n,side_effect=forbidden))
        cls.input=contexts()['BALANCED'];cls.module=base.default_registry().resolve('hypertrophy')
        cls.context=cls.module.constraints(base.Request('hypertrophy',cls.input))
        cls.strategy=default(cls.context,old_candidates(cls.context))
    @classmethod
    def tearDownClass(cls):cls.guard.close()

    def test_old_sources_and_journals_unchanged(self):self.assertEqual(len(verify()['journals']),2)
    def test_compound_correction_is_coherent_and_id_stable(self):
        e=enrich(BY_KEY['close_grip_push_up']);self.assertEqual(e['key'],'close_grip_push_up')
        self.assertEqual(e['pattern'],'horizontal_push');self.assertEqual(e['canonical_pattern'],'elbow_extension')
        self.assertEqual(e['joint_class'],'multi_joint');self.assertEqual(e['primary'],BY_KEY[e['key']]['primary'])
        self.assertEqual(e['supporting'],BY_KEY[e['key']]['supporting']);self.assertIn('primary_compound',e['role_options'])
        self.assertEqual(base.prescription_options(e,'build'),[(6,10,120,2)])
        self.assertEqual(base.warmup_reservation(e,self.context['profile']),2)
    def test_chinup_supinated_without_mutating_historical_metadata(self):
        old=base.enrich(BY_KEY['chin_up']);self.assertEqual(old['grip'],'neutral')
        self.assertEqual(enrich(BY_KEY['chin_up'])['grip'],'supinated')
        self.assertEqual(base.enrich(BY_KEY['chin_up']),old)
    def test_incompatible_compound_and_seated_paths_are_explicitly_blocked(self):
        entries,audit=pool(self.context,self.strategy['focus'],True)
        self.assertIn('close_grip_push_up',audit['incompatible_paths']);self.assertIn('seated_leg_curl',audit['incompatible_paths'])
        self.assertNotIn('close_grip_push_up',{e['key'] for e in entries})
        self.assertNotIn('seated_leg_curl',{e['key'] for e in entries})
    def test_materialiser_still_rejects_corrected_compound_role(self):
        old=read(ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/BALANCED-r1-result.json')['construction']
        raw=deepcopy(old['raw']);found=False
        for s in raw['workouts'].values():
            for e in s['exercises']:
                if e['exercise_key']=='close_grip_push_up':e['role']='primary_compound';found=True
        self.assertTrue(found)
        with self.assertRaisesRegex(ValueError,'appropriate role'):materialise(raw,base.Request('hypertrophy',self.input),old['roadmap'],self.context)
    def test_seated_preference_changes_compatibility_without_inventing_it(self):
        ctx=deepcopy(self.context);ctx['exercise_preferences']={'prefer':['seated_leg_curl'],'avoid':[]}
        entries,a=pool(ctx,self.strategy['focus'],True)
        self.assertIn('seated_leg_curl',{e['key'] for e in entries});self.assertNotIn('seated_leg_curl',a['incompatible_paths'])
        self.assertNotIn('exercise_preferences',self.context)
    def test_incline_retention_is_bounded_not_all_variants(self):
        b,_=pool(self.context,self.strategy['focus'],False);c,_=pool(self.context,self.strategy['focus'],True)
        added={e['key'] for e in c}-{e['key'] for e in b}
        self.assertEqual(len(added),1);self.assertTrue(all('incline' in k for k in added))
    def test_exclusions_survive_preservation(self):
        ctx=deepcopy(self.context);ctx['exercise_preferences']={'avoid':['incline_barbell_press','incline_dumbbell_press'],'prefer':[]}
        entries,_=pool(ctx,self.strategy['focus'],True);self.assertFalse(any('incline' in e['key'] and 'press' in e['key'] for e in entries))
    def test_unavailable_equipment_not_reintroduced(self):
        i=deepcopy(self.input);i['body_details']['trainingEnvironment']='home';i['profile']['equipment']='dumbbells only'
        ctx=self.module.constraints(base.Request('hypertrophy',i));s=default(ctx,old_candidates(ctx));entries,_=pool(ctx,s['focus'],True)
        self.assertTrue(all(set(e['equipment'])<= {'dumbbells'} for e in entries))
    def test_intent_preserves_recovery_and_beginner_omissions(self):
        self.assertTrue(intent(self.input,self.context)['coverage_preference_active'])
        ctx=deepcopy(self.context);ctx['workload_budget']['phase']='recovery'
        self.assertFalse(intent(self.input,ctx)['coverage_preference_active'])
        ctx['profile']['experience']='beginner';self.assertEqual(intent(self.input,ctx)['mode'],'beginner_calibration')
    def test_general_goal_is_not_silently_physique(self):
        i=deepcopy(self.input);i['_stage7b_goal_context']='general_muscle_development'
        self.assertFalse(intent(i,self.context)['coverage_preference_active'])
    def test_soft_objective_requires_real_cap_and_does_not_edit_budget(self):
        entries,_=pool(self.context,self.strategy['focus'],True);m,choices,obj,_=frozen.build(self.context,entries,self.strategy)
        budget=deepcopy(self.context['workload_budget']);contract=intent(self.input,self.context)
        with self.assertRaises(ValueError):add_preferences(m,choices,obj,entries,contract,None)
        r=add_preferences(m,choices,obj,entries,contract,55)
        self.assertFalse(r['hard_regional_constraints_added']);self.assertEqual(self.context['workload_budget'],budget)
        self.assertTrue(any(row=={s:1 for s,z,o,w in choices.values()} and bounds[1]==55 for row,bounds in zip(m.rows,m.bounds)))
    def test_credits_parent_and_regions_not_summed(self):
        old=read(ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/BALANCED-r1-result.json')['construction']['block']
        entries,_=pool(self.context,self.strategy['focus'],True);r=review(old,self.context,entries,intent(self.input,self.context))
        self.assertEqual(r['broad_workload'],base.count_groups(old['weeks'][0]['workouts']))
        self.assertEqual(r['regions']['front_delts']['direct_sets'],2)
        self.assertEqual(r['regions']['front_delts']['supporting_sets'],8)
        self.assertTrue(r['parent_region_volumes_must_not_be_summed']);self.assertFalse(r['credits_are_biological_measurements'])
    def test_omission_is_unresolved_not_fabricated_adequacy(self):
        old=read(ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/BALANCED-r1-result.json')['construction']['block']
        entries,_=pool(self.context,self.strategy['focus'],True);r=review(old,self.context,entries,intent(self.input,self.context))
        rear=next(x for x in r['omissions'] if x['region']=='rear_delts')
        self.assertEqual(rear['classification'],'unresolved_coaching_concern');self.assertTrue(rear['available_direct_alternatives'])
    def test_named_model_identity_ignores_index_permutation(self):
        a=base.Model();a.var(('x',),cost=2);a.var(('y',),hi=3);a.add({0:1,1:2},hi=4)
        b=base.Model();b.var(('y',),hi=3);b.var(('x',),cost=2);b.add({1:1,0:2},hi=4)
        self.assertEqual(named_model(a,a.cost)['sha256'],named_model(b,b.cost)['sha256'])
        b.bounds[0]=(b.bounds[0][0],5);self.assertNotEqual(named_model(a,a.cost)['sha256'],named_model(b,b.cost)['sha256'])
    def test_regional_placement_and_explicit_core_priority_exception(self):
        ctx=deepcopy(self.context);ctx['profile']['specific_focus']='Side delts';c=intent(self.input,ctx)
        self.assertLess(order_key(enrich(BY_KEY['cable_lateral_raise']),ctx,c),order_key(enrich(BY_KEY['barbell_bench']),ctx,c))
        i=deepcopy(self.input);i['profile']['specific_focus']='Core'
        ctx=self.module.constraints(base.Request('hypertrophy',i));c=intent(i,ctx)
        self.assertLess(order_key(enrich(BY_KEY['cable_crunch']),ctx,c),order_key(enrich(BY_KEY['barbell_bench']),ctx,c))
    def test_preparation_replacement_preserves_hard_time_bound(self):
        entries,_=pool(self.context,self.strategy['focus'],True)
        m,choices,obj,_=frozen.build(self.context,entries,self.strategy,preparation='conservative')
        old=list(m.bounds);ordered_preparation(m,choices,self.context,entries,intent(self.input,self.context))
        self.assertEqual(m.bounds[:len(old)],old)
        self.assertTrue(any(n[0]=='stage7b_warmup_needed' for n in m.names))
    def test_unchanged_validator_rejects_unsupported_numeric_load(self):
        old=read(ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/BALANCED-r1-result.json')['construction'];raw=deepcopy(old['raw'])
        for s in raw['workouts'].values():
            for e in s['exercises']:
                for t in e['sets']:
                    if t['set_type']=='working':t['load_kg']=100
        result=frozen.assess(raw,self.context,self.strategy,old_candidates(self.context),old['purposes'],old['roadmap'])
        self.assertNotEqual(result['status'],'awaiting_qualitative_review')
    def test_missing_logs_hold_before_constructor(self):
        from experiments.stage6e2.schedule import plan,frozen_contract
        i=deepcopy(self.input);i['previous_programme']=read(ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/BALANCED-r1-result.json')['construction']['block']
        with self.assertRaisesRegex(ValueError,'missing logs'):plan(i,frozen_contract(i))

if __name__=='__main__':unittest.main(verbosity=2)
