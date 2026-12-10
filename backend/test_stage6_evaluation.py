from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import json
from unittest.mock import patch
from scripts.evaluate_coaching_lifecycle import repeat_cases,cases,estimate


class Stage6EvaluationTests(unittest.TestCase):
    def test_live_rejection_and_clarification_both_reach_review_packet(self):
        from scripts.build_stage6_review_pack import build
        with TemporaryDirectory() as directory:
            root=Path(directory);details=root/'details';result=estimate(1,['H02'],1,False,details)
            folder=details/'H02-r01';outcome=json.loads((folder/'outcome.json').read_text())
            outcome['block']['strategy'].pop('quality_report',None)
            events=[{'stage':'roadmap_validated','roadmap':outcome['roadmap']},
                {'stage':'block_proposed','block':outcome['block']},
                {'stage':'block_validation_failed','issues':[{'id':'coverage:hamstrings'}]}]
            (folder/'events.json').write_text(json.dumps(events));(folder/'outcome.json').unlink()
            # Simulated transport metadata only; no SDK/network use or actual live call.
            run={**result['cases'][0],'status':'failed','usage':[{'model':'gpt-4o-mini'}],'error_type':'CoachingError'}
            source=root/'summary.json';source.write_text(json.dumps({'model':'gpt-4o-mini','outcomes':[run]}))
            output=root/'packet';build(details,source,output)
            packet=json.loads((output/'reviewer/P001.json').read_text())
            self.assertEqual(packet['generation_kind'],'live AI');self.assertEqual(packet['outcome']['status'],'failed')
            self.assertEqual(len(packet['outcome']['block']['weeks']),2)
            self.assertEqual(packet['draft_and_validation_history'][-1]['stage'],'block_validation_failed')
            (folder/'outcome.json').write_text(json.dumps({'status':'needs_information','questions':['Clarify tolerance.']}))
            build(details,source,root/'clarification')
            packet=json.loads((root/'clarification/reviewer/P001.json').read_text())
            self.assertEqual(packet['generation_kind'],'live AI');self.assertEqual(packet['outcome']['questions'],['Clarify tolerance.'])

    def test_default_estimate_helpers_keep_distinct_attempt_directories(self):
        first=estimate(1,['H12']);second=estimate(1,['H12'])
        self.assertNotEqual(first['artifact_root'],second['artifact_root'])
        for result in (first,second):
            self.assertTrue((Path(result['artifact_root'])/'H12-r01/outcome.json').exists())
            self.assertEqual(result['cases'][0]['fixture_tasks'],0)

    def test_provider_initialisation_failure_is_retained_without_dispatch(self):
        from scripts.evaluate_coaching_lifecycle import main,ROOT
        with (TemporaryDirectory() as directory,
            patch('scripts.evaluate_coaching_lifecycle.claim_approval') as claim,
            patch('dotenv.load_dotenv') as loader,patch('openai.OpenAI',side_effect=RuntimeError('synthetic startup failure'))):
            with patch('sys.argv',['evaluate','--live','--approval-id','SYNTHETIC_TEST_ONLY','--max-cost-usd','.01','--cases','H12','--output',directory]):
                with self.assertRaisesRegex(RuntimeError,'synthetic startup'):main()
            claim.assert_called_once()
            self.assertEqual([call.args[0] for call in loader.call_args_list],[ROOT/'.env',ROOT/'backend/.env'])
            saved=json.loads(next(Path(directory).glob('live-*/summary.json')).read_text())
            self.assertEqual(saved['startup_failure']['stage'],'provider_initialisation')
            self.assertEqual(saved['budget']['recorded_or_reserved_usd'],0)
            self.assertFalse(saved['outcomes'])

    def test_repeats_have_distinct_audit_ids_and_identical_inputs(self):
        rows=repeat_cases(cases(1,['H02']),3)
        self.assertEqual(len({r['evaluation_id'] for r in rows}),3)
        self.assertEqual(len({r['input_sha256'] for r in rows}),1)
        self.assertEqual(rows[0]['input'],rows[2]['input'])
        for n in (0,4,True):
            with self.assertRaises(ValueError):repeat_cases([],n)

    def test_actual_generated_fixture_is_reviewed_without_model_or_database(self):
        with (TemporaryDirectory() as folder,patch('openai.OpenAI.__init__',side_effect=AssertionError('No paid SDK')),
            patch('sqlite3.connect',side_effect=AssertionError('No real database'))):
            report=estimate(1,['H02'],2,True,Path(folder))
            self.assertEqual(len(report['cases']),2)
            self.assertTrue(all(c['offline_failure'] is None for c in report['cases']),report['cases'])
            for row in report['cases']:
                self.assertTrue((Path(folder)/row['evaluation_id']/'coaching-reviews/summary.json').exists())

    def test_review_packet_keeps_full_programmes_blank_judgements_and_previous_reviews(self):
        from scripts.build_stage6_review_pack import build
        with TemporaryDirectory() as directory:
            root=Path(directory);details=root/'details';report=estimate(1,['H02'],1,True,details)
            source=root/'estimate.json';source.write_text(json.dumps(report),encoding='utf-8')
            destination=root/'packet';build(details,source,destination)
            packet=json.loads((destination/'reviewer/P001.json').read_text())
            assessment=json.loads((destination/'reviewer/P001-assessment.json').read_text())
            self.assertEqual(packet['generation_kind'],'offline fixture')
            self.assertIn('recent_results',packet['initial_review_evidence'])
            self.assertEqual(len(packet['outcome']['block']['weeks']),2)
            self.assertEqual(len(packet['coaching_reviews']),7)
            self.assertTrue(all(f['judgement'] is None for f in assessment['findings']))
            self.assertFalse(assessment['professional_validation_claimed'])
            with self.assertRaises(FileExistsError):build(details,source,destination)

    def test_advanced_generated_block_substitution_preserves_unique_session_exercises(self):
        with TemporaryDirectory() as directory:
            report=estimate(1,['H08'],1,True,Path(directory))
            self.assertIsNone(report['cases'][0]['offline_failure'],report['cases'])
            result=json.loads((Path(directory)/'H08-r01/coaching-reviews/preference_change/outcome.json').read_text())
            for week in result['proposed_block']['weeks']:
                for session in week['workouts']:
                    keys=[e['exercise_key'] for e in session['exercises']]
                    self.assertEqual(len(keys),len(set(keys)))


if __name__=='__main__':unittest.main()
