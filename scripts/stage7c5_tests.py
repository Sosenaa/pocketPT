"""Focused recorded-evidence and PROPOSED-policy tests; no paid transport."""
from pathlib import Path
import sys,unittest,io,time,json
from decimal import Decimal
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'scripts'),str(ROOT),str(ROOT/'backend')]
from contextlib import ExitStack
from unittest.mock import patch
from stage7c5_future_policy import duration,classifications,DISPOSITIONS
from stage7c5_review import OUT,MANIFEST,IDENTITY,preserve,decimal_cost,choices
from experiments.stage7c4.evidence import read,save,sha,OUT as READY
from experiments.stage7c4.manifest import Manifest
from experiments.stage7c4.ledger import Ledger
from experiments.stage6d.contracts import fingerprint
from experiments.stage7b2.evaluate import guard

class FutureDurationExamples(unittest.TestCase):
    def test_owner_table(self):
        for minutes in (55,60,60.5,65,70,72):
            with self.subTest(minutes=minutes):
                r=duration(60,str(float(minutes)*60),'preferred',True)
                self.assertEqual(r['disposition'],'fully_compliant' if minutes<=60 else 'acceptable_preference_deviation')
        r=duration(60,4380,'preferred',True);self.assertEqual(r['disposition'],'material_coaching_concern');self.assertTrue(r['revision_required'])
    def test_exact_boundary_no_rounding(self):
        self.assertEqual(duration('60',4320,'preferred',True)['disposition'],'acceptable_preference_deviation')
        self.assertEqual(duration('60','4320.0001','preferred',True)['disposition'],'material_coaching_concern')
        self.assertEqual(duration('60','3600.0001','strict',True)['disposition'],'mandatory_rejection')
    def test_short_and_long_sessions(self):
        for minutes,boundary in ((15,1080),(30,2160),(90,6480),(120,8640)):
            with self.subTest(minutes=minutes):
                self.assertEqual(duration(minutes,boundary,'preferred',True)['disposition'],'acceptable_preference_deviation')
                self.assertTrue(duration(minutes,boundary+1,'preferred',True)['revision_required'])
    def test_unknown_consent_cannot_invent_time(self):
        for mode in ('preferred','unknown'):
            self.assertEqual(duration(60,3630,mode)['disposition'],'clarification_required')
        self.assertEqual(duration(60,3600,'unknown')['disposition'],'fully_compliant')
    def test_refusal_is_binding(self):
        self.assertEqual(duration(60,3630,'preferred',False)['disposition'],'mandatory_rejection')
    def test_explicit_strict_limit_wins(self):
        self.assertEqual(duration(60,3630,'preferred',True,60)['disposition'],'mandatory_rejection')
        self.assertEqual(duration(60,3300,'preferred',True,50)['disposition'],'mandatory_rejection')
    def test_no_compounded_day_tolerance(self):
        r=duration(60,3601,'preferred',True,60);self.assertEqual(r['effective_max_seconds'],'3600');self.assertTrue(r['revision_required'])
    def test_invalid_inputs(self):
        for value in (True,False,0,-1,'NaN','Infinity','bad'):
            for field in ('preferred','actual'):
                with self.subTest(value=value,field=field),self.assertRaises(ValueError):duration(value if field=='preferred' else 60,value if field=='actual' else 3300,'preferred',True)
        with self.assertRaises(ValueError):duration(60,3600,'preferred','yes')
        with self.assertRaises(ValueError):duration(60,3600,'automatic',True)
    def test_no_acceptance_or_registration(self):
        r=duration(60,3600,'strict');self.assertFalse(r['accepted']);self.assertFalse(r['production_registered']);self.assertFalse(r['historical_results_changed']);self.assertIn(r['disposition'],DISPOSITIONS)
    def test_caller_input_unmodified(self):
        v={'preferred_minutes':60,'actual_seconds':3900,'mode':'preferred','consent':True};before=dict(v);duration(**v);self.assertEqual(v,before)

