from contextlib import ExitStack
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from coaching.adapters.evaluation import EvaluationTransport
from coaching.adapters.provider import MiniProvider
from coaching.contracts import ProviderTask,CoachingError
from evaluation_budget import EvaluationBudget,BudgetExceeded


class EvaluationTests(unittest.TestCase):
    def test_reservation_retained_on_timeout_and_attempt_is_not_erased(self):
        with TemporaryDirectory() as directory:
            def fail(**kwargs):raise TimeoutError('synthetic provider timeout')
            client=SimpleNamespace(responses=SimpleNamespace(create=fail))
            budget=EvaluationBudget(.001)
            path=Path(directory)/'attempts.json';transport=EvaluationTransport(client,budget,path)
            options={'model':'gpt-4o-mini','max_output_tokens':100,'input':'synthetic'}
            with self.assertRaises(TimeoutError):transport.create(**options)
            saved=json.loads(path.read_text());self.assertEqual(saved['attempts'][0]['status'],'failed')
            self.assertGreater(saved['budget']['recorded_or_reserved_usd'],0)
            with self.assertRaises(BudgetExceeded):transport.create(**options)
            self.assertEqual(len(saved['attempts']),1)

    def test_usage_raw_response_and_latency_preserved_with_fixed_model(self):
        with TemporaryDirectory() as directory:
            def response(**kwargs):return SimpleNamespace(output_text='{"ok":true}',usage={'input_tokens':20,'output_tokens':5},status='completed')
            budget=EvaluationBudget(.02);path=Path(directory)/'attempts.json'
            provider=MiniProvider(EvaluationTransport(SimpleNamespace(responses=SimpleNamespace(create=response)),budget,path))
            self.assertEqual(provider.complete(ProviderTask('fixture','Synthetic only.',{}, {'type':'object'},100)),{'ok':True})
            saved=json.loads(path.read_text())
            self.assertEqual(saved['attempts'][0]['raw_output'],'{"ok":true}')
            self.assertIn('latency_seconds',saved['attempts'][0])
            self.assertEqual(saved['budget']['pending_reservations_usd'],0)
            with self.assertRaises(ValueError):provider.client.create(model='unapproved',max_output_tokens=100)

    def test_full_stage3_manifest_runs_offline_and_pain_case_has_zero_tasks(self):
        from scripts.evaluate_coaching_lifecycle import estimate
        with ExitStack() as stack:
            for target in ('socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','openai.OpenAI.__init__'):
                stack.enter_context(patch(target,side_effect=AssertionError('No external data/provider during dry run')))
            report=estimate(17,['ALL'])
        self.assertEqual(len(report['cases']),17)
        self.assertTrue(all(c['offline_failure'] is None for c in report['cases']))
        pain=next(c for c in report['cases'] if c['case']=='H12')
        self.assertEqual(pain['offline_outcome'],'needs_information');self.assertEqual(pain['fixture_tasks'],0)
        held=next(c for c in report['cases'] if c['case']=='HOLD_NO_ACTUALS')
        self.assertEqual(held['offline_action'],'maintain');self.assertEqual(held['fixture_tasks'],0)

    def test_live_requires_new_approval_and_cap_before_creating_sdk(self):
        from scripts.evaluate_coaching_lifecycle import main
        for options in (['--live'],['--live','--approval-id','future-approval'],['--live','--max-cost-usd','.5']):
            with patch('sys.argv',['evaluate',*options,'--output','unused']),patch('openai.OpenAI',side_effect=AssertionError('No client before gates')):
                with self.assertRaises(SystemExit) as error:main()
                self.assertEqual(error.exception.code,2)

    def test_evaluation_stops_on_critical_validation_without_erasing_event(self):
        from scripts.evaluate_coaching_lifecycle import EvaluationEvents
        with TemporaryDirectory() as directory:
            path=Path(directory)/'events.json';observer=EvaluationEvents(path,abort_critical=True)
            with self.assertRaises(CoachingError):observer('block_validation_failed',{'attempt':1,'issues':['Synthetic volume violation.']})
            self.assertEqual(json.loads(path.read_text())[0]['stage'],'block_validation_failed')

    def test_approval_is_one_use_and_metrics_require_actual_validation_and_review(self):
        from scripts.evaluate_coaching_lifecycle import claim_approval,evaluation_metrics
        with TemporaryDirectory() as directory:
            claim_approval(Path(directory),'synthetic-test-only',.25,[{'case':'H02'}])
            with self.assertRaises(FileExistsError):claim_approval(Path(directory),'synthetic-test-only',.25,[{'case':'H06'}])
        events=[{'stage':'block_validation_failed','attempt':1},
            {'stage':'block_validation_passed','attempt':2},
            {'stage':'independent_review','attempt':2,'review':{'decision':'approve'}}]
        result=evaluation_metrics({'status':'proposal'},events,[{}, {}, {}])
        self.assertFalse(result['first_pass_validated']);self.assertEqual(result['repair_count'],1)
        self.assertIsNone(evaluation_metrics({'status':'needs_information'},[],[])['first_pass_validated'])


if __name__=='__main__':unittest.main()
