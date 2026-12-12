from copy import deepcopy
from datetime import datetime,timedelta,timezone
from contextlib import ExitStack
from unittest.mock import patch
import unittest,uuid,time,io,sys,json
from .binding import OUT,ROOT,read,save,preserve,first,diagnostic,final
from .manifest import Manifest,build,approval_template,PAIR_RESERVE,SCOPE_CAP
from .ledger import Ledger,Session,LIVE
from .adapter import run_attempt,receive,RecordedTransport,live_send
from experiments.stage8.policy import cases,Authority
from experiments.stage8.tests import authored,exact_seconds
from experiments.stage8.diagnostics import assess
from experiments.stage7c4.test_tools import call_response,final_response
from experiments.stage7c4 import ledger as original_ledger,adapter as original_adapter
from experiments.stage7c1.pilot import RESERVE
from experiments.stage7b2.evaluate import guard
from experiments.stage6d.contracts import fingerprint

class DurationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.a=cases()[0]
    def all_days(self,seconds):
        w=exact_seconds(self.a,seconds);groups=deepcopy(w['sessions']['Monday']['exercises'][0]['working'])
        for s in w['sessions'].values():s['exercises'][0]['working']=deepcopy(groups)
        return w
    def test_complete_all_day_65_through_72_and_fractional_outcomes(self):
        before=deepcopy(self.a.base.context);rows=[]
        for seconds in (3900,3960,4200,4290,4320):
            r=assess(self.a,self.all_days(seconds));self.assertEqual(r['status'],'valid_awaiting_qualitative_review',r['mandatory_failures']);self.assertEqual(r['mandatory_failures'],[])
            for s in r['block']['weeks'][0]['workouts']:
                if s['exercises']:
                    self.assertEqual(s['duration_seconds'],seconds);self.assertEqual(s['duration_minutes'],seconds/60);self.assertEqual(s['preferred_duration_minutes'],60)
            self.assertFalse(r['structural_duration_integration']['extra_tolerance_in_structural_validator'])
            self.assertEqual(self.a.base.context,before);self.assertFalse(r['accepted']);rows.append({'seconds_per_training_day':seconds,'complete_status':r['status'],'failures':r['mandatory_failures'],'duration_integration':r['structural_duration_integration']})
        save(OUT/'duration-complete-evidence.json',rows)
    def test_72_minutes_one_second_and_no_second_tolerance(self):
        for seconds in (4321,4800,5184):
            r=assess(self.a,self.all_days(seconds));self.assertEqual(r['status'],'mandatory_rejection');self.assertTrue(any(d['id']=='maximum_duration' for d in r['mandatory_failures']))
    def test_strict_maximum_complete_pass_and_fail(self):
        a=Authority(self.a.original,{'Monday':60});w=exact_seconds(a,3600);r=assess(a,w);self.assertEqual(r['status'],'valid_awaiting_qualitative_review',r['mandatory_failures'])
        r=assess(a,exact_seconds(a,3601));self.assertEqual(r['status'],'mandatory_rejection');self.assertTrue(any(d['id']=='maximum_duration' for d in r['mandatory_failures']))
    def test_25_minute_session_complete_valid_no_minimum(self):
        r=assess(self.a,self.all_days(1500));self.assertEqual(r['status'],'valid_awaiting_qualitative_review',r['mandatory_failures']);self.assertEqual(r['mandatory_failures'],[])
    def test_shared_validator_code_globals_and_input_remain_unchanged(self):
        import training_coach
        callback=training_coach.estimated_limit_minutes;code=training_coach.validate_programme.__code__;before=deepcopy(self.a.base.context)
        assess(self.a,self.all_days(4290));self.assertIs(training_coach.estimated_limit_minutes,callback);self.assertIs(training_coach.validate_programme.__code__,code);self.assertEqual(self.a.base.context,before)