class ConstraintClassification(unittest.TestCase):
    def test_all_identified_requirements_traceable(self):
        rows=classifications();self.assertEqual(len({r['id'] for r in rows}),len(rows));self.assertEqual({r['proposed_category'] for r in rows},{'A','B','C','D'})
        fields=('current_source_and_validator','current_model_communication','current_rejection_behaviour','intended_product_purpose','required_evidence_or_consent','consequences_of_deviation','proposed_future_disposition')
        for r in rows:
            self.assertTrue(all(isinstance(r[k],str) and r[k].strip() for k in fields));self.assertTrue(r['historical_enforcement_unchanged']);self.assertTrue(r['proposal_not_implemented'])
    def test_true_limits_do_not_become_preferences(self):
        rows={r['id']:r for r in classifications()}
        for k in ('strict_duration','identity','screening','equipment_exclusions','committed_days','workload_ceiling_anchor','unknown_load_progression','tool_and_spend_limits'):self.assertEqual(rows[k]['proposed_category'],'A')
        self.assertEqual(rows['preferred_duration']['proposed_category'],'B');self.assertEqual(rows['reference_total_cap']['proposed_category'],'D')
    def test_future_proposal_cannot_rewrite_current_cap(self):
        m=Manifest(read(READY/'frozen/low-manifest.json'));self.assertEqual(m.hash,MANIFEST)
        self.assertEqual([m.case(slot)['authority'].base.data['reference']['cap'] for slot in ('BALANCED','LOWER')],[53,56])

class RetainedLiveEvidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state,cls.events,_=Ledger().load();cls.scope=cls.state['runs'][IDENTITY]
        cls.folder=Ledger().root/IDENTITY;cls.seal=read(OUT/'journal-seal.json')
    def test_only_low_four_serial_reconciled_requests(self):
        self.assertEqual(set(self.state['runs']),{IDENTITY});self.assertEqual(self.events,24);self.assertEqual(self.scope['status'],'complete_awaiting_review')
        self.assertEqual(self.scope['approval']['effort'],'low');self.assertEqual([a['slot'] for a in self.scope['attempts']],['BALANCED','LOWER'])
        for a in self.scope['attempts']:
            self.assertEqual([q['phase'] for q in a['requests']],['draft','final']);self.assertTrue(all(q['status']=='reconciled' for q in a['requests']));self.assertEqual(a['tool_calls'],1)
    def test_decimal_usage_independent(self):
        rows=read(OUT/'review-v2/request-measurements.json');self.assertEqual(len(rows),4)
        for row in rows:self.assertEqual(decimal_cost(row['complete_usage']),(row['standard_usage_derived_nano'],row['accounted_upper_nano']))
        self.assertEqual(sum(r['standard_usage_derived_nano'] for r in rows),13685475)
        self.assertLess(sum(r['accounted_upper_nano'] for r in rows),self.scope['approval']['cap_nano'])
    def test_original_draft_final_and_correlation(self):
        for slot in ('BALANCED','LOWER'):
            r=read(OUT/'review-v2/full'/(slot+'-complete-comparison.json'));q=r['live_saved_result']
            self.assertEqual(fingerprint(r['candidates']['DRAFT']['wire']),r['tool_result']['draft_sha256']);self.assertEqual(q['draft_sha256'],r['tool_result']['draft_sha256'])
            self.assertTrue(r['all_unaccepted']);self.assertIsNone(q['publication']);self.assertFalse(r['screening']['private_alpha_screening_passed'])
    def test_lower_ignored_working_allocation_feedback(self):
        r=read(OUT/'review-v2/full/LOWER-complete-comparison.json')
        self.assertTrue(r['clinical_choices_unchanged_after_tool']);self.assertEqual(choices(r['candidates']['DRAFT']['wire']),choices(r['candidates']['FINAL']['wire']))
        self.assertEqual(r['candidates']['FINAL']['frozen_result']['status'],'prescription_rejected')
        self.assertEqual(len(r['candidates']['FINAL']['measured']['workload_violations']),7)
    def test_clarification_does_not_invent_a_final_workout(self):
        r=read(OUT/'review-v2/full/BALANCED-complete-comparison.json');f=r['candidates']['FINAL']
        self.assertEqual(f['wire']['decision'],'needs_information');self.assertFalse(f['measured']['performed']);self.assertTrue(all(not s['exercises'] for s in f['wire']['sessions'].values()))
        self.assertTrue(r['candidates']['PYTHON_CONTROL']['measured']['reference_cap_pass'])
    def test_neutral_choices_are_not_sanitised(self):
        for slot in ('BALANCED','LOWER'):
            r=read(OUT/'review-v2/full'/(slot+'-complete-comparison.json'));mapping=read(OUT/'review-v2'/(slot+'-neutral-mapping-SEPARATE.json'))
            for label,key in mapping.items():
                n=read(OUT/'review-v2/neutral'/slot/(label+'.json'))
                self.assertEqual(n['clinical_proposal']['sessions'],r['candidates'][key]['wire']['sessions'])
            self.assertFalse(read(OUT/'review-v2/neutral'/slot/'blank-review-form.json')['assessment_complete'])
    def test_consumed_scope_cannot_be_reused(self):
        before=Ledger().path.read_bytes();m=Manifest(read(READY/'frozen/low-manifest.json'))
        with self.assertRaises(ValueError):Ledger().claim(m,self.scope['approval'],key_available=True)
        self.assertEqual(Ledger().path.read_bytes(),before)
    def test_medium_ungranted_cannot_create_run(self):
        before=Ledger().path.read_bytes();m=Manifest(read(READY/'frozen/medium-manifest.json'));a=read(READY/'frozen/medium-approval-UNGRANTED.json')
        self.assertFalse(a['approved'])
        with self.assertRaises(ValueError):Ledger().claim(m,a,key_available=True)
        self.assertEqual(Ledger().path.read_bytes(),before)
    def test_journal_and_history_preserved(self):
        self.assertEqual(sha(Ledger().path.read_bytes()),self.seal['sha256']);preserve()

