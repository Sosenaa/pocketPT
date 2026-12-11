"""Offline schedule/Responses/approval/usage regressions. No actual SDK client."""
from copy import deepcopy
from datetime import datetime,timedelta,timezone
import json,tarfile,unittest,uuid
from pathlib import Path
from .prepare import build,sizes
from .manifest import Manifest,approval_template
from .schedule import plan,frozen_contract,compile_for_plan,construct_for_plan
from .config import usage_cost,reservation,MODEL
from .ledger import Ledger
from .adapter import Adapter,response_text,decode_envelope
from experiments.stage6e.fixtures import RecordedClient,RecordedFactory
from experiments.stage6e1.fixtures import contexts,authored
from experiments.stage6e1.domain import ROOT,verify_baseline
from experiments.stage6d.contracts import SandboxError,fingerprint

def sample(strategy):
    return {'id':'resp_explicit_synthetic','model':MODEL,'status':'completed','error':None,'incomplete_details':None,'usage':{'input_tokens':5000,'input_tokens_details':{'cached_tokens':1000,'cache_write_tokens':500,'cache_write_tokens_details':{'ttl_30m_tokens':500,'ttl_12h_tokens':0}},'output_tokens':3000,'output_tokens_details':{'reasoning_tokens':1700},'total_tokens':8000},'output':[{'type':'reasoning','id':'rs_synthetic','summary':[]},{'type':'message','role':'assistant','status':'completed','content':[{'type':'output_text','text':json.dumps(strategy)}]}]}

class ReadinessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.low=Manifest(build('low'));cls.medium=Manifest(build('medium'))
        with tarfile.open(ROOT/'docs/fixtures/stage6e1/complete-offline-evidence.tar.gz') as t:cls.baseline=json.load(t.extractfile('stage6e1-evaluation-final/BALANCED/result.json'))['construction']
    def p(self,name='BALANCED'):c=contexts()[name];return plan(c,frozen_contract(c))
    def ledger(self):return Ledger(ROOT/'.training-evaluation'/('stage6e2-tests-'+uuid.uuid4().hex),offline=True)
    def approval(self,m=None):
        a=approval_template(m or self.low,offline=True);a.update(approved=True,approval_id='stage6e2-test-'+uuid.uuid4().hex,owner_attestation='SYNTHETIC TRANSPORT-FREE TEST ONLY; never owner paid authorisation.',expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat());return a
    def dispatch(self,value,constructor=None):
        ledger=self.ledger();approval=self.approval();client=RecordedClient(value);factory=RecordedFactory(client)
        with ledger.claim(self.low,approval) as s:
            result=Adapter(factory,constructor=constructor or (lambda *a,**k:deepcopy(self.baseline))).dispatch(s,'BALANCED-r1')
        return ledger,approval,client,result
    def test_old179_and_v3_unchanged(self):self.assertEqual(len(verify_baseline()['sha256']),179);self.low.verify()
    def test_four_available_four_committed(self):
        p=self.p();self.assertEqual(len(p['committed_days']),4);self.assertEqual(p['projected_input'],p['original_input'])
    def test_five_available_three_explicitly_selected(self):
        c=contexts()['BALANCED'];c['profile'].update(available_days=['Monday','Tuesday','Wednesday','Thursday','Friday'],weekly_minutes=300);original=deepcopy(c)
        spec={'version':1,'available_days':c['profile']['available_days'],'requested_sessions':3,'mandatory_days':['Monday'],'optional_days':['Tuesday','Wednesday','Thursday','Friday'],'selected_days':['Monday','Wednesday','Friday'],'source':'Explicit synthetic schedule selection; no AI inferred intent.'};p=plan(c,spec)
        self.assertEqual(c,original);self.assertEqual(p['selected_rest_days'],['Tuesday','Thursday']);self.assertEqual(p['projected_input']['profile']['available_days'],['Monday','Wednesday','Friday']);self.assertEqual(p['projected_input']['recent_results'],c['recent_results'])
    def test_unknown_subset_needs_information(self):
        c=contexts()['BALANCED'];s=frozen_contract(c);s.update(requested_sessions=3,selected_days=[],mandatory_days=[],optional_days=s['available_days'])
        with self.assertRaisesRegex(SandboxError,'Select the requested subset'):plan(c,s)
    def test_mandatory_not_selected_conflicts(self):
        c=contexts()['BALANCED'];s=frozen_contract(c);s['selected_days']=s['selected_days'][:-1]
        with self.assertRaises(SandboxError):plan(c,s)
    def test_impossible_frequency(self):
        c=contexts()['BALANCED'];s=frozen_contract(c);s['requested_sessions']=5
        with self.assertRaises(SandboxError):plan(c,s)
    def test_optional_mandatory_overlap(self):
        c=contexts()['BALANCED'];s=frozen_contract(c);s['optional_days']=['Monday']
        with self.assertRaises(SandboxError):plan(c,s)
    def test_missing_day_is_explicit_conflict(self):
        p=self.p();comp=compile_for_plan(p,authored(p['domain']));fake=deepcopy(self.baseline);del fake['purposes']['Monday']
        r=construct_for_plan(p,comp,constructor=lambda *a,**k:fake);self.assertEqual(r['status'],'construction_conflict');self.assertEqual(r['construction'],fake);self.assertFalse(r['accepted'])
    def test_regional_original_remains_rejected(self):
        with tarfile.open(ROOT/'docs/fixtures/stage6e1/complete-offline-evidence.tar.gz') as t:r=json.load(t.extractfile('stage6e1-evaluation-final/REGIONAL__regional/result.json'))
        p=self.p('REGIONAL');comp=compile_for_plan(p,r['provider_records'][0]['original_response']);result=construct_for_plan(p,comp,constructor=lambda *a,**k:r['construction'])
        self.assertEqual(result['status'],'construction_conflict');self.assertEqual(result['conflict']['kind'],'committed_training_days')
    def test_recovery_preserves_independent_budget(self):
        p=self.p('RECOVERY');c=compile_for_plan(p,authored(p['domain']));self.assertEqual(c['compiled']['authoritative_facts']['phase'],'recovery');self.assertEqual(c['compiled']['authoritative_facts']['workload_budget'],p['domain'].facts['workload_budget'])
    def test_hard_time_not_expanded(self):
        p=self.p('HARD_TIME');self.assertTrue(all(v['mode']=='hard' and v['hard_minutes']==25 for v in p['domain'].times.values()))
    def test_two_independent_manifest_scopes(self):
        self.assertNotEqual(self.low.hash,self.medium.hash)
        for a,b in zip(self.low.data['requests'],self.medium.data['requests']):
            self.assertEqual(a['athlete_sha256'],b['athlete_sha256']);x=deepcopy(a['prepared_request']);x['reasoning']={'effort':'medium'};self.assertEqual(x,b['prepared_request'])
    def test_only_luna_low_medium(self):
        self.assertEqual(self.low.data['model'],MODEL);self.assertEqual(len(self.low.data['requests']),8);self.assertEqual(self.low.data['output_limit'],25000)
    def test_no_900_assumption(self):
        r=sizes();self.assertTrue(all(v==25000 for v in r['proposed_limits'].values()));self.assertTrue(all(x['authored_all_options_max_rationale_bytes']>900 and x['model_tokens'] is None for x in r['rows']))
    def test_usage_does_not_double_bill_reasoning(self):
        u=sample({})['usage'];r=usage_cost(u,'low');self.assertEqual(r['standard_usage_derived_nano'],3500*100+1000*10+500*125+3000*500);self.assertEqual(r['reasoning_tokens_in_output_total'],1700)
    def test_long_context_premiums_and_reserve(self):
        self.assertEqual(reservation('low'),309375000);u=sample({})['usage'];u.update(input_tokens=300000,total_tokens=303000);self.assertLess(usage_cost(u,'low')['accounted_upper_nano'],reservation('low'))
    def test_bad_usage_keeps_max_reserve(self):
        u=sample({})['usage'];u['output_tokens_details']['reasoning_tokens']=4000
        with self.assertRaises(SandboxError):usage_cost(u,'low')
    def test_cache_write_unknown_not_free(self):
        u=sample({})['usage'];del u['input_tokens_details']['cache_write_tokens']
        with self.assertRaises(SandboxError):usage_cost(u,'low')
    def test_unknown_billing_dimension_stops(self):
        u=sample({})['usage'];u['audio_tokens']=1
        with self.assertRaises(SandboxError):usage_cost(u,'low')
    def test_old_mini_usage_not_reused(self):
        u=sample({})['usage'];u['input_tokens_details']={'cached_tokens':0};u.pop('output_tokens_details')
        with self.assertRaises(SandboxError):usage_cost(u,'low')
    def test_ungranted_approval_rejected(self):
        with self.assertRaises(SandboxError):self.ledger().claim(self.low,approval_template(self.low,offline=True))
    def test_scope_cannot_cross_reasoning_configuration(self):
        with self.assertRaises(SandboxError):self.ledger().claim(self.medium,self.approval())
    def test_consumed_approval_not_reused(self):
        l=self.ledger();a=self.approval()
        with l.claim(self.low,a):pass
        with self.assertRaises(SandboxError):l.claim(self.low,a)
    def test_request_tampering_rejected(self):
        d=deepcopy(self.low.data);d['requests'][0]['prepared_request']['max_output_tokens']=900
        with self.assertRaises(SandboxError):Manifest(d)
    def test_cap_cannot_reserve_dispatch(self):
        l=self.ledger();a=self.approval();a['cap_nano']=100;client=RecordedClient({});factory=RecordedFactory(client)
        with l.claim(self.low,a) as s:
            with self.assertRaises(SandboxError):Adapter(factory).dispatch(s,'BALANCED-r1')
        factory.assert_not_called()
    def test_pending_request_survives_interruption(self):
        l=self.ledger();a=self.approval()
        with l.claim(self.low,a) as s:s.reserve('BALANCED-r1')
        run=l.load()[0]['runs'][a['approval_id']];self.assertEqual(run['status'],'interrupted');self.assertEqual(run['requests'][0]['accounted_nano'],309375000)
    def test_no_reordering_or_paid_repairs(self):
        with self.ledger().claim(self.low,self.approval()) as s:
            with self.assertRaises(SandboxError):s.reserve('LOWER-r1')
    def test_transport_free_factory_only(self):
        with self.ledger().claim(self.low,self.approval()) as s:
            with self.assertRaises(SandboxError):Adapter(lambda:object()).dispatch(s,'BALANCED-r1')
    def test_success_keeps_raw_reasoning_usage_and_unaccepted(self):
        p=self.p();l,a,client,r=self.dispatch(sample(authored(p['domain'])));self.assertEqual(r['status'],'awaiting_qualitative_review');self.assertFalse(r['accepted']);self.assertEqual(r['paid_calls'],0)
        folder=l.root/a['approval_id'];self.assertTrue((folder/'BALANCED-r1-response.raw').exists());self.assertTrue((folder/'BALANCED-r1-compiled.json').exists());self.assertEqual(len(client.calls),1)
    def test_incomplete_reasoning_no_visible_text_stops(self):
        value=sample({});value.update(status='incomplete',incomplete_details={'reason':'max_output_tokens'},output=[{'type':'reasoning','summary':[]}])
        with self.assertRaisesRegex(SandboxError,'Reasoning/output budget'):self.dispatch(value)
    def test_refusal_stops(self):
        v=sample({});v['output'][-1]['content']=[{'type':'refusal','refusal':'Synthetic refusal'}]
        with self.assertRaises(SandboxError):self.dispatch(v)
    def test_semantic_rejection_stops_and_retains_raw(self):
        p=self.p();v=authored(p['domain']);v['exercise_preferences']=[{'option_id':'invented','rank':3}]
        with self.assertRaises(SandboxError):self.dispatch(sample(v))
    def test_malformed_response_stops(self):
        with self.assertRaises(SandboxError):self.dispatch(b'{')
    def test_unexpected_model_no_fallback(self):
        v=sample({});v['model']='gpt-6.1-terra'
        with self.assertRaises(SandboxError):self.dispatch(v)
    def test_construction_conflict_stops(self):
        p=self.p();fake=deepcopy(self.baseline);fake['purposes'].pop('Monday');l,a,c,r=self.dispatch(sample(authored(p['domain'])),constructor=lambda *a,**k:fake);self.assertEqual(r['status'],'construction_conflict');self.assertEqual(l.load()[0]['runs'][a['approval_id']]['status'],'stopped')
    def test_independent_validation_failure_stops(self):
        p=self.p();bad=deepcopy(self.baseline);bad['raw']['workouts']['Monday']['exercises'][0]['sets'][0]['repeat']=999
        l,a,c,r=self.dispatch(sample(authored(p['domain'])),constructor=lambda *a,**k:bad);self.assertEqual(r['status'],'independently_invalid');self.assertFalse(r['ready_for_acceptance'])
    def test_provider_failure_reserve_not_released(self):
        l=self.ledger();a=self.approval();factory=RecordedFactory(RecordedClient(None,error=RuntimeError('synthetic provider failure')))
        with l.claim(self.low,a) as s:
            with self.assertRaises(RuntimeError):Adapter(factory).dispatch(s,'BALANCED-r1')
        self.assertEqual(l.load()[0]['runs'][a['approval_id']]['requests'][0]['accounted_nano'],309375000)
    def test_duplicate_envelope_key(self):
        with self.assertRaises(SandboxError):decode_envelope(b'{"status":"completed","status":"incomplete"}')
    def test_reasoning_only_completed_rejected(self):
        v=sample({});v['output']=v['output'][:1]
        with self.assertRaises(SandboxError):response_text(v)
    def test_no_tool_output(self):
        v=sample({});v['output'].append({'type':'function_call','name':'anything'})
        with self.assertRaises(SandboxError):response_text(v)
    def test_durable_spending_state_cannot_be_mutated(self):
        with self.ledger().claim(self.low,self.approval()) as s:
            s.run['requests'].append({'accounted_nano':0})
            with self.assertRaises(SandboxError):s.active()
    def test_torn_journal_never_resets(self):
        l=self.ledger();l.path.write_bytes(b'{')
        with self.assertRaises(SandboxError):l.claim(self.low,self.approval())
        self.assertEqual(l.path.read_bytes(),b'{')
    def test_expired_approval_no_consumption(self):
        l=self.ledger();a=self.approval();a['expires_utc']='2026-12-10T00:00:00+00:00'
        with self.assertRaises(SandboxError):l.claim(self.low,a)
        self.assertEqual(l.load()[0]['runs'],{})
    def test_simultaneous_scope_lock(self):
        l=self.ledger()
        with l.claim(self.low,self.approval()):
            with self.assertRaises(SandboxError):l.claim(self.medium,self.approval(self.medium))
    def test_environment_change_rejected(self):
        d=deepcopy(self.low.data);d['environment']['openai']='unreviewed'
        with self.assertRaises(SandboxError):Manifest(d)
    def test_unreviewed_service_tier_stops(self):
        v=sample({});v['service_tier']='priority'
        with self.assertRaises(SandboxError):self.dispatch(v)
    def test_operator_errors_do_not_print_provider_message(self):
        import io
        from contextlib import redirect_stderr
        from unittest.mock import patch
        from .cli import safe_main
        output=io.StringIO()
        with redirect_stderr(output),patch('experiments.stage6e2.cli.main',side_effect=RuntimeError('PRIVATE_SENTINEL')):
            with self.assertRaises(SystemExit):safe_main()
        self.assertNotIn('PRIVATE_SENTINEL',output.getvalue());self.assertIn('RuntimeError',output.getvalue())

if __name__=='__main__':unittest.main()
