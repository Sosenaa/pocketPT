"""Retired adjustment writes stay closed; previously applied history remains readable."""
from contextlib import closing
import json
import unittest
from unittest.mock import patch

import test_weekly_review as weekly

PROPOSAL = {"decision": "adjust", "title": "A lighter training week",
            "reason": "Recorded recovery was poor.", "follow_up": "Review recovery after these sessions.",
            "questions": [], "changes": [{"exercise_id": 11, "workout_id": 1, "date": "2026-12-03",
            "name": "Fixture exercise", "reason": "Reduce sets.",
            "before": {"sets": "3", "reps": "8", "weight_kg": None},
            "after": {"sets": "2", "reps": "8", "weight_kg": None}}]}


class AdjustmentCompatibilityTests(unittest.TestCase):
    setUp = weekly.WeeklyReviewTests.setUp
    tearDown = weekly.WeeklyReviewTests.tearDown
    connection = weekly.WeeklyReviewTests.connection
    client_for = weekly.WeeklyReviewTests.client_for

    def historical(self, status='applied'):
        with closing(self.connection()) as con, con:
            plan_id=con.execute('SELECT id FROM training_plans WHERE user_id=1 ORDER BY id DESC LIMIT 1').fetchone()[0]
            return con.execute('''INSERT INTO training_adjustments(user_id,plan_id,review_end,start_date,end_date,
                context_hash,context_json,proposal_json,status) VALUES(?,?,?,?,?,?,?,?,?)''',
                (1,plan_id,'2026-12-01','2026-12-02','2026-12-08','historical','{}',json.dumps(PROPOSAL),status)).lastrowid

    def test_retired_creation_and_apply_cannot_call_ai_or_change_plan(self):
        with closing(self.connection()) as con:
            before=tuple(con.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
                         for table in ('training_plans','workouts','exercises','training_adjustments'))
        with patch('app.OpenAI') as provider:
            created=self.client.post('/api/trainingAdjustments',json={'review_end':'2026-12-01'})
            applied=self.client.post('/api/trainingAdjustments/1/apply',json={})
        self.assertEqual(created.status_code,409)
        self.assertEqual(created.json['code'],'programme_review_required')
        self.assertEqual(applied.status_code,409)
        provider.assert_not_called()
        with closing(self.connection()) as con:
            self.assertEqual(tuple(con.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
                                   for table in ('training_plans','workouts','exercises','training_adjustments')),before)

    def test_historical_applied_adjustment_is_readable_and_can_be_stopped(self):
        identity=self.historical()
        listed=self.client.get('/api/trainingAdjustments?end=2026-12-01')
        self.assertEqual(listed.status_code,200)
        self.assertEqual(listed.json['proposals'][0]['id'],identity)
        stopped=self.client.post(f'/api/trainingAdjustments/{identity}/stop')
        self.assertEqual(stopped.status_code,200,stopped.json)
        self.assertEqual(stopped.json['status'],'stopped')
        self.assertEqual(self.client.post(f'/api/trainingAdjustments/{identity}/stop').json,stopped.json)
        self.assertEqual(self.client.get('/api/trainingAdjustments?end=2026-12-01').json['proposals'][0]['status'],'stopped')

    def test_historical_records_remain_owned_and_pending_cannot_be_stopped(self):
        identity=self.historical('proposed')
        self.assertEqual(self.client_for(2).get('/api/trainingAdjustments?end=2026-12-01').json['proposals'],[])
        self.assertEqual(self.client_for(2).post(f'/api/trainingAdjustments/{identity}/stop').status_code,404)
        self.assertEqual(self.client.post(f'/api/trainingAdjustments/{identity}/stop').status_code,409)
        self.assertEqual(self.app.test_client().post('/api/trainingAdjustments',json={}).status_code,401)


if __name__ == '__main__':
    unittest.main()
