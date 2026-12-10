"""Independent contract regressions and retained counterexamples, OFFLINE only."""
from contextlib import ExitStack
from copy import deepcopy
from datetime import date,timedelta
import hashlib
import json
from pathlib import Path
import sys
import tarfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6c1.evaluate import inputs
from experiments.stage6c2.engine import optimise,build,assess
from experiments.stage6c2.strategy import validate,default,availability
from experiments.stage6c2.calibration import history,reuse
from experiments.stage6c2 import policy
from experiments.stage6c import optimizer as base
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates,enrich
from exercise_catalogue import BY_KEY


def retained_result(stage,case):
    p=ROOT/'.training-evaluation'/stage/case/'result.json'
    if p.exists():return json.loads(p.read_text())
    with tarfile.open(ROOT/'docs/fixtures/stage6c1/complete-evaluation-evidence.tar.gz') as t:return json.load(t.extractfile(stage+'/'+case+'/result.json'))


def first_probe():
    p=ROOT/'.training-evaluation/stage6c2-HO_POSTERIOR_3DAY-first.json'
    if p.exists():return json.loads(p.read_text())
    with tarfile.open(ROOT/'docs/fixtures/stage6c2/early-probes.tar.gz') as t:return json.load(t.extractfile('stage6c2-HO_POSTERIOR_3DAY-first.json'))


def measured_context(source):
    c=deepcopy(source);c['checkins']=[{'week_end':'2026-12-07','recovery':'good','technique':'confident','energy':'normal','difficulty':'manageable'}]
    c['recent_results']=[{'exercise_id':9001,'date':'2026-12-06','name':BY_KEY['barbell_bench']['name'],'is_complete':True,
        'prescription':{'kind':'resistance','exercise_key':'barbell_bench','optional':False,'targets':[{'repeat':3,'reps_min':6,'reps_max':10,'set_type':'working'}]},
        'sets':[{'weight':35,'reps':8,'rpe':8,'completed':True} for _ in range(3)]}]
    return c


class PolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guard=ExitStack()
        for t in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):cls.guard.enter_context(patch(t,side_effect=AssertionError('OFFLINE ONLY')))
        cls.rows={r['case']:r for r in inputs('frozen')+inputs('holdout')};cls.input=deepcopy(cls.rows['H02']['input'])
        cls.module=default_registry().resolve('hypertrophy');cls.ctx=cls.module.constraints(Request('hypertrophy',cls.input));cls.pool=candidates(cls.ctx)
    @classmethod
    def tearDownClass(cls):cls.guard.close()

    def test_closed_strategy_forbids_numeric_and_acceptance_overrides(self):
        for k in ('sets','load_kg','rest','targets','budget','model','accepted','hard_minutes','time','minimum_dose','workload_policy'):
            with self.subTest(k=k),self.assertRaises(ValueError):validate({'version':2,'objective':'hypertrophy',k:1},self.ctx,self.pool)
        for v in (True,1,3):
            with self.assertRaises(ValueError):validate({'version':v,'objective':'hypertrophy'},self.ctx,self.pool)

    def test_unsafe_or_contradictory_strategy_rejected(self):
        for extra in ({'recovery':'ignore'},{'phase_objective':'automatic_increase'},{'priority_muscles':['chest'],'maintenance_muscles':['chest']},{'session_purposes':{'Monday':['regional']}},{'session_purposes':{'Friday':['restricted']}},{'exercise_rankings':{'imaginary':3}},{'exercise_rankings':{'barbell_bench':True}},{'weekly_intent':'established_tolerance'}):
            with self.subTest(extra=extra),self.assertRaises(ValueError):validate({'version':2,'objective':'hypertrophy',**extra},self.ctx,self.pool)

    def test_single_prose_and_fake_reference_cannot_waive_quality(self):
        for value in ('A long explanation that used to waive the one-exercise check.',{'exercise_key':'barbell_bench','purpose':'exact_variant_calibration','evidence_ref':'invented'}):
            with self.assertRaises(ValueError):validate({'version':2,'objective':'hypertrophy','single_sessions':{'Monday':value}},self.ctx,self.pool)

    def test_single_context_requires_actual_typed_evidence_and_short_day(self):
        c=self.module.constraints(Request('hypertrophy',measured_context(self.input)));c['session_time_limits']={'Monday':20}
        h=history(c,'barbell_bench');s=validate({'version':2,'objective':'hypertrophy','single_sessions':{'Monday':{'exercise_key':'barbell_bench','purpose':'exact_variant_calibration','evidence_ref':h['reference']}},'session_purposes':{'Monday':['calibration']}},c,candidates(c))
        self.assertIn('Monday',s['single_sessions'])

    def test_hard_time_never_uses_tolerance_implicitly(self):
        c=deepcopy(self.ctx);c['session_time_limits']={'Monday':20}
        self.assertEqual(availability(c)['Monday']['hard_seconds'],1200)
        for mode in ('hard','preferred'):
            c['_experimental_availability']={'Monday':{'mode':mode,'hard_minutes':24}}
            with self.assertRaises(ValueError):availability(c)
        c['_experimental_availability']['Monday']['mode']='flexible';self.assertEqual(availability(c)['Monday']['hard_seconds'],1440)
        c['_experimental_availability']['Monday']['hard_minutes']=28.8
        with self.assertRaises(ValueError):availability(c)

    def test_contextual_dose_bands_are_not_a_universal_maximum(self):
        c=deepcopy(self.ctx);c['workload_budget']['phase']='build';c['profile']['experience']='intermediate'
        a=policy.dose_envelope(enrich(BY_KEY['deadlift']),c,(6,10,120,2));b=policy.dose_envelope(enrich(BY_KEY['rear_delt_fly']),c,(10,15,75,2))
        self.assertLess(a['routine_upper'],b['routine_upper'])
        c['workload_budget']['phase']='recovery';d=policy.dose_envelope(enrich(BY_KEY['rear_delt_fly']),c,(10,15,75,3));self.assertLess(d['routine_upper'],b['routine_upper'])
        self.assertEqual(policy.change_limit(25),4);self.assertEqual(policy.change_limit(80),10)

    def test_demonstrated_tolerance_differs_from_an_experience_label(self):
        c=measured_context(self.input);c=self.module.constraints(Request('hypertrophy',c));c['workload_budget']['phase']='build'
        self.assertEqual(history(c,'barbell_bench')['status'],'recent_exact')
        h=policy.dose_envelope(enrich(BY_KEY['barbell_bench']),c,(6,10,120,2));self.assertEqual(h['routine_upper'],3)

    def test_original_dose_failure_is_revision_required_not_ready(self):
        r=retained_result('stage6c1-final-holdouts','HO_POSTERIOR_3DAY');original=deepcopy(r)
        c=self.module.constraints(Request('hypertrophy',self.rows['HO_POSTERIOR_3DAY']['input']));pool=candidates(c);s=default(c,pool)
        judged=assess(r['raw'],c,s,pool,r['selected_structure']['purposes'],r['roadmap'])
        self.assertTrue(judged['independent_valid']);self.assertEqual(judged['status'],'coaching_revision_required');self.assertFalse(judged['ready_for_acceptance']);self.assertEqual(r,original)
        self.assertTrue(any(x['id'].startswith('dose:') for x in judged['quality']['issues']))

    def test_initial_fragmented_probe_is_retained_and_rejected_by_quality(self):
        r=first_probe();c=self.module.constraints(Request('hypertrophy',self.rows['HO_POSTERIOR_3DAY']['input']));pool=candidates(c)
        judged=assess(r['raw'],c,default(c,pool),pool,r['purposes'],r['roadmap'])
        self.assertEqual(judged['status'],'coaching_revision_required');self.assertTrue(any(x['id'].startswith('practical_changes:') for x in judged['quality']['issues']))

    def test_lats_catalogue_conflict_stops_before_solver(self):
        with patch('experiments.stage6c2.engine.solve',side_effect=AssertionError('No solve')):
            r=optimise(self.rows['HO_LATS_HOME']['input']);self.assertEqual(r['status'],'constraint_policy_conflict');self.assertIn('lats',r['conflict']['regions'])

    def test_missing_logs_and_symptoms_do_not_call_solver(self):
        for case in ('H12','HOLD_NO_ACTUALS'):
            with patch('experiments.stage6c2.engine.solve',side_effect=AssertionError('No solve')):self.assertFalse(optimise(self.rows[case]['input'])['solver_called'])

    def test_known_name_is_not_complete_load_evidence(self):
        c=self.module.constraints(Request('hypertrophy',self.rows['HO_KNOWN_VARIANTS']['input']));self.assertEqual(history(c,'barbell_bench')['status'],'incomplete')

    def test_load_reuse_never_infers_variants_or_increments(self):
        c=self.module.constraints(Request('hypertrophy',measured_context(self.input)))
        raw={'workouts':{'Monday':{'exercises':[{'exercise_key':'barbell_bench','load_reference':None,'sets':[{'repeat':3,'reps_min':6,'reps_max':10,'rir':2,'set_type':'working','load_kg':None}]}]}}}
        report=reuse(raw,c);self.assertEqual(raw['workouts']['Monday']['exercises'][0]['sets'][0]['load_kg'],35);self.assertEqual(report[0]['status'],'reused_exact')
        self.assertNotEqual(history(c,'dumbbell_bench')['status'],'recent_exact')

    def test_incomplete_outdated_and_missing_effort_do_not_reuse(self):
        for change,expected in [('incomplete','incomplete'),('old','outdated'),('effort','missing_effort')]:
            c=measured_context(self.input)
            if change=='incomplete':c['recent_results'][0]['sets'][0]['completed']=False
            if change=='old':c['recent_results'][0]['date']='2026-11-10'
            if change=='effort':c['recent_results'][0]['sets'][0]['rpe']=None
            self.assertEqual(history(c,'barbell_bench')['status'],expected)

    def test_assistance_units_are_not_external_kg(self):
        c=measured_context(self.input);c['recent_results'][0]['prescription']['exercise_key']='assisted_pull_up';c['recent_results'][0]['name']=BY_KEY['assisted_pull_up']['name'];ctx=self.module.constraints(Request('hypertrophy',c))
        raw={'workouts':{'Monday':{'exercises':[{'exercise_key':'assisted_pull_up','load_reference':None,'sets':[{'repeat':3,'reps_min':6,'reps_max':10,'rir':2,'set_type':'working','load_kg':35}]}]}}}
        r=reuse(raw,ctx);self.assertIsNone(raw['workouts']['Monday']['exercises'][0]['sets'][0]['load_kg']);self.assertEqual(r[0]['status'],'unsupported_load_units')

    def test_conflicting_name_and_id_do_not_transfer_loads(self):
        c=measured_context(self.input);c['recent_results'][0]['prescription']['exercise_key']='dumbbell_bench'
        self.assertEqual(history(c,'dumbbell_bench')['status'],'identity_conflict')

    def test_demonstrated_extension_requires_matching_reps_and_effort(self):
        c=measured_context(self.input);c['profile']['experience']='advanced';row=c['recent_results'][0];row['prescription']['targets'][0]['repeat']=6;row['sets']=row['sets']*2
        other=deepcopy(row);other['date']='2026-12-03';c['recent_results'].append(other);ctx=self.module.constraints(Request('hypertrophy',c));ctx['workload_budget']['phase']='build';entry=enrich(BY_KEY['barbell_bench'])
        self.assertEqual(policy.dose_envelope(entry,ctx,(6,10,120,2))['routine_upper'],6)
        self.assertLess(policy.dose_envelope(entry,ctx,(6,10,120,0))['routine_upper'],6)
        self.assertLess(policy.dose_envelope(entry,ctx,(8,12,120,2))['routine_upper'],6)

    def test_mixed_actual_rep_brackets_cannot_use_only_the_first(self):
        c=measured_context(self.input);c['recent_results'][0]['prescription']['targets']=[{'repeat':1,'reps_min':6,'reps_max':10,'set_type':'working'},{'repeat':2,'reps_min':8,'reps_max':12,'set_type':'working'}];ctx=self.module.constraints(Request('hypertrophy',c))
        raw={'workouts':{'Monday':{'exercises':[{'exercise_key':'barbell_bench','load_reference':None,'sets':[{'repeat':3,'reps_min':6,'reps_max':10,'rir':2,'set_type':'working','load_kg':None}]}]}}}
        reuse(raw,ctx);self.assertIsNone(raw['workouts']['Monday']['exercises'][0]['sets'][0]['load_kg'])

    def test_malformed_single_key_is_rejected_as_input(self):
        with self.assertRaises(ValueError):validate({'version':2,'objective':'hypertrophy','single_sessions':{'Monday':{'exercise_key':[],'purpose':'exact_variant_calibration','evidence_ref':'x'}}},self.ctx,self.pool)

    def test_full_purpose_needs_major_lower_push_and_pull(self):
        needed=policy.purpose_requirements('full',{})
        self.assertFalse(all(g&{'calf_raise','elbow_flexion','core_flexion'} for g in needed))
        self.assertTrue(all(g&{'squat','horizontal_push','horizontal_pull'} for g in needed))
        self.assertNotEqual(needed,policy.purpose_requirements('restricted',{}))

    def test_protected_base_rows_are_not_weakened(self):
        strategy=default(self.ctx,self.pool);original=base.build(self.ctx,self.pool)[0]
        m,choices,obj,info=build(self.ctx,self.pool,strategy,preparation='conservative')
        self.assertEqual(m.rows[:len(original.rows)],original.rows);self.assertEqual(m.bounds[:len(original.bounds)],original.bounds)
        self.assertEqual(m.lower[:len(original.names)],original.lower);self.assertEqual(m.upper[:len(original.names)],original.upper)
        self.assertTrue(info['old_template_rows_removed'])

    def test_nonprescription_retained_outcomes_are_not_treated_as_raw(self):
        from types import SimpleNamespace
        fake=SimpleNamespace(status=1,x=None,message='Synthetic bounded search stop',mip_gap=None,telemetry={})
        with patch('experiments.stage6c2.engine.solve',return_value=fake) as solver:
            r=optimise(self.input,retained={'status':'infeasible_under_model'})
            self.assertEqual(r['status'],'search_exhausted');self.assertEqual(solver.call_count,1)
            self.assertEqual(r['attempts'][0]['kind'],'retained_nonprescription_outcome')

    def test_broader_options_do_not_shorten_rest_or_remove_preparation(self):
        s=default(self.ctx,self.pool);a=build(self.ctx,self.pool,s,options='standard')[1];b=build(self.ctx,self.pool,s,options='supported_variation')[1]
        for key in a:self.assertGreaterEqual(b[key][2][2],a[key][2][2]);self.assertEqual(a[key][3],b[key][3])

    def test_frozen_sources_and_raw_holdout_definitions_unchanged(self):
        p=json.loads((ROOT/'docs/fixtures/stage6c1/protected-source-proof.json').read_text())['canonical_lf_sha256']
        for path,h in p.items():self.assertEqual(hashlib.sha256((ROOT/path).read_text(encoding='utf-8').encode()).hexdigest(),h,path)
        p=json.loads((ROOT/'docs/fixtures/stage6c1/source-and-input-proof.json').read_text())['byte_sha256']
        for path,h in p.items():self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),h,path)


if __name__=='__main__':unittest.main()
