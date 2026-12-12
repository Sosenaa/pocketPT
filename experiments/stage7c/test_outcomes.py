"""Retained complete programmes and actual single-construction/effect evidence."""
from .evidence import ROOT,OUT,OLD,read,sha,verify
from .contract import AREAS
from experiments.stage6d.contracts import fingerprint
import unittest

class OutcomeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.spec=read(OUT/'manifest.json');cls.runs={r['id']:read(OUT/'runs'/(r['id']+'.json')) for r in cls.spec['cases']}
    def test_scope_is_retained_twelve_not_new_cohort(self):
        self.assertEqual(len(self.runs),12);self.assertEqual(self.spec['revision_contexts'],['A01','A03'])
    def test_all_authored_results_retained(self):self.assertTrue(all(r['status']=='authored_contract_validated' for r in self.runs.values()))
    def test_every_candidate_has_all_fifteen_areas(self):
        for r in self.runs.values():
            for a in r['raw_authored_response']['candidate_assessments']:self.assertEqual({x['area'] for x in a['areas']},set(AREAS))
    def test_only_two_global_revision_slots_consumed(self):
        self.assertEqual({p.stem for p in (OUT/'revision-slots').glob('*.json')},{'A01','A03'})
        for key in ('A01','A03'):self.assertEqual(self.runs[key]['revision']['construction_attempts'],1)
    def test_originals_retained_and_not_accepted(self):
        for r in self.runs.values():
            self.assertFalse(r['accepted']);self.assertEqual(r['paid_calls'],0);self.assertIsNone(r['professional_assessment'])
            if r.get('revision'):
                v=r['revision'];self.assertTrue(v['original_retained']);self.assertFalse(v['improvement_established']);self.assertFalse(v['accepted']);self.assertIsNone(v['publication'])
    def test_two_revisions_freshly_independently_valid(self):
        for key in ('A01','A03'):
            v=self.runs[key]['revision'];self.assertEqual(v['status'],'revised_candidate_awaiting_review');self.assertEqual(v['independent_revalidation']['status'],'awaiting_qualitative_review')
            self.assertEqual(v['constructed_candidate']['block'],v['independent_revalidation']['block'])
    def test_reference_cap_at_adapter_boundary(self):
        for key in ('A01','A03'):
            v=self.runs[key]['revision'];after=v['comparison']['candidates']['revised'];before=v['comparison']['candidates']['original']
            self.assertLessEqual(after['working_sets'],v['trusted_reference_cap']);self.assertLessEqual(after['working_sets'],before['working_sets'])
    def test_preserved_targets_days_units_and_roadmap(self):
        for key in ('A01','A03'):
            p=self.runs[key]['revision']['comparison'];a,b=p['candidates']['original'],p['candidates']['revised']
            self.assertEqual(a['roadmap'],b['roadmap']);self.assertEqual(set(d for d,e in a['day_exercises'].items() if e),set(d for d,e in b['day_exercises'].items() if e))
            for e in b['calibration']:
                if e['exercise_key'] in ('chin_up','assisted_pull_up','close_grip_push_up'):self.assertEqual(e['status'],'unsupported_load_units')
    def test_effectiveness_distinguishes_target_and_tradeoff(self):
        rows={r['case']:r for r in read(OUT/'review/recommendation-effectiveness.json')}
        self.assertEqual(rows['A01']['deadlift_before'],5);self.assertEqual(rows['A01']['deadlift_after'],0)
        self.assertEqual(rows['A03']['deadlift_before'],2);self.assertEqual(rows['A03']['deadlift_after'],6)
        self.assertTrue(all(r['programme_changed'] and r['objective_changed'] and r['original_retained'] for r in rows.values()))
    def test_authored_followups_do_not_call_or_activate(self):
        for r in read(OUT/'review/authored-followups.json'):
            self.assertEqual(r['new_revision_constructions'],0);self.assertIsNone(r['activation']);self.assertFalse(r['validated']['accepted'])
    def test_all_six_decision_outcomes_exercised(self):
        decisions={r['raw_authored_response']['decision'] for r in self.runs.values()}
        decisions|={read(p)['authored_response']['decision'] for p in (OUT/'variants').glob('*.json')}
        from .contract import DECISIONS
        self.assertEqual(decisions,set(DECISIONS))
    def test_effect_probes_not_relabelled_constructions(self):
        for p in (OUT/'variants').glob('*.json'):self.assertEqual(read(p)['construction_attempts'],0)
        a=read(OUT/'variants/explanation.json');self.assertEqual(a['before_model'],a['after_model']);self.assertEqual(a['no_construction_probe']['status'],'no_mathematical_effect')
        a=read(OUT/'variants/purpose.json');self.assertNotEqual(a['before_model'],a['after_model'])
    def test_seven_neutral_packets_byte_identical_and_blank(self):
        r=read(OUT/'review/neutral-retention.json');self.assertEqual(r['packet_count'],7);self.assertEqual(r['human_assessments'],0)
        for n,h in r['sha256'].items():self.assertEqual(sha((OUT/'review/neutral'/n).read_bytes()),h)
    def test_frozen_generation_source_and_later_correction(self):
        changes=read(OUT/'post-construction-correction-v2.json')['changed_sha256']
        self.assertEqual(set(changes),{'experiments/stage7c/revision.py','experiments/stage7c/variants.py',
            'experiments/stage7c/test_review.py','experiments/stage7c/tests.py'})
        for n,h in read(OUT/'construction-source.json')['sha256'].items():
            self.assertEqual(sha((OUT/'source-as-constructed'/n).read_bytes()),h)
            self.assertEqual(sha((ROOT/n).read_bytes()),changes.get(n,h))
        self.assertEqual(read(OUT/'variants-first-failure.json')['variant'],'overlap')
    def test_future_pilot_is_ungranted_and_separate(self):
        p=read(OUT/'pilot/ungranted-proposal.json');self.assertFalse(p['approved']);self.assertFalse(p['live_sender_implemented'])
        self.assertEqual(p['operation'],'qualitative_review');self.assertEqual(p['ordered_slots'],['P01','A01','P04','P05']);self.assertEqual(p['actual_paid_usd'],0)
        for m in read(OUT/'pilot/measurements.json'):
            req=read(OUT/'pilot'/(m['slot']+'-prepared-request.json'))['request'];self.assertEqual(fingerprint(req),m['request_sha256'])
    def test_previous_sources_evidence_and_journals_unchanged(self):verify()

if __name__=='__main__':unittest.main(verbosity=2)
