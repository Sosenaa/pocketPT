from .contracts import cases,screening,schema,parse,tool_schema,NAME
from .diagnostics import check_programme_draft,final_assessment
from .requests import first,final,tool_call
from .manifest import Manifest,build,approval_template,PAIR_RESERVE,SCOPE_CAP
from .ledger import Ledger,LIVE
from .adapter import RecordedTransport,run_attempt
from .evidence import ROOT,OUT,read,verify,save
from experiments.stage7c1.prescription import from_control
from experiments.stage7c1.pilot import RESERVE,cost
from experiments.stage6d.contracts import canonical,fingerprint
from copy import deepcopy
from datetime import datetime,timedelta,timezone
from unittest.mock import patch
import unittest,uuid

def envelope(effort,output):
    return {'id':'resp_mock_transport_free_'+uuid.uuid4().hex,'status':'completed','model':'gpt-6-luna','reasoning':{'effort':effort},'max_output_tokens':25000,
            'service_tier':'default','error':None,'incomplete_details':None,
            'usage':{'input_tokens':10000,'output_tokens':2000,'total_tokens':12000,
                     'input_tokens_details':{'cached_tokens':0,'cache_write_tokens':10000,'cache_write_tokens_details':{'ttl_30m_tokens':10000,'ttl_12h_tokens':0}},
                     'output_tokens_details':{'reasoning_tokens':500}},'output':output}
def call_response(draft,effort='low'):
    return envelope(effort,[{'id':'reason_mock','type':'reasoning','summary':[],'encrypted_content':'opaque_returned_fixture_not_private_reasoning'},
        {'id':'fc_mock','type':'function_call','name':NAME,'call_id':'call_mock','arguments':canonical({'draft':draft}),'status':'completed'}])
def final_response(wire,effort='low'):
    return envelope(effort,[{'type':'message','role':'assistant','status':'completed','content':[{'type':'output_text','text':canonical(wire)}]}])
def good(c):
    A=read(ROOT/'.training-evaluation/stage7c1-ai-led-benchmark/A'/(c['id']+'.json'))
    return from_control(c['authority'].base,A['construction']['raw'],A['construction']['purposes'])
def interface_only_authored_draft(c):
    d=deepcopy(c['original']['wire'])
    for s in d['sessions'].values():
        s['reason']='Authored mock session rationale for testing exact unchanged working prescriptions.'
        for e in s['exercises']:
            if len(e['reason'].strip())<20:e['reason']='Authored mock rationale for this original canonical exercise.'
    return d

class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.cases=cases();cls.c=cls.cases[0];cls.a=cls.c['authority'];cls.good=good(cls.c)
    def m(self,effort='low'):return Manifest(build(effort))
    def ledger(self):return Ledger(OUT/'simulated-ledgers'/uuid.uuid4().hex,offline=True)
    def grant(self,m,**changes):
        a=approval_template(m,True);a.update(approved=True,approval_id='stage7c4-mock-'+uuid.uuid4().hex,
            owner_attestation='Transport-free synthetic authority only, no paid calls.',expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat());a.update(changes);return a

