"""Owned server phases, terminal errors and no-AI holds; provider is mocked."""
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from unittest.mock import patch
import unittest
import test_training_coach as workflow
import generation_progress as progress


class GenerationProgressTests(unittest.TestCase):
    setUp = workflow.CoachingTests.setUp
    tearDown = workflow.CoachingTests.tearDown
    connection = workflow.CoachingTests.connection
    client_for = workflow.CoachingTests.client_for
    profile = workflow.CoachingTests.profile
    provider = workflow.CoachingTests.provider
    generate = workflow.CoachingTests.generate
    plan = workflow.CoachingTests.plan
    request_id = 'test-plan-generation-request-123'

    def status(self, client=None):
        return (client or self.client).get('/api/planGeneration/progress/'+self.request_id)

    def test_server_stages_and_ready_status_are_owned_and_not_cached(self):
        self.profile(); observed = []
        def report(stage):
            progress.report(stage)
            observed.append(progress.read(1, self.request_id)['stage'])
        with self.provider(workflow.programme()), patch('training_coach.report_generation', side_effect=report):
            response = self.client.post('/api/generateTrainingPlan', json={}, headers={'X-PocketPT-Generation': self.request_id})
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertEqual(observed[0], 'reviewing')
        self.assertIn('building', observed); self.assertIn('checking', observed)
        state = self.status()
        self.assertEqual(state.get_json()['stage'], 'ready')
        self.assertEqual(set(state.get_json()), {'stage', 'updated_at'})
        self.assertIn('no-store', state.headers['Cache-Control'])
        self.assertEqual(self.status(self.client_for(2)).status_code, 404)
        self.assertEqual(self.status(self.app.test_client()).status_code, 401)

    def test_failed_validation_reports_refining_then_failed_not_ready(self):
        self.profile(); observed = []
        draft = workflow.programme()
        draft['weeks'][0]['workouts'][1]['exercises'][0]['targets'][0]['load_kg'] = 90
        with self.provider(draft), patch('training_coach.report_generation', side_effect=lambda stage: observed.append(stage)):
            response = self.client.post('/api/generateTrainingPlan', json={}, headers={'X-PocketPT-Generation': self.request_id})
        self.assertEqual(response.status_code, 502)
        self.assertIn('refining', observed)
        self.assertEqual(self.status().get_json()['stage'], 'failed')

    def test_missing_results_reports_unchanged_without_ai_or_a_new_plan(self):
        plan_id = self.generate()
        with patch('app.OpenAI') as provider:
            response = self.client.post('/api/trainingCoach/review', json={'feedback': ''}, headers={'X-PocketPT-Generation': self.request_id})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['programme']['decision'], 'keep')
        self.assertEqual(self.status().get_json()['stage'], 'unchanged')
        provider.return_value.responses.create.assert_not_called()
        self.assertEqual(self.plan()['plan_id'], plan_id)

    def test_old_request_cannot_overwrite_new_request_progress(self):
        from flask import g, session
        with closing(self.connection()) as con, con:
            con.execute("INSERT INTO generation_progress VALUES(1,?,'reviewing',?)", (self.request_id, progress.time.time()))
        with self.app.test_request_context():
            session['id'] = 1; g.generation_id = 'older-generation-request'
            progress.report('ready')
        self.assertEqual(self.status().get_json()['stage'], 'reviewing')

    def test_progress_remains_readable_while_generation_is_waiting(self):
        self.profile()
        entered, release = Event(), Event()
        generating_client = self.client_for(1)
        def readiness(*args):
            entered.set()
            if not release.wait(5): raise ValueError('Fixture did not release.')
            return {'decision': 'ready', 'assessment': 'Fixture information supports planning.', 'questions': []}
        with self.provider(workflow.programme()), patch('training_coach.assess_readiness', side_effect=readiness), ThreadPoolExecutor(max_workers=1) as pool:
            pending = pool.submit(generating_client.post, '/api/generateTrainingPlan', json={}, headers={'X-PocketPT-Generation': self.request_id})
            try:
                self.assertTrue(entered.wait(3))
                self.assertFalse(pending.done())
                self.assertEqual(self.status().get_json()['stage'], 'reviewing')
            finally:
                release.set()
            self.assertEqual(pending.result(timeout=5).status_code, 201)

    def test_invalid_identifiers_and_stale_status_are_not_accepted(self):
        with patch('app.OpenAI') as provider:
            response = self.client.post('/api/generateTrainingPlan', json={}, headers={'X-PocketPT-Generation': '../bad'})
        self.assertEqual(response.status_code, 400); provider.assert_not_called()
        with closing(self.connection()) as con, con:
            con.execute("INSERT INTO generation_progress VALUES(1,?,'reviewing',?)", (self.request_id, progress.time.time()-301))
        self.assertEqual(self.status().status_code, 404)


if __name__ == '__main__': unittest.main()
