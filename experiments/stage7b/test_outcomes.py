"""Controlled no-incumbent/day-contract adversaries, NOT real solver outcomes."""
from copy import deepcopy
from contextlib import ExitStack
from types import SimpleNamespace
from unittest.mock import patch
import unittest
from .evidence import ROOT,read
from .engine import construct
from experiments.stage6e1.fixtures import contexts,authored
from experiments.stage6e2.schedule import plan,frozen_contract,compile_for_plan,construct_for_plan

class ControlledOutcomeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guards=ExitStack()
        def forbidden(*a,**k):raise AssertionError('No real transport,DB or solver in controlled outcome tests')
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.getaddrinfo','sqlite3.connect','experiments.stage6c.optimizer.Model.solve'):cls.guards.enter_context(patch(n,side_effect=forbidden))
        cls.input=contexts()['BALANCED'];cls.p=plan(cls.input,frozen_contract(cls.input))
        cls.compiled=compile_for_plan(cls.p,authored(cls.p['domain'],'upper_first'))
    @classmethod
    def tearDownClass(cls):cls.guards.close()
    def no_incumbent(self,status):
        fake=SimpleNamespace(status=status,x=None,message='CONTROLLED test fixture: no incumbent',telemetry={'synthetic_solver_observation':True},mip_gap=None)
        with patch('experiments.stage7b.engine.solve',return_value=fake):
            return construct(self.input,strategy_input=self.compiled['compiled']['raw_strategy_v2'],configuration='B')
    def test_budget_exhaustion_remains_search_exhaustion_not_infeasibility(self):
        r=self.no_incumbent(1);self.assertEqual(r['status'],'search_exhausted');self.assertNotIn('block',r)
        self.assertFalse(r['accepted']);self.assertEqual(r['paid_calls'],0)
    def test_proven_finite_infeasibility_is_distinct(self):
        r=self.no_incumbent(2);self.assertEqual(r['status'],'constraint_policy_conflict');self.assertNotIn('block',r)
        self.assertEqual(r['attempts'][0]['raw_status'],2)
    def test_unknown_solver_failure_is_not_relabelled_infeasibility(self):
        r=self.no_incumbent(4);self.assertEqual(r['status'],'search_exhausted');self.assertEqual(r['attempts'][0]['raw_status'],4)
    def test_missing_committed_purpose_is_retained_as_conflict(self):
        old=read(ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/BALANCED-r1-result.json')['construction']
        c=deepcopy(old);c['strategy']=deepcopy(self.compiled['compiled']['normalized_strategy_v2']);c['purposes'].pop('Monday')
        result=construct_for_plan(self.p,self.compiled,constructor=lambda *a,**k:deepcopy(c))
        self.assertEqual(result['status'],'construction_conflict');self.assertFalse(result['accepted'])
        self.assertEqual(result['conflict']['kind'],'committed_training_days')
        self.assertEqual(result['construction'],c)

if __name__=='__main__':unittest.main(verbosity=2)
