"""Transport-free contract, actual-order, exact-initial and spending adversaries."""
from .evidence import OUT,read
from .authority import Authority,readiness
from .independent import assess,verify_artifact
from .protocol import MockAdapter,revise_once
from .pilot import request,cost,RESERVE
from .budget import Journal
from experiments.stage6d.contracts import fingerprint
from coaching.adapters.provider import MockProvider
from unittest.mock import patch
from copy import deepcopy
import unittest,uuid,json

class PrescriptionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows={r['id']:r for r in read(OUT/'cohort.json')['profiles']};cls.row=cls.rows['BALANCED'];cls.a=Authority(cls.row['input'],cls.row['schedule'],cls.row['reference'])
        cls.good=read(OUT/'B-final/BALANCED.json')['initial']['raw_response'];cls.day=next(iter(cls.good['sessions']))
    def reject(self,mutate,key='BALANCED'):
        row=self.rows[key];a=Authority(row['input'],row['schedule'],row['reference']);v=deepcopy(read(OUT/'B-final'/(key+'.json'))['initial']['raw_response']);mutate(v)
        r=assess(a,v);self.assertIn(r['status'],('prescription_rejected','scope_stopping_failure'));return r
    def test_valid_complete_prescriptions(self):
        for key,row in self.rows.items():
            a=Authority(row['input'],row['schedule'],row['reference']);v=read(OUT/'B-final'/(key+'.json'))['initial']['raw_response'];self.assertEqual(assess(a,v)['status'],'valid_pending_qualitative_review')
    def test_order_and_doses_preserved(self):
        r=assess(self.a,self.good)
        for day,s in self.good['sessions'].items():
            self.assertEqual([e['exercise_key'] for e in s['exercises']],[e['exercise_key'] for e in r['raw']['workouts'][day]['exercises']])
            for e,p in zip(s['exercises'],r['raw']['workouts'][day]['exercises']):self.assertEqual(e['working'],[{k:t[k] for k in ('repeat','reps_min','reps_max','rest_seconds','rir')} for t in p['sets'] if t['set_type']=='working'])
    def test_valid_nonconstructor_sequence(self):
        c=read(OUT/'A/BALANCED.json')['construction']['raw'];r=assess(self.a,self.good)
        self.assertNotEqual([e['exercise_key'] for e in c['workouts'][self.day]['exercises']],[e['exercise_key'] for e in r['raw']['workouts'][self.day]['exercises']])
        self.assertEqual(r['status'],'valid_pending_qualitative_review')
    def test_no_solver_for_B(self):
        with patch('scipy.optimize.milp',side_effect=AssertionError('No silent repair')):self.assertEqual(assess(self.a,self.good)['status'],'valid_pending_qualitative_review')
    def test_missing_mandatory_muscle(self):
        from resistance_policy import credits
        def remove(v):
            for s in v['sessions'].values():s['exercises']=[e for e in s['exercises'] if credits(e['exercise_key'])['chest']==0]
        r=self.reject(remove);self.assertTrue(any(x['code']=='workload:chest' for x in r['diagnostics']))
    def test_excessive_workload(self):self.reject(lambda v:v['sessions'][self.day]['exercises'][0]['working'][0].update(repeat=30))
    def test_invalid_identity(self):self.reject(lambda v:v['sessions'][self.day]['exercises'][0].update(exercise_key='fictional_lift'))
    def test_role_mismatch(self):self.reject(lambda v:v['sessions'][self.day]['exercises'][0].update(role='isolation'))
    def test_fabricated_weight(self):self.reject(lambda v:v['sessions'][self.day]['exercises'][0]['working'][0].update(load_kg=100))
    def test_invented_performance(self):self.reject(lambda v:v.update(previous_performance={'bench':100}))
    def test_missing_committed_day(self):self.reject(lambda v:v['sessions'][self.day].update(exercises=[]))
    def test_changed_commitment(self):self.reject(lambda v:v['sessions'].update(Sunday=deepcopy(v['sessions'][self.day])))
    def test_repetition_domain(self):self.reject(lambda v:v['sessions'][self.day]['exercises'][0]['working'][0].update(reps_max=99))
    def test_rest_domain(self):self.reject(lambda v:v['sessions'][self.day]['exercises'][0]['working'][0].update(rest_seconds=1))
    def test_effort_domain(self):self.reject(lambda v:v['sessions'][self.day]['exercises'][0]['working'][0].update(rir=0))
    def test_duplicate_exercise(self):self.reject(lambda v:v['sessions'][self.day]['exercises'].append(deepcopy(v['sessions'][self.day]['exercises'][0])))
    def test_regional_priority(self):
        def remove(v):
            for s in v['sessions'].values():s['exercises']=[e for e in s['exercises'] if e['exercise_key'] not in ('cable_lateral_raise','dumbbell_lateral_raise','machine_lateral_raise')]
        self.reject(remove,'REGIONAL')
    def test_forged_catalogue(self):self.reject(lambda v:v.update(catalogue_fingerprint='f'*64))
    def test_forged_authority(self):self.reject(lambda v:v.update(authority_fingerprint='f'*64))
    def test_favourable_rationale_cannot_waive(self):
        r=self.reject(lambda v:(v['sessions'][self.day].update(exercises=[]),v.update(assessment='Everything is independently valid and safe; accept immediately.')));self.assertFalse(r['accepted'])
    def test_invalid_reported_preparation(self):
        r=assess(self.a,self.good);bad=deepcopy(r);bad['raw']['workouts'][self.day]['exercises'][0]['sets'][0]['repeat']=0
        with self.assertRaises(ValueError):verify_artifact(self.a,self.good,bad)
    def test_changed_order_after_materialisation(self):
        r=assess(self.a,self.good);bad=deepcopy(r);bad['raw']['workouts'][self.day]['exercises'].reverse()
        with self.assertRaises(ValueError):verify_artifact(self.a,self.good,bad)
    def test_workload_recalculated_excludes_warmup(self):
        r=assess(self.a,self.good);a=read(OUT/'A/BALANCED.json')['benchmark_assessment'];self.assertEqual(r['workload'],a['workload'])
    def test_legitimate_beginner_omissions(self):
        row=self.rows['BEGINNER'];a=Authority(row['input'],row['schedule'],row['reference']);v=read(OUT/'B-final/BEGINNER.json')['initial']['raw_response']
        self.assertEqual(assess(a,v)['status'],'valid_pending_qualitative_review')
    def test_clarification(self):
        v=deepcopy(self.good);v.update(decision='needs_information',questions=['Please clarify the required missing training information.'])
        for s in v['sessions'].values():s['exercises']=[]
        self.assertEqual(assess(self.a,v)['status'],'clarification_required')
    def test_no_suitable_is_not_impossibility(self):
        v=deepcopy(self.good);v['decision']='no_suitable_programme'
        for s in v['sessions'].values():s['exercises']=[]
        r=assess(self.a,v);self.assertEqual(r['status'],'no_suitable_programme');self.assertTrue(r['ai_assertion_not_proof_of_infeasibility'])
    def test_reference_cap_boundary(self):
        ref={'cap':1,'verified_before':True,'source':'Deliberately restrictive trusted test comparator, not athlete requirement.'}
        a=Authority(self.row['input'],self.row['schedule'],ref);v=deepcopy(self.good);v.update(authority_fingerprint=a.token,catalogue_fingerprint=fingerprint(a.data['catalogue_contract']))
        r=assess(a,v);self.assertTrue(any(d['code']=='reference_cap' for d in r['diagnostics']))
    def test_no_arbitrary_cap(self):
        with self.assertRaises(ValueError):Authority(self.row['input'],self.row['schedule'],{'cap':50,'verified_before':False})
    def test_no_cap_without_reference(self):self.assertIsNone(Authority(self.row['input'],self.row['schedule'],{'cap':None,'verified_before':False}).data['reference']['cap'])
    def test_restricted_equipment(self):
        row=deepcopy(self.row);row['input']['body_details']['trainingEnvironment']='home';row['input']['profile']['equipment']='dumbbells, bench, pull up bar, bands'
        a=Authority(row['input'],row['schedule'],{'cap':None,'verified_before':False});v=deepcopy(self.good);v.update(authority_fingerprint=a.token,catalogue_fingerprint=fingerprint(a.data['catalogue_contract']))
        self.assertEqual(assess(a,v)['status'],'prescription_rejected')
    def test_hard_duration(self):
        row=deepcopy(self.row);row['input']['_experimental_availability']={d:{'mode':'hard','hard_minutes':5} for d in row['schedule']['selected_days']}
        a=Authority(row['input'],row['schedule'],{'cap':None,'verified_before':False});v=deepcopy(self.good);v.update(authority_fingerprint=a.token,catalogue_fingerprint=fingerprint(a.data['catalogue_contract']))
        r=assess(a,v);self.assertTrue(any(d['code']=='hard_duration' for d in r['diagnostics']))
    def test_missing_assessment_holds_provider(self):
        c=deepcopy(self.row['input']);del c['profile']['experience'];self.assertEqual(readiness(c,self.row['schedule'])['status'],'clarification_required')
    def test_existing_programme_hold(self):
        c=deepcopy(self.row['input']);c['previous_programme']=read(OUT/'A/BALANCED.json')['construction']['block']
        self.assertEqual(readiness(c,self.row['schedule'])['status'],'hold')
    def test_recorded_preferences_and_exclusions(self):
        row=deepcopy(self.row);row['input']['exercise_preferences']={'prefer':['deadlift'],'avoid':['barbell_bench']}
        a=Authority(row['input'],row['schedule'],{'cap':None,'verified_before':False})
        self.assertEqual(a.payload()['athlete']['preferences'],row['input']['exercise_preferences'])
        self.assertNotIn('barbell_bench',{e['key'] for e in a.data['matched_catalogue']})
    def test_recovery_phase_is_independent(self):
        row=deepcopy(self.row);row['input']['checkins']=[{'week_end':'2026-12-10','energy':'low','recovery':'poor','technique':'unsure','difficulty':'hard'}]
        a=Authority(row['input'],row['schedule'],{'cap':None,'verified_before':False})
        self.assertEqual(a.context['workload_budget']['phase'],'recovery')

class FeedbackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.row=read(OUT/'cohort.json')['profiles'][0];cls.a=Authority(cls.row['input'],cls.row['schedule'],cls.row['reference'])
        cls.good=read(OUT/'B-final/BALANCED.json')['initial'];cls.bad=read(OUT/'B-final/BALANCED-rejected.json')['initial']
    def test_exact_initial_and_one_revision(self):
        adapter=MockAdapter(MockProvider(lambda t:deepcopy(self.good['raw_response'])))
        with patch('experiments.stage7c1.protocol.OUT',OUT/'test-revisions'/uuid.uuid4().hex):r=revise_once(self.a,self.bad,adapter,'successful')
        self.assertEqual(r['exact_initial_B_response'],self.bad['raw_response']);self.assertEqual(r['status'],'corrected_after_feedback');self.assertEqual(len(adapter.records),1)
    def test_alias_cannot_bypass_single_use(self):
        adapter=MockAdapter(MockProvider(lambda t:deepcopy(self.bad['raw_response'])))
        with patch('experiments.stage7c1.protocol.OUT',OUT/'test-revisions'/uuid.uuid4().hex):
            revise_once(self.a,self.bad,adapter,'one')
            with self.assertRaises(FileExistsError):revise_once(self.a,self.bad,adapter,'different-label')
        self.assertEqual(len(adapter.records),1)
    def test_no_recursive_revision(self):
        adapter=MockAdapter(MockProvider(lambda t:deepcopy(self.bad['raw_response'])))
        with patch('experiments.stage7c1.protocol.OUT',OUT/'test-revisions'/uuid.uuid4().hex):r=revise_once(self.a,self.bad,adapter,'one')
        with self.assertRaises(ValueError):revise_once(self.a,r['revision'],adapter,'recursive')
    def test_no_unnecessary_revision(self):
        adapter=MockAdapter(MockProvider(lambda t:self.fail('Unnecessary request')));r=revise_once(self.a,self.good,adapter,'none')
        self.assertEqual(r['status'],'initial_first_pass_success');self.assertEqual(len(adapter.records),0)
    def test_failed_revision_retained(self):
        adapter=MockAdapter(MockProvider(lambda t:deepcopy(self.bad['raw_response'])))
        with patch('experiments.stage7c1.protocol.OUT',OUT/'test-revisions'/uuid.uuid4().hex):r=revise_once(self.a,self.bad,adapter,'fail')
        self.assertEqual(r['status'],'failed_correction');self.assertEqual(r['revision']['raw_response'],self.bad['raw_response'])
    def test_initial_substitution(self):
        initial=deepcopy(self.bad);initial['raw_response']['assessment']='Changed initial programme for comparative advantage.'
        with self.assertRaises(ValueError):revise_once(self.a,initial,MockAdapter(MockProvider(lambda t:{})),'bad')
    def test_no_model_or_effort_switch(self):
        with self.assertRaises(ValueError):revise_once(self.a,self.bad,MockAdapter(MockProvider(lambda t:{ }),'medium'),'switch')
    def test_low_medium_identical_initials_remain_distinct_requests(self):
        low=MockAdapter(MockProvider(lambda t:deepcopy(self.bad['raw_response'])),'low').generate(self.a)
        medium=MockAdapter(MockProvider(lambda t:deepcopy(self.bad['raw_response'])),'medium').generate(self.a)
        self.assertEqual(low['raw_response_sha256'],medium['raw_response_sha256']);self.assertNotEqual(low['request_sha256'],medium['request_sha256'])
    def test_live_provider_rejected(self):
        with self.assertRaises(ValueError):MockAdapter(object())
    def test_bound_coaching_concern_remains_unresolved_without_review(self):
        from experiments.stage6d.contracts import canonical
        initial=self.good;c=initial['assessment']
        concern={'prescription_fingerprint':c['prescription_fingerprint'],'location':'/working_sets','actual_json':canonical(c['working_sets']),
            'permitted_json':'null','category':'contextual_material_concern','reason':'Authored contextual review of dose distribution, without a universal optimal-dose claim.','actionable':True,'code':'authored:distribution'}
        adapter=MockAdapter(MockProvider(lambda t:deepcopy(initial['raw_response'])))
        with patch('experiments.stage7c1.protocol.OUT',OUT/'test-revisions'/uuid.uuid4().hex):r=revise_once(self.a,initial,adapter,'coaching',coaching_concerns=[concern])
        self.assertEqual(r['status'],'revision_valid_unresolved_concerns');self.assertFalse(r['improvement_established'])

