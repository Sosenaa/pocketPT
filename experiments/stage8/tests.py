"""Focused offline boundaries and recorded interaction; no construction matrix."""
from copy import deepcopy
from contextlib import ExitStack
from unittest.mock import patch
from decimal import Decimal
import unittest,io,time,sys
from .policy import ROOT,OUT,cases,duration,Authority,preserve,read,save
from .diagnostics import assess,project,check_programme_draft,schema,tool
from .protocol import initial,continuation,demonstrate,RecordedTransport
from experiments.stage7c1.prescription import from_control
from experiments.stage7c4.test_tools import call_response,final_response
from experiments.stage6d.contracts import fingerprint,canonical
from experiments.stage7b2.evaluate import guard
from experiments.stage6c import optimizer as calculations

def authored(a):
    A=read(ROOT/'.training-evaluation/stage7c1-ai-led-benchmark/A'/(a.id+'.json'))
    w=from_control(a.base,A['construction']['raw'],A['construction']['purposes'])
    w.update(version='stage8.prescription.1',authority_fingerprint=a.token,
        assessment='Authored offline fixture from retained A choices; not fresh AI or professional coaching evidence.')
    return w

def retarget(a,w):
    w['authority_fingerprint']=a.token;w['catalogue_fingerprint']=fingerprint(a.base.data['catalogue_contract']);return w

def exact_seconds(a,seconds):
    w=authored(a)
    for s in w['sessions'].values():
        e=deepcopy(next(e for s in w['sessions'].values() for e in s['exercises'] if e['exercise_key']=='barbell_bench'))
        e['working']=[{'repeat':1,'reps_min':10,'reps_max':10,'rest_seconds':0,'rir':3} for _ in range(3)];s['exercises']=[e]
    block,_,_=project(a,w);base=calculations.session_seconds(next(s for s in block['weeks'][0]['workouts'] if s['day_name']=='Monday'))
    remain=seconds-base;assert 0<=remain<=7200
    row=w['sessions']['Monday']['exercises'][0]['working'];row[0]['rest_seconds']=min(3600,remain);row[1]['rest_seconds']=max(0,remain-3600)
    return w

class PolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.a={a.id:a for a in cases()}
    def test_four_facts_and_explicit_new_scenario(self):
        for key,a in self.a.items():
            self.assertEqual(a.original['input'],a.base.data['input']);self.assertIsNone(a.base.data['reference']['cap']);self.assertFalse(a.screen['private_alpha_screening_passed'])
            self.assertEqual(set(a.times),set(a.original['schedule']['selected_days']))
            self.assertEqual(Decimal(a.times[next(iter(a.times))]['maximum_seconds']),Decimal(3240 if key=='BEGINNER' else 4320))
    def test_all_owner_duration_examples_exact(self):
        for mins,seconds in ((30,2160),(45,3240),(60,4320),(90,6480)):
            self.assertEqual(Decimal(duration(mins)['maximum_seconds']),Decimal(seconds))
        self.assertEqual(Decimal(duration(60,60)['maximum_seconds']),Decimal(3600))
    def test_invalid_duration_cannot_expand_availability(self):
        for value in (True,0,-1,'NaN','Infinity','bad'):
            with self.assertRaises(ValueError):duration(60,value)
        with self.assertRaises(ValueError):duration(True)
    def test_72_minutes_boundary_and_one_second(self):
        a=self.a['BALANCED'];boundary=exact_seconds(a,4320);pass_result=assess(a,boundary)
        self.assertFalse(any(d['id']=='maximum_duration' for d in pass_result['mandatory_failures']))
        self.assertEqual(pass_result['measurements']['sessions']['Monday']['calculated_seconds'],4320)
        rejected=assess(a,exact_seconds(a,4321));self.assertTrue(any(d['id']=='maximum_duration' for d in rejected['mandatory_failures']))
    def test_explicit_hard_restriction_is_not_overridden(self):
        row=deepcopy(self.a['BALANCED'].original);row['input']['session_time_limits']={'Monday':60}
        a=Authority(row);r=assess(a,exact_seconds(a,3601));self.assertEqual(a.times['Monday']['maximum_seconds'],'3600')
        self.assertTrue(any(d['id']=='maximum_duration' for d in r['mandatory_failures']))
    def test_existing_saved_hard_mode_wins(self):
        row=deepcopy(self.a['BALANCED'].original);row['input']['_experimental_availability']={'Monday':{'mode':'hard','hard_minutes':50}}
        a=Authority(row);self.assertEqual(a.times['Monday']['maximum_seconds'],'3000')
    def test_nonfixed_reps_rest_rir_and_five_six_sets(self):
        a=self.a['BALANCED']
        for n in (5,6):
            w=authored(a);e=next(e for e in w['sessions']['Monday']['exercises'] if e['exercise_key']=='barbell_bench')
            e['working']=[{'repeat':n,'reps_min':7,'reps_max':13,'rest_seconds':151,'rir':3}]
            r=assess(a,w);self.assertEqual(r['status'],'valid_awaiting_qualitative_review',r['mandatory_failures'])
            self.assertGreater(r['measurements']['weekly_working_sets'],53)
    def test_precise_minimum_is_not_rejection(self):
        a=self.a['LOWER'];w=authored(a)
        for s in w['sessions'].values():s['exercises']=[e for e in s['exercises'] if e['exercise_key'] not in ('seated_calf_raise','cable_crunch','dead_bug')]
        r=assess(a,w);self.assertEqual(r['status'],'valid_awaiting_qualitative_review',r['mandatory_failures'])
        self.assertEqual(r['measurements']['groups']['calves']['equivalent_sets'],0)
    def test_short_calibration_can_remain_numerically_valid(self):
        a=self.a['BEGINNER'];w=authored(a)
        for s in w['sessions'].values():
            e=s['exercises'][0];e['working']=[{'repeat':1,'reps_min':8,'reps_max':10,'rest_seconds':150,'rir':4}];s['exercises']=[e]
        r=assess(a,w);self.assertEqual(r['status'],'valid_awaiting_qualitative_review',r['mandatory_failures'])
        self.assertTrue(all(s['calculated_seconds']<1500 for s in r['measurements']['sessions'].values()))
        self.assertTrue(any(o['id'].startswith('productive_time:') for o in r['coaching_observations']))
    def test_priority_absence_is_visible_not_hidden_by_indirect(self):
        a=self.a['REGIONAL'];w=authored(a)
        for s in w['sessions'].values():s['exercises']=[e for e in s['exercises'] if 'side_delts' not in calculations.BY_KEY[e['exercise_key']]['primary']]
        r=assess(a,w);self.assertTrue(any(d['id']=='priority_neglect:side_delts' and d['kind']=='material_coaching_concern' for d in r['coaching_observations']));self.assertFalse(r['accepted'])
    def test_existing_ceilings_still_block(self):
        a=self.a['BALANCED'];w=authored(a);e=next(e for e in w['sessions']['Monday']['exercises'] if e['exercise_key']=='barbell_bench');e['working'][0]['repeat']=30
        r=assess(a,w);self.assertTrue(any(d['id'].startswith('existing_group_ceiling:') for d in r['mandatory_failures']))
    def test_invalid_identity_equipment_and_roles(self):
        a=self.a['BALANCED'];w=authored(a);w['sessions']['Monday']['exercises'][0]['exercise_key']='arbitrary_unknown_lift'
        self.assertEqual(assess(a,w)['status'],'invalid_arguments_or_prescription')
        w=authored(a);w['authority_fingerprint']='invented';self.assertEqual(assess(a,w)['status'],'invalid_arguments_or_prescription')
        w=authored(a);w['sessions']['Monday']['exercises'][0]['role']='accessory';self.assertEqual(assess(a,w)['status'],'mandatory_rejection')
        row=deepcopy(a.original);row['input']['profile']['equipment']='no barbell';other=Authority(row)
        available={e['key'] for e in other.base.data['matched_catalogue']};self.assertNotIn('barbell_bench',available)
    def test_bad_data_duplicate_and_missing_day(self):
        a=self.a['BALANCED']
        for kind in ('range','sets','duplicate','day'):
            w=authored(a);s=w['sessions']['Monday'];e=s['exercises'][0]
            if kind=='range':e['working'][0].update(reps_min=13,reps_max=7)
            elif kind=='sets':e['working']=[{**e['working'][0],'repeat':16}]*2
            elif kind=='duplicate':s['exercises'].append(deepcopy(e))
            else:s['exercises']=[]
            self.assertEqual(assess(a,w)['status'],'mandatory_rejection',kind)
    def test_no_invented_load_clearance_recovery_or_progression(self):
        a=self.a['BALANCED'];w=authored(a);r=assess(a,w)
        self.assertFalse(r['accepted']);self.assertFalse(r['private_alpha_eligible']);self.assertEqual(a.screen['status'],'incomplete')
        self.assertTrue(all(t['load_kg'] is None for s in r['block']['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets']))
        w['sessions']['Monday']['exercises'][0]['working'][0]['load_kg']=100;self.assertEqual(assess(a,w)['status'],'invalid_arguments_or_prescription')
    def test_reported_restriction_blocks_research_prescription(self):
        row=deepcopy(self.a['BALANCED'].original);row['input']['profile']['limitations']='New unassessed chest pain when exercising.'
        with self.assertRaisesRegex(ValueError,'No prescription request: clarification_required'):Authority(row)
    def test_workload_warmup_timing_exact_and_no_rewrite(self):
        a=self.a['BALANCED'];w=authored(a);before=deepcopy(w);r=assess(a,w)
        n=sum(t['repeat'] for s in w['sessions'].values() for e in s['exercises'] for t in e['working'])
        self.assertEqual(r['measurements']['weekly_working_sets'],n);self.assertEqual(w,before)
        for s in r['block']['weeks'][0]['workouts']:
            if s['exercises']:self.assertEqual(r['measurements']['sessions'][s['day_name']]['calculated_seconds'],calculations.session_seconds(s))
        for v in r['measurements']['muscles'].values():self.assertEqual(v['equivalent_sets'],v['direct_sets']+.5*v['supporting_sets'])
    def test_new_schema_text_is_interface_not_twenty_char_quality(self):
        a=self.a['BALANCED'];w=authored(a);w['assessment']='Research only.'
        for s in w['sessions'].values():
            s['reason']='Training.'
            for e in s['exercises']:e['reason']='Short cue.'
        self.assertEqual(assess(a,w)['status'],'valid_awaiting_qualitative_review')
    def test_untrusted_authority_mutation_is_detected(self):
        a=Authority(self.a['BALANCED'].original);a.safeguards['group_maxima']['chest']=999
        with self.assertRaises(ValueError):initial(a)
    def test_four_fresh_prompts_no_control_solution(self):
        for a in self.a.values():
            q,meta=initial(a);p=read_payload=q['input'][0]['content']
            self.assertNotIn('original_initial',p);self.assertNotIn('reference_cap',p);self.assertNotIn('working',canonical(a.payload()['catalogue']))
            self.assertEqual(q['reasoning']['effort'],'low');self.assertFalse(q['parallel_tool_calls']);self.assertEqual(meta['reserve_nano'],598125000)

class InteractionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.a=cases()[0]
    def response(self,w,phase):return call_response(w,'low') if phase=='draft' else final_response(w,'low')
    def test_one_factual_check_then_fresh_final(self):
        a=self.a;w=authored(a)
        t=RecordedTransport([call_response(w,'low'),final_response(w,'low')]);r=demonstrate(a,t)
        self.assertEqual(len(r['requests']),2);self.assertEqual(r['tool_calls'],1);self.assertEqual(r['paid_calls'],0);self.assertFalse(r['accepted'])
        self.assertEqual(r['requests'][1]['tools'],[]);self.assertEqual(r['requests'][1]['input'][-1]['call_id'],r['responses'][0]['output'][-1]['call_id'])
    def test_favourable_draft_does_not_waive_changed_final(self):
        a=self.a;w=authored(a);bad=deepcopy(w);bad['sessions']['Monday']['exercises'][0]['working'][0]['repeat']=30
        r=demonstrate(a,RecordedTransport([call_response(w,'low'),final_response(bad,'low')]));self.assertEqual(r['final_result']['status'],'mandatory_rejection')
    def test_multiple_unknown_calls_and_bad_arguments_stop(self):
        a=self.a;w=authored(a)
        for mode in ('multiple','unknown','bad_json'):
            v=call_response(w,'low')
            if mode=='multiple':v['output'].append(deepcopy(v['output'][-1]))
            elif mode=='unknown':v['output'][-1]['name']='design_replacement'
            else:v['output'][-1]['arguments']='{invalid'
            t=RecordedTransport([v,final_response(w,'low')])
            with self.assertRaises(ValueError):demonstrate(a,t)
            self.assertEqual(len(t.requests),1)
    def test_fabricated_favourable_result_not_correlated(self):
        a=self.a;w=authored(a);q,_=initial(a);v=call_response(w,'low');r=check_programme_draft(a,v['output'][-1]['arguments']);r['draft_sha256']='invented'
        with self.assertRaises(ValueError):continuation(a,q,v,r)
    def test_no_live_transport_injection(self):
        with self.assertRaises(ValueError):demonstrate(self.a,lambda _:None)
    def test_unknown_usage_or_wrong_identity_stops_before_continuation(self):
        w=authored(self.a)
        for mode in ('usage','model','effort','response_id'):
            v=call_response(w,'low')
            if mode=='usage':v['usage']['unrecognised_billable_dimension']=10
            elif mode=='model':v['model']='not-authorised'
            elif mode=='effort':v['reasoning']['effort']='medium'
            else:v['id']=None
            t=RecordedTransport([v,final_response(w,'low')])
            with self.assertRaises(ValueError):demonstrate(self.a,t)
            self.assertEqual(len(t.requests),1)
    def test_extra_final_tool_is_not_a_third_dispatch(self):
        w=authored(self.a);t=RecordedTransport([call_response(w,'low'),call_response(w,'low')])
        with self.assertRaises(ValueError):demonstrate(self.a,t)
        self.assertEqual(len(t.requests),2)

def run(label):
    stream=io.StringIO();start=time.perf_counter();p=OUT/'tests'/(label+'.log');p.parent.mkdir(parents=True,exist_ok=True)
    class Tee:
        def write(self,v):stream.write(v);log.write(v);log.flush()
        def flush(self):log.flush()
    names=[__name__+'.PolicyTests',__name__+'.InteractionTests','experiments.stage7c2.test_readiness.AccountingTests','test_training_review_policy.EvidenceGateTests']
    with p.open('x',encoding='utf-8') as log,ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No optimiser')))
        r=unittest.TextTestRunner(stream=Tee(),verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    save(OUT/'tests'/(label+'.json'),{'tests':r.testsRun,'failures':len(r.failures),'errors':len(r.errors),'skips':len(r.skipped),'seconds':time.perf_counter()-start,'output':stream.getvalue(),'paid_calls':0,'network_sdk_database_solver_blocked':True})
    print(stream.getvalue());preserve();raise SystemExit(0 if r.wasSuccessful() else 1)

if __name__=='__main__':run(sys.argv[1])
