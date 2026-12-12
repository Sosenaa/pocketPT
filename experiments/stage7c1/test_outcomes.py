from .evidence import ROOT,OUT,C,read,sha,verify
from .authority import Authority
from .pilot import request,RESERVE
from experiments.stage6d.contracts import fingerprint
import unittest
class EvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.rows=read(OUT/'cohort.json')['profiles']
    def test_exact_four_original_profiles(self):self.assertEqual([r['id'] for r in self.rows],['BALANCED','LOWER','REGIONAL','BEGINNER'])
    def test_reference_minimum_includes_all_declared_valid_before(self):
        for row,audit in zip(self.rows,read(OUT/'reference-audit.json')):
            values=[r['sets'] for r in audit['references'] if r['valid_independent_before']]
            self.assertEqual(row['reference']['cap'],min(values));self.assertTrue(all('failure' in r for r in audit['references']))
    def test_only_four_fresh_A_controls(self):self.assertEqual(len(list((OUT/'A').glob('*.json'))),4)
    def test_original_A_source_retained(self):
        changes=read(OUT/'post-construction-changes.json')['sha256']
        self.assertEqual(set(changes),{'experiments/stage7c1/authority.py','experiments/stage7c1/protocol.py','experiments/stage7c1/study.py'})
        for n,h in read(OUT/'construction-source.json')['sha256'].items():
            self.assertEqual(sha((OUT/'source-as-constructed'/n).read_bytes()),h);self.assertEqual(sha((ROOT/n).read_bytes()),changes.get(n,h))
    def test_A_B_shared_workload_and_volume(self):
        for row in self.rows:
            A=read(OUT/'A'/(row['id']+'.json'))['benchmark_assessment'];B=read(OUT/'B-final'/(row['id']+'.json'))['initial']['assessment']
            self.assertEqual(A['status'],'valid_pending_qualitative_review');self.assertEqual(B['status'],'valid_pending_qualitative_review')
            self.assertEqual(A['workload'],B['workload']);self.assertLessEqual(B['working_sets'],row['reference']['cap'])
    def test_final_C_exact_B_and_no_reinitialisation(self):
        for row in self.rows:
            for kind,initialname in [('corrected','rejected'),('failed','failed-initial')]:
                b=read(OUT/'B-final'/(row['id']+'-'+initialname+'.json'))['initial'];c=read(OUT/'C-final'/(row['id']+'-'+kind+'.json'))
                self.assertEqual(c['initial_B_sha256'],b['raw_response_sha256']);self.assertEqual(c['exact_initial_B_response'],b['raw_response']);self.assertEqual(c['revision_requests'],1)
    def test_valid_initials_avoid_requests(self):
        for row in self.rows:self.assertEqual(read(OUT/'C-final'/(row['id']+'-valid.json'))['revision_requests'],0)
    def test_eight_distinct_mock_revision_initials(self):
        markers=[read(p) for p in (OUT/'revision-slots-final').glob('*.json')];self.assertEqual(len(markers),8)
        self.assertEqual(len({(r['initial_request_sha256'],r['initial_sha256']) for r in markers}),8)
    def test_all_success_failed_outcomes_retained(self):
        for row in self.rows:
            self.assertEqual(read(OUT/'C-final'/(row['id']+'-corrected.json'))['status'],'corrected_after_feedback')
            self.assertEqual(read(OUT/'C-final'/(row['id']+'-failed.json'))['status'],'failed_correction')
    def test_no_automatic_acceptance_or_quality_claim(self):
        for row in self.rows:
            for p in (OUT/'C-final').glob(row['id']+'-*.json'):
                r=read(p);self.assertFalse(r['accepted']);self.assertFalse(r['improvement_established']);self.assertIsNone(r['publication'])
    def test_eight_frozen_requests_and_no_paid_authority(self):
        for row in self.rows:
            a=Authority(row['input'],row['schedule'],row['reference'])
            for effort in ('low','medium'):
                q=read(OUT/'pilot'/(row['id']+'-'+effort+'-initial.json'));o,m=request(a,effort)
                self.assertEqual(o,q['request']);self.assertFalse(q['approved']);self.assertEqual(m['reservation_nano'],RESERVE)
        self.assertFalse(read(OUT/'pilot/revision-template.json')['dispatchable'])
    def test_original_seven_reviewer_packets(self):
        h=read(OUT/'review/retained-seven-sha256.json')
        for n,v in h.items():self.assertEqual(sha((OUT/'review/retained-seven'/n).read_bytes()),v)
    def test_alias_investigation_and_failed_test_evidence_retained(self):
        self.assertEqual(len(read(OUT/'single-revision-guard-investigation.json')['demonstrated']),2)
        self.assertEqual(read(OUT/'tests/initial.json')['errors'],1)
    def test_previous_sources_evidence_and_live_journals_unchanged(self):verify()
if __name__=='__main__':unittest.main(verbosity=2)