class DiagnosticTests(Base):
    def test_valid_draft_factual_no_replacement(self):
        d=check_programme_draft(self.a,{'draft':self.good});self.assertEqual(d['status'],'checked');self.assertEqual(d['independent_status'],'valid_pending_qualitative_review')
        self.assertEqual(d['summary']['weekly_working_sets'],53);self.assertNotIn('replacement',d);self.assertFalse(d['accepted'])
    def test_exact_original_prescriptions_unchanged_and_stricter_interface(self):
        for c in self.cases:
            raw=c['original']['original_raw_text'];self.assertEqual(fingerprint(__import__('json').loads(raw)),fingerprint(c['original']['wire']))
            d=check_programme_draft(c['authority'],{'draft':c['original']['wire']})
            self.assertIn(d['status'],('invalid_tool_arguments','checked'))
            if d['status']=='checked':self.assertNotEqual(d['independent_status'],'valid_pending_qualitative_review')
    def test_exact_72_set_deficits(self):
        v=check_programme_draft(self.a,{'draft':interface_only_authored_draft(self.c)})
        self.assertEqual(v['summary']['weekly_working_sets'],72);self.assertEqual(v['summary']['remaining_reference_allowance'],-19)
        self.assertEqual(v['summary']['groups']['quads']['equivalent_sets'],9);self.assertEqual(v['summary']['groups']['hamstrings']['equivalent_sets'],9)
        self.assertTrue(any(x['code']=='workload:quads' for x in v['diagnostics']))
    def test_exact_lower_30_second_overrun(self):
        c=self.cases[1];d=check_programme_draft(c['authority'],{'draft':interface_only_authored_draft(c)})
        self.assertEqual(d['summary']['sessions']['Friday']['actual_minutes'],60.5)
        self.assertTrue(any(x['code']=='hard_duration' and x['actual']==3630 for x in d['diagnostics']))
    def test_independent_dose_5_vs_4(self):
        c=self.cases[3];d=check_programme_draft(c['authority'],{'draft':interface_only_authored_draft(c)})
        self.assertTrue(any(x['code']=='matched_dose' and x['actual']==5 and x['permitted']=={'maximum':4} for x in d['diagnostics']))
        self.assertEqual(d['summary']['weekly_working_sets'],56)
    def test_invalid_exercise_detected_without_arbitrary_lookup(self):
        v=deepcopy(self.good);v['sessions']['Monday']['exercises'][0]['exercise_key']='__import__("os").system("bad")'
        self.assertEqual(check_programme_draft(self.a,{'draft':v})['status'],'invalid_tool_arguments')
        r=check_programme_draft(self.a,{'draft':v})['diagnostics'][0]
        self.assertIn('exercise_key',r['location']);self.assertEqual(r['actual'],v['sessions']['Monday']['exercises'][0]['exercise_key']);self.assertIn('enum',r['permitted'])
    def test_no_mutation_of_draft_or_authority(self):
        d=deepcopy(self.good);before=fingerprint(d);token=self.a.token;check_programme_draft(self.a,{'draft':d});self.assertEqual(fingerprint(d),before);self.assertEqual(self.a.token,token)
    def test_authority_replacement_rejected(self):
        self.assertEqual(check_programme_draft(self.a,{'draft':self.good,'athlete':{'target':1}})['status'],'invalid_tool_arguments')
    def test_wrong_authority_and_catalogue_rejected(self):
        for field in ('authority_fingerprint','catalogue_fingerprint'):
            d=deepcopy(self.good);d[field]='f'*64;self.assertEqual(check_programme_draft(self.a,{'draft':d})['status'],'invalid_tool_arguments')
    def test_missing_training_day_explained(self):
        d=deepcopy(self.good);d['sessions']['Monday']['exercises']=[];r=check_programme_draft(self.a,{'draft':d})
        self.assertTrue(any(x['code']=='committed_day' for x in r['diagnostics']))
    def test_text_120_boundary_and_minimum(self):
        d=deepcopy(self.good);d['sessions']['Monday']['reason']='a'*120;parse(d,schema(self.a))
        d['sessions']['Monday']['reason']='a'*121
        with self.assertRaises(ValueError):parse(d,schema(self.a))
        d=deepcopy(self.good);d['sessions']['Monday']['exercises'][0]['reason']='a'*19
        with self.assertRaises(ValueError):parse(d,schema(self.a))
    def test_no_optimiser_invoked(self):
        with patch('scipy.optimize.milp',side_effect=AssertionError('No solve')):self.assertEqual(check_programme_draft(self.a,{'draft':self.good})['status'],'checked')
    def test_incomplete_screen_is_not_invented_pass(self):
        self.assertEqual(self.a.screen['status'],'incomplete');self.assertTrue(self.a.screen['diagnostic_draft_permitted']);self.assertFalse(self.a.screen['private_alpha_screening_passed'])
    def test_missing_nonessential_actuals_separate(self):
        self.assertIn('actual_performance',self.a.screen['nonessential_missing']);self.assertIn('recovery_observations',self.a.screen['nonessential_missing'])
    def test_completed_screen_requires_provenance(self):
        r=deepcopy(self.a.screen['receipt']);r.update(status='completed_passed',evidence_ref='')
        with self.assertRaises(ValueError):screening(self.a.base.context,r)
        r['evidence_ref']='mock-explicit-client-screen-receipt';self.assertTrue(screening(self.a.base.context,r)['private_alpha_screening_passed'])
    def test_restrictions_cannot_be_waived(self):
        r=deepcopy(self.a.screen['receipt']);r.update(status='completed_passed',evidence_ref='mock',reported_restrictions='Unassessed shoulder restriction')
        with self.assertRaises(ValueError):screening(self.a.base.context,r)
        r['status']='reported_restrictions';self.assertFalse(screening(self.a.base.context,r)['diagnostic_draft_permitted'])
    def test_final_changed_after_favourable_tool_is_rejected(self):
        r=check_programme_draft(self.a,{'draft':self.good});self.assertEqual(r['independent_status'],'valid_pending_qualitative_review')
        d=deepcopy(self.good);d['sessions']['Monday']['exercises'][0]['working'][0]['repeat']=30
        self.assertEqual(final_assessment(self.a,d)['status'],'prescription_rejected')
    def test_final_short_text_candidate_rejection(self):
        d=deepcopy(self.good);d['sessions']['Monday']['exercises'][0]['reason']='Too short'
        self.assertEqual(final_assessment(self.a,d)['status'],'prescription_rejected')
    def test_historical_evidence_preserved(self):verify()

