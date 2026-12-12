"""Focused checks reusing existing recorded transport, ledger and fixture helpers."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
import unittest,uuid,io,time
from copy import deepcopy
from datetime import datetime,timedelta,timezone
from contextlib import ExitStack
from unittest.mock import patch
import stage83_binding as b
from experiments.stage81 import binding,manifest,ledger,adapter
from experiments.stage8 import protocol
from experiments.stage7c4.test_tools import call_response,final_response
from experiments.stage7c4.adapter import RecordedTransport
from experiments.stage7b2.evaluate import guard

class Focused(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.m=b.Manifest(b.read(b.OUT/'frozen/execution-manifest.json'))
    def local_ledger(self):return b.Ledger(b.OUT/'simulated-ledgers'/uuid.uuid4().hex,offline=True)
    def grant(self,**changes):
        a=b.approval_template(self.m,True)
        a.update(approved=True,approval_id='stage81-stage83-mock-'+uuid.uuid4().hex,
            owner_attestation='Transport-free test grant only; never paid owner authority.',
            expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat())
        a.update(changes);return a
    def recordings(self,slot):
        folder=ROOT/'.training-evaluation/stage81-live-ledger/stage81-owner-stage82-low-20261212-01'
        return RecordedTransport([(folder/(slot+'-'+phase+'-response.raw')).read_bytes() for phase in ('draft','final')])
    def test_only_brief_changes_in_exact_historical_request_and_authority(self):
        for slot in b.ORDER:
            a=self.m.case(slot);old,_=binding.first(a);new,_=b.first(a)
            self.assertEqual([k for k in old if old[k]!=new[k]],['instructions'])
            frozen=next(r for r in self.m.data['attempts'] if r['slot']==slot)
            self.assertEqual(new,frozen['prepared_request']);self.assertEqual(a.state(),frozen['authority'])
            before=b.read(ROOT/'.training-evaluation/stage81-readiness/frozen/execution-manifest.json')
            previous=next(r for r in before['attempts'] if r['slot']==slot)
            self.assertEqual(a.token,previous['authority_sha256']);self.assertEqual(new['input'],previous['prepared_request']['input'])
            self.assertEqual(new['tools'],previous['prepared_request']['tools'])
    def test_brief_concise_and_all_guidelines_remain_soft(self):
        self.assertLessEqual(len(b.BRIEF.split()),len(protocol.BRIEF.split())*1.15)
        self.assertLessEqual(len(b.BRIEF.encode()),len(protocol.BRIEF.encode())*1.15)
        for phrase in ('Unknown recovery is not poor recovery','not a requirement','no minimum duration','Never invent','insufficient actual evidence means hold'):
            self.assertIn(phrase,b.BRIEF)
    def test_manifest_and_ungranted_template_have_exact_smaller_scope(self):
        self.assertEqual(self.m.data,b.build());self.assertEqual([r['slot'] for r in self.m.data['attempts']],list(b.ORDER))
        self.assertEqual(self.m.data['max_requests'],4);self.assertEqual(self.m.data['proposed_cap_nano'],2392500000)
        self.assertEqual(self.m.data['request_reserve_nano'],598125000);self.assertEqual(self.m.data['pair_reserve_nano'],1196250000)
        a=b.approval_template(self.m);self.assertFalse(a['approved']);self.assertEqual(a['cap_nano'],2392500000)
        self.assertNotEqual(self.m.hash,b.fingerprint(b.read(ROOT/'.training-evaluation/stage81-readiness/frozen/execution-manifest.json')))
    def test_existing_operational_code_objects_and_shared_globals_unchanged(self):
        for new,old in ((b.first,protocol.initial),(b.continuation,protocol.continuation),(b.final,binding.final),
            (b.run_attempt,adapter.run_attempt),(b.Ledger.claim,ledger.Ledger.claim),(b.Session.reserve,ledger.Session.reserve)):
            self.assertIs(new.__code__,old.__code__)
            self.assertIsNot(new.__globals__,old.__globals__)
        self.assertIs(protocol.initial.__globals__['BRIEF'],protocol.BRIEF)
        self.assertIs(adapter.run_attempt.__globals__['first'],binding.first)
        self.assertIs(b.diagnostic,binding.diagnostic);self.assertIs(b.final_assessment,binding.final_assessment)
        for name in ('load','append'):self.assertIs(getattr(b.Ledger,name),getattr(ledger.Ledger,name))
        for name in ('active','begin','stop','reconcile','tool_completed','complete','__exit__'):
            self.assertIs(getattr(b.Session,name),getattr(ledger.Session,name))
    def test_two_complete_recorded_pairs_exact_bound_diagnostics_and_fresh_validation(self):
        l=self.local_ledger();rows=[]
        with l.claim(self.m,self.grant()) as s:
            for slot in b.ORDER:
                t=self.recordings(slot);r=b.run_attempt(s,slot,t)
                self.assertEqual(len(t.requests),2);self.assertEqual(r['tool_calls'],1)
                self.assertEqual(r['status'],'valid_awaiting_qualitative_review');self.assertFalse(r['accepted'])
                self.assertEqual(t.requests[0]['instructions'],b.BRIEF);self.assertEqual(t.requests[1]['instructions'],b.BRIEF)
                d=b.read(s.folder/(slot+'-tool-result.json'))
                self.assertEqual(t.requests[1]['input'][-1]['output'],b.continuation.__globals__['canonical'](d['assessment']))
                self.assertEqual(t.requests[1],b.read(s.folder/(slot+'-final-request.json')))
                rows.append({'slot':slot,'status':r['status'],'provider_requests':2,'tool_calls':1,'accepted':False})
            self.assertEqual(s.run['status'],'complete_awaiting_review')
            self.assertEqual(sum(len(a['requests']) for a in s.run['attempts']),4)
        b.save(b.OUT/'recorded-compatibility.json',{'kind':'Recorded Stage8.2 responses used as fixtures; NOT new Stage8.3 AI quality evidence',
            'results':rows,'simulated_ledger':str(l.root.relative_to(ROOT)),'paid_calls':0})
    def test_small_pair_budget_and_reservations_are_unchanged(self):
        t=self.recordings('BALANCED')
        with self.local_ledger().claim(self.m,self.grant(cap_nano=1196249999)) as s:
            with self.assertRaises(ValueError):b.run_attempt(s,'BALANCED',t)
            self.assertEqual(s.run['status'],'stopped')
        self.assertEqual(t.requests,[])
        with self.local_ledger().claim(self.m,self.grant()) as s:
            a=s.begin('BALANCED');self.assertEqual(a['remaining_pair_reservation'],1196250000)
            s.reserve(a,'draft',b.first(self.m.case('BALANCED'))[0])
            self.assertEqual(a['remaining_pair_reservation'],598125000);self.assertEqual(a['requests'][0]['accounted_nano'],598125000)
    def test_old_medium_ungranted_and_excess_cap_grants_rejected(self):
        for changes in ({'effort':'medium'},{'scope':'stage81-simplified-fresh-low-v1'},{'cap_nano':2392500001},{'approved':False}):
            with self.assertRaises(ValueError):self.local_ledger().claim(self.m,self.grant(**changes))
        # Read-only rejection: a proposal must not append to the canonical journal.
        with self.assertRaises(ValueError):b.Ledger().claim(self.m,b.approval_template(self.m),key_available=True)
    def test_wrong_order_third_profile_duplicate_scope_and_extra_dispatch_forbidden(self):
        for slot in ('LOWER','REGIONAL','BEGINNER'):
            t=self.recordings('BALANCED')
            with self.local_ledger().claim(self.m,self.grant()) as s:
                # The unchanged adapter's frozen-row lookup raises StopIteration
                # for an omitted slot; ordinary wrong order raises ValueError.
                with self.assertRaises((ValueError,StopIteration)):b.run_attempt(s,slot,t)
                self.assertEqual(s.run['status'],'stopped')
            self.assertEqual(t.requests,[])
        l=self.local_ledger()
        with l.claim(self.m,self.grant()):pass
        with self.assertRaises(ValueError):l.claim(self.m,self.grant())
        with self.local_ledger().claim(self.m,self.grant()) as s:
            b.run_attempt(s,'BALANCED',self.recordings('BALANCED'))
            with self.assertRaises(ValueError):s.reserve(s.run['attempts'][0],'final',b.first(self.m.case('BALANCED'))[0])
            with self.assertRaises(ValueError):s.tool_completed(s.run['attempts'][0],{'status':'checked'})
    def test_final_recomputed_and_operational_failures_stop_without_retry(self):
        a=self.m.case('BALANCED');good=b.read(ROOT/'.training-evaluation/stage81-live-ledger/stage81-owner-stage82-low-20261212-01/BALANCED-tool-arguments.raw.json')['draft']
        bad=deepcopy(good);bad['sessions']['Monday']['exercises'][0]['working'][0]['repeat']=30
        with self.local_ledger().claim(self.m,self.grant()) as s:
            r=b.run_attempt(s,'BALANCED',RecordedTransport([call_response(good),final_response(bad)]))
            self.assertEqual(r['status'],'mandatory_rejection');self.assertTrue(r['mandatory_failures'])
        for response in (TimeoutError('recorded only'),{**call_response(good),'usage':{'unreviewed':1}}):
            t=RecordedTransport([response])
            with self.local_ledger().claim(self.m,self.grant()) as s:
                with self.assertRaises((ValueError,TimeoutError)):b.run_attempt(s,'BALANCED',t)
                self.assertEqual(s.run['status'],'stopped')
            self.assertEqual(len(t.requests),1)
    def test_historical_manifest_sources_programmes_and_paid_journals_unchanged(self):
        b.preserve();manifest.Manifest(b.read(ROOT/'.training-evaluation/stage81-readiness/frozen/execution-manifest.json')).verify()

def run(label):
    stream=io.StringIO();start=time.perf_counter()
    with ExitStack() as stack:
        guard(stack);stack.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No solver')))
        result=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Focused))
    b.save(b.OUT/'tests'/(label+'.json'),{'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),
        'seconds':time.perf_counter()-start,'output':stream.getvalue(),'paid_calls':0,'sdk_network_database_solver_blocked':True})
    print(stream.getvalue());b.preserve();raise SystemExit(0 if result.wasSuccessful() else 1)

if __name__=='__main__':run(sys.argv[1])
