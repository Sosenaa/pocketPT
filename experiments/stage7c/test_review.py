"""Transport-free adversaries. Contract units reuse freshly independently built facts;
separate adapter tests always rebuild them through real materialisation.
"""
from .evidence import OUT,read,verify
from .study import authority,authored,blank,concern,rec
from .adapter import rebuild,Authority,reference
from .contract import validate
from .revision import revise,compile_recommendations
from .pilot import ReviewAdapter,request
from coaching.adapters.provider import MockProvider
from copy import deepcopy
from unittest.mock import patch
import unittest,uuid,json

class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows={r['id']:r for r in read(OUT/'manifest.json')['cases']};cls.auth={};cls.b={};cls.v={}
        for key in ('A01','A03','A07','NO','EQ'):
            a=authority(cls.rows[key]);b=rebuild(a);cls.auth[key]=a;cls.b[key]=b;cls.v[key]=authored(cls.rows[key],b)
    def check(self,value,key='A01'):
        with patch('experiments.stage7c.contract.rebuild',return_value=deepcopy(self.b[key])):return validate(self.auth[key],value)
    def bad(self,fn,key='A01'):
        value=deepcopy(self.v[key]);fn(value)
        with self.assertRaises(ValueError):self.check(value,key)
    def test_legitimate_uncertain_contextual_review(self):self.assertFalse(self.check(self.v['A01'])['accepted'])
    def test_all_areas_required(self):self.bad(lambda v:v['candidate_assessments'][0]['areas'].pop())
    def test_duplicate_candidate(self):self.bad(lambda v:v['candidate_assessments'].__setitem__(1,deepcopy(v['candidate_assessments'][0])))
    def test_invented_exercise(self):self.bad(lambda v:v['concerns'][0].update(exercise_key='imaginary_lift'))
    def test_wrong_actual_day(self):self.bad(lambda v:v['concerns'][0].update(day='Sunday'))
    def test_wrong_day_anchor(self):
        def change(v):v['concerns'][0]['evidence']=[reference(self.b['A01'],'A','/day_exercises/Monday')]
        self.bad(change)
    def test_incorrect_workload(self):self.bad(lambda v:v['concerns'][0]['evidence'][0].update(pointer='/workload/chest/direct_sets',value_json='999'))
    def test_another_candidate_reference(self):self.bad(lambda v:v['concerns'][0]['evidence'][0].update(candidate='L'))
    def test_forged_programme_fingerprint(self):self.bad(lambda v:v['candidate_assessments'][0].update(programme_fingerprint='f'*64))
    def test_cross_candidate_fingerprint(self):self.bad(lambda v:v['candidate_assessments'][0].update(programme_fingerprint=self.b['A01']['candidates']['A']['programme_fingerprint']))
    def test_forged_catalogue(self):self.bad(lambda v:v['candidate_assessments'][-1].update(catalogue_version=self.b['A01']['candidates']['L']['catalogue_version']))
    def test_forged_bundle(self):self.bad(lambda v:v.update(bundle_fingerprint='f'*64))
    def test_invented_observation(self):self.bad(lambda v:v['concerns'][0]['evidence'][0].update(candidate='ATHLETE',pointer='/assessed_context/checkins',value_json='[{"recovery":"good"}]'))
    def test_false_physiological_certainty(self):self.bad(lambda v:v.update(rationale='This guarantees growth and is physiologically superior.'))
    def test_untyped_athlete_claim(self):self.bad(lambda v:v.update(rationale='The athlete reports excellent recovery and tolerates this workload.'))
    def test_load_suggestion(self):self.bad(lambda v:v['recommendations'][0].update(rationale='Increase the load to 100 kg immediately.'))
    def test_numerical_prescription_override(self):self.bad(lambda v:v['recommendations'][0].update(sets=5))
    def test_budget_override(self):self.bad(lambda v:v.update(workload_budget={'chest':100}))
    def test_mandatory_commitment_override(self):self.bad(lambda v:v['recommendations'][0].update(kind='reconsider_purpose',option_id='',rank=0,day='Sunday',purpose='upper'))
    def test_unoffered_equipment(self):self.bad(lambda v:v['recommendations'][0].update(option_id='horizontal_push:imaginary_machine',rank=3))
    def test_aligned_seated_not_silently_added_to_v3(self):self.bad(lambda v:v['recommendations'][0].update(option_id='knee_flexion:seated_leg_curl',rank=3))
    def test_rank_outside_bounded_authority(self):self.bad(lambda v:v['recommendations'][0].update(rank=4))
    def test_unsupported_response_version(self):self.bad(lambda v:v.update(version=2))
    def test_invalid_favourable_review(self):
        self.bad(lambda v:(v.update(decision='suitable_pending_acceptance',selected_candidate='N'),v['candidate_assessments'][0].update(disposition='suitable_pending')),'NO')
    def test_conflicting_decision_rationale(self):self.bad(lambda v:v.update(decision='suitable_pending_acceptance',selected_candidate='A'))
    def test_unbounded_revision_array(self):self.bad(lambda v:v.update(recommendations=v['recommendations']*5))
    def test_duplicate_conflicting_recommendations(self):self.bad(lambda v:v['recommendations'].append({**v['recommendations'][0],'rank':-3}))
    def test_unrelated_recommendation_concern(self):self.bad(lambda v:v['recommendations'][0].update(concern_ids=['not_a_concern']))
    def test_duplicate_fact_json(self):self.bad(lambda v:v['concerns'][0]['evidence'][0].update(value_json='{"x":1,"x":2}'))
    def test_nonfinite_fact(self):self.bad(lambda v:v['concerns'][0]['evidence'][0].update(value_json='NaN'))
    def test_noncanonical_pointer(self):self.bad(lambda v:v['concerns'][0]['evidence'][0].update(pointer='/complete_programme/weeks/-1'))
    def test_false_missing_information(self):self.bad(lambda v:v['recommendations'][0].update(kind='ask_information',option_id='',rank=0,information_key='nonexistent_missing_field'))
    def test_no_clear_preference_cannot_hide_concerns(self):self.bad(lambda v:v.update(decision='no_clear_preference'))
    def test_equal_alternatives_no_preference(self):self.assertEqual(self.check(self.v['EQ'],'EQ')['review']['decision'],'no_clear_preference')
    def test_duplicate_models_not_independent_preference(self):self.bad(lambda v:v.update(decision='prefer_candidate',selected_candidate='A'),'EQ')
    def test_single_candidate_no_comparative_preference(self):self.bad(lambda v:v.update(decision='prefer_candidate',selected_candidate='A'),'A07')
    def test_valid_day_level_concern_without_exercise(self):
        value=deepcopy(self.v['A01']);value['concerns'][0]['exercise_key']='';self.check(value)
    def test_unknown_loads_are_not_automatic_failure(self):self.assertEqual(self.check(self.v['A07'],'A07')['review']['decision'],'suitable_pending_acceptance')
    def test_no_acceptance_or_quality_score_field(self):self.bad(lambda v:v.update(quality_score=100,accepted=True))
    def test_explicit_policy_review_not_pretend_execution(self):
        value=deepcopy(self.v['A01']);value['recommendations']=[rec('A',value['concerns'][0]['id'],'specialist_policy_review')]
        self.assertEqual(self.check(value)['recommendation_effects'][0]['representation'],'unrepresentable_specialist_review')
    def test_safe_numeric_facts_remain_in_references(self):
        value=deepcopy(self.v['A01']);value['concerns'][0]['evidence'].append(reference(self.b['A01'],'A','/workload/hamstrings/direct_sets'));self.check(value)

class AdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.row=next(r for r in read(OUT/'manifest.json')['cases'] if r['id']=='A01')
    def test_corrected_and_legacy_materialisation(self):
        b=rebuild(authority(self.row));self.assertTrue(b['candidates']['A']['eligible_for_favour']);self.assertTrue(b['candidates']['L']['eligible_for_favour'])
    def test_constructor_flags_and_summaries_ignored(self):
        a=authority(self.row);records=a.snapshot()['records'];records['A']['candidate'].update(independent_valid=False,actual_minutes={'Monday':99999},accepted=True)
        b=rebuild(a,records);self.assertTrue(b['candidates']['A']['eligible_for_favour']);self.assertNotEqual(b['candidates']['A']['durations'],{'Monday':99999})
    def test_forged_candidate_version(self):
        a=authority(self.row);r=a.snapshot()['records'];r['A']['candidate']['catalogue_contract']['version']='forged'
        with self.assertRaises(ValueError):rebuild(a,r)
    def test_forged_context(self):
        a=authority(self.row);r=a.snapshot()['records'];r['A']['input']['profile']['session_minutes']=200
        with self.assertRaises(ValueError):rebuild(a,r)
    def test_forged_raw_programme(self):
        a=authority(self.row);r=a.snapshot()['records'];r['A']['candidate']['raw']['workouts']['Monday']['exercises']=[]
        with self.assertRaises(ValueError):rebuild(a,r)
    def test_cross_version_substitution(self):
        a=authority(self.row);r=a.snapshot()['records'];r['A']=deepcopy(r['L'])
        with self.assertRaises(ValueError):rebuild(a,r)
    def test_mutated_trusted_scope(self):
        a=authority(self.row);a.data['expected']['A']['cap']=1000
        with self.assertRaises(ValueError):rebuild(a)
    def test_invalid_flags_cannot_make_programme_valid(self):
        r=deepcopy(self.row);c=r['records']['A']['candidate'];c['raw']['allocation']['Monday'][0]['working_sets']=100
        c.update(independent_valid=True,ready_for_acceptance=True)
        b=rebuild(authority(r));self.assertFalse(b['candidates']['A']['eligible_for_favour'])
    def test_forged_independent_role(self):
        r=deepcopy(self.row);c=r['records']['A']['candidate'];c['raw']['workouts']['Monday']['exercises'][0]['role']='isolation'
        b=rebuild(authority(r));self.assertFalse(b['candidates']['A']['eligible_for_favour'])

class RevisionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.row=next(r for r in read(OUT/'manifest.json')['cases'] if r['id']=='A01');cls.a=authority(cls.row);cls.b=rebuild(cls.a);cls.v=authored(cls.row,cls.b)
    def test_strategy_change_is_not_client_preference(self):
        original=self.a.snapshot();v=validate(self.a,self.v);p,c,e=compile_recommendations(self.a,v,'A')
        self.assertEqual(original,self.a.snapshot());self.assertEqual(p['original_input'],original['records']['A']['input'])
        self.assertNotEqual(c,original['records']['A']['compiled']);self.assertTrue(all('NOT recorded client preference' in x['provenance'] for x in e))
    def test_explanation_only_has_no_model_effect(self):
        v=deepcopy(self.v);v['recommendations']=[rec('A',v['concerns'][0]['id'],'explain_tradeoff')]
        result=revise(self.a,v,'A',constructor=lambda *a,**k:self.fail('Must not construct metadata-only change'))
        self.assertEqual(result['status'],'no_mathematical_effect');self.assertEqual(result['construction_attempts'],0)
    def test_unrepresentable_has_no_hidden_execution(self):
        v=deepcopy(self.v);v['recommendations']=[rec('A',v['concerns'][0]['id'],'review_regional_coverage')]
        result=revise(self.a,v,'A',constructor=lambda *a,**k:self.fail('Must not construct unrepresentable request'))
        self.assertEqual(result['status'],'unresolved_recommendation')
    def test_single_use_revision_survives_failure(self):
        root=OUT/'test-revisions'/uuid.uuid4().hex;calls=[]
        def failure(*a,**k):calls.append(1);raise RuntimeError('Authored constructor failure retained.')
        with patch('experiments.stage7c.revision.OUT',root):
            result=revise(self.a,self.v,'A',constructor=failure)
            self.assertEqual(result['status'],'unresolved_execution_failure')
            with self.assertRaises(FileExistsError):revise(self.a,self.v,'A',constructor=failure)
        self.assertEqual(len(calls),1)
    def test_reference_cap_boundary_ignores_favourable_flags(self):
        root=OUT/'test-revisions'/uuid.uuid4().hex
        def forged(p,compiled,version,cap):
            c=deepcopy(self.row['records']['A']['candidate']);c['raw']['workouts']['Monday']['exercises'][0]['sets'][-1]['repeat']=30
            c.update(independent_valid=True,accepted=True,volume_reference_cap=9999);return c
        with patch('experiments.stage7c.revision.OUT',root):result=revise(self.a,self.v,'A',constructor=forged)
        self.assertEqual(result['status'],'unresolved_validation');self.assertTrue(result['original_retained']);self.assertFalse(result['accepted'])
    def test_nonapproved_context_cannot_construct(self):
        r=deepcopy(self.row);r['revision_allowed']=False;a=authority(r);v=authored(r,rebuild(a))
        with self.assertRaises(ValueError):revise(a,v,'A',constructor=lambda *a,**k:self.fail('No context grant'))
    def test_historical_string_wire_translates_without_rewriting_history(self):
        row=next(r for r in read(OUT/'manifest.json')['cases'] if r['id']=='P01');a=authority(row);original=a.snapshot();b=rebuild(a);label='X'
        self.assertIsInstance(original['records'][label]['compiled']['compiled']['original_response'],str)
        v=blank(b,'revision_required');day=next(d for d,keys in b['candidates'][label]['day_exercises'].items() if keys);key=b['candidates'][label]['day_exercises'][day][0]
        ident=concern(b,v,label,'redundancy',day=day,key=key)
        from experiments.stage6e2.schedule import plan
        p=plan(row['records'][label]['input'],row['records'][label]['compiled']['schedule']);option=next(k for k,x in p['domain'].exercise_options.items() if x['exercise_key']==key)
        v['recommendations']=[rec(label,ident,'prefer_exercise',option_id=option,rank=3)]
        _,compiled,_=compile_recommendations(a,validate(a,v),label)
        self.assertEqual(compiled['compiled']['normalized_strategy_v2']['exercise_rankings'][key],3);self.assertEqual(a.snapshot(),original)

class PilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.row=next(r for r in read(OUT/'manifest.json')['cases'] if r['id']=='A07');cls.a=authority(cls.row)
    def test_mock_only_adapter_and_raw_retention(self):
        b=rebuild(self.a);raw=authored(self.row,b);adapter=ReviewAdapter(MockProvider(lambda task:raw));result=adapter.review(self.a)
        self.assertFalse(result['accepted']);self.assertEqual(adapter.records[0]['raw_response'],raw);self.assertEqual(adapter.records[0]['actual_paid_usd'],0)
    def test_live_like_provider_rejected_before_task(self):
        with self.assertRaises(ValueError):ReviewAdapter(object())
    def test_provider_failure_not_retried(self):
        calls=[]
        def bad(t):calls.append(1);raise RuntimeError('Authored provider failure')
        adapter=ReviewAdapter(MockProvider(bad))
        with self.assertRaises(RuntimeError):adapter.review(self.a)
        self.assertEqual(len(calls),1);self.assertEqual(adapter.records[0]['status'],'stopped')
    def test_schema_budget_has_reasoning_and_no_live_approval(self):
        o,m=request(self.a);self.assertEqual(o['model'],'gpt-6-luna');self.assertEqual(o['reasoning'],{'effort':'low'});self.assertEqual(o['max_output_tokens'],25000)
        self.assertFalse(m['paid_approval_granted']);self.assertTrue(o['text']['format']['strict']);self.assertEqual(o['tools'],[])

if __name__=='__main__':unittest.main(verbosity=2)
