"""Focused retained-evidence checks; zero transport, no athlete simulation."""
import unittest, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage82_review import OUT, IDENTITY, MANIFEST, read, sha, preserve
from experiments.stage81.ledger import Ledger
from experiments.stage6d.contracts import fingerprint
from experiments.stage7b2.evaluate import guard
from contextlib import ExitStack

class Evidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stack=ExitStack();guard(cls.stack)
        cls.ledger=Ledger();cls.state,cls.events,cls.tip=cls.ledger.load()
        cls.scope=cls.state['runs'][IDENTITY]
        cls.folder=cls.ledger.root/IDENTITY
        cls.records=[read(OUT/'review/full'/(s+'-complete-comparison.json')) for s in ('BALANCED','LOWER','REGIONAL','BEGINNER')]
    @classmethod
    def tearDownClass(cls):cls.stack.close()
    def test_exact_scope_consumed_not_resumable(self):
        self.assertEqual(list(self.state['runs']),[IDENTITY])
        self.assertEqual(self.scope['status'],'complete_awaiting_review')
        self.assertEqual(self.scope['approval']['manifest_sha256'],MANIFEST)
        self.assertEqual(self.events,46)
        self.assertEqual(self.scope['approval']['cap_nano'],4785000000)
    def test_frozen_order_counts_and_all_reservations_reconciled(self):
        self.assertEqual([a['slot'] for a in self.scope['attempts']],['BALANCED','LOWER','REGIONAL','BEGINNER'])
        for a in self.scope['attempts']:
            self.assertEqual([r['phase'] for r in a['requests']],['draft','final'])
            self.assertEqual(a['tool_calls'],1);self.assertEqual(a['remaining_pair_reservation'],0)
            self.assertTrue(all(r['status']=='reconciled' for r in a['requests']))
    def test_requests_and_responses_match_canonical_journal(self):
        ids=[]
        for a in self.scope['attempts']:
            for r in a['requests']:
                prefix=a['slot']+'-'+r['phase']
                self.assertEqual(sha((self.folder/(prefix+'-response.raw')).read_bytes()),r['raw_sha256'])
                q=read(self.folder/(prefix+'-request.json'))
                self.assertEqual(fingerprint(q),r['request_sha256'])
                self.assertEqual(q['model'],'gpt-6-luna');self.assertEqual(q['reasoning']['effort'],'low')
                self.assertEqual(q['max_output_tokens'],25000)
                if r['phase']=='final':self.assertEqual(q['tools'],[]);self.assertEqual(q['tool_choice'],'none')
                ids.append(r['response_id'])
        self.assertEqual(len(ids),len(set(ids)))
    def test_accounting_matches_all_reconciled_requests(self):
        summary=read(OUT/'review/accounting-summary.json')
        requests=[r for a in self.scope['attempts'] for r in a['requests']]
        self.assertEqual(summary['standard_usage_derived_nano'],sum(r['cost']['standard_usage_derived_nano'] for r in requests))
        self.assertEqual(summary['accounted_upper_nano'],sum(r['accounted_nano'] for r in requests))
        self.assertLessEqual(summary['accounted_upper_nano'],4785000000)
        self.assertEqual(summary['output_tokens'],11279);self.assertEqual(summary['reasoning_tokens_included_in_output'],452)
    def test_all_eight_assessments_keep_unknowns_and_gates(self):
        for r in self.records:
            self.assertFalse(r['authority']['screening']['private_alpha_screening_passed'])
            for phase in ('draft','final'):
                a=r[phase]['assessment']
                self.assertFalse(a['accepted']);self.assertFalse(a['private_alpha_eligible']);self.assertIsNone(a['publication'])
                self.assertEqual(a['mandatory_failures'],[])
                for w in a['block']['weeks'][0]['workouts']:
                    for e in w['exercises']:
                        self.assertIsNone(e['load_reference'])
                        self.assertTrue(all(t['load_kg'] is None for t in e['typed_prescription']['sets']))
    def test_readable_tables_preserve_every_working_dose_and_order(self):
        for r in self.records:
            for phase in ('draft','final'):
                md=(OUT/'review/programmes'/(r['profile']+'-'+phase+'.md')).read_text(encoding='utf-8')
                wire=r[phase]['wire']
                for d,s in wire['sessions'].items():
                    section=md.split('## '+d+' — ')[1].split('\n## ')[0]
                    position=-1
                    for e in s['exercises']:
                        found=section.index('(`'+e['exercise_key']+'`)')
                        self.assertGreater(found,position);position=found
                        for t in e['working']:self.assertIn(f"{t['repeat']} x {t['reps_min']}–{t['reps_max']}",section)
    def test_reported_durations_and_sets_are_calculated_not_preferences(self):
        for r in self.records:
            for phase in ('draft','final'):
                a=r[phase]['assessment'];m=a['measurements']
                total=sum(t['repeat'] for s in r[phase]['wire']['sessions'].values() for e in s['exercises'] for t in e['working'])
                self.assertEqual(total,m['weekly_working_sets'])
                for w in a['block']['weeks'][0]['workouts']:
                    if not w['exercises']:
                        self.assertEqual(w['session_type'],'rest')
                        self.assertEqual(w['duration_minutes'],0)
                        self.assertNotIn(w['day_name'],m['sessions'])
                        continue
                    s=m['sessions'][w['day_name']]
                    self.assertEqual(w['duration_seconds'],s['calculated_seconds'])
                    self.assertEqual(w['duration_minutes'],s['calculated_seconds']/60)
                    self.assertLessEqual(w['duration_seconds'],float(s['maximum_seconds']))
    def test_previous_sources_and_journals_and_new_seal_unchanged(self):
        self.assertGreater(preserve()['sources'],0)
        seal=read(OUT/'journal-seal.json')
        self.assertEqual(sha(self.ledger.path.read_bytes()),seal['sha256'])
        self.assertEqual(self.tip,seal['chain_tip'])

if __name__=='__main__':
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Evidence))
    report={'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),
            'failed_details':[(str(t),s) for t,s in result.failures+result.errors],'provider_calls':0,'kind':'retained live-evidence assertions, transport blocked'}
    p=OUT/'review/focused-evidence-tests.json'
    if p.exists():
        i=2
        while (OUT/f'review/focused-evidence-tests-{i}.json').exists():i+=1
        p=OUT/f'review/focused-evidence-tests-{i}.json'
    p.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    sys.exit(0 if result.wasSuccessful() else 1)