class Operations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.m=Manifest(build())
    def ledger(self):return Ledger(OUT/'simulated-ledgers'/uuid.uuid4().hex,offline=True)
    def grant(self,**changes):
        a=approval_template(self.m,True);a.update(approved=True,approval_id='stage81-mock-'+uuid.uuid4().hex,owner_attestation='Transport-free synthetic approval only, no paid execution authority.',expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat());a.update(changes);return a
    def good(self,slot='BALANCED'):return authored(self.m.case(slot))
    def transport(self,slot='BALANCED',bad=False):
        w=self.good(slot);end=deepcopy(w)
        if bad:end['sessions'][next(iter(end['sessions']))]['exercises'][0]['working'][0]['repeat']=30
        return RecordedTransport([call_response(w),final_response(end)])
    def test_existing_operational_components_are_reused(self):
        for name in ('load','append'):self.assertIs(getattr(Ledger,name),getattr(original_ledger.Ledger,name))
        for name in ('active','stop','reconcile','tool_completed','__exit__'):self.assertIs(getattr(Session,name),getattr(original_ledger.Session,name))
        self.assertIs(receive,original_adapter.receive);self.assertIs(live_send,original_adapter.live_send)
    def test_all_four_serial_pairs_complete_eight_retained_requests(self):
        l=self.ledger();a=self.grant();summaries=[]
        with l.claim(self.m,a) as s:
            for slot in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
                t=self.transport(slot,bad=slot=='LOWER');r=run_attempt(s,slot,t)
                self.assertEqual(r['status'],'mandatory_rejection' if slot=='LOWER' else 'valid_awaiting_qualitative_review');self.assertFalse(r['accepted']);self.assertEqual(len(t.requests),2)
                call=read(s.folder/(slot+'-draft-request.json'));self.assertEqual(call,t.requests[0])
                self.assertEqual(read(s.folder/(slot+'-final-request.json')),t.requests[1]);self.assertEqual(t.requests[1]['tools'],[])
                self.assertEqual(t.requests[1]['input'][:-1],t.requests[0]['input']+read_response(s.folder/(slot+'-draft-response.raw'))['output'])
                self.assertEqual(t.requests[1]['input'][-1]['call_id'],r['tool_call_id'])
                for suffix in ('draft-response.raw','final-response.raw','tool-arguments.raw.json','tool-result.json','final-result.json'):self.assertTrue((s.folder/(slot+'-'+suffix)).is_file())
                summaries.append({'slot':slot,'status':r['status'],'requests':len(t.requests),'tool_calls':r['tool_calls'],'accepted':False})
            self.assertEqual(s.run['status'],'complete_awaiting_review');self.assertEqual(sum(len(a['requests']) for a in s.run['attempts']),8)
            self.assertLess(sum(q['accounted_nano'] for a in s.run['attempts'] for q in a['requests']),SCOPE_CAP)
        save(OUT/'operational-four-profile-demonstration.json',{'kind':'AUTHORED MOCK ONLY; no live AI evidence','ledger':str(l.root.relative_to(ROOT)),'results':summaries,'paid_calls':0})
    def test_complete_pair_reserved_before_first_dispatch(self):
        l=self.ledger()
        with l.claim(self.m,self.grant()) as s:
            r=s.begin('BALANCED');self.assertEqual(r['remaining_pair_reservation'],PAIR_RESERVE)
            s.reserve(r,'draft',first(self.m.case('BALANCED'))[0]);self.assertEqual(r['remaining_pair_reservation'],RESERVE);self.assertEqual(r['requests'][0]['accounted_nano'],RESERVE)
        self.assertEqual(l.load()[0]['runs'][s.identity]['status'],'stopped')
    def test_insufficient_pair_cap_zero_dispatch(self):
        l=self.ledger();t=self.transport()
        with l.claim(self.m,self.grant(cap_nano=PAIR_RESERVE-1)) as s:
            with self.assertRaises(ValueError):run_attempt(s,'BALANCED',t)
        self.assertEqual(t.requests,[])
    def test_ungranted_live_scope_creates_no_live_journal(self):
        self.assertFalse(LIVE.exists())
        with self.assertRaises(ValueError):Ledger().claim(self.m,approval_template(self.m),key_available=True)
        self.assertFalse(LIVE.exists())
    def test_medium_old_scope_expired_and_model_approvals_rejected(self):
        for change in ({'effort':'medium'},{'scope':'stage7c4-tool-revision-low-v1'},{'model':'gpt-4o-mini'},{'expires_utc':(datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat()}):
            with self.assertRaises(ValueError):self.ledger().claim(self.m,self.grant(**change))
    def test_duplicate_scope_alias_and_no_resume(self):
        l=self.ledger();a=self.grant()
        with l.claim(self.m,a):pass
        with self.assertRaises(ValueError):l.claim(self.m,self.grant())
    def test_wrong_order_and_repeat_cannot_dispatch(self):
        for slot in ('LOWER','REGIONAL'):
            t=self.transport(slot)
            with self.ledger().claim(self.m,self.grant()) as s:
                with self.assertRaises(ValueError):run_attempt(s,slot,t)
            self.assertEqual(t.requests,[])
    def test_interruption_retains_pair_and_stops_scope(self):
        l=self.ledger();t=RecordedTransport([TimeoutError('recorded interruption')])
        with l.claim(self.m,self.grant()) as s:
            with self.assertRaises(TimeoutError):run_attempt(s,'BALANCED',t)
            self.assertEqual(s.run['status'],'stopped');r=s.run['attempts'][0];self.assertEqual(r['remaining_pair_reservation']+sum(q['accounted_nano'] for q in r['requests']),PAIR_RESERVE)
        self.assertEqual(len(t.requests),1)
    def test_unknown_usage_and_malformed_multiple_tools_stop(self):
        for mode in ('usage','arguments','multiple','unknown','refusal'):
            v=call_response(self.good())
            if mode=='usage':v['usage']['unreviewed']=1
            elif mode=='arguments':v['output'][-1]['arguments']='{bad'
            elif mode=='multiple':v['output'].append(deepcopy(v['output'][-1]))
            elif mode=='unknown':v['output'][-1]['name']='repair_programme'
            else:v['output']=[{'type':'message','content':[{'type':'refusal','refusal':'Recorded refusal'}]}]
            t=RecordedTransport([v,final_response(self.good())])
            with self.ledger().claim(self.m,self.grant()) as s:
                with self.assertRaises(ValueError):run_attempt(s,'BALANCED',t)
                self.assertEqual(s.run['status'],'stopped');self.assertTrue((s.folder/'BALANCED-draft-response.raw').exists())
            self.assertEqual(len(t.requests),1)
    def test_dynamic_request_mutation_prevented_before_second_dispatch(self):
        l=self.ledger();a=self.m.case('BALANCED');q,_=first(a);t=self.transport()
        with l.claim(self.m,self.grant()) as s:
            r=s.begin('BALANCED');v=receive(s,r,'draft',q,t);d=diagnostic(a,v['output'][-1]['arguments']);save(s.folder/'BALANCED-tool-result.json',d);s.tool_completed(r,d)
            second=final(a,q,v,d);second['input'][-1]['output']='fabricated'
            with self.assertRaises(ValueError):s.reserve(r,'final',second)
        self.assertEqual(len(t.requests),1)
    def test_good_draft_changed_final_is_freshly_rejected(self):
        with self.ledger().claim(self.m,self.grant()) as s:
            r=run_attempt(s,'BALANCED',self.transport(bad=True));self.assertEqual(r['status'],'mandatory_rejection');self.assertTrue(r['mandatory_failures'])
    def test_bad_final_identity_stops_scope(self):
        w=self.good();bad=deepcopy(w);bad['authority_fingerprint']='wrong';t=RecordedTransport([call_response(w),final_response(bad)])
        with self.ledger().claim(self.m,self.grant()) as s:
            with self.assertRaises(ValueError):run_attempt(s,'BALANCED',t)
            self.assertEqual(s.run['status'],'stopped')
    def test_third_dispatch_and_second_diagnostic_are_forbidden(self):
        with self.ledger().claim(self.m,self.grant()) as s:
            run_attempt(s,'BALANCED',self.transport());r=s.run['attempts'][0]
            with self.assertRaises(ValueError):s.reserve(r,'final',first(self.m.case('BALANCED'))[0])
            with self.assertRaises(ValueError):s.tool_completed(r,{'status':'checked'})
    def test_current_bound_source_and_historical_preservation(self):
        self.m.verify();preserve()

def read_response(p):return json.loads(p.read_bytes())

def run(label):
    names=[__name__+'.DurationTests',__name__+'.Operations','experiments.stage8.tests.PolicyTests','experiments.stage8.tests.InteractionTests',
        'experiments.stage7c2.test_readiness.AccountingTests','test_training_review_policy.EvidenceGateTests']
    start=time.perf_counter();stream=io.StringIO();path=OUT/'tests'/(label+'.log');path.parent.mkdir(parents=True,exist_ok=True)
    class Tee:
        def write(self,v):stream.write(v);log.write(v);log.flush()
        def flush(self):log.flush()
    with path.open('x',encoding='utf-8') as log,ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No optimiser')))
        r=unittest.TextTestRunner(stream=Tee(),verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    save(OUT/'tests'/(label+'.json'),{'tests':r.testsRun,'failures':len(r.failures),'errors':len(r.errors),'skips':len(r.skipped),'seconds':time.perf_counter()-start,'output':stream.getvalue(),'paid_calls':0,'sdk_network_database_solver_blocked':True})
    print(stream.getvalue());preserve();raise SystemExit(0 if r.wasSuccessful() else 1)

if __name__=='__main__':run(sys.argv[1])
