"""Offline allocation/legacy rejection tests. No live or physiological claim."""
from copy import deepcopy
from contextlib import ExitStack
import json
from pathlib import Path
import tarfile
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from coaching.contracts import Request,Owner,CoachingError
from coaching.adapters.bootstrap import default_registry
from coaching.adapters.provider import MockProvider
from coaching.planning import PlanningService
from coaching.disciplines.hypertrophy_allocation import planning_brief,capacity_bounds,information_contract,from_raw,candidate_matrix
from coaching.disciplines.hypertrophy_catalogue import candidates
from coaching.disciplines.hypertrophy_programming import materialise,quality_issues
from resistance_policy import count_groups,validate_budget
from resistance_structure import session_seconds
from scripts.evaluate_coaching_lifecycle import cases,ArtifactRepository
from coaching_fixture_data import prescription_fixture
from test_coaching_roadmap import roadmap_fixture

ROOT=Path(__file__).resolve().parents[1]
GOAL={'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}}


def fixture(identifier='H02'):
    ctx=deepcopy(cases(1,[identifier])[0]['input']);module=default_registry().resolve('hypertrophy')
    request=Request('hypertrophy',ctx);constraints=module.constraints(request);roadmap=roadmap_fixture(2)
    raw=prescription_fixture({'profile':ctx['profile'],'budget':constraints['workload_budget'],
        'roadmap':roadmap,'candidates':candidates(constraints)})
    return module,request,constraints,roadmap,raw


class AllocationTests(unittest.TestCase):
    def test_unequal_per_set_reps_rest_and_effort_are_not_flattened(self):
        module,request,ctx,roadmap,raw=fixture()
        exercise=next(e for s in raw['workouts'].values() for e in s['exercises'])
        total=sum(t['repeat'] for t in exercise['sets'] if t['set_type']=='working');base=deepcopy(exercise['sets'][0])
        exercise['sets']=[{**base,'repeat':1,'reps_min':max(8,12-2*i),'reps_max':max(8,12-2*i),
            'rest_seconds':max(120,180-30*i),'rir':2} for i in range(total)]
        raw['allocation']=from_raw(raw['workouts']);block=materialise(raw,request,roadmap,ctx)
        module.validate_block(request,roadmap,ctx,block)
        got=next(e for s in block['weeks'][0]['workouts'] for e in s['exercises'])
        self.assertEqual(got['typed_prescription']['sets'],exercise['sets'])
        self.assertEqual([t['reps_max'] for t in got['targets']],[t['reps_max'] for t in exercise['sets']])
        self.assertTrue(all(t['load_kg'] is None for t in got['targets']))

    def test_compact_candidate_table_preserves_pool_and_credit_semantics(self):
        _,_,ctx,_,_=fixture();entries=candidates(ctx);table=candidate_matrix(entries)
        restored=[dict(zip(table['columns'],row)) for row in table['rows']]
        self.assertEqual([e['key'] for e in restored],[e['key'] for e in entries])
        for row in restored:
            self.assertTrue(all(value in (.5,1) for value in row['group_credits'].values()))
            self.assertEqual(len(row['prescription_examples']['rep_examples']),2)
    def test_actual_competing_muscle_priorities_have_direct_distribution(self):
        module,request,_,roadmap,_=fixture();context=deepcopy(dict(request.context));context['profile']['specific_focus']='Chest and Back'
        request=Request('hypertrophy',context);constraints=module.constraints(request)
        raw=prescription_fixture({'profile':context['profile'],'budget':constraints['workload_budget'],
            'roadmap':roadmap,'candidates':candidates(constraints)})
        block=materialise(raw,request,roadmap,constraints);module.validate_block(request,roadmap,constraints,block)
        for group in ('chest','back'):
            self.assertTrue(constraints['workload_budget']['groups'][group]['priority'])
            self.assertGreaterEqual(len(block['strategy']['generation_allocation']['groups'][group]['direct_days']),2)

    def test_correct_workload_table_does_not_waive_infeasible_duration(self):
        module,request,ctx,roadmap,raw=fixture()
        exercise=next(e for s in raw['workouts'].values() for e in s['exercises'])
        exercise['sets'][0]['rest_seconds']=3600
        block=materialise(raw,request,roadmap,ctx)
        with self.assertRaises(ValueError):module.validate_block(request,roadmap,ctx,block)

    def test_scoped_repair_trace_matches_retained_sound_sessions(self):
        module,request,ctx,roadmap,raw=fixture();original=materialise(raw,request,roadmap,ctx)
        days=[d for d,session in raw['workouts'].items() if session['exercises']];changed=deepcopy(raw)
        changed['workouts'][days[1]]['exercises'][0]['sets'][0]['repeat']+=1
        changed['allocation']=from_raw(changed['workouts'])
        result=module.propose_block(request,roadmap,ctx,MockProvider(lambda _:changed),draft=original,
            issues=[{'id':'fatigue:'+days[0],'scope':days[0]}])
        self.assertEqual(result['weeks'][0]['workouts'],original['weeks'][0]['workouts'])
        ledger=count_groups(result['weeks'][0]['workouts'])
        for group,row in ledger.items():self.assertEqual(result['strategy']['generation_allocation']['groups'][group]['equivalent_sets'],row['equivalent_sets'])

    def test_group_arithmetic_matches_independent_ledger_without_double_credit(self):
        module,request,ctx,roadmap,raw=fixture()
        before=deepcopy(ctx['workload_budget']);block=materialise(raw,request,roadmap,ctx)
        module.validate_block(request,roadmap,ctx,block)
        compiled=block['strategy']['generation_allocation'];independent=count_groups(block['weeks'][0]['workouts'])
        for group,row in independent.items():
            self.assertEqual({k:compiled['groups'][group][k] for k in ('direct_sets','supporting_sets','equivalent_sets')},
                {k:row[k] for k in ('direct_sets','supporting_sets','equivalent_sets')})
            self.assertEqual(len(compiled['groups'][group]['direct_days']),row['frequency'])
        self.assertEqual(ctx['workload_budget'],before)
        for session in block['weeks'][0]['workouts']:
            self.assertEqual(compiled['sessions'][session['day_name']]['calculated_seconds'],session_seconds(session))

    def test_inconsistent_counts_order_and_invalid_numbers_are_rejected(self):
        _,request,ctx,roadmap,raw=fixture();day=next(d for d,rows in raw['allocation'].items() if len(rows)>1)
        for value in (True,-1,2.5,float('nan'),31):
            altered=deepcopy(raw);altered['allocation'][day][0]['working_sets']=value
            with self.subTest(value=value),self.assertRaises(CoachingError):materialise(altered,request,roadmap,ctx)
        for mode in ('count','order','duplicate','unavailable','missing_day'):
            altered=deepcopy(raw)
            if mode=='count':altered['allocation'][day][0]['working_sets']+=1
            if mode=='order':altered['allocation'][day].reverse()
            if mode=='duplicate':altered['allocation'][day].append(deepcopy(altered['allocation'][day][0]))
            if mode=='unavailable':altered['allocation'][day][0]['exercise_key']='invented_variant'
            if mode=='missing_day':altered['allocation'].pop(day)
            with self.subTest(mode=mode),self.assertRaises(CoachingError):materialise(altered,request,roadmap,ctx)

    def test_warmups_do_not_fill_working_intent_and_variable_doses_remain_owned(self):
        _,request,ctx,roadmap,raw=fixture();day=next(d for d,v in raw['workouts'].items() if len(v['exercises'])>1)
        exercises=raw['workouts'][day]['exercises'];exercises[0]['sets'][0]['repeat']=4;exercises[1]['sets'][0]['repeat']=2
        raw['allocation']=from_raw(raw['workouts']);warmup=deepcopy(exercises[0]['sets'][0]);warmup.update(set_type='warmup',repeat=2)
        exercises[0]['sets'].insert(0,warmup)
        block=materialise(raw,request,roadmap,ctx)
        self.assertEqual([r['working_sets'] for r in raw['allocation'][day]][:2],[4,2])
        self.assertEqual(block['strategy']['generation_allocation']['sessions'][day]['exercises'],raw['allocation'][day])
        exercises[0]['sets'][1]['repeat']=3
        with self.assertRaisesRegex(CoachingError,'warmups'):materialise(raw,request,roadmap,ctx)

    def test_essential_unknowns_and_safety_still_clarify_optional_loads_do_not(self):
        module,request,ctx,_,_=fixture('H02');info=information_contract(request.context)
        self.assertFalse(info['essential_missing']);self.assertTrue(info['calibration_permitted'])
        self.assertEqual(module.assess(request,GOAL)['status'],'ready')
        for setting in ('days','minutes','equipment','pain'):
            raw=deepcopy(dict(request.context))
            if setting=='days':raw['profile']['available_days']=[]
            if setting=='minutes':raw['profile']['session_minutes']=None
            if setting=='equipment':raw['body_details']['trainingEnvironment']='';raw['profile']['equipment']=''
            if setting=='pain':raw['profile']['limitations']='New unassessed knee pain.'
            with self.subTest(setting=setting):self.assertEqual(module.assess(Request('hypertrophy',raw),GOAL)['status'],'needs_information')
        for baseline in ('','Unknown working loads.','Regular four-day training; no measured kg.'):
            raw=deepcopy(dict(request.context));raw['profile']['baseline']=baseline
            self.assertEqual(module.assess(Request('hypertrophy',raw),GOAL)['status'],'ready')
        for minutes in (10,180,360):
            raw=deepcopy(dict(request.context));raw['profile']['session_minutes']=minutes
            self.assertFalse(information_contract(raw)['essential_missing'])

    def test_competing_priorities_and_capacity_bounds_do_not_change_targets(self):
        module,request,ctx,_,_=fixture();ctx=deepcopy(ctx)
        for group in ('chest','back'):ctx['workload_budget']['groups'][group]['priority']=True
        old=deepcopy(ctx);brief=planning_brief(ctx,candidates(ctx));self.assertEqual(ctx,old)
        for group in ('chest','back'):self.assertEqual(brief['groups'][group]['direct_frequency_review_minimum'],2)
        self.assertEqual(brief['capacity_screen']['status'],'not_proven_infeasible')
        ctx['workload_budget']['groups']['chest'].update(target_sets=100000,max_sets=100000)
        self.assertEqual(capacity_bounds(ctx,candidates(ctx))['status'],'provably_infeasible')
        with patch.object(module,'constraints',return_value=ctx):self.assertEqual(module.assess(request,GOAL)['status'],'needs_information')

    def test_balanced_prioritised_short_equipment_and_recovery_controls(self):
        sizes=set()
        for case in ('H01','H02','H04','H05','H06','H07','H08','H09','H10','H11','CF_PRIORITY','CF_TIME'):
            with self.subTest(case=case):
                module,request,ctx,roadmap,raw=fixture(case);block=materialise(raw,request,roadmap,ctx)
                module.validate_block(request,roadmap,ctx,block)
                sizes.add(sum(t['repeat'] for s in block['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working'))
                self.assertTrue(all(t['load_kg'] is None for s in block['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets']))
        self.assertGreater(len(sizes),4)

    def test_frozen_leg_failure_still_fails_unchanged_independent_checks(self):
        archive=ROOT/'docs/fixtures/stage6-live-2026-12-10/exact-live-attempts-and-approval.tar.gz'
        with tarfile.open(archive) as tar:
            prefix='live-20261210T044017001634/H06-r01/'
            events=json.load(tar.extractfile(prefix+'events.json'));attempts=json.load(tar.extractfile(prefix+'attempts.json'))['attempts']
        _,request,ctx,_,_=fixture('H06');module=default_registry().resolve('hypertrophy')
        roadmap=next(e['roadmap'] for e in events if e['stage']=='roadmap_validated')
        raw=json.loads(attempts[-1]['raw_output'])
        for allocation in (False,True):
            supplied=deepcopy(raw)
            if allocation:supplied['allocation']=from_raw(supplied['workouts'])
            block=materialise(supplied,request,roadmap,ctx)
            with self.assertRaises(CoachingError):module.validate_block(request,roadmap,ctx,block)
            _,issues=quality_issues(block,ctx)
            self.assertEqual({i['id'] for i in issues},{'coverage:back','coverage:hamstrings','priority:hamstrings','coverage:biceps','coverage:core'})
            self.assertEqual(next(i['reference_sets'] for i in issues if i['id']=='coverage:hamstrings'),12)
        changed=deepcopy(ctx);changed['workload_budget']['groups']['chest']['max_sets']=1
        good=fixture()[4];block=materialise(good,fixture()[1],fixture()[3],changed)
        self.assertTrue(validate_budget(block['weeks'][0]['workouts'],changed['workload_budget'])[0])

    def test_same_call_contract_and_qualitative_review_cannot_be_bypassed(self):
        module,request,_,_,_=fixture()
        for decision in ('approve','revise'):
            with TemporaryDirectory() as directory,ExitStack() as guards:
                for name in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):
                    guards.enter_context(patch(name,side_effect=AssertionError('Offline only')))
                def respond(task):
                    if task.name=='coaching_roadmap_v1':
                        self.assertTrue(task.payload['information_contract']['calibration_permitted']);return roadmap_fixture(2)
                    if task.name=='hypertrophy_prescription_v1':
                        self.assertIn('workload_worksheet',task.payload);self.assertIn('allocation',task.schema['required'])
                        return prescription_fixture(task.payload)
                    self.assertNotIn('generation_allocation',task.payload['block']['strategy'])
                    return {'decision':decision,'assessment':'Offline transport check, not qualified coaching assessment.',
                        'issues':[] if decision=='approve' else ['Reconsider this proposed programme before any acceptance.']}
                provider=MockProvider(respond);repo=ArtifactRepository(Path(directory));service=PlanningService(default_registry(),repo)
                if decision=='approve':
                    result=service.propose(Owner(1),'stage6a-test','hypertrophy',{'objective':'build_muscle'},dict(request.context),provider)
                    self.assertEqual(len(provider.tasks),3);self.assertIn('allocation',result['prompt_versions'][1])
                else:
                    with self.assertRaises(CoachingError):service.propose(Owner(1),'stage6a-test','hypertrophy',{'objective':'build_muscle'},dict(request.context),provider)
                    self.assertIsNone(repo.result);self.assertEqual(len(provider.tasks),7)


if __name__=='__main__':unittest.main()
