"""Offline v3 authority/choice/compiler regression tests. No provider transport."""
from copy import deepcopy
import json,subprocess,sys,unittest
from pathlib import Path
from .domain import Domain,verify_baseline,ROOT
from .fixtures import contexts,authored,provider
from .compiler import compile_strategy
from .provider import Adapter,request_options,MODEL
from .wire import schema,parse,metrics
from .pipeline import run
from .bridge import construct
from experiments.stage6d.contracts import SandboxError,fingerprint
from experiments.stage6d.provider import strategy_schema,decode
from experiments.stage6d.contracts import parse as old_parse

class InterfaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.inputs=contexts()
    def d(self,name='BALANCED'):return Domain(self.inputs[name])
    def rejected(self,response,domain=None):
        with self.assertRaises(SandboxError):compile_strategy(domain or self.d(),response)
    def test_baseline_unchanged(self):self.assertEqual(len(verify_baseline()['sha256']),179)
    def test_four_exact_frozen_profiles(self):
        from experiments.stage6e.manifest import Manifest
        from experiments.stage6e.prescription import context_for
        manifest=Manifest()
        for name in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
            d=self.d(name);c=compile_strategy(d,authored(d));self.assertEqual(c['input_sha256'],fingerprint(self.inputs[name]))
            self.assertEqual(fingerprint(self.inputs[name]),fingerprint(context_for(manifest,name+'-r1')[0]))
            for f in ('objective','priority_muscles','maintenance_muscles','phase_objective','recovery','calibration_requirements'):
                self.assertEqual(c['normalized_strategy_v2'][f],d.base[f])
            self.assertEqual(c['authoritative_facts']['workload_budget'],d.context['workload_budget'])
            self.assertEqual(c['raw_strategy_v2']['maintenance_muscles'],[])
    def test_historical_original_rejected(self):
        raw=json.loads((ROOT/'docs/fixtures/stage6e-live-2026-12-11/parsed-original-strategy.json').read_text())
        d=self.d();value=old_parse(raw,strategy_schema(d.context,d.entries))
        with self.assertRaisesRegex(SandboxError,'Priority and maintenance'):decode(value,d.context,d.entries)
        self.rejected(raw,d)
    def test_no_ai_owned_facts(self):
        d=self.d();s=schema(d)['properties']
        for field in ('objective','priority_muscles','maintenance_muscles','phase','recovery','workload_budget','availability'):
            self.assertNotIn(field,s);r=authored(d);r[field]=[];self.rejected(r,d)
    def test_priority_lower_and_regional(self):
        self.assertIn('quads',self.d('LOWER').base['priority_muscles'])
        self.assertIn('side_delts',self.d('REGIONAL').base['priority_muscles'])
    def test_beginner_calibration_owned(self):
        d=self.d('BEGINNER');c=compile_strategy(d,authored(d));self.assertEqual(c['raw_strategy_v2']['phase_objective'],'establish_baseline')
    def test_missing_exact_no_special_schema(self):
        for n in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
            d=self.d(n);self.assertFalse(any(d.special.values()));self.assertEqual(metrics(schema(d))['anyof_variants'],0)
    def test_no_calibration_without_exact(self):
        d=self.d();r=authored(d);r['sessions']['Monday']['purpose']='calibration';self.rejected(r,d)
    def test_fabricated_reference_rejected(self):
        d=self.d();r=authored(d);r['sessions']['Monday']['evidence_ref']='none';self.rejected(r,d)
    def test_fabricated_special_rejected(self):
        d=self.d('EXACT_SPECIAL');r=authored(d);r['sessions']['Monday']={'special_option_id':'cal-fabricated','rationale':'Unsupported made-up reference.'};self.rejected(r,d)
    def test_positive_exact_special(self):
        d=self.d('EXACT_SPECIAL');token=next(iter(d.special['Monday']));r=authored(d);r['sessions']['Monday']={'special_option_id':token,'rationale':'Authored supported exact-variant calibration test.'};c=compile_strategy(d,r)
        self.assertEqual(c['raw_strategy_v2']['single_sessions']['Monday'],d.special['Monday'][token]);self.assertEqual(c['raw_strategy_v2']['session_purposes']['Monday'],['calibration'])
        self.assertEqual(metrics(schema(d))['anyof_variants'],2)
    def test_special_is_optional(self):
        d=self.d('EXACT_SPECIAL');self.assertEqual(compile_strategy(d,authored(d))['raw_strategy_v2']['single_sessions'],{})
    def test_special_and_normal_mutually_exclusive(self):
        d=self.d('EXACT_SPECIAL');r=authored(d);r['sessions']['Monday']['special_option_id']=next(iter(d.special['Monday']));self.rejected(r,d)
    def test_stale_exact_has_no_special(self):
        x=deepcopy(self.inputs['EXACT_SPECIAL']);x['recent_results'][0]['date']='2026-11-01';self.assertFalse(any(Domain(x).special.values()))
    def test_incomplete_exact_has_no_special(self):
        x=deepcopy(self.inputs['EXACT_SPECIAL']);x['recent_results'][0]['sets'][0]['completed']=False;self.assertFalse(any(Domain(x).special.values()))
    def test_regional_conflict_before_provider(self):
        p=provider({});r=run(self.inputs['LATS_CONFLICT'],p,synthetic=True);self.assertEqual(r['failure']['code'],'regional_catalogue_conflict');self.assertEqual(r['provider_records'],[])
    def test_unsupported_upper_chest(self):
        x=deepcopy(self.inputs['BALANCED']);x['profile']['specific_focus']='Upper chest'
        from experiments.stage6c1.focus import parse_focus
        self.assertTrue(parse_focus(x['profile']['specific_focus'])['unsupported_detail'])
        with self.assertRaises(SandboxError):Domain(x)
    def test_invalid_day(self):
        d=self.d();r=authored(d);r['sessions']['Sunday']=r['sessions']['Monday'];self.rejected(r,d)
    def test_hard_availability_preserved(self):
        d=self.d('HARD_TIME');c=compile_strategy(d,authored(d));self.assertEqual(c['authoritative_facts']['availability'],d.times)
        for v in d.times.values():self.assertEqual(v['mode'],'hard');self.assertLessEqual(v['hard_minutes'],v['target_minutes'])
    def test_no_restricted_when_long(self):
        d=self.d();self.assertTrue(all('restricted' not in p for p in d.purposes.values()))
    def test_invalid_exercise(self):
        d=self.d();r=authored(d);r['exercise_preferences']=[{'option_id':'horizontal_push:invented','rank':3}];self.rejected(r,d)
    def test_family_identity_binding(self):
        d=self.d();r=authored(d);r['exercise_preferences']=[{'option_id':'squat:barbell_bench','rank':3}];self.rejected(r,d)
    def test_avoid_excluded(self):
        x=deepcopy(self.inputs['BALANCED']);x['exercise_preferences']={'avoid':['barbell_bench'],'prefer':[]};d=Domain(x);self.assertNotIn('horizontal_push:barbell_bench',d.exercise_options)
    def test_more_than_eight_preferences(self):
        d=self.d();r=authored(d);r['exercise_preferences']=[{'option_id':k,'rank':1} for k in list(d.exercise_options)[:12]];self.assertEqual(len(compile_strategy(d,r)['raw_strategy_v2']['exercise_rankings']),12)
    def test_empty_preferences_valid(self):
        d=self.d();self.assertEqual(compile_strategy(d,authored(d))['raw_strategy_v2']['exercise_rankings'],{})
    def test_duplicate_exercise(self):
        d=self.d();r=authored(d);row={'option_id':next(iter(d.exercise_options)),'rank':1};r['exercise_preferences']=[row,row];self.rejected(r,d)
    def test_duplicate_family(self):
        d=self.d();r=authored(d);f=next(iter(d.families));r['preferred_families']=[f,f];self.rejected(r,d)
    def test_rank_bounds(self):
        d=self.d();r=authored(d)
        for rank in (4,-4,True,2.1):r['exercise_preferences']=[{'option_id':next(iter(d.exercise_options)),'rank':rank}];self.rejected(r,d)
    def test_duplicate_reviews(self):
        d=self.d('BEGINNER');r=authored(d);row={'category':d.review_categories[0],'rationale':'Request a later independent review.'};r['review_requests']=[row,row];self.rejected(r,d)
    def test_contextual_reviews(self):
        d=self.d('BEGINNER');r=authored(d);r['review_requests']=[{'category':'calibration','rationale':'Request supported calibration review.'}];self.assertEqual(compile_strategy(d,r)['raw_strategy_v2']['exception_review_requests'],['calibration'])
        r['review_requests'][0]['category']='time';self.rejected(r,d)
    def test_numerical_override(self):
        d=self.d()
        for field in ('sets','load_kg','session_minutes','budget','max_sets'):
            r=authored(d);r[field]=100;self.rejected(r,d)
    def test_bad_json(self):
        for raw in ('{','{"version":3,"version":3}','{"version":NaN}'):
            self.rejected(raw)
    def test_missing_field(self):
        d=self.d();r=authored(d);del r['sessions'];self.rejected(r,d)
    def test_weak_rationale_rejected_not_repaired(self):
        d=self.d();r=authored(d);r['weekly_rationale']='';self.rejected(r,d)
    def test_domain_tamper(self):
        d=self.d();d.facts['phase']='fake'
        with self.assertRaises(SandboxError):compile_strategy(d,authored(d))
    def test_compiled_tamper(self):
        d=self.d();c=compile_strategy(d,authored(d));c['raw_strategy_v2']['maintenance_muscles']=['calves']
        with self.assertRaises(SandboxError):construct(d.input,c,constructor=lambda *a,**k:None)
    def test_raw_failure_retained(self):
        d=self.d();r=authored(d);r['sets']=100;a=Adapter(provider(r))
        with self.assertRaises(SandboxError):a.get(d)
        self.assertEqual(a.records[0]['original_response'],r);self.assertEqual(a.records[0]['status'],'rejected')
    def test_only_exact_mock(self):
        with self.assertRaises(SandboxError):Adapter(object())
    def test_explicit_synthetic(self):
        with self.assertRaises(ValueError):run(self.inputs['BALANCED'],provider({}))
    def test_documented_schema_limits_and_model(self):
        self.assertEqual(MODEL,'gpt-4o-mini')
        for name in ('BALANCED','LOWER','REGIONAL','BEGINNER','EXACT_SPECIAL'):
            options,size=request_options(self.d(name));self.assertLess(size['json_bytes'],30000);self.assertLess(size['local_schema_metrics']['enum_values'],1000);self.assertFalse(size['remote_acceptance_verified'])
    def test_actual_c2_compatibility(self):
        from experiments.stage6c2.strategy import validate
        d=self.d();c=compile_strategy(d,authored(d));self.assertEqual(validate(c['raw_strategy_v2'],d.context,d.entries),c['normalized_strategy_v2'])
    def test_missing_constructed_day_rejected_and_preserved(self):
        d=self.d();r=authored(d);fake={'status':'awaiting_qualitative_review','raw':{'unaccepted_test_marker':True},'purposes':{'Tuesday':'upper'}}
        result=run(d.input,provider(r),synthetic=True,constructor=lambda *a,**k:deepcopy(fake))
        self.assertEqual(result['status'],'construction_bridge_rejected');self.assertEqual(result['construction'],fake);self.assertFalse(result['accepted'])
    def test_standalone_import(self):
        x=subprocess.run([sys.executable,'-B','-c','from experiments.stage6e1.fixtures import contexts; print(len(contexts()))'],cwd=ROOT,capture_output=True,text=True);self.assertEqual(x.returncode,0,x.stderr);self.assertEqual(x.stdout.strip(),'8')

if __name__=='__main__':unittest.main()
