"""Transport-free approval/accounting/provider/prescription adversarial checks."""
from contextlib import ExitStack
from copy import deepcopy
from datetime import datetime,timedelta,timezone
import json,subprocess,sys,unittest,uuid
from pathlib import Path
from unittest.mock import Mock,patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from .manifest import Manifest,approval_template,implementation,environment,preflight
from .ledger import Ledger
from .adapter import LiveStrategyAdapter
from .fixtures import RecordedClient,RecordedFactory,response_for,wire_for
from .prescription import construct
from experiments.stage6d.contracts import SandboxError,canonical,fingerprint

class ReadinessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guards=ExitStack()
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):cls.guards.enter_context(patch(target,side_effect=AssertionError('Stage6E transport-free tests only')))
        cls.manifest=Manifest()
        with __import__('tarfile').open(ROOT/'docs/fixtures/stage6d/complete-offline-evidence.tar.gz') as t:cls.old=json.load(t.extractfile('stage6d-matrix-final/BALANCED/result.json'))['attempts'][0]['construction']
    @classmethod
    def tearDownClass(cls):cls.guards.close()
    def setUp(self):
        self.root=ROOT/'.training-evaluation'/('stage6e-test-'+uuid.uuid4().hex);self.ledger=Ledger(self.root,offline=True);self.approval=approval_template(self.manifest);self.approval.update(approved=True,approval_id='synthetic-approval-0001',owner_attestation='Synthetic test permission, never live authority.',mode='transport_free_test',preflight_reviewed_on=datetime.now(timezone.utc).date().isoformat(),expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat())
    def cached(self,*a,**kw):
        return deepcopy(self.old)
    def adapter(self,value=None,**kwargs):
        client=RecordedClient(value if value is not None else response_for('BALANCED-r1'),**kwargs);factory=RecordedFactory(client);return LiveStrategyAdapter(factory,constructor=self.cached),factory,client
    def failure(self,value,code,**kw):
        adapter,factory,client=self.adapter(value,**kw)
        with self.ledger.begin(self.approval,self.manifest) as session:
            with self.assertRaises(SandboxError) as e:adapter.dispatch(session,'BALANCED-r1')
            self.assertEqual(e.exception.code,code);self.assertEqual(session.run['status'],'stopped');self.assertEqual(len(client.calls),1)
        return self.ledger.inspect()['runs'][self.approval['approval_id']]
    def test_missing_approval_never_creates_client(self):
        adapter,factory,client=self.adapter()
        with self.assertRaises(SandboxError):self.ledger.begin(None,self.manifest)
        factory.assert_not_called()
    def test_ungranted_and_live_mode_approvals_rejected_offline(self):
        for change in ({'approved':False},{'mode':'live'},{'cap_nano':True},{'manifest_sha256':'wrong'},{'implementation_sha256':'wrong'},{'environment':{}},{'expires_utc':'2000-01-01T00:00:00+00:00'}):
            with self.subTest(change=change),self.assertRaises(SandboxError):self.ledger.begin({**self.approval,**change},self.manifest)
    def test_live_ledger_path_cannot_be_changed(self):
        with self.assertRaises(ValueError):Ledger(self.root,offline=False)
    def test_approval_and_scope_cannot_be_reused(self):
        with self.ledger.begin(self.approval,self.manifest) as session:session.stop('stopped','Synthetic stop')
        for approval in (self.approval,{**self.approval,'approval_id':'different-approval-0002'}):
            with self.assertRaises(SandboxError):self.ledger.begin(approval,self.manifest)
    def test_changed_request_and_model_rejected_before_reservation(self):
        for field,value in [('model','other'),('input','changed')]:
            manifest=Manifest();manifest.rows['BALANCED-r1']['prepared_request'][field]=value
            with self.assertRaises(SandboxError):self.ledger.begin(self.approval,manifest)
    def test_changed_lookup_cannot_bypass_manifest(self):
        m=Manifest();m.rows=deepcopy(m.rows);m.rows['BALANCED-r1']['prepared_request']['input']='tampered'
        with self.assertRaises(SandboxError):m.request('BALANCED-r1')
    def test_reservation_and_exact_request_persist_before_dispatch(self):
        def callback(options):
            state,_,_=self.ledger.load();r=state['runs'][self.approval['approval_id']]['requests'][0]
            self.assertEqual(r['status'],'reserved');self.assertEqual(r['accounted_nano'],19_740_000);self.assertEqual(fingerprint(options),r['request_sha256']);self.assertTrue((self.root/self.approval['approval_id']/'BALANCED-r1-request.json').exists())
        adapter,_,client=self.adapter(callback=callback)
        with self.ledger.begin(self.approval,self.manifest) as s:r=adapter.dispatch(s,'BALANCED-r1');self.assertEqual(r['status'],'awaiting_qualitative_review');s.stop('completed','Synthetic first slot only')
        self.assertTrue(client.closed)
    def test_duplicate_dispatch_is_blocked(self):
        adapter,_,client=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s:
            adapter.dispatch(s,'BALANCED-r1')
            with self.assertRaises(SandboxError):adapter.dispatch(s,'BALANCED-r1')
            self.assertEqual(len(client.calls),1)
    def test_critique_repair_reorder_and_extra_profile_blocked(self):
        with self.ledger.begin(self.approval,self.manifest) as s:
            for slot,kind in [('BALANCED-r1','critique'),('BALANCED-r1','repair'),('LOWER-r1','strategy'),('OTHER-r1','strategy')]:
                with self.assertRaises(SandboxError):s.reserve(slot,kind=kind)
            self.assertEqual(s.run['requests'],[])
    def test_insufficient_cap_blocks_factory_and_charges_nothing(self):
        self.approval['cap_nano']=1;adapter,factory,client=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s:
            with self.assertRaises(SandboxError):adapter.dispatch(s,'BALANCED-r1')
            self.assertEqual(s.run['status'],'budget_stop');self.assertEqual(s.run['requests'],[])
        factory.assert_not_called()
    def test_timeout_keeps_full_reservation_and_stops(self):
        adapter,factory,client=self.adapter(error=TimeoutError('Synthetic timeout'))
        with self.ledger.begin(self.approval,self.manifest) as s:
            with self.assertRaises(TimeoutError):adapter.dispatch(s,'BALANCED-r1')
            self.assertEqual(s.run['requests'][0]['accounted_nano'],19_740_000)
            with self.assertRaises(SandboxError):adapter.dispatch(s,'BALANCED-r2')
        self.assertEqual(factory.call_count,1)
    def test_unexpected_model_preserves_raw_and_reservation(self):
        v=response_for('BALANCED-r1');v['model']='different-model';r=self.failure(v,'unexpected_model');self.assertEqual(r['requests'][0]['accounted_nano'],19_740_000);self.assertTrue((self.root/self.approval['approval_id']/'BALANCED-r1-response.raw').exists())
    def test_refusal_and_incomplete_stop_after_usage_reconciliation(self):
        for kind in ('refusal','incomplete'):
            self.setUp();v=response_for('BALANCED-r1')
            if kind=='refusal':v['output'][0]['content']=[{'type':'refusal','refusal':'Synthetic refusal.'}]
            else:v.update(status='incomplete',incomplete_details={'reason':'max_output_tokens'})
            r=self.failure(v,'provider_'+kind);self.assertLess(r['requests'][0]['accounted_nano'],19_740_000)
    def test_usage_boolean_negative_overflow_inconsistent_and_missing(self):
        for usage in (None,{'input_tokens':True,'output_tokens':1},{'input_tokens':-1,'output_tokens':1},{'input_tokens':128001,'output_tokens':1},{'input_tokens':1,'output_tokens':901},{'input_tokens':1,'output_tokens':1,'total_tokens':True},{'input_tokens':1,'output_tokens':1,'input_tokens_details':False}):
            self.setUp();v=response_for('BALANCED-r1');v['usage']=usage;r=self.failure(v,'usage_invalid');self.assertEqual(r['requests'][0]['accounted_nano'],19_740_000)
    def test_malformed_raw_and_numerical_override_retained(self):
        self.failure(b'not json','malformed_output');self.setUp();v=response_for('BALANCED-r1');wire=wire_for('BALANCED-r1');wire['sets']=20;v['output'][0]['content'][0]['text']=json.dumps(wire);self.failure(v,'invalid_response')
    def test_schema_valid_semantically_unsupported_strategy_stops(self):
        v=response_for('BALANCED-r1');wire=wire_for('BALANCED-r1');wire['weekly_intent']='regional_emphasis';v['output'][0]['content'][0]['text']=json.dumps(wire);self.failure(v,'invalid_strategy')
    def test_unsupported_remote_schema_is_classified(self):self.failure({'error':{'code':'invalid_json_schema'}},'unsupported_schema',status=400)
    def test_sdk_retries_cannot_be_enabled(self):
        adapter,factory,client=self.adapter();client.max_retries=2
        with self.ledger.begin(self.approval,self.manifest) as s:
            with self.assertRaises(SandboxError):adapter.dispatch(s,'BALANCED-r1')
        self.assertEqual(client.calls,[])
    def test_success_has_no_qualitative_assessment_or_publication(self):
        adapter,_,_=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s:
            r=adapter.dispatch(s,'BALANCED-r1');self.assertFalse(r['accepted']);self.assertFalse(r['ready_for_acceptance']);self.assertIsNone(r['publication']);self.assertEqual(r['qualitative_review']['status'],'not_performed');self.assertEqual(s.run['requests'][0]['status'],'completed')
    def test_forged_valid_flags_cannot_skip_independent_validation(self):
        def bad(*a,**k):
            v=deepcopy(self.old);v['raw']['workouts']['Monday']['exercises'][0]['sets'][0]['load_kg']=-1;v['independent_valid']=True;return v
        adapter,_,_=self.adapter();adapter.constructor=bad
        with self.ledger.begin(self.approval,self.manifest) as s:
            r=adapter.dispatch(s,'BALANCED-r1');self.assertEqual(r['status'],'independently_invalid');self.assertEqual(s.run['status'],'independently_invalid')
    def test_quality_revision_stops_without_mock_critique(self):
        original=__import__('experiments.stage6c2.engine',fromlist=['assess']).assess
        def quality(*a,**k):return {**original(*a,**k),'status':'coaching_revision_required'}
        adapter,_,_=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s,patch('experiments.stage6e.prescription.engine.assess',side_effect=quality):
            r=adapter.dispatch(s,'BALANCED-r1');self.assertEqual(s.run['status'],'coaching_revision_required');self.assertEqual(r['qualitative_review']['status'],'not_performed')
    def test_journal_corruption_blocks_execution(self):
        with self.ledger.begin(self.approval,self.manifest) as s:s.stop('stopped','Test')
        with self.ledger.path.open('ab') as f:f.write(b'partial')
        with self.assertRaises(SandboxError):self.ledger.recover()
    def test_closed_session_cannot_reconcile_or_dispatch(self):
        with self.ledger.begin(self.approval,self.manifest) as s:r=s.reserve('BALANCED-r1')
        with self.assertRaises(SandboxError):s.usage(r,{'input_tokens':1,'output_tokens':1})
    def test_cross_process_lock_and_crash_recovery(self):
        approval=self.root/'test-approval.json';approval.write_text(json.dumps(self.approval))
        command=[sys.executable,'-B','-m','experiments.stage6e.test_worker']
        with self.ledger.begin(self.approval,self.manifest) as s:
            p=subprocess.run(command+['lock',str(self.root),str(approval)],cwd=ROOT,capture_output=True,text=True,timeout=20);self.assertEqual(p.returncode,0,p.stderr);self.assertIn('execution_locked',p.stdout)
        self.setUp();approval=self.root/'test-approval.json';approval.write_text(json.dumps(self.approval));p=subprocess.run(command+['crash',str(self.root),str(approval)],cwd=ROOT,capture_output=True,text=True,timeout=20);self.assertEqual(p.returncode,93,p.stderr)
        state=Ledger(self.root,offline=True).recover();run=state['runs'][self.approval['approval_id']];self.assertEqual(run['status'],'interrupted');self.assertEqual(run['requests'][0]['accounted_nano'],19_740_000)
        with self.assertRaises(SandboxError):self.ledger.begin(self.approval,self.manifest)
    def test_cap_can_stop_before_eight_even_with_valid_usage(self):
        with self.ledger.begin(self.approval,self.manifest) as s:
            for slot in ('BALANCED-r1','BALANCED-r2'):
                r=s.reserve(slot);s.usage(r,{'input_tokens':128000,'output_tokens':900});s.completed(r,'synthetic-accounting-only')
            with self.assertRaises(SandboxError):s.reserve('LOWER-r1')
            self.assertEqual(len(s.run['requests']),2);self.assertEqual(s.run['status'],'budget_stop');self.assertEqual(sum(r['accounted_nano'] for r in s.run['requests']),39_480_000)
    def test_cached_usage_is_validated_and_separately_costed(self):
        with self.ledger.begin(self.approval,self.manifest) as s:
            r=s.reserve('BALANCED-r1');s.usage(r,{'input_tokens':100,'output_tokens':1,'input_tokens_details':{'cached_tokens':40}});self.assertEqual(r['accounted_nano'],12600);self.assertEqual(r['actual_paid_usd'],0)
    def test_raw_response_is_present_before_wire_interpretation(self):
        from . import adapter as module
        original=module.parse
        def parse(raw,schema):
            self.assertTrue((self.root/self.approval['approval_id']/'BALANCED-r1-response.raw').exists());return original(raw,schema)
        adapter,_,_=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s,patch.object(module,'parse',side_effect=parse):adapter.dispatch(s,'BALANCED-r1')
    def test_duplicate_provider_envelope_keys_are_rejected(self):self.failure(b'{"model":"wrong","model":"gpt-4o-mini"}','malformed_output')
    def test_state_persistence_failure_never_dispatches(self):
        adapter,factory,client=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s:
            with patch.object(self.ledger,'append',side_effect=OSError('Synthetic disk failure')),self.assertRaises(OSError):adapter.dispatch(s,'BALANCED-r1')
            factory.assert_not_called()
    def test_raw_evidence_cannot_be_overwritten(self):
        adapter,_,_=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s:
            p=s.folder/'BALANCED-r1-response.raw';p.write_bytes(b'synthetic preexisting evidence')
            with self.assertRaises(FileExistsError):adapter.dispatch(s,'BALANCED-r1')
            self.assertEqual(p.read_bytes(),b'synthetic preexisting evidence');self.assertEqual(s.run['requests'][0]['accounted_nano'],19_740_000)
    def test_pricing_or_model_public_preflight_change_blocks_dispatch(self):
        p=deepcopy(preflight());p['standard_usd_per_million_tokens']['input']=10
        with patch('experiments.stage6e.manifest.preflight',return_value=p),self.assertRaises(SandboxError):Manifest()
    def test_implementation_changed_after_approval_blocks_factory(self):
        adapter,factory,_=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s:
            with patch('experiments.stage6e.ledger.implementation',return_value='changed'),self.assertRaises(SandboxError):adapter.dispatch(s,'BALANCED-r1')
            factory.assert_not_called()
    def test_complete_construction_survives_comparison_failure(self):
        adapter,_,_=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s,patch('experiments.stage6e.comparison.compare',side_effect=ValueError('Synthetic comparison failure')):
            with self.assertRaises(ValueError):adapter.dispatch(s,'BALANCED-r1')
            saved=json.loads((s.folder/'BALANCED-r1-construction.json').read_text());self.assertIn('raw',saved['construction']);self.assertFalse(saved['accepted'])
    def test_synthetic_approval_cannot_construct_an_arbitrary_client(self):
        factory=Mock(side_effect=AssertionError('SDK/client construction forbidden'))
        with self.ledger.begin(self.approval,self.manifest) as s:
            with self.assertRaises(SandboxError) as e:LiveStrategyAdapter(factory).dispatch(s,'BALANCED-r1')
            self.assertEqual(e.exception.code,'offline_transport_forbidden');factory.assert_not_called();self.assertEqual(s.run['requests'],[])
    def test_transport_mode_is_not_a_truthy_string(self):
        with self.assertRaises(ValueError):Ledger(self.root,offline='false')
    def test_expiry_is_rechecked_before_each_request(self):
        adapter,factory,_=self.adapter()
        with self.ledger.begin(self.approval,self.manifest) as s:
            with patch('experiments.stage6e.ledger.datetime') as clock:
                clock.now.return_value=datetime.fromisoformat(self.approval['expires_utc'])+timedelta(seconds=1);clock.fromisoformat.side_effect=datetime.fromisoformat
                with self.assertRaises(SandboxError) as e:adapter.dispatch(s,'BALANCED-r1')
                self.assertEqual(e.exception.code,'preflight_expired');factory.assert_not_called()
    def test_session_mode_cap_and_approval_cannot_be_changed(self):
        with self.ledger.begin(self.approval,self.manifest) as s:
            self.ledger.offline=False
            with self.assertRaises(SandboxError):s.active()
            self.ledger.offline=True;s.run['cap_nano']+=1
            with self.assertRaises(SandboxError):s.active()
            s.run['cap_nano']-=1;s.run['approval']['approved']=False
            with self.assertRaises(SandboxError):s.active()

if __name__=='__main__':unittest.main()