def run():
    names=[__name__+'.FutureDurationExamples',__name__+'.ConstraintClassification',__name__+'.RetainedLiveEvidence',
        'experiments.stage7c2.test_readiness.AccountingTests','test_training_review_policy.EvidenceGateTests',
        'experiments.stage7c4.test_tools.DiagnosticTests.test_exact_lower_30_second_overrun',
        'experiments.stage7c4.test_tools.DiagnosticTests.test_final_changed_after_favourable_tool_is_rejected',
        'experiments.stage7c4.test_tools.ProtocolTests.test_complete_pair_reservation',
        'experiments.stage7c4.test_tools.ProtocolTests.test_double_execution_or_third_request_denied',
        'experiments.stage7c4.test_tools.ProtocolTests.test_undeclared_dynamic_continuation_cannot_dispatch']
    start=time.perf_counter();stream=io.StringIO();logpath=OUT/'tests/final.log';logpath.parent.mkdir(parents=True,exist_ok=True)
    class Tee:
        def write(self,v):stream.write(v);log.write(v);log.flush()
        def flush(self):log.flush()
    with logpath.open('x',encoding='utf-8') as log,ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No solver')))
        result=unittest.TextTestRunner(stream=Tee(),verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    save(OUT/'tests/final.json',{'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),
        'seconds':time.perf_counter()-start,'suites':names,'output':stream.getvalue(),'provider_calls_during_tests':0,'network_sdk_database_solver_blocked':True})
    save(OUT/'proposed-policy/classifications.json',classifications())
    save(OUT/'proposed-policy/duration-boundaries.json',[{'preferred_minutes':60,'calculated_minutes':m,'result':duration(60,str(Decimal(str(m))*60),'preferred',True)} for m in (55,60,60.5,65,70,72,73)]+
         [{'preferred_minutes':60,'calculated_minutes':60.5,'result':duration(60,3630,'strict')}])
    print(stream.getvalue());raise SystemExit(0 if result.wasSuccessful() else 1)

if __name__=='__main__':run()
