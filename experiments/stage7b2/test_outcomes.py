"""Actual retained matched outcomes; no solve and no model-quality score."""
from .evidence import ROOT,OUT,PREVIOUS,read,sha,verify
from . import catalogue
from .engine import assess
from experiments.stage6e2.schedule import plan,frozen_contract
from experiments.stage6c2.calibration import history,reuse
from resistance_structure import session_seconds
from copy import deepcopy
import unittest

class OutcomeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spec=read(OUT/'manifest-v3.json')
        cls.records={(r['id'],v):read(OUT/'final-runs'/(r['id']+'-'+v+'.json'))['result'] for r in cls.spec['cases'] for v in ('legacy','aligned')}
        cls.contexts={r['id']:plan(r['input'],frozen_contract(r['input']))['domain'].context for r in cls.spec['cases']}
    def test_predeclared_small_matched_scope(self):
        self.assertEqual(len(self.spec['cases']),8);self.assertEqual(len(self.records),16)
        self.assertEqual(self.spec['seconds'],6);self.assertEqual(self.spec['nodes'],1000)
    def test_complete_independent_rechecks(self):
        pairs=read(OUT/'final-review/complete-comparisons.json')
        checked=[c for p in pairs for c in p['independent_rechecks'].values() if c['block_equal'] is not None]
        self.assertEqual(len(checked),14)
        self.assertTrue(all(c['status']=='awaiting_qualitative_review' and c['block_equal'] for c in checked))
    def test_original_targets_and_ceilings(self):
        for row in self.spec['cases']:
            a,b=[self.records[row['id'],v] for v in ('legacy','aligned')]
            self.assertEqual(a['budget'],b['budget']);self.assertEqual(a['compiled'],b['compiled'])
    def test_committed_days_unchanged(self):
        for (key,v),c in self.records.items():
            if c.get('block'):
                actual=[s['day_name'] for s in c['block']['weeks'][0]['workouts'] if s['exercises']]
                self.assertEqual(actual,self.contexts[key]['profile']['available_days'])
    def test_recalculated_timing_with_no_hard_overrun(self):
        for (key,v),c in self.records.items():
            if c.get('block'):
                for s in c['block']['weeks'][0]['workouts']:
                    self.assertEqual(c['actual_minutes'][s['day_name']],session_seconds(s)/60)
                    self.assertLessEqual(session_seconds(s),self.contexts[key]['profile']['session_minutes']*60)
    def test_close_grip_full_programme_roles(self):
        expected={'legacy':{'Monday':'isolation','Thursday':'isolation'},
            'aligned':{'Monday':'secondary_compound','Thursday':'primary_compound'}}
        for version,roles in expected.items():
            c=self.records['C04',version]
            actual={s['day_name']:e['role'] for s in c['block']['weeks'][0]['workouts'] for e in s['exercises'] if e['exercise_key']=='close_grip_push_up'}
            self.assertEqual(actual,roles)
    def test_ordinary_seated_eligible_not_compulsory(self):
        c=self.contexts['C01'];self.assertNotIn('exercise_preferences',c)
        keys={e['key'] for e in catalogue.candidates(c,catalogue.ALIGNED)}
        self.assertTrue({'seated_leg_curl','lying_leg_curl'}<=keys)
        # Actual C01 solution may use prone; eligibility never obliges selection.
        self.assertTrue(self.records['C01','aligned']['independent_valid'])
    def test_recorded_seated_preference_selected(self):
        c=self.records['C02','aligned']
        self.assertTrue(any(e['exercise_key']=='seated_leg_curl' for s in c['block']['weeks'][0]['workouts'] for e in s['exercises']))
    def test_restricted_conflict_not_waived(self):
        for v in ('legacy','aligned'):
            c=self.records['C06',v]
            self.assertEqual(c['status'],'constraint_policy_conflict');self.assertEqual(c['attempt']['status'],2)
            self.assertNotIn('seated_leg_curl',c['modelled_keys']);self.assertNotIn('lying_leg_curl',c['modelled_keys'])
    def test_beginner_null_calibration_preserved(self):
        for v in ('legacy','aligned'):
            c=self.records['C07',v];self.assertEqual(c['budget']['phase'],'calibration')
            self.assertTrue(all(t['load_kg'] is None for s in c['raw']['workouts'].values() for e in s['exercises'] for t in e['sets']))
    def test_seven_packets_and_21_exact_historical_replays(self):
        audits=read(OUT/'final-review/reviewer-packet-audit.json');self.assertEqual(len(audits),7)
        replay=[r for a in audits for r in a['complete_replays']];self.assertEqual(len(replay),21)
        self.assertTrue(all(r['historical_block_exact'] for r in replay))
        for a in audits:
            folder=OUT/'final-review/neutral'/a['packet']
            for n,h in a['original_files_sha256'].items():self.assertEqual(sha((folder/n).read_bytes()),h)
            f=read(folder/'qualified-review-blank.json');self.assertIsNone(f['reviewer']);self.assertEqual(f['findings'],[]);self.assertFalse(f['professional_assessment_complete'])
    def test_no_acceptance_or_paid_requests(self):
        for c in self.records.values():
            self.assertFalse(c['accepted']);self.assertFalse(c['ready_for_acceptance']);self.assertIsNone(c['publication']);self.assertEqual(c['paid_calls'],0)
    def test_failed_attempts_and_source_retained(self):
        self.assertEqual(read(OUT/'runs/C01-aligned.json')['status'],'study_error')
        self.assertEqual(read(OUT/'tests/initial-contract.json')['errors'],1)
        for n,h in read(OUT/'manifest.json')['source_sha256'].items():self.assertEqual(sha((OUT/'source-first-attempt'/n).read_bytes()),h)
    def test_version_downgrade_rejected(self):
        c=self.records['C04','aligned'];ctx=self.contexts['C04']
        judged=assess(c['raw'],ctx,c['strategy'],c['purposes'],catalogue.ALIGNED,catalogue.contract(ctx,catalogue.LEGACY),c['roadmap'])
        self.assertEqual(judged['status'],'independently_invalid')
    def test_obsolete_role_full_programme_rejected(self):
        c=self.records['C04','aligned'];raw=deepcopy(c['raw'])
        next(e for s in raw['workouts'].values() for e in s['exercises'] if e['exercise_key']=='close_grip_push_up')['role']='isolation'
        judged=assess(raw,self.contexts['C04'],c['strategy'],c['purposes'],catalogue.ALIGNED,c['catalogue_contract'],c['roadmap'])
        self.assertEqual(judged['status'],'independently_invalid')
    def test_unverified_warmup_rejected(self):
        c=self.records['C04','aligned'];raw=deepcopy(c['raw']);t=next(t for s in raw['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='warmup');t['rir']=0
        judged=assess(raw,self.contexts['C04'],c['strategy'],c['purposes'],catalogue.ALIGNED,c['catalogue_contract'],c['roadmap'])
        self.assertEqual(judged['status'],'independently_invalid')
    def test_bodyweight_units_not_treated_as_external_kg(self):
        c=self.records['C08','aligned'];ctx=self.contexts['C08'];raw=deepcopy(c['raw'])
        report=reuse(raw,ctx)
        relevant=[r for r in report if r['exercise_key'] in ('chin_up','close_grip_push_up')]
        self.assertTrue(relevant);self.assertTrue(all(r['status']=='unsupported_load_units' for r in relevant))
        self.assertTrue(all(t['load_kg'] is None for s in raw['workouts'].values() for e in s['exercises'] if e['exercise_key'] in ('chin_up','close_grip_push_up') for t in e['sets']))
    def test_history_never_transfers_seated_to_prone(self):
        ctx=deepcopy(self.contexts['C02']);original=deepcopy(ctx)
        rows=read(PREVIOUS/'runs/N1-K.json')['input']['recent_results']
        ctx['recent_results']=deepcopy(rows)
        for row in ctx['recent_results']:row['name']='Seated Leg Curl';row['prescription']['exercise_key']='seated_leg_curl'
        self.assertEqual(history(ctx,'lying_leg_curl')['status'],'related_or_unmatched_only')
        self.assertEqual(self.contexts['C02'],original)
    def test_frozen_constructor_sources_unchanged(self):
        corrections=read(OUT/'post-construction-test-correction.json')['sha256']
        self.assertEqual(set(corrections),{'experiments/stage7b2/test_outcomes.py','experiments/stage7b2/regressions.py'})
        for n,h in self.spec['source_sha256'].items():
            self.assertEqual(sha((OUT/'source-final-construction'/n).read_bytes()),h,n)
            self.assertEqual(sha((ROOT/n).read_bytes()),corrections.get(n,h),n)
    def test_historical_preservation(self):verify()
    def test_v2_matched_volume_cap_preserved(self):
        for row in self.spec['cases']:
            a,b=[self.records[row['id'],v] for v in ('legacy','aligned')]
            reference=self.spec['references'][row['id']]
            if reference['cap'] is None:
                self.assertNotIn('raw',b);continue
            self.assertEqual(reference['cap'],sum(t['repeat'] for s in a['raw']['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working'))
            if b.get('raw'):
                self.assertLessEqual(sum(t['repeat'] for s in b['raw']['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working'),reference['cap'])
    def test_over_cap_first_attempt_rejected_independently(self):
        c=read(OUT/'corrected-runs/C04-aligned.json')['result'];cap=self.spec['references']['C04']['cap']
        judged=assess(c['raw'],self.contexts['C04'],c['strategy'],c['purposes'],catalogue.ALIGNED,c['catalogue_contract'],c['roadmap'],cap=cap)
        self.assertEqual(judged['status'],'independently_invalid');self.assertIn('volume-reference',judged['failure']['message'])
    def test_prior_uncapped_evidence_sources_preserved(self):
        for n,h in read(OUT/'manifest-v2.json')['source_sha256'].items():self.assertEqual(sha((OUT/'source-second-attempt'/n).read_bytes()),h)
        self.assertEqual(read(OUT/'tests/final-regressions.json')['tests'],175)

if __name__=='__main__':unittest.main(verbosity=2)
