"""Adversarial OFFLINE checks: existing validators, no solver self-certification."""
from contextlib import ExitStack
from copy import deepcopy
import json
from pathlib import Path
import random
import sys
import tarfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from scripts.evaluate_coaching_lifecycle import cases
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates,enrich
from coaching.disciplines.hypertrophy_programming import materialise
from coaching.disciplines.hypertrophy_allocation import from_raw
from exercise_catalogue import BY_KEY
from resistance_policy import credits,count_groups,GROUPS
from resistance_structure import session_seconds
from experiments.stage6c.optimizer import optimise,Model,build,catalogue_audit,warmup_reservation
from experiments.stage6c.roadmap import make_roadmap,semantic_findings,frozen_contract,attach_explanation,validate_criteria,criteria
from experiments.stage6c.bounded_search import search


class PrototypeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guards=ExitStack()
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):
            cls.guards.enter_context(patch(target,side_effect=AssertionError('Stage6C offline only')))
        cls.input=deepcopy(cases(1,['H01'])[0]['input']);cls.result=optimise(cls.input,seconds=20,nodes=100)
        assert cls.result['status']=='feasible_found',cls.result
        cls.module=default_registry().resolve('hypertrophy');cls.request=Request('hypertrophy',cls.input);cls.ctx=cls.module.constraints(cls.request)
    @classmethod
    def tearDownClass(cls):cls.guards.close()

    def test_full_independent_validation_and_warmups(self):
        r=self.result;self.assertEqual(r['independent_deterministic_validation'],'passed');self.assertFalse(r['accepted'])
        self.assertEqual(r['qualitative_critique'],'not performed; required before any acceptance')
        self.module.validate_block(self.request,r['roadmap'],self.ctx,deepcopy(r['block']))
        for session in r['block']['weeks'][0]['workouts']:
            self.assertLessEqual(session_seconds(session),self.input['profile']['session_minutes']*60)
        self.assertTrue(any(w['actual_ramp_sets'] for w in r['warmup_plan'].values()))
        for values in r['warmup_plan'].values():self.assertLessEqual(values['actual_ramp_sets'],values['reserved_ramp_sets'])

    def test_all_exercise_roles_constructed_valid_and_unknown_kg(self):
        pool={e['key']:e for e in candidates(self.ctx)}
        for session in self.result['raw']['workouts'].values():
            for e in session['exercises']:
                self.assertIn(e['role'],pool[e['exercise_key']]['role_options'])
                self.assertTrue(all(t['load_kg'] is None for t in e['sets']))

    def test_unknown_load_isolation_reserves_rehearsal_without_universal_warmup_count(self):
        p=self.input['profile']
        self.assertEqual(warmup_reservation(enrich(BY_KEY['leg_extension']),p),1)
        self.assertEqual(warmup_reservation(enrich(BY_KEY['barbell_bench']),p),2)
        self.assertEqual(warmup_reservation(enrich(BY_KEY['leg_extension']),{**p,'experience':'intermediate'},{'leg_extension'}),0)

    def test_integer_overlap_never_double_counts_and_warmups_excluded(self):
        rng=random.Random(601)
        for _ in range(100):
            key=rng.choice(sorted(BY_KEY));n=rng.randint(1,20)
            counts=count_groups([{'exercises':[{'exercise_key':key,'kind':'resistance','targets':[{'repeat':n,'set_type':'working'},{'repeat':5,'set_type':'warmup'}]}]}])
            for group,factor in credits(key).items():
                self.assertIn(factor,(0,.5,1));self.assertEqual(counts[group]['equivalent_sets']*10,n*int(factor*10))

    def test_independent_validator_rejects_mutated_doses_time_load_and_role(self):
        for mutation in ('ceilings','core','time','load','role'):
            raw=deepcopy(self.result['raw']);active=[s for s in raw['workouts'].values() if s['exercises']];e=active[0]['exercises'][0]
            if mutation=='ceilings':
                for s in active:
                    for x in s['exercises']:
                        for t in x['sets']:
                            if t['set_type']=='working':t['repeat']=28
            if mutation=='core':
                for s in active:s['exercises']=[x for x in s['exercises'] if credits(x['exercise_key'])['core']!=1]
            if mutation=='time':e['sets'][-1]['rest_seconds']=3600
            if mutation=='load':e['sets'][-1]['load_kg']=1999
            if mutation=='role':e['role']='invented_role'
            raw['allocation']=from_raw(raw['workouts'])
            with self.subTest(mutation=mutation),self.assertRaises(ValueError):
                b=materialise(raw,self.request,self.result['roadmap'],self.ctx)
                self.module.validate_block(self.request,self.result['roadmap'],self.ctx,b)

    def test_frozen_original_and_stage6b_failures_remain_rejected(self):
        for archive,prefix in (
            ('stage6-live-2026-12-10/exact-live-attempts-and-approval.tar.gz','live-20261210T044017001634/H06-r01/'),
            ('stage6b-live-2026-12-10/exact-approved-live-attempt-and-ledger.tar.gz','live-20261210T180526454948/H06-r01/')):
            with tarfile.open(ROOT/'docs/fixtures'/archive) as tar:a=json.load(tar.extractfile(prefix+'attempts.json'))['attempts']
            ctx=deepcopy(cases(1,['H06'])[0]['input']);req=Request('hypertrophy',ctx);constraints=self.module.constraints(req)
            with self.subTest(archive=archive),self.assertRaises(ValueError):
                b=materialise(json.loads(a[-1]['raw_output']),req,json.loads(a[0]['raw_output']),constraints)
                self.module.validate_block(req,json.loads(a[0]['raw_output']),constraints,b)

    def test_pain_and_missing_information_never_call_solver(self):
        for case in ('H12',):
            with patch.object(Model,'solve',side_effect=AssertionError('Must not solve before readiness')):
                r=optimise(cases(1,[case])[0]['input']);self.assertEqual(r['status'],'essential_information_missing')
        ctx=deepcopy(self.input);ctx['profile']['available_days']=[]
        with patch.object(Model,'solve',side_effect=AssertionError('Must not solve before readiness')):
            self.assertEqual(optimise(ctx)['status'],'essential_information_missing')

    def test_incomplete_actuals_keep_existing_without_solver(self):
        ctx=cases(1,['HOLD_NO_ACTUALS'])[0]['input']
        with patch.object(Model,'solve',side_effect=AssertionError('Incomplete logs do not earn a new programme')):
            self.assertEqual(optimise(ctx)['status'],'maintain_existing')

    def test_timeout_is_not_infeasibility(self):
        empty=SimpleNamespace(status=1,x=None,message='synthetic node/time exhaustion',mip_gap=None)
        with patch.object(Model,'solve',return_value=empty):
            r=optimise(self.input);self.assertEqual(r['status'],'search_exhausted');self.assertNotIn('raw',r)

    def test_bounded_oracle_agrees_with_milp_and_proves_only_its_domain(self):
        rng=random.Random(606)
        for i in range(12):
            m=Model();x=m.var(('variant1',),hi=4);y=m.var(('variant2',),hi=4)
            required=rng.randint(1,12);m.add({x:2,y:1},lo=required,hi=10);cost=[2,3]
            exact=search(m,cost);solved=m.solve(cost,3,100)
            got=m.exact_incumbent(solved)
            if exact['status']=='infeasible_under_model':self.assertEqual(solved.status,2)
            else:self.assertEqual(sum(c*v for c,v in zip(cost,got)),exact['objective'])
        self.assertEqual(search(m,cost,maximum_nodes=0)['status'],'search_exhausted')

    def test_canonical_candidate_order_produces_identical_model_and_programme(self):
        pool=candidates(self.ctx);reversed_pool=list(reversed(pool));captured=[]
        original=Model.solve
        def record(m,objective,seconds,nodes):
            captured.append((m.names,m.rows,m.bounds,objective))
            return SimpleNamespace(status=1,x=None,message='synthetic bounded stop',mip_gap=None)
        with patch.object(Model,'solve',record):
            optimise(self.input,candidate_order=pool);optimise(self.input,candidate_order=reversed_pool)
        self.assertEqual(captured[0],captured[1])
        m=Model();m.var('x',hi=4);m.var('y',hi=4);m.add({0:2,1:1},lo=3)
        self.assertEqual(m.exact_incumbent(original(m,[2,3],3,100)),m.exact_incumbent(original(m,[2,3],3,100)))

    def test_detects_coverage_distinct_dedup_collision_without_changing_catalogue(self):
        a=enrich(BY_KEY['cable_fly']);b=deepcopy(a);b.update(key='synthetic_other_coverage',primary=['rear_delts'],supporting=[])
        with patch('experiments.stage6c.optimizer.available',return_value=[a,b]),patch('experiments.stage6c.optimizer.enrich',side_effect=deepcopy),patch('experiments.stage6c.optimizer.candidates',return_value=[a]):
            result=catalogue_audit(self.ctx)
        self.assertEqual(len(result['coverage_collisions']),1);self.assertFalse(result['coverage_collisions'][0][1]['retained'])

    def test_structured_roadmap_and_historical_semantic_contradiction(self):
        self.assertFalse(semantic_findings(self.result['roadmap']))
        changed=deepcopy(self.result['roadmap']);changed['phases'][0]['horizon_weeks']=2
        changed['phases'][0]['exit_criteria']=['Record performance over four weeks and perform a 1RM test.']
        self.assertEqual({r['issue'] for r in semantic_findings(changed)},{'observation_window_exceeds_horizon','unjustified_maximal_testing'})
        structured=criteria(self.ctx);structured.update(horizon_weeks=2,evidence_window_days=28)
        with self.assertRaises(ValueError):validate_criteria(structured)
        structured=criteria(self.ctx);structured['requires_maximal_test']=True
        with self.assertRaises(ValueError):validate_criteria(structured)

    def test_native_memory_measurement_reports_positive_peak(self):
        from experiments.stage6c.evaluate import peak_rss
        self.assertGreater(peak_rss(),0)

    def test_ai_annotation_cannot_override_frozen_prescription(self):
        b=self.result['block'];r=self.result['roadmap'];token=frozen_contract(b,r)
        self.assertFalse(attach_explanation(b,r,token,{'explanation':'Review actual response before changes.'})['accepted'])
        with self.assertRaises(ValueError):attach_explanation(b,r,token,{'sets':7})
        changed=deepcopy(b);changed['weeks'][0]['workouts'][0]['exercises'][0]['targets'][-1]['repeat']+=1
        with self.assertRaises(ValueError):attach_explanation(changed,r,token,{'explanation':'Override dosage.'})

    def test_persistent_anchors_cannot_be_renewed_by_optimiser(self):
        ctx=deepcopy(self.input);old=deepcopy(self.result['block']);old['coaching_metadata']={'engine_version':4,'profile':deepcopy(ctx['profile'])}
        old['strategy']['workload_budget']['anchor_groups']={g:3 for g in GROUPS}
        ctx['previous_programme']=old;ctx['_new_programme_requested']=True
        before=deepcopy(ctx)
        with patch.object(Model,'solve',return_value=SimpleNamespace(status=2,x=None,message='synthetic contradictory bounds',mip_gap=None)):
            r=optimise(ctx)
        self.assertEqual(ctx,before)
        for spec in r['budget']['groups'].values():self.assertLessEqual(spec['max_sets'],3)


if __name__=='__main__':unittest.main()
