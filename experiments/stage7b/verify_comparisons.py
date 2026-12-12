"""Independent evidence invariants for the completed matrix; no solves or senders."""
import unittest
from copy import deepcopy
from .evidence import ROOT,OUT,read,sha,verify
from experiments.stage6c import optimizer as base
from experiments.stage6c2.strategy import availability

class CompletedMatrix(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spec=read(OUT/'manifest.json')
        cls.records={(r['id'],c):read(OUT/'runs'/(r['id']+'-'+c+'.json')) for r in cls.spec['cases'] for c in cls.spec['configurations']}
    def test_complete_first_matrix_and_extra_repeats_retained(self):
        self.assertEqual(len(self.records),225)
        self.assertEqual(len(list((OUT/'repeats').glob('*.json'))),9)
        for (i,c),r in self.records.items():self.assertEqual((r['id'],r['configuration'],r['repeat']),(i,c,False))
    def test_exact_inputs_not_retuned(self):
        for case in self.spec['cases']:
            for c in self.spec['configurations']:
                r=self.records[case['id'],c];self.assertEqual(r['input'],case['input']);self.assertEqual(r['original_wire'],case['wire'])
    def test_no_paid_publication_or_fabricated_professional_judgments(self):
        for r in self.records.values():
            self.assertEqual(r['paid_calls'],0);self.assertFalse(r['accepted']);self.assertIsNone(r['publication']);self.assertIsNone(r['professional_assessment'])
            self.assertNotEqual(r['status'],'review_tool_error')
    def test_frozen_experiment_source_and_old_history_are_exact(self):
        verify()
        for n,h in self.spec['source_sha256'].items():self.assertEqual(sha((ROOT/n).read_bytes()),h)
    def test_same_compiled_authority_across_configurations(self):
        for case in self.spec['cases']:
            compiled=[self.records[case['id'],c]['compiled'] for c in self.spec['configurations'] if 'compiled' in self.records[case['id'],c]]
            self.assertTrue(all(c==compiled[0] for c in compiled))
    def test_new_coverage_never_inflates_matched_total_sets(self):
        for (i,c),r in self.records.items():
            construction=r.get('result',{}).get('construction',{})
            if c in ('D','E') and construction.get('block'):
                n=sum(t['repeat'] for s in construction['block']['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working')
                self.assertIsInstance(r['set_cap'],int);self.assertLessEqual(n,r['set_cap'])
    def test_workload_targets_and_ceilings_unchanged(self):
        for r in self.records.values():
            c=r.get('result',{}).get('construction',{})
            if c.get('budget'):
                self.assertEqual(c['budget'],r['compiled']['compiled']['authoritative_facts']['workload_budget'])
    def test_independent_success_requires_final_bridge_validation(self):
        for r in self.records.values():
            if r['status']=='awaiting_qualitative_review':
                result=r['result'];c=result['construction'];self.assertTrue(c['independent_valid'])
                self.assertEqual(result['independent_revalidation']['status'],'awaiting_qualitative_review')
                self.assertFalse(result['accepted']);self.assertFalse(result['ready_for_acceptance'])
    def test_exercise_eligibility_and_new_contract_quarantines(self):
        for (i,cfg),r in self.records.items():
            c=r.get('result',{}).get('construction',{})
            if c.get('block'):
                keys={e['exercise_key'] for s in c['block']['weeks'][0]['workouts'] for e in s['exercises']}
                allowed=set(r['compiled']['compiled']['authoritative_facts']['eligible_exercise_keys'])
                self.assertLessEqual(keys,allowed)
                if cfg!='A':self.assertNotIn('close_grip_push_up',keys)
    def test_committed_days_and_hard_time_always_checked(self):
        for r in self.records.values():
            c=r.get('result',{}).get('construction',{})
            if c.get('block'):
                times=r['compiled']['compiled']['authoritative_facts']['availability'];sessions=c['block']['weeks'][0]['workouts']
                actual={s['day_name'] for s in sessions if s['exercises']}
                if actual!=set(r['compiled']['schedule']['selected_days']):
                    self.assertNotEqual(r['status'],'awaiting_qualitative_review')
                    self.assertEqual(r['status'],'construction_conflict')
                for s in sessions:
                    if s['exercises'] and base.session_seconds(s)>times[s['day_name']]['hard_seconds']:
                        self.assertNotEqual(r['status'],'awaiting_qualitative_review')
                        self.assertTrue(c.get('quality',{}).get('issues') or r['result'].get('independent_revalidation',{}).get('failure'))
    def test_preparation_reconciles_with_typed_warmup_sets(self):
        for r in self.records.values():
            c=r.get('result',{}).get('construction',{})
            if c.get('block'):
                for s in c['block']['weeks'][0]['workouts']:
                    for e in s['exercises']:
                        n=sum(t['repeat'] for t in e['typed_prescription']['sets'] if t['set_type']=='warmup')
                        self.assertEqual(n,c['warmup_plan'][s['day_name']+':'+e['exercise_key']]['actual_ramp_sets'])
    def test_missing_logs_and_information_hold_before_strategy_or_solve(self):
        for cfg in 'ABCDE':
            self.assertEqual(self.records['Q16',cfg]['status'],'existing_programme_maintained')
            for i in ('Q15','Q16'):self.assertNotIn('result',self.records[i,cfg])
    def test_solver_outcomes_are_not_conflated(self):
        for r in self.records.values():
            c=r.get('result',{}).get('construction',{})
            if c.get('status')=='constraint_policy_conflict' and c.get('attempts'):self.assertEqual(c['attempts'][-1]['raw_status'],2)
            if c.get('status')=='search_exhausted':self.assertNotEqual(c['attempts'][-1]['raw_status'],2)
    def test_all_repeated_named_models_are_explicit(self):
        for p in (OUT/'repeats').glob('*.json'):
            a=read(OUT/'runs'/p.name);b=read(p);ca=a.get('result',{}).get('construction',{});cb=b.get('result',{}).get('construction',{})
            if ca.get('named_model') and cb.get('named_model'):self.assertEqual(ca['named_model']['sha256'],cb['named_model']['sha256'])
    def test_unfilled_neutral_forms_and_mapping_count(self):
        n=OUT/'review/neutral';self.assertEqual(len(list(n.iterdir())),45)
        for d in n.iterdir():
            f=read(d/'qualified-review-blank.json');self.assertFalse(f['professional_assessment_complete']);self.assertIsNone(f['credentials']);self.assertEqual(f['findings'],[])

if __name__=='__main__':unittest.main(verbosity=2)