class ProtocolTests(Base):
    def test_exact_one_call_and_correlation(self):
        v=call_response(self.good);call=tool_call(v);opts,_=first(self.a,self.c['original'],'low');r=check_programme_draft(self.a,call['arguments']);second=final(opts,v,call,r,self.a)
        self.assertEqual(second['input'][-1]['call_id'],call['call_id']);self.assertEqual(second['input'][-2],v['output'][-1]);self.assertEqual(second['input'][-3],v['output'][0]);self.assertEqual(second['tools'],[])
    def test_unknown_tool(self):
        v=call_response(self.good);v['output'][-1]['name']='run_python'
        with self.assertRaises(ValueError):tool_call(v)
    def test_duplicate_multiple_calls(self):
        v=call_response(self.good);v['output'].append(deepcopy(v['output'][-1]))
        with self.assertRaises(ValueError):tool_call(v)
    def test_missing_tool_identity(self):
        v=call_response(self.good);v['output'][-1]['call_id']=''
        with self.assertRaises(ValueError):tool_call(v)
    def test_fabricated_result_correlation_rejected(self):
        v=call_response(self.good);call=tool_call(v);opts,_=first(self.a,self.c['original'],'low');r=check_programme_draft(self.a,call['arguments']);r['draft_sha256']='f'*64
        with self.assertRaises(ValueError):final(opts,v,call,r,self.a)
    def test_bounded_configuration(self):
        p,_=first(self.a,self.c['original'],'low');self.assertFalse(p['parallel_tool_calls']);self.assertEqual(p['tool_choice'],{'type':'function','name':NAME});self.assertEqual(p['max_output_tokens'],25000);self.assertTrue(p['tools'][0]['strict'])
    def test_successful_mock_pair_never_accepts(self):
        m=self.m();l=self.ledger();t=RecordedTransport([call_response(self.good),final_response(self.good)])
        with l.claim(m,self.grant(m)) as s:
            r=run_attempt(s,'BALANCED',t);self.assertEqual(r['status'],'valid_pending_qualitative_review');self.assertFalse(r['accepted']);self.assertTrue(r['diagnostic_draft_only']);self.assertEqual(len(t.requests),2)
    def test_final_invalid_workload_remains_rejected(self):
        m=self.m();l=self.ledger();bad=deepcopy(self.good);bad['sessions']['Monday']['exercises'][0]['working'][0]['repeat']=30
        with l.claim(m,self.grant(m)) as s:r=run_attempt(s,'BALANCED',RecordedTransport([call_response(self.good),final_response(bad)]));self.assertEqual(r['status'],'prescription_rejected')
    def stopped(self,first_value):
        m=self.m();l=self.ledger();t=RecordedTransport([first_value,final_response(self.good)])
        with l.claim(m,self.grant(m)) as s:
            with self.assertRaises(BaseException):run_attempt(s,'BALANCED',t)
            self.assertEqual(s.run['status'],'stopped');self.assertEqual(len(t.requests),1)
        return s
    def test_malformed_tool_arguments_stop(self):
        v=call_response(self.good);v['output'][-1]['arguments']='{"draft":'
        self.stopped(v)
    def test_duplicate_json_arguments_stop(self):
        v=call_response(self.good);v['output'][-1]['arguments']='{"draft":{},"draft":{}}';self.stopped(v)
    def test_multiple_calls_no_second_dispatch(self):
        v=call_response(self.good);v['output'].append(deepcopy(v['output'][-1]));self.stopped(v)
    def test_refusal_no_second_dispatch(self):
        v=envelope('low',[{'type':'message','role':'assistant','status':'completed','content':[{'type':'refusal','refusal':'No'}]}]);self.stopped(v)
    def test_unknown_usage_keeps_reserved_pair(self):
        v=call_response(self.good);v['usage']['input_tokens_details']['unknown_price']=1;s=self.stopped(v)
        self.assertEqual(s.run['attempts'][0]['requests'][0]['accounted_nano'],RESERVE);self.assertEqual(s.run['attempts'][0]['remaining_pair_reservation'],RESERVE)
    def test_interruption_keeps_pair(self):
        s=self.stopped(KeyboardInterrupt());self.assertEqual(s.run['attempts'][0]['remaining_pair_reservation'],RESERVE)
    def test_nonfinite_tool_arguments_stop(self):
        v=call_response(self.good);v['output'][-1]['arguments']='{"draft":NaN}';self.stopped(v)
    def test_duplicate_provider_response_stops(self):
        m=self.m();l=self.ledger();v=call_response(self.good);end=final_response(self.good);end['id']=v['id']
        with l.claim(m,self.grant(m)) as s:
            with self.assertRaises(ValueError):run_attempt(s,'BALANCED',RecordedTransport([v,end]))
            self.assertEqual(s.run['status'],'stopped')
    def test_frozen_request_not_replaced_at_dispatch(self):
        m=self.m();l=self.ledger()
        with l.claim(m,self.grant(m)) as s:
            r=s.begin('BALANCED');opts,_=first(self.a,self.c['original'],'low');opts['max_output_tokens']=900
            with self.assertRaises(ValueError):s.reserve(r,'draft',opts)
            self.assertEqual(r['requests'],[])
    def test_undeclared_dynamic_continuation_cannot_dispatch(self):
        m=self.m();l=self.ledger()
        from experiments.stage7c4.requests import final as real_final
        def corrupt(*args):
            v=real_final(*args);v['model']='gpt-4o-mini';return v
        with l.claim(m,self.grant(m)) as s:
            t=RecordedTransport([call_response(self.good),final_response(self.good)])
            with patch('experiments.stage7c4.adapter.final',side_effect=corrupt):
                with self.assertRaises(ValueError):run_attempt(s,'BALANCED',t)
            self.assertEqual(len(t.requests),1)
    def test_production_db_path_is_never_allowed_by_test_guard(self):
        from .tests import isolated_db
        with self.assertRaises(AssertionError):isolated_db(lambda *a:None,ROOT/'backend/production.db')
    def test_final_extra_tool_call_stops_after_two_requests(self):
        m=self.m();l=self.ledger();t=RecordedTransport([call_response(self.good),call_response(self.good)])
        with l.claim(m,self.grant(m)) as s:
            with self.assertRaises(ValueError):run_attempt(s,'BALANCED',t)
            self.assertEqual(len(t.requests),2);self.assertEqual(s.run['status'],'stopped')
    def test_model_and_effort_mismatch(self):
        for field,value in [('model','gpt-4o-mini'),('reasoning',{'effort':'medium'})]:
            v=call_response(self.good);v[field]=value;self.stopped(v)
    def test_target_budget_refused_before_any_dispatch(self):
        m=self.m();l=self.ledger();t=RecordedTransport([])
        with l.claim(m,self.grant(m,cap_nano=750000000)) as s:
            with self.assertRaises(ValueError):run_attempt(s,'BALANCED',t)
            self.assertEqual(t.requests,[])
    def test_double_execution_or_third_request_denied(self):
        m=self.m();l=self.ledger()
        with l.claim(m,self.grant(m)) as s:
            run_attempt(s,'BALANCED',RecordedTransport([call_response(self.good),final_response(self.good)]))
            with self.assertRaises(ValueError):run_attempt(s,'BALANCED',RecordedTransport([]))
    def test_approval_alias_cannot_repeat_scope(self):
        m=self.m();l=self.ledger()
        with l.claim(m,self.grant(m)):pass
        with self.assertRaises(ValueError):l.claim(m,self.grant(m))
    def test_ungranted_approval_does_not_create_live_journal(self):
        m=self.m()
        with self.assertRaises(ValueError):Ledger().claim(m,approval_template(m))
        self.assertFalse(LIVE.exists())
    def test_old_scope_id_not_reusable(self):
        m=self.m()
        with self.assertRaises(ValueError):self.ledger().claim(m,self.grant(m,approval_id='stage7c2-consumed-approval'))
    def test_frozen_source_changes_detected(self):
        m=self.m()
        with patch('experiments.stage7c4.manifest.sources',return_value={}):
            with self.assertRaises(ValueError):m.verify()
    def test_frozen_original_response_identity_detected(self):
        m=self.m();m.data['attempts'][0]['original_response_sha256']='f'*64
        with self.assertRaises(ValueError):m.verify()
    def test_complete_pair_reservation(self):
        self.assertEqual(PAIR_RESERVE,1196250000);self.assertEqual(SCOPE_CAP,2392500000)

if __name__=='__main__':unittest.main()
