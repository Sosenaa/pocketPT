"""Adversarial offline tests: version authority is independent of constructor claims."""
from .evidence import ROOT,OUT,PREVIOUS,read,verify
from . import catalogue
from .materialisation import interpreter,materialise_and_validate,BOUND
from .engine import contextual_build,preparation,assess
from copy import deepcopy
import unittest,inspect
from coaching.disciplines import hypertrophy_catalogue as old,hypertrophy_programming as original
from exercise_catalogue import BY_KEY
from experiments.stage6c import optimizer as base
from experiments.stage6c2 import engine as frozen
from experiments.stage6e2.schedule import plan,frozen_contract

class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record=read(PREVIOUS/'runs/LOW_BALANCED-r1-K.json');cls.c=cls.record['result']['construction']
        cls.context=plan(cls.record['input'],frozen_contract(cls.record['input']))['domain'].context
        cls.envelope=catalogue.contract(cls.context,catalogue.ALIGNED)
    def test_legacy_exact_metadata(self):self.assertEqual(catalogue.candidates(self.context,catalogue.LEGACY),old.candidates(self.context))
    def test_code_objects_unchanged_private_namespace(self):
        bound=interpreter(self.context,catalogue.ALIGNED,self.envelope)
        for n in BOUND:
            self.assertIs(getattr(bound,n).__code__,getattr(original,n).__code__)
            self.assertIsNot(getattr(bound,n).__globals__,original.__dict__)
        self.assertIs(original.candidates,old.candidates)
    def test_stable_ids_and_credit_fields(self):
        for e in BY_KEY.values():
            after=catalogue.enrich(e,catalogue.ALIGNED)
            for k in ('key','name','primary','supporting','equipment'):self.assertEqual(e[k],after[k])
    def test_close_grip_compound(self):
        e=catalogue.enrich(BY_KEY['close_grip_push_up'],catalogue.ALIGNED)
        self.assertEqual(e['pattern'],'horizontal_push');self.assertEqual(e['primary'],['triceps'])
        self.assertEqual(e['role_options'],['primary_compound','secondary_compound'])
        self.assertEqual(e['anatomical_actions'],['elbow_extension','shoulder_horizontal_adduction'])
    def test_chin_grip(self):self.assertEqual(catalogue.enrich(BY_KEY['chin_up'],catalogue.ALIGNED)['grip'],'supinated')
    def test_no_invented_neutral_pullup(self):
        rows=catalogue.candidates(self.context,catalogue.ALIGNED)
        self.assertFalse(any(e['pattern']=='vertical_pull' and e['grip']=='neutral' for e in rows))
    def test_seated_prone_both_ordinary_eligible(self):
        rows={e['key']:e for e in catalogue.candidates(self.context,catalogue.ALIGNED)}
        self.assertNotEqual(rows['seated_leg_curl']['execution_position'],rows['lying_leg_curl']['execution_position'])
        self.assertNotIn('exercise_preferences',self.record['input'])
    def test_incline_distinction_inherited(self):
        for k in ('incline_barbell_press','incline_dumbbell_press','incline_push_up'):
            self.assertEqual(catalogue.enrich(BY_KEY[k],catalogue.ALIGNED)['angle'],old.enrich(BY_KEY[k])['angle'])
    def test_restricted_equipment(self):
        c=deepcopy(self.context);c['body_details']['trainingEnvironment']='home';c['profile']['equipment']='dumbbells, bench'
        keys={e['key'] for e in catalogue.candidates(c,catalogue.ALIGNED)}
        self.assertNotIn('seated_leg_curl',keys);self.assertNotIn('lying_leg_curl',keys);self.assertNotIn('chin_up',keys)
    def test_avoid_preserved(self):
        c=deepcopy(self.context);c['exercise_preferences']={'prefer':[],'avoid':['seated_leg_curl']}
        self.assertNotIn('seated_leg_curl',{e['key'] for e in catalogue.candidates(c,catalogue.ALIGNED)})
    def test_invalid_version(self):
        with self.assertRaises(ValueError):catalogue.contract(self.context,'invented')
    def test_forged_entry_hash(self):
        e=deepcopy(self.envelope);e['entries_sha256']='f'*64
        with self.assertRaises(ValueError):catalogue.verify(self.context,catalogue.ALIGNED,e)
    def test_cross_version_envelope(self):
        with self.assertRaises(ValueError):catalogue.verify(self.context,catalogue.LEGACY,self.envelope)
    def test_forged_favourable_flag(self):
        e=deepcopy(self.envelope);e['independent_valid']=True
        with self.assertRaises(ValueError):catalogue.verify(self.context,catalogue.ALIGNED,e)
    def test_changed_context(self):
        c=deepcopy(self.context);c['profile']['equipment']='none'
        with self.assertRaises(ValueError):catalogue.verify(c,catalogue.ALIGNED,self.envelope)
    def test_legacy_complete_replay_exact(self):
        block,audit=materialise_and_validate(self.c['raw'],base.Request('hypertrophy',self.context),self.c['roadmap'],self.context,catalogue.LEGACY,catalogue.contract(self.context,catalogue.LEGACY))
        self.assertEqual(block,self.c['block'])
    def single(self,key,role):
        raw=deepcopy(self.c['raw']);raw.pop('allocation',None)
        item=next(e for s in raw['workouts'].values() for e in s['exercises'])
        item.update(exercise_key=key,role=role)
        return raw
    def materialise(self,raw,version=catalogue.ALIGNED,context=None):
        c=context or self.context
        return interpreter(c,version,catalogue.contract(c,version)).materialise(raw,base.Request('hypertrophy',c),self.c['roadmap'],c)
    def test_corrected_compound_materialises_without_projection(self):
        b=self.materialise(self.single('close_grip_push_up','primary_compound'))
        e=next(e for s in b['weeks'][0]['workouts'] for e in s['exercises'])
        self.assertEqual(e['role'],'primary_compound');self.assertEqual(e['exercise_key'],'close_grip_push_up')
    def test_legacy_rejects_new_compound_role(self):
        with self.assertRaises(ValueError):self.materialise(self.single('close_grip_push_up','primary_compound'),catalogue.LEGACY)
    def test_aligned_rejects_obsolete_isolation_role(self):
        with self.assertRaises(ValueError):self.materialise(self.single('close_grip_push_up','isolation'))
    def test_ordinary_seated_materialises(self):self.materialise(self.single('seated_leg_curl','isolation'))
    def test_unavailable_candidate_rejected_independently(self):
        c=deepcopy(self.context);c['body_details']['trainingEnvironment']='home';c['profile']['equipment']='dumbbells'
        with self.assertRaises(ValueError):self.materialise(self.single('seated_leg_curl','isolation'),context=c)
    def test_unknown_identity_rejected(self):
        with self.assertRaises(ValueError):self.materialise(self.single('fake_exercise','primary_compound'))
    def test_independent_workloads_ignore_constructor_allocation(self):
        raw=deepcopy(self.c['raw']);raw['allocation']['Monday'][0]['working_sets']=100
        with self.assertRaises((ValueError,KeyError,TypeError)):self.materialise(raw)
    def test_original_build_not_modified(self):
        # Private binding invokes identical bytecode and preserves all objective constants.
        self.assertIn('FunctionType(frozen.build.__code__',inspect.getsource(contextual_build))
    def test_compound_preparation_and_options_recalculated(self):
        e=catalogue.enrich(BY_KEY['close_grip_push_up'],catalogue.ALIGNED)
        legacy=catalogue.enrich(BY_KEY['close_grip_push_up'],catalogue.LEGACY)
        self.assertEqual(base.warmup_reservation(e,self.context['profile']),2)
        self.assertEqual(base.warmup_reservation(legacy,self.context['profile']),1)
        self.assertEqual(base.prescription_options(e,'build'),[(6,10,120,2)])
        self.assertEqual(base.prescription_options(legacy,'build'),[(10,15,75,2)])
    def test_changed_claimed_workload_rejected(self):
        raw=deepcopy(self.c['raw']);raw['workouts']['Monday']['exercises'][0]['sets'][-1]['repeat']=30
        r=assess(raw,self.context,self.c['strategy'],self.c['purposes'],catalogue.LEGACY,catalogue.contract(self.context,catalogue.LEGACY),self.c['roadmap'])
        self.assertEqual(r['status'],'independently_invalid')
    def test_missing_committed_day_rejected(self):
        raw=deepcopy(self.c['raw']);raw['workouts']['Monday']['exercises']=[];raw['workouts']['Monday']['duration_minutes']=0
        r=assess(raw,self.context,self.c['strategy'],self.c['purposes'],catalogue.LEGACY,catalogue.contract(self.context,catalogue.LEGACY),self.c['roadmap'])
        self.assertEqual(r['status'],'independently_invalid')
    def test_policy_only_stale_lookup_changed(self):
        from . import policy
        source=inspect.getsource(frozen.policy).replace('from .calibration import','from experiments.stage6c2.calibration import').replace('    from experiments.stage6c.optimizer import BY_KEY\n','').replace("patterns={BY_KEY[e['exercise_key']]['pattern']","patterns={by_key[e['exercise_key']]['pattern']")
        self.assertEqual(source,inspect.getsource(policy))
    def test_historical_bytes_and_journals(self):verify()
    def test_internal_strategy_validator_diff_is_dependency_only(self):
        from experiments.stage6c1.strategy import validate_strategy as old_validate
        from .strategy_v1 import validate_strategy as new_validate
        expected=inspect.getsource(old_validate).replace('validate_strategy(raw,context):','validate_strategy(raw,context,version):').replace('    from coaching.disciplines.hypertrophy_catalogue import candidates\n','').replace('candidates(context)','candidates(context,version)')
        self.assertEqual(expected,inspect.getsource(new_validate))
        raw={'version':1,'exercise_rankings':{'barbell_bench':1}}
        self.assertEqual(old_validate(raw,self.context),new_validate(raw,self.context,catalogue.LEGACY))
    def test_internal_strategy_rejects_unavailable_identity(self):
        from .strategy_v1 import validate_strategy
        c=deepcopy(self.context);c['body_details']['trainingEnvironment']='home';c['profile']['equipment']='dumbbells'
        with self.assertRaises(ValueError):validate_strategy({'version':1,'exercise_rankings':{'seated_leg_curl':0}},c,catalogue.ALIGNED)

if __name__=='__main__':unittest.main(verbosity=2)
