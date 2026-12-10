"""Offline invariants; programme-quality regressions use retained complete runs."""
from contextlib import ExitStack
from copy import deepcopy
import json
from pathlib import Path
import random
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6c1.focus import parse_focus,regional_findings
from experiments.stage6c1.strategy import validate_strategy,default_strategy,structures
from experiments.stage6c1.suitability import suitability,reduce_candidates
from experiments.stage6c1.optimizer import optimise,build
from experiments.stage6c1.solver import solve
from experiments.stage6c.optimizer import Model
from experiments.stage6c.bounded_search import search
from experiments.stage6c.evaluate import scenarios
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import enrich,candidates
from exercise_catalogue import BY_KEY


class RefinementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guards=ExitStack()
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):
            cls.guards.enter_context(patch(target,side_effect=AssertionError('OFFLINE ONLY')))
        cls.inputs={r['case']:r for r in scenarios()};cls.input=deepcopy(cls.inputs['H02']['input'])
        cls.module=default_registry().resolve('hypertrophy');cls.ctx=cls.module.constraints(Request('hypertrophy',cls.input))

    @classmethod
    def tearDownClass(cls):cls.guards.close()

    def test_canonical_aliases_and_legacy_groups(self):
        for region,terms in {'side_delts':['Side delts','lateral deltoids','medial shoulders'],
            'rear_delts':['Rear delts','posterior deltoids'],'front_delts':['front delts','anterior deltoids'],
            'lats':['lats','latissimus dorsi'],'upper_back':['upper back']}.items():
            for term in terms:
                with self.subTest(term=term):self.assertEqual(parse_focus(term)['regions'],[region])
        self.assertEqual(parse_focus('Chest and Back')['broad_groups'],['back','chest'])
        self.assertEqual(parse_focus('Arms and legs')['groups'],['biceps','hamstrings','quads','triceps'])
        self.assertEqual(parse_focus('Hamstrings while maintaining chest')['groups'],['hamstrings'])
        self.assertEqual(parse_focus('Side delts')['broad_groups'],[])

    def test_unsupported_precision_requires_clarification(self):
        ctx=deepcopy(self.input);ctx['profile']['specific_focus']='inner chest'
        with patch('experiments.stage6c1.optimizer.solve',side_effect=AssertionError('No solve')):
            self.assertEqual(optimise(ctx)['status'],'focus_clarification_required')

    def test_strategies_cannot_override_hard_prescriptions(self):
        for key in ('sets','target_sets','budget','load_kg','rest_seconds','accepted','model'):
            with self.subTest(key=key),self.assertRaises(ValueError):validate_strategy({'version':1,key:99},self.ctx)
        for rank in (4,-4,True,1.5):
            with self.assertRaises(ValueError):validate_strategy({'version':1,'exercise_rankings':{'barbell_bench':rank}},self.ctx)
        with self.assertRaises(ValueError):validate_strategy({'version':1,'exercise_rankings':{'not_a_real_id':1}},self.ctx)

    def test_single_exercise_purpose_is_explicit_and_bounded(self):
        with self.assertRaises(ValueError):validate_strategy({'version':1,'single_exercise_justifications':{'Monday':'why'}},self.ctx)
        s=validate_strategy({'version':1,'single_exercise_justifications':{'Monday':'Athlete requests a short focused practice appointment.'}},self.ctx)
        self.assertIn('Monday',s['single_exercise_justifications'])

    def test_all_structure_types_remain_available_including_restricted(self):
        library=structures(self.ctx['profile']['available_days'])
        self.assertEqual({s['kind'] for s in library},{'full_body','upper_lower','push_pull_legs','priority_hybrid','restricted_time'})
        strategy=validate_strategy({'version':1,'session_structures':['restricted_time']},self.ctx)
        entries,reduction=reduce_candidates(candidates(self.ctx),self.ctx,strategy['canonical_focus']);strategy['ranking_data']=reduction['rankings']
        m,choices,parts,obj,info=build(self.ctx,entries,strategy)
        self.assertEqual([t['kind'] for t in info['templates']],['restricted_time'])

    def test_bodyweight_and_band_are_contextual_not_banned(self):
        e=enrich(BY_KEY['bodyweight_squat']);band=enrich(BY_KEY['band_pulldown']);focus=parse_focus('quads')
        self.assertGreater(suitability(e,self.ctx,focus)['cost'],0)
        preferred=deepcopy(self.ctx);preferred['exercise_preferences']={'prefer':[e['key']]}
        self.assertLess(suitability(e,preferred,focus)['cost'],0)
        home=deepcopy(self.ctx);home['body_details']['trainingEnvironment']='home'
        self.assertEqual(suitability(e,home,focus)['cost'],0)
        self.assertEqual(suitability(band,home,focus)['cost'],0)

    def test_candidate_reduction_preserves_preferences_and_coverage(self):
        entries=candidates(self.ctx);focus=parse_focus('chest')
        reduced,data=reduce_candidates(entries,self.ctx,focus)
        signature=lambda e:(e['pattern'],tuple(e['primary']),tuple(e['supporting']),tuple(e['role_options']))
        self.assertEqual({signature(e) for e in entries},{signature(e) for e in reduced})
        self.assertFalse(set(data['modelled_keys'])-set(data['eligible_keys']))

    def test_regional_validation_checks_emphasis_not_hash(self):
        def block(key,n):return {'weeks':[{'workouts':[{'day_name':'Monday','exercises':[{'exercise_key':key,'targets':[{'repeat':n,'set_type':'working'}]}]}]}]}
        b=block('lateral_raise',4)
        self.assertFalse(regional_findings(b,parse_focus('side delts'))['regional_emphasis_conflicts'])
        self.assertTrue(regional_findings(b,parse_focus('rear delts'))['regional_emphasis_conflicts'])

    def test_unknown_engine_and_uninstalled_cp_never_fallback(self):
        m=Model();m.var('x')
        with self.assertRaises(ValueError):solve(m,[1],1,1,engine='automatic')
        with patch('experiments.stage6c1.solver.CP_TARGET',ROOT/'nonexistent-stage6c1-solver'),self.assertRaises(RuntimeError):solve(m,[1],1,1,engine='cpsat')

    def test_cp_requires_integer_constraints(self):
        m=Model();m.var('x',hi=3);m.add({0:.25},lo=1)
        with self.assertRaises(ValueError):solve(m,[1],1,100,engine='cpsat')

    def test_both_solvers_agree_with_tiny_exact_oracle(self):
        rng=random.Random(6101)
        for _ in range(8):
            m=Model();m.var('x',hi=4);m.var('y',hi=4);m.add({0:2,1:1},lo=rng.randint(1,12),hi=10)
            obj=[2,3];oracle=search(m,obj)
            for engine in ('highs','cpsat'):
                got=solve(m,obj,2,100,engine=engine,preferred=lambda v:True)
                if oracle['status']=='infeasible_under_model':self.assertEqual(got.status,2)
                else:
                    values=m.exact_incumbent(got);self.assertIsNotNone(values);self.assertEqual(sum(c*n for c,n in zip(obj,values)),oracle['objective'])

    def test_cp_hint_and_callback_are_recorded(self):
        m=Model();m.var('x',hi=4);m.add({0:1},lo=2)
        got=solve(m,[1],1,100,engine='cpsat',hint=[3],preferred=lambda v:v[0]<=3)
        self.assertTrue(got.telemetry['hint_used']);self.assertIsNotNone(got.telemetry['time_to_first_feasible_exact'])
        self.assertIsNotNone(got.telemetry['time_to_preferred_quality_exact'])

    def test_no_evidence_no_solver_and_readiness_hold(self):
        for name in ('H12','HOLD_NO_ACTUALS'):
            with patch('experiments.stage6c1.optimizer.solve',side_effect=AssertionError('No solve')):
                self.assertFalse(optimise(self.inputs[name]['input'])['solver_called'])
        ctx=deepcopy(self.input);ctx['profile']['available_days']=[]
        with patch('experiments.stage6c1.optimizer.solve',side_effect=AssertionError('No solve')):self.assertFalse(optimise(ctx)['solver_called'])

    def test_unresolved_symptom_never_reaches_solver(self):
        ctx=deepcopy(self.input);ctx['profile']['limitations']='New unexplained shoulder pain'
        with patch('experiments.stage6c1.optimizer.solve',side_effect=AssertionError('No solve')):
            self.assertEqual(optimise(ctx)['status'],'readiness_review_required')

    def test_twenty_percent_tolerance_applied_once_to_smallest_limit(self):
        ctx=deepcopy(self.ctx);ctx['session_time_limits']={'Monday':20};strategy=default_strategy(ctx)
        entries,reduction=reduce_candidates(candidates(ctx),ctx,strategy['canonical_focus']);strategy['ranking_data']=reduction['rankings']
        strict=build(ctx,entries,strategy)[0];broad=build(ctx,entries,strategy,use_tolerance=True)[0]
        changed=[(x,y) for x,y in zip(strict.bounds,broad.bounds) if x!=y]
        self.assertEqual(len(changed),len(ctx['profile']['available_days']))
        self.assertIn(((-float('inf'),1200),(-float('inf'),1440)),changed)
        self.assertEqual(ctx['profile']['session_minutes'],self.ctx['profile']['session_minutes'])

    def test_shared_preparation_preserves_work_rest_coefficients(self):
        strategy=default_strategy(self.ctx);entries,reduction=reduce_candidates(candidates(self.ctx),self.ctx,strategy['canonical_focus']);strategy['ranking_data']=reduction['rankings']
        strict,choices,*_=build(self.ctx,entries,strategy);broader,_,*_=build(self.ctx,entries,strategy,shared_preparation=True)
        from experiments.stage6c.optimizer import build as frozen_build
        protected=frozen_build(self.ctx,entries)[0]
        # New preparation rows precede new template rows. Only the original
        # protected row prefix shares indices; do not compare unrelated rows.
        self.assertEqual(protected.bounds,broader.bounds[:len(protected.bounds)])
        for day in self.ctx['profile']['available_days']:
            index=next(i for i,row in enumerate(strict.rows) if row.get(next(j for j,n in enumerate(strict.names) if n==('active',day)))==240)
            for (d,k,o),(sets,z,opt,w) in choices.items():
                if d==day:self.assertEqual(strict.rows[index][sets],broader.rows[index][sets])

    def test_timeout_not_infeasible(self):
        fake=SimpleNamespace(status=1,x=None,message='synthetic exhaustion',mip_gap=None,telemetry={})
        with patch('experiments.stage6c1.optimizer.solve',return_value=fake):self.assertEqual(optimise(self.input)['status'],'search_exhausted')
        fake.status=2
        with patch('experiments.stage6c1.optimizer.solve',return_value=fake):self.assertEqual(optimise(self.input)['status'],'infeasible_under_model')

    def test_inputs_are_not_mutated(self):
        original=deepcopy(self.input)
        fake=SimpleNamespace(status=1,x=None,message='synthetic exhaustion',mip_gap=None,telemetry={})
        with patch('experiments.stage6c1.optimizer.solve',return_value=fake):optimise(self.input)
        self.assertEqual(self.input,original)

    def test_protected_stage6c_sources_unchanged(self):
        import hashlib
        frozen=json.loads((ROOT/'docs/fixtures/stage6c/summary.json').read_text(encoding='utf-8'))
        for path,digest in frozen['canonical_lf_source_sha256'].items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_text(encoding='utf-8').encode()).hexdigest(),digest,path)


if __name__=='__main__':unittest.main()
