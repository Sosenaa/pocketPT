"""AI output is mocked; routing, context, validation and dated persistence run."""
from contextlib import closing
from copy import deepcopy
import json
from types import SimpleNamespace
from unittest.mock import patch
import unittest
from openai import OpenAIError
import test_weekly_review as weekly

PROPOSAL = {"decision": "adjust", "title": "A lighter training week", "reason": "Your feedback reports poor recovery.",
            "follow_up": "Review energy and recovery after these sessions before increasing training.", "questions": [],
            "changes": [{"exercise_id": 11, "sets": 2, "reps": "8", "weight_kg": None, "reason": "Reduce sets for the next session."}]}


class AdjustmentTests(unittest.TestCase):
    setUp = weekly.WeeklyReviewTests.setUp
    tearDown = weekly.WeeklyReviewTests.tearDown
    connection = weekly.WeeklyReviewTests.connection
    client_for = weekly.WeeklyReviewTests.client_for
    checkin = weekly.WeeklyReviewTests.checkin

    def prepare(self):
        self.checkin(energy='low', recovery='poor')
        self.client.put('/api/trainingDiary/exercises/11',json={'date':'2026-11-26','weight':40,'reps':8,'sets_completed':3})

    def propose(self, value=None, **payload):
        with patch('app.OpenAI') as provider:
            provider.return_value.responses.create.return_value=SimpleNamespace(output_text=json.dumps(PROPOSAL if value is None else value))
            response=self.client.post('/api/trainingAdjustments',json={'review_end':'2026-12-01',**payload})
            return response, provider

    def test_propose_apply_future_only_and_preserve_completed_records(self):
        self.prepare()
        before=self.client.get('/api/trainingDiary?date=2026-11-26').get_json()
        response,provider=self.propose()
        self.assertEqual(response.status_code,201,response.get_json())
        item=response.get_json()
        context=json.loads(provider.return_value.responses.create.call_args.kwargs['input'])
        self.assertEqual(context['weekly_feedback']['recovery'],'poor')
        self.assertEqual(context['recent_sessions'][0]['weight'],40)
        self.assertNotIn('email',context['profile'])
        def exercise(day):
            return self.client.get('/api/getTrainingPlan?date='+day).get_json()['workouts'][0]['exercises'][0]
        self.assertEqual(exercise('2026-12-03')['sets'],'3')
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{item['id']}/apply").status_code,200)
        self.assertEqual(exercise('2026-12-03')['sets'],'2')
        self.assertEqual(exercise('2026-11-26')['sets'],'3')
        self.assertEqual(exercise('2026-12-10')['sets'],'3')
        self.assertEqual(self.client.get('/api/trainingDiary?date=2026-11-26').get_json(),before)
        logged=self.client.put('/api/trainingDiary/exercises/11',json={'date':'2026-12-03','weight':40,'reps':8,'sets_completed':2}).get_json()
        self.assertEqual(logged['completions'][0]['planned_sets'],'2')
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{item['id']}/apply").status_code,200)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT sets FROM exercises WHERE id=11').fetchone()[0],'3')
            self.assertEqual(con.execute("SELECT COUNT(*) FROM training_adjustments WHERE status='applied'").fetchone()[0],1)

    def test_missing_feedback_and_ownership(self):
        self.assertEqual(self.propose()[0].status_code,409)
        self.prepare()
        item=self.propose()[0].get_json()
        other=self.client_for(2)
        self.assertEqual(other.get('/api/trainingAdjustments?end=2026-12-01').get_json()['proposals'],[])
        for action in ('apply','stop'):
            self.assertEqual(other.post(f"/api/trainingAdjustments/{item['id']}/{action}").status_code,404)
        guest=self.app.test_client()
        self.assertEqual(guest.post('/api/trainingAdjustments',json={}).status_code,401)
        self.assertEqual(guest.get('/api/trainingAdjustments').status_code,401)

    def test_unsafe_or_invented_changes_do_not_save_a_proposal(self):
        self.prepare()
        for edits in ({'exercise_id':21},{'sets':4},{'sets':True},{'reps':'1'},{'reps':'50'},
                      {'weight_kg':44},{'weight_kg':float('nan')},{'exercise_id':12,'weight_kg':20}):
            value=deepcopy(PROPOSAL)
            value['changes'][0].update(edits)
            response,_=self.propose(value)
            self.assertEqual(response.status_code,502,(edits,response.get_json()))
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM training_adjustments').fetchone()[0],0)

    def test_feedback_or_plan_changes_make_pending_proposals_stale(self):
        self.prepare()
        item=self.propose()[0].get_json()
        self.checkin(energy='low',recovery='poor',notes='Changed feedback')
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{item['id']}/apply").status_code,409)
        item=self.propose()[0].get_json()
        with closing(self.connection()) as con,con:
            con.execute("INSERT INTO training_plans(user_id,plan_name) VALUES(1,'Replacement')")
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{item['id']}/apply").status_code,409)

    def test_already_logged_future_workout_is_not_changed(self):
        self.prepare()
        item=self.propose()[0].get_json()
        self.client.put('/api/trainingDiary/exercises/11',json={'date':'2026-12-03','weight':40,'reps':8,'sets_completed':3})
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{item['id']}/apply").status_code,409)

    def test_only_one_overlapping_adjustment_and_stop_keeps_history(self):
        self.prepare()
        first=self.propose()[0].get_json()
        second=self.propose()[0].get_json()
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{first['id']}/apply").status_code,200)
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{second['id']}/apply").status_code,409)
        self.assertEqual(self.propose()[0].status_code,409)
        other_week=self.client.get('/api/trainingAdjustments?end=2026-11-30').get_json()['proposals']
        self.assertEqual(other_week[0]['id'],first['id'])
        stopped=self.client.post(f"/api/trainingAdjustments/{first['id']}/stop")
        self.assertEqual(stopped.status_code,200)
        self.assertEqual(stopped.get_json()['status'],'stopped')
        exercise=self.client.get('/api/getTrainingPlan?date=2026-12-03').get_json()['workouts'][0]['exercises'][0]
        self.assertEqual(exercise['sets'],'3')
        self.assertEqual(len(self.client.get('/api/trainingAdjustments?end=2026-12-01').get_json()['proposals']),2)

    def test_questions_and_clarification_and_provider_failure(self):
        self.prepare()
        value={**PROPOSAL,'decision':'needs_information','changes':[],'questions':['How long have you felt this way?']}
        response,_=self.propose(value)
        self.assertEqual(response.status_code,201)
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{response.get_json()['id']}/apply").status_code,409)
        source_id=response.get_json()['id']
        response,provider=self.propose(clarification='Only this week; no pain or illness.', clarification_for=source_id)
        self.assertIn('Only this week',provider.return_value.responses.create.call_args.kwargs['input'])
        self.assertIn('How long have you felt this way?',provider.return_value.responses.create.call_args.kwargs['input'])
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{response.get_json()['id']}/apply").status_code,200)
        self.client.post(f"/api/trainingAdjustments/{response.get_json()['id']}/stop")
        with patch('app.OpenAI',side_effect=OpenAIError('Unavailable')):
            self.assertEqual(self.client.post('/api/trainingAdjustments',json={'review_end':'2026-12-01'}).status_code,503)

    def test_changed_data_during_provider_request_is_rejected(self):
        self.prepare()
        def result(**kwargs):
            self.checkin(energy='low',recovery='poor',notes='Saved while generation was running')
            return SimpleNamespace(output_text=json.dumps(PROPOSAL))
        with patch('app.OpenAI') as provider:
            provider.return_value.responses.create.side_effect=result
            self.assertEqual(self.client.post('/api/trainingAdjustments',json={'review_end':'2026-12-01'}).status_code,409)

    def test_eligible_small_load_progression_is_used_only_after_apply(self):
        self.prepare()
        self.client.put('/api/trainingDiary/exercises/11',json={'date':'2026-12-01','weight':40,'reps':8,'sets_completed':3})
        self.checkin()
        value=deepcopy(PROPOSAL)
        value['changes'][0].update(sets=3,weight_kg=42)
        response,_=self.propose(value)
        self.assertEqual(response.status_code,201,response.get_json())
        item=response.get_json()
        self.assertEqual(self.client.post(f"/api/trainingAdjustments/{item['id']}/apply").status_code,200)
        exercise=self.client.get('/api/getTrainingPlan?date=2026-12-03').get_json()['workouts'][0]['exercises'][0]
        self.assertEqual(exercise['target_weight_kg'],42)

    def test_invalid_response_and_old_checkin_leave_plan_unchanged(self):
        self.prepare()
        with patch('app.OpenAI') as provider:
            provider.return_value.responses.create.return_value=SimpleNamespace(output_text='This is not JSON')
            self.assertEqual(self.client.post('/api/trainingAdjustments',json={'review_end':'2026-12-01'}).status_code,502)
            self.assertEqual(self.client.post('/api/trainingAdjustments',json={'review_end':'2026-11-01'}).status_code,409)
        self.assertEqual(self.client.post('/api/trainingAdjustments',json=[]).status_code,400)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM training_adjustments').fetchone()[0],0)


if __name__=='__main__':
    unittest.main()
