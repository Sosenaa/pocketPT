"""Completed focused study invariants and source/candidate identity preservation."""
from copy import deepcopy
from collections import Counter
import ast,unittest
from .evidence import ROOT,OUT,OLD,read,sha,verify
from experiments.stage6c import optimizer as base

class FocusedEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spec=read(OUT/'manifest.json');cls.records={(r['id'],k):read(OUT/'runs'/(r['id']+'-'+k+'.json')) for r in cls.spec['cases'] for k in 'KRT'}
    def test_exact_predeclared_scope_and_repeats(self):
        self.assertEqual(len(self.spec['cases']),16);self.assertEqual(len(self.records),48)
        self.assertEqual(len(list((OUT/'repeats').glob('*.json'))),4)
        self.assertTrue(self.spec['unseen_inputs_frozen_before_construction'])
    def test_all_inputs_and_strategies_bound_identically(self):
        for row in self.spec['cases']:
            comps=[]
            for k in 'KRT':
                r=self.records[row['id'],k];self.assertEqual(r['input'],row['input'])
                if 'compiled' in r:comps.append(r['compiled'])
            self.assertTrue(all(c==comps[0] for c in comps))
    def test_historical_git_source_and_working_evidence_intact(self):
        self.assertEqual(len(verify()['sha256']),1404)
        old=read(OUT/'preserved-working-evidence.json')
        for n,h in old['sha256'].items():self.assertEqual(sha((OLD/n).read_bytes()),h,n)
    def test_exact_source_as_constructed_and_numeric_builder_preserved(self):
        for n,h in self.spec['source_sha256'].items():self.assertEqual(sha((OUT/'source-as-constructed'/n).read_bytes()),h,n)
        n='experiments/stage7b1/engine.py'
        def fn(p):
            tree=ast.parse(p.read_text(encoding='utf-8'));return ast.dump(next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='build'))
        self.assertEqual(fn(ROOT/n),fn(OUT/'source-as-constructed'/n))
    def test_all_valid_candidates_independently_pass_final_bridge(self):
        for r in self.records.values():
            self.assertFalse(r['accepted']);self.assertIsNone(r['publication']);self.assertEqual(r['paid_calls'],0)
            if r['status']=='awaiting_qualitative_review':
                result=r['result'];self.assertEqual(result['independent_revalidation']['status'],'awaiting_qualitative_review')
                self.assertTrue(result['construction']['independent_valid']);self.assertFalse(result['ready_for_acceptance'])
    def test_v2_volume_reference_and_fresh_conservative_cap(self):
        for row in self.spec['cases']:
            refs=row['reference']['counts'];k=self.records[row['id'],'K'].get('result',{}).get('construction',{})
            for kind in 'KRT':
                r=self.records[row['id'],kind];c=r.get('result',{}).get('construction',{})
                if not c.get('block'):continue
                n=c['demand_review']['weekly']['working_sets']
                for ref in refs:self.assertLessEqual(n,ref['sets'])
                if kind!='K':self.assertLessEqual(n,k['demand_review']['weekly']['working_sets']);self.assertLessEqual(n,r['cap'])
    def test_cap_unavailable_information_and_missing_log_holds_preserved(self):
        for kind in 'KRT':
            self.assertEqual(self.records['Q16',kind]['status'],'existing_programme_maintained')
            self.assertEqual(self.records['Q15',kind]['status'],'essential_information_required')
            for key in ('Q16','Q15'):self.assertNotIn('result',self.records[key,kind])
        for key in ('Q09','Q10','N2'):
            self.assertEqual(self.records[key,'K']['status'],'constraint_policy_conflict')
            for kind in 'RT':self.assertEqual(self.records[key,kind]['status'],'valid_reference_unavailable')
    def test_hard_days_time_and_workload_budgets(self):
        for r in self.records.values():
            c=r.get('result',{}).get('construction',{})
            if not c.get('block'):continue
            comp=r['compiled'];self.assertEqual(c['budget'],comp['compiled']['authoritative_facts']['workload_budget'])
            w=c['block']['weeks'][0]['workouts'];self.assertEqual({s['day_name'] for s in w if s['exercises']},set(comp['schedule']['selected_days']))
            for s in w:
                if s['exercises']:self.assertLessEqual(base.session_seconds(s),comp['compiled']['authoritative_facts']['availability'][s['day_name']]['hard_seconds'])
    def test_warmups_units_and_demand_counts_reconcile(self):
        for r in self.records.values():
            c=r.get('result',{}).get('construction',{})
            if not c.get('block'):continue
            w=c['block']['weeks'][0]['workouts'];count=0
            for s in w:
                for e in s['exercises']:
                    count+=sum(t['repeat'] for t in e['targets'] if t['set_type']=='working')
                    warm=sum(t['repeat'] for t in e['targets'] if t['set_type']=='warmup')
                    self.assertEqual(warm,c['warmup_plan'][s['day_name']+':'+e['exercise_key']]['actual_ramp_sets'])
                    if r['id']!='N1':self.assertTrue(all(t['load_kg'] is None for t in e['targets']))
            self.assertEqual(count,c['demand_review']['weekly']['working_sets'])
    def test_old_objective_audit_is_exact_and_contains_no_new_solves(self):
        a=read(OUT/'objective-interaction-audit.json');self.assertEqual(a['new_solves'],0);self.assertEqual(len(a['rows']),20)
        self.assertTrue(all(r['exact_incumbent_rechecked'] for r in a['rows']))
        r=next(x for x in a['rows'] if x['case']=='LOW_BALANCED-r1' and x['configuration']=='D')
        self.assertEqual(len(r['one_more_set_counterfactuals']),2)
        self.assertTrue(all(x['coverage_bonus_change']==0 and x['violated_rows'] for x in r['one_more_set_counterfactuals']))
    def test_neutral_review_and_authored_decisions_cannot_publish(self):
        for p in (OUT/'review/neutral').iterdir():
            f=read(p/'qualified-review-blank.json');self.assertIsNone(f['qualifications']);self.assertEqual(f['findings'],[]);self.assertFalse(f['professional_assessment_complete'])
        s=read(OUT/'review/summary.json');self.assertEqual(s['neutral_packets'],7)
        for r in read(OUT/'review/authored-contract-examples.json'):
            self.assertTrue(r['validated_result']['mock_or_authored']);self.assertFalse(r['validated_result']['accepted']);self.assertIsNone(r['validated_result']['publication'])
    def test_repeat_and_duplicate_identity_is_explicit(self):
        for r in read(OUT/'review/repeats.json'):self.assertTrue(r['same_model'])
        for r in self.records.values():
            c=r.get('result',{}).get('construction',{})
            if c.get('equivalent_model_reuse'):self.assertTrue(c['equivalent_model_reuse']['no_new_solve'])

if __name__=='__main__':unittest.main(verbosity=2)
