"""Mocked orchestration/adversarial controls; no paid clients or publication."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from copy import deepcopy
import json
from pathlib import Path
import sys
import tarfile
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from coaching.adapters.provider import MockProvider
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from experiments.stage6c2.strategy import default,validate
from experiments.stage6d.provider import StrategyAdapter,ReservationLedger,prepare,request_options,wire,decode,MODEL
from experiments.stage6d.contracts import SandboxError,parse,fingerprint
from experiments.stage6d.pipeline import Sandbox,verify_baseline
from experiments.stage6d.fixtures import strategy_provider,critique_provider,APPROVE,REVISE
from experiments.stage6d.critique import CritiqueAdapter,make_task
from experiments.stage6d.explanations import explain
from experiments.stage6d.cases import cases,execute


def cached():
    p=ROOT/'.training-evaluation/stage6d-first-probes/BALANCED/result.json'
    if p.exists():return json.loads(p.read_text(encoding='utf-8'))['attempts'][0]['construction']
    with tarfile.open(ROOT/'docs/fixtures/stage6d/early-probes.tar.gz') as t:return json.load(t.extractfile('stage6d-first-probes/BALANCED/result.json'))['attempts'][0]['construction']


class SandboxTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guards=ExitStack()
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):cls.guards.enter_context(patch(target,side_effect=AssertionError('Stage6D mock-only test')))
        cls.rows={r['case']:r for r in cases()};cls.input=deepcopy(cls.rows['BALANCED']['context']);cls.module=default_registry().resolve('hypertrophy');cls.ctx=cls.module.constraints(Request('hypertrophy',cls.input));cls.pool=candidates(cls.ctx);cls.valid=default(cls.ctx,cls.pool);cls.fixture=wire(cls.valid)
    @classmethod
    def tearDownClass(cls):cls.guards.close()

    def ctor(self,context,**kw):
        value=deepcopy(cached());value['strategy']=validate(kw['strategy_input'],self.ctx,self.pool);return value

    def test_frozen_constructor_and_evidence_remain_exact(self):self.assertEqual(verify_baseline()['base_commit'],'e366e3b')
    def test_only_mock_provider_can_be_injected(self):
        with self.assertRaises(SandboxError):StrategyAdapter(object())
        with self.assertRaises(SandboxError):CritiqueAdapter(object())
    def test_schema_wire_roundtrip_preserves_strategy_semantics(self):
        task=prepare(self.ctx,self.pool);parsed=parse(self.fixture,task.schema);normal,raw=decode(parsed,self.ctx,self.pool);self.assertEqual(normal,self.valid)
        self.assertNotIn('focus',raw);self.assertNotIn('authority',raw)
    def test_every_object_in_schema_is_closed_and_required(self):
        def visit(s):
            if s['type']=='object':
                self.assertFalse(s['additionalProperties']);self.assertEqual(set(s['required']),set(s['properties']))
                for c in s['properties'].values():visit(c)
            elif s['type']=='array':visit(s['items'])
        visit(prepare(self.ctx,self.pool).schema)
    def test_duplicate_json_and_duplicate_days_rejected(self):
        schema=prepare(self.ctx,self.pool).schema
        with self.assertRaises(SandboxError):parse('{"version":2,"version":2}',schema)
        record=deepcopy(self.fixture);record['session_purposes'].append(deepcopy(record['session_purposes'][0]))
        with self.assertRaises(SandboxError):decode(parse(record,schema),self.ctx,self.pool)
    def test_numeric_time_model_and_acceptance_overrides_rejected(self):
        for key in ('sets','load_kg','time','budget','model','accepted'):
            record={**deepcopy(self.fixture),key:True}
            with self.subTest(key=key),self.assertRaises(SandboxError):parse(record,prepare(self.ctx,self.pool).schema)
    def test_ordinal_rank_is_not_boolean_or_unbounded(self):
        for rank in (True,4,-4):
            record=deepcopy(self.fixture);record['exercise_rankings']=[{'exercise_key':self.pool[0]['key'],'rank':rank}]
            with self.assertRaises(SandboxError):parse(record,prepare(self.ctx,self.pool).schema)
    def test_invalid_strategy_failure_and_raw_response_retained(self):
        adapter=StrategyAdapter(strategy_provider({**self.fixture,'sets':10}))
        with self.assertRaises(SandboxError):adapter.get(self.ctx,self.pool)
        self.assertIn('sets',adapter.records[0]['raw_response']);self.assertTrue(adapter.ledger.stopped)
        self.assertEqual(adapter.ledger.rows[0]['status'],'failed_reservation_retained')
    def test_request_sizes_and_model_are_real_prepared_kwargs(self):
        task=prepare(self.ctx,self.pool);request,sizes=request_options(task)
        self.assertEqual(request['model'],MODEL);self.assertEqual(request['max_output_tokens'],900);self.assertGreater(sizes['json_bytes'],0);self.assertIsNone(sizes['exact_billable_tokens'])
        from openai.resources.responses.responses import Responses
        import inspect
        self.assertTrue(set(request)<=set(inspect.signature(Responses.create).parameters))
    def test_full_context_reservations_bound_concurrent_requests(self):
        ledger=ReservationLedger()
        def reserve(_):
            try:return ledger.reserve()
            except SandboxError:return None
        with ThreadPoolExecutor(max_workers=8) as pool:ids=list(pool.map(reserve,range(8)))
        self.assertEqual(len([i for i in ids if i]),2);self.assertLessEqual(sum(r['reserved_nano'] for r in ledger.rows),50_000_000)
    def test_eight_serial_calls_with_valid_simulated_usage_fit_cap(self):
        ledger=ReservationLedger()
        for _ in range(8):i=ledger.reserve();ledger.settle(i,4000,900)
        self.assertEqual(sum(r['reserved_nano'] for r in ledger.rows),9_120_000)
        with self.assertRaises(SandboxError):ledger.reserve()
        self.assertTrue(all(r['actual_paid_usd']==0 for r in ledger.rows))
    def test_unreconciled_failures_and_unscoped_critique_never_release_budget(self):
        ledger=ReservationLedger();i=ledger.reserve();reserved=ledger.rows[0]['reserved_nano'];ledger.fail(i)
        self.assertEqual(ledger.rows[0]['reserved_nano'],reserved)
        with self.assertRaises(SandboxError):ledger.reserve()
        with self.assertRaises(SandboxError):ReservationLedger().reserve('critique')
        with self.assertRaises(SandboxError):ReservationLedger().reserve(model='unapproved')
    def test_bad_usage_or_double_settlement_stops(self):
        ledger=ReservationLedger();i=ledger.reserve()
        with self.assertRaises(SandboxError):ledger.settle(i,True,100)
        self.assertTrue(ledger.stopped)
    def test_invalid_reservation_identity_cannot_settle_another_request(self):
        for identity in (0,-1,True,99):
            ledger=ReservationLedger();ledger.reserve()
            with self.subTest(identity=identity),self.assertRaises(SandboxError):ledger.settle(identity,1,1)
            self.assertTrue(ledger.stopped);self.assertEqual(ledger.rows[0]['status'],'reserved')
    def test_provider_failure_has_explicit_origin_and_no_candidate(self):
        r=execute(self.rows['PROVIDER_FAILURE']);self.assertEqual(r['status'],'strategy_provider_failure');self.assertEqual(r['failure']['code'],'strategy_provider_failure');self.assertEqual(r['attempts'],[])
    def test_mock_favourable_never_accepts_or_publishes(self):
        p=Sandbox(strategy_provider(self.fixture),critique_provider(APPROVE),self.ctor);r=p.run(self.input,synthetic=True)
        self.assertEqual(r['status'],'awaiting_qualitative_review');self.assertFalse(r['accepted']);self.assertFalse(r['ready_for_acceptance']);self.assertIsNone(r['publication']);self.assertEqual(len(r['critique_records']),1)
    def test_unresolved_symptoms_and_missing_logs_skip_strategy_and_critique(self):
        for name in ('SYMPTOMS','MISSING_ACTUALS'):
            r=execute(self.rows[name]);self.assertEqual(r['strategy_records'],[]);self.assertEqual(r['critique_records'],[]);self.assertTrue(r['current_state_unchanged'])
    def test_existing_evidence_adaptation_is_proposed_without_generation(self):
        r=execute(self.rows['ADAPTATION']);self.assertEqual(r['status'],'lifecycle_proposal_awaiting_review');self.assertEqual(r['lifecycle_decision']['action'],'progress');self.assertEqual(r['strategy_records'],[]);self.assertFalse(r['accepted'])
    def test_independent_rejection_and_quality_issue_cannot_be_overridden(self):
        for name,status in [('INDEPENDENT_REJECTION','independently_invalid'),('FAVOURABLE_CANNOT_OVERRIDE','coaching_revision_required')]:
            r=execute(self.rows[name]);self.assertEqual(r['status'],status);self.assertEqual(r['critique_records'],[]);self.assertFalse(r['accepted'])
    def test_critique_cannot_change_numeric_prescription(self):
        candidate=cached();explanation=explain(self.ctx,self.valid,candidate);before=fingerprint(candidate);bad={**deepcopy(APPROVE),'sets':7}
        with self.assertRaises(SandboxError):CritiqueAdapter(critique_provider(bad)).review(self.ctx,self.valid,candidate,explanation)
        self.assertEqual(fingerprint(candidate),before)
    def test_stale_or_inconsistent_critique_is_rejected(self):
        for change in ({'prescription_fingerprint':'0'*64},{'decision':'revise'}):
            value={**deepcopy(APPROVE),**change}
            with self.assertRaises(SandboxError):CritiqueAdapter(critique_provider(value)).review(self.ctx,self.valid,cached(),{})
    def test_critique_requires_all_areas_and_cannot_hide_concerns(self):
        omitted=deepcopy(APPROVE);omitted['checks'].pop()
        hidden=deepcopy(APPROVE);hidden['checks'][0]['judgement']='concern'
        empty=deepcopy(APPROVE);empty['checks'][0]['rationale']=''
        for value in (omitted,hidden,empty):
            with self.subTest(value=value),self.assertRaises(SandboxError):CritiqueAdapter(critique_provider(value)).review(self.ctx,self.valid,cached(),{})
    def test_critique_payload_has_all_weeks_and_working_warmup_targets(self):
        c=cached();task,token=make_task(self.ctx,self.valid,c,{})
        self.assertEqual(task.payload['complete_weeks'],c['block']['weeks'])
        types={t['set_type'] for w in task.payload['complete_weeks'] for s in w['workouts'] for e in s['exercises'] for t in e['targets']}
        self.assertEqual(types,{'working','warmup'})
    def test_critique_revision_preserves_candidate_until_explicit_reoptimisation(self):
        p=Sandbox(strategy_provider(self.fixture),critique_provider(REVISE),self.ctor);r=p.run(self.input,synthetic=True)
        self.assertEqual(r['status'],'coaching_revision_required');self.assertEqual(len(r['attempts']),1);self.assertTrue(r['candidate']['independent_valid']);self.assertFalse(r['accepted'])
    def test_reoptimisation_is_bounded_and_independently_revalidated(self):
        count=[0]
        def constructor(*a,**kw):count[0]+=1;return self.ctor(*a,**kw)
        p=Sandbox(strategy_provider(self.fixture),critique_provider(REVISE),constructor);r=p.run(self.input,synthetic=True,revision_provider=strategy_provider(self.fixture))
        self.assertEqual(count[0],2);self.assertEqual(len(r['attempts']),2);self.assertEqual(r['status'],'coaching_revision_required')
    def test_explanation_is_non_mutating_and_conditional(self):
        c=cached();before=fingerprint(c);x=explain(self.ctx,self.valid,c)
        self.assertEqual(fingerprint(c),before);self.assertFalse(x['progression']['calendar_alone_advances']);self.assertIn('scaffolds',x['limitations'][0])
    def test_non_synthetic_entry_denied(self):
        with self.assertRaises(SandboxError):Sandbox(strategy_provider(self.fixture),critique_provider(APPROVE)).run(self.input)


if __name__=='__main__':unittest.main()
