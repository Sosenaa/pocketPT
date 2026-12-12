"""Objective feasibility, conservative references and evidence-bound mock review."""
from copy import deepcopy
from contextlib import ExitStack
from types import SimpleNamespace
from unittest.mock import patch
import unittest
from .evidence import ROOT,OUT,OLD,read,verify
from .engine import build
from .demand import observe
from .comparison import bundle,validate,token
from experiments.stage6e2.schedule import plan

class SelectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g=ExitStack()
        def forbidden(*a,**k):raise AssertionError('No transport,DB or solve in targeted tests')
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.getaddrinfo','sqlite3.connect','experiments.stage6c.optimizer.Model.solve'):cls.g.enter_context(patch(n,side_effect=forbidden))
        cls.old=read(OLD/'runs/LOW_BALANCED-r1-D.json');cls.record=deepcopy(cls.old);cls.record['kind']='R'
        cls.comp=cls.old['compiled'];cls.ctx=plan(cls.old['input'],cls.comp['schedule'])['domain'].context
        cls.ref=observe(read(OLD/'runs/LOW_BALANCED-r1-A.json')['result']['construction']['block'],cls.ctx)
    @classmethod
    def tearDownClass(cls):cls.g.close()
    def decision(self,records,kind='no_clear_preference'):
        b=bundle(records)
        return {'version':1,'bundle_fingerprint':b['fingerprint'],'decision':kind,'preferred':None,'evidence':[],'concerns':[],'questions':[],'interpretation':'no_clear_dominance'}
    def test_old_source_history_and_journals_preserved(self):self.assertEqual(len(verify()['journals']),2)
    def test_demand_union_does_not_double_count_systemic_and_lumbar(self):
        r=observe(self.old['result']['construction']['block'],self.ctx)
        self.assertEqual(r['weekly']['deadlift_sets'],6);self.assertEqual(r['weekly']['higher_union_sets'],6)
        self.assertEqual(r['weekly']['higher_lumbar_sets'],6);self.assertEqual(r['weekly']['higher_systemic_sets'],6)
        self.assertIsNone(r['ratio']);self.assertFalse(r['physiological_fatigue_measured'])
    def test_soft_relative_preference_preserves_a_more_demanding_feasible_incumbent(self):
        args=build(self.old['input'],self.comp['compiled']['raw_strategy_v2'],'T',55,self.ref)
        m,choices,obj=args[:3];old=self.old['result']['construction'];a=old['attempts'][-1]
        named={token(n):v for n,v in zip(a['variable_names'],a['values'])};values=[named.get(token(n),0) for n in m.names]
        extra=args[-1];self.assertEqual(self.ref['weekly']['higher_union_sets'],2)
        values[extra['variable']]=6-self.ref['weekly']['higher_union_sets']
        self.assertIsNotNone(m.exact_incumbent(SimpleNamespace(x=values)))
        self.assertEqual(obj[extra['variable']],600);self.assertFalse(extra['hard_limit'])
        self.assertEqual(args[-2]['terms'][0]['weight'],600)
    def test_zero_reference_does_not_remove_deadlift_choice(self):
        ref=deepcopy(self.ref);ref['weekly']['higher_union_sets']=0
        args=build(self.old['input'],self.comp['compiled']['raw_strategy_v2'],'T',55,ref)
        self.assertTrue(any(k=='deadlift' for d,k,n in args[1]));self.assertEqual(args[-1]['reference_higher_union_sets'],0)
    def test_k_and_r_have_same_independent_budget_and_candidate_pool(self):
        a=build(self.old['input'],self.comp['compiled']['raw_strategy_v2'],'K',55,None)
        b=build(self.old['input'],self.comp['compiled']['raw_strategy_v2'],'R',55,None)
        self.assertEqual(a[4]['workload_budget'],b[4]['workload_budget']);self.assertEqual(a[7],b[7])
    def test_no_new_rep_rest_or_effort_domain(self):
        args=build(self.old['input'],self.comp['compiled']['raw_strategy_v2'],'T',55,self.ref)
        for s,z,o,w in args[1].values():self.assertIn(o,[(6,10,120,2),(10,15,75,2)])
    def test_compound_and_ordinary_seated_paths_stay_blocked(self):
        args=build(self.old['input'],self.comp['compiled']['raw_strategy_v2'],'K',55,None)
        self.assertIn('close_grip_push_up',args[7]['incompatible_paths']);self.assertIn('seated_leg_curl',args[7]['incompatible_paths'])
    def test_preference_is_not_acceptance(self):
        rs=[self.record];d=self.decision(rs,'prefer');b=bundle(rs)
        d.update(preferred='R',interpretation='authored_tradeoff_for_review',evidence=[{'candidate':'R','path':['demand','weekly','working_sets'],'value':b['facts']['R']['demand']['weekly']['working_sets']}])
        before=token(rs);out=validate(rs,d)
        self.assertEqual(token(rs),before);self.assertFalse(out['accepted']);self.assertIsNone(out['publication']);self.assertTrue(out['mock_or_authored'])
    def test_forged_valid_flag_cannot_authorise_invalid_raw(self):
        r=deepcopy(self.record);c=r['result']['construction'];c['independent_valid']=True
        c['raw']['workouts']['Monday']['exercises'][0]['role']='made_up_role'
        rs=[r];d=self.decision(rs,'prefer');d.update(preferred='R',evidence=[{'candidate':'R','path':['independent_revalidation_status'],'value':'independently_invalid'}])
        self.assertFalse(bundle(rs)['valid']['R'])
        with self.assertRaises(ValueError):validate(rs,d)
    def test_changed_materialised_block_not_preferred_even_if_raw_valid(self):
        r=deepcopy(self.record);r['result']['construction']['block']['weeks'][0]['workouts'][0]['exercises'][0]['name']='Invented'
        self.assertFalse(bundle([r])['valid']['R'])
    def test_invented_measured_fatigue_fact_rejected(self):
        rs=[self.record];d=self.decision(rs);d['evidence']=[{'candidate':'R','path':['demand','measured_fatigue'],'value':8}]
        with self.assertRaises(ValueError):validate(rs,d)
    def test_stale_fact_value_rejected(self):
        rs=[self.record];d=self.decision(rs);d['evidence']=[{'candidate':'R','path':['demand','weekly','working_sets'],'value':999}]
        with self.assertRaises(ValueError):validate(rs,d)
    def test_no_clear_preference_is_legitimate(self):self.assertIsNone(validate([self.record],self.decision([self.record]))['preferred_for_review'])
    def test_all_candidates_can_require_reconsideration(self):
        rs=[self.record];d=self.decision(rs,'all_require_reconsideration');d['interpretation']='all_need_reconsideration'
        d['concerns']=[{'candidate':'R','class':'material_coaching_concern','day':'Tuesday','exercise_key':'deadlift','fact_path':['demand','weekly','deadlift_sets'],'value':6}]
        self.assertFalse(validate(rs,d)['accepted'])
    def test_day_exercise_pair_is_verified_not_just_global_membership(self):
        rs=[self.record];d=self.decision(rs);d['concerns']=[{'candidate':'R','class':'context_dependent_opportunity','day':'Monday','exercise_key':'deadlift','fact_path':['demand','weekly','deadlift_sets'],'value':6}]
        with self.assertRaises(ValueError):validate(rs,d)
    def test_information_request_uses_actual_missing_fields(self):
        rs=[self.record];d=self.decision(rs,'needs_information');d.update(interpretation='missing_information',questions=[{'input_path':['recent_results'],'question':'What comparable results have you recorded recently?'}])
        self.assertIsNone(validate(rs,d)['preferred_for_review'])
        d['questions'][0]['input_path']=['profile','available_days']
        with self.assertRaises(ValueError):validate(rs,d)
    def test_unknown_fields_cannot_smuggle_approval_or_athlete_facts(self):
        rs=[self.record];d=self.decision(rs);d['measured_fatigue']=8
        with self.assertRaises(ValueError):validate(rs,d)
    def test_distinct_contexts_or_strategies_not_silently_compared(self):
        r=deepcopy(self.record);r['kind']='K';r['input']['profile']['session_minutes']=45
        with self.assertRaises(ValueError):bundle([self.record,r])
    def test_stale_bundle_token_rejected(self):
        rs=[self.record];d=self.decision(rs);d['bundle_fingerprint']='wrong'
        with self.assertRaises(ValueError):validate(rs,d)

if __name__=='__main__':unittest.main(verbosity=2)