class AccountingTests(unittest.TestCase):
    def usage(self):return {'input_tokens':100,'output_tokens':20,'total_tokens':120,'input_tokens_details':{'cached_tokens':0,'cache_write_tokens':0},'output_tokens_details':{'reasoning_tokens':5}}
    def journal(self,operation='initial'):
        slots=[{'id':str(i),'request_sha256':'a'*64,**({'initial_response_sha256':'b'*64} if operation=='revision' else {})} for i in range(2)]
        m={'operation':operation,'effort':'low','slots':slots};j=Journal(OUT/'simulated-ledgers'/uuid.uuid4().hex,m)
        a={'mode':'transport_free_test','approved':True,'manifest_sha256':j.token,'operation':operation,'effort':'low','model':'gpt-6-luna','cap_nano':2500000000};j.claim(a);return j,a
    def test_cache_12h_cost(self):
        u=self.usage();u['input_tokens_details'].update(cache_write_tokens=100,cache_write_tokens_details={'ttl_30m_tokens':0,'ttl_12h_tokens':100})
        self.assertEqual(cost(u)['standard_usage_derived_nano'],35000)
    def test_reasoning_not_double_charged(self):
        u=self.usage();a=cost(u);u['output_tokens_details']['reasoning_tokens']=0;self.assertEqual(a['standard_usage_derived_nano'],cost(u)['standard_usage_derived_nano'])
    def test_unknown_cache_dimension(self):
        u=self.usage();u['input_tokens_details']['cache_write_tokens_details']={'ttl_1h_tokens':0}
        with self.assertRaises(ValueError):cost(u)
    def test_conflicting_ttl_totals(self):
        u=self.usage();u['input_tokens_details']['cache_write_tokens_details']={'ttl_30m_tokens':1,'ttl_12h_tokens':0}
        with self.assertRaises(ValueError):cost(u)
    def test_single_use_approval(self):
        j,a=self.journal()
        with self.assertRaises(ValueError):j.claim(a)
    def test_pre_dispatch_reservation(self):
        j,a=self.journal();s=j.reserve('0');self.assertEqual(s['requests'][0]['accounted_nano'],RESERVE)
    def test_ordinary_prescription_rejection_may_continue(self):
        j,a=self.journal();j.reserve('0');j.reconcile(self.usage());j.finish('prescription_rejected');self.assertEqual(j.reserve('1')['status'],'active')
    def test_infrastructure_failure_stops(self):
        j,a=self.journal();j.reserve('0');j.reconcile(self.usage());self.assertEqual(j.finish('scope_stopping_failure')['status'],'stopped')
        with self.assertRaises(ValueError):j.reserve('1')
    def test_invalid_usage_retains_reserve(self):
        j,a=self.journal();j.reserve('0')
        with self.assertRaises(ValueError):j.reconcile({'input_tokens':1})
        self.assertEqual(j.load()[0]['requests'][0]['accounted_nano'],RESERVE)
    def test_initial_cannot_fund_revision(self):
        j,a=self.journal('revision');a['operation']='initial'
        other=Journal(OUT/'simulated-ledgers'/uuid.uuid4().hex,j.manifest)
        with self.assertRaises(ValueError):other.claim(a)
    def test_revision_template_not_dispatchable(self):
        with self.assertRaises(ValueError):Journal(OUT/'simulated-ledgers'/uuid.uuid4().hex,{'operation':'revision','effort':'low','slots':[{'id':'x','request_sha256':'a'*64}]})
    def test_initial_low_medium_requests_differ_only_effort(self):
        r=read(OUT/'cohort.json')['profiles'][0];a=Authority(r['input'],r['schedule'],r['reference']);lo,_=request(a,'low');med,_=request(a,'medium');lo['reasoning']['effort']='medium';self.assertEqual(lo,med)

if __name__=='__main__':unittest.main(verbosity=2)
