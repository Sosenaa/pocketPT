"""Offline evidence regressions: no programme solve, SDK or database access."""
import unittest
import sys
from collections import Counter
from contextlib import ExitStack
from unittest.mock import patch
from .baseline import ROOT,OUT,read,sha,verify
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]


class EvidenceReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guard=ExitStack()
        def forbidden(*a,**k):raise AssertionError('Review tests must not send, solve or open DB')
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):
            cls.guard.enter_context(patch(n,side_effect=forbidden))
        cls.h=read(OUT/'historical-coaching-audit.json')['all_cases']
        cls.r={r['id']:read(OUT/'holdout-runs'/(r['id']+'.json')) for r in read(OUT/'holdout-inputs.json')['cases']}

    @classmethod
    def tearDownClass(cls):cls.guard.close()

    def test_original_source_history_and_journals_unchanged(self):
        b=verify();self.assertEqual(len(b['tracked_sha256']),1199)
        self.assertEqual(len(b['journal_sha256']),2)

    def test_every_historical_week_accounted_for(self):
        self.assertEqual(Counter(x['origin'] for x in self.h),{'LOW':8,'MEDIUM':8,'MANUAL_OFFLINE':5})
        self.assertEqual(sum(x['all_weeks_reviewed'] for x in self.h),37)
        self.assertEqual(sum(x['all_weeks_reviewed'] for x in self.h if x['origin']!='MANUAL_OFFLINE'),28)
        self.assertTrue(all(x['unique_prescription_weeks']==1 for x in self.h))

    def test_typed_working_sets_reconcile_and_warmups_separate(self):
        for row in self.h:
            working=warmups=0
            for session in row['sessions'].values():
                for e in session['exercises']:
                    n=sum(t['repeat'] for t in e['typed_sets'] if t['set_type']=='working')
                    self.assertEqual(n,e['working_sets']);working+=n
                    warmups+=sum(t['repeat'] for t in e['typed_sets'] if t['set_type']=='warmup')
            self.assertEqual(working,row['metrics']['working_sets']);self.assertGreater(warmups,0)

    def test_balanced_accepted_arithmetic_does_not_imply_regions(self):
        row=next(r for r in self.h if r['id']=='LOW_BALANCED-r1')
        g=row['metrics']['groups'];self.assertEqual(g['shoulders']['equivalent_sets'],6)
        self.assertEqual((g['shoulders']['direct_sets'],g['shoulders']['supporting_sets']),(2,8))
        self.assertEqual(g['biceps']['equivalent_sets'],5.5)
        self.assertEqual(row['original_workload_budget']['groups']['biceps']['target_sets'],6)
        self.assertEqual(row['regional']['side_delts']['direct_sets'],0)
        self.assertEqual(row['regional']['rear_delts']['direct_sets'],0)

    def test_relevant_candidates_not_missing_from_balanced_domain(self):
        p=read(OUT/'candidate-pool-audit.json')['BALANCED']
        self.assertEqual(tuple(len(p[k]) for k in ('canonical_eligible','overlay_candidates','construction_candidates')),(63,61,40))
        for region in ('side_delts','rear_delts','biceps'):self.assertTrue(p['offered_side_rear_biceps'][region])
        self.assertIn('seated_leg_curl',p['removed_by_overlay'])
        self.assertIn('incline_barbell_press',p['removed_by_search_reduction'])

    def test_current_questionable_metadata_preserved_not_silently_fixed(self):
        c=read(OUT/'catalogue-audit.json');self.assertEqual(len(c['all_canonical_entries']),63)
        entries={x['key']:x for x in c['all_enriched_entries']}
        self.assertEqual(entries['close_grip_push_up']['role_options'],['isolation','accessory'])
        self.assertEqual(entries['chin_up']['grip'],'neutral')
        self.assertFalse(c['production_catalogue_modified'])

    def test_holdout_input_binding_and_no_retuning(self):
        spec=read(OUT/'holdout-inputs.json');summary=read(OUT/'holdout-run-summary.json')
        self.assertTrue(spec['predeclared_before_first_run'])
        self.assertEqual(summary['input_sha256'],sha((OUT/'holdout-inputs.json').read_bytes()))
        for row in spec['cases']:self.assertEqual(row['input'],self.r[row['id']]['input'])

    def test_all_outcomes_retained_and_no_acceptance(self):
        counts=Counter(r['status'] for r in self.r.values())
        self.assertEqual(counts,{'awaiting_qualitative_review':11,'constraint_policy_conflict':3,'essential_information_required':1,'existing_programme_maintained':1})
        for r in self.r.values():
            self.assertEqual(r['paid_calls'],0);self.assertFalse(r['accepted']);self.assertFalse(r['ready_for_acceptance'])
            self.assertIsNone(r['publication']);self.assertIsNone(r['qualified_assessment'])

    def test_infeasibility_not_timeouts_or_repaired_passes(self):
        for k in ('Q09','Q10','Q14'):
            c=self.r[k]['result']['construction'];self.assertNotIn('block',c)
            self.assertTrue(c['attempts']);self.assertTrue(all(a['raw_status']==2 for a in c['attempts']))
        for k in ('Q09','Q14'):self.assertEqual(self.r[k]['input']['profile']['session_minutes'],25)

    def test_restricted_equipment_not_invented_and_clarification_no_solve(self):
        r=self.r['Q10'];self.assertEqual(r['input']['profile']['equipment'],'dumbbells only')
        self.assertEqual(r['input']['body_details']['trainingEnvironment'],'home')
        self.assertNotIn('authored_strategy',self.r['Q15']);self.assertNotIn('result',self.r['Q15'])

    def test_missing_actuals_hold_before_strategy_or_solve(self):
        r=self.r['Q16'];self.assertEqual(r['input']['recent_results'],[])
        self.assertTrue(r['input']['previous_programme']['weeks'])
        self.assertNotIn('authored_strategy',r);self.assertNotIn('result',r)
        self.assertIn('missing logs',r['failure']['message'])

    def test_phase_and_regional_circumstances_have_effect(self):
        rows={r['id']:r for r in read(OUT/'holdout-review-summary.json')['rows']}
        self.assertEqual(self.r['Q12']['compiled']['compiled']['authoritative_facts']['phase'],'recovery')
        self.assertLess(rows['Q12']['observations']['metrics']['working_sets'],rows['Q01']['observations']['metrics']['working_sets'])
        for k,region in (('Q05','side_delts'),('Q06','rear_delts')):
            self.assertGreater(rows[k]['observations']['regional'][region]['direct_sets'],0)
            self.assertEqual(rows['Q01']['observations']['regional'][region]['direct_sets'],0)

    def test_full_programmes_and_readable_exports_exist(self):
        for r in self.h:self.assertGreater((OUT/'historical-audit'/(r['id']+'.md')).stat().st_size,1000)
        for k,r in self.r.items():
            p=OUT/'holdout-reviews'/(k+'.md')
            self.assertEqual(p.exists(),r['status']=='awaiting_qualitative_review')
            if p.exists():self.assertGreater(p.stat().st_size,1000)

    def test_neutral_packets_preserved_and_human_results_unfilled(self):
        d=OUT/'qualified-review';p=read(d/'preservation.json')
        for n,h in p['sha256'].items():
            f=d/'preserved-low-medium'/n.removeprefix('low-medium/') if n.startswith('low-medium/') else d/n
            self.assertEqual(sha(f.read_bytes()),h)
        form=read(d/'blank-qualified-review.json')
        self.assertEqual(len(form['finding_classes']),6)
        self.assertIsNone(form['reviewer_name']);self.assertIsNone(form['qualifications'])
        self.assertIsNone(form['acceptance']);self.assertFalse(form['professional_assessment_complete'])
        self.assertEqual(form['findings'],[]);self.assertEqual(p['professional_assessments_performed'],0)

    def test_exact_source_index_resolves_existing_lifecycle_and_contract(self):
        index=read(OUT/'source-responsibility-index-v2.json')
        for n,v in index.items():self.assertEqual(sha((ROOT/n).read_bytes()),v['sha256'])
        for n in ('backend/coaching/disciplines/hypertrophy_lifecycle.py','experiments/stage6e1/wire.py'):self.assertIn(n,index)
        self.assertTrue((OUT/'source-index-clarification.json').is_file())

    def test_evidence_has_access_and_uncertainty_not_just_urls(self):
        r=read(ROOT/'docs/fixtures/stage7a/references.json')['records']
        self.assertEqual(len(r),18);self.assertEqual(len({x['id'] for x in r}),18)
        for x in r:
            for k in ('citation','url','type','population','access','supports','does_not_support'):self.assertTrue(x[k])


if __name__=='__main__':unittest.main(verbosity=2)
