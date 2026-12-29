"""End-to-end private-alpha verification for early future-workout logging, weekly review, and continuation."""
from contextlib import closing
from datetime import date, timedelta
import json
import unittest
from unittest.mock import patch

from test_private_alpha import AlphaTests
from coaching.private_alpha import continuation, concerns


class EarlyWeekFlowTests(AlphaTests):
    def _log_all_at_today(self, plan, today):
        logged_count = 0
        with patch('progress_storage.current_day', return_value=today):
            for w in plan['workouts']:
                for e in w['exercises']:
                    if e['prescription'].get('optional'):
                        continue
                    r = self.request(
                        'PUT',
                        f'exercises/{e["exercise_id"]}/sets',
                        {'date': w['date'], 'sets': self.actuals(e), 'expected_revision': 0},
                    )
                    self.assertEqual(r.status_code, 200, r.json)
                    logged_count += 1
        self.assertGreater(logged_count, 0)
        return logged_count

    def test_future_workout_logging_preserves_dates_and_actual_timestamps(self):
        self.prepare()
        plan = self.accepted(self.imported(horizon=1))
        # Pick a workout strictly in the future relative to TODAY (2026-12-12)
        future_workouts = [w for w in plan['workouts'] if date.fromisoformat(w['date']) > date(2026, 12, 12)]
        self.assertTrue(future_workouts, 'Expected future scheduled workouts in accepted programme')
        w = future_workouts[0]

        with patch('progress_storage.current_day', return_value=date(2026, 12, 12)):
            for e in w['exercises']:
                if e['prescription'].get('optional'):
                    continue
                r = self.request(
                    'PUT',
                    f'exercises/{e["exercise_id"]}/sets',
                    {'date': w['date'], 'sets': self.actuals(e), 'expected_revision': 0},
                )
                self.assertEqual(r.status_code, 200, r.json)

        with closing(self.store.connect()) as con:
            completion = con.execute(
                'SELECT entry_date, snapshot_json FROM exercise_completions WHERE user_id=1 AND workout_id=?',
                (w['id'],),
            ).fetchone()
            self.assertIsNotNone(completion)
            # Scheduled session date preserved
            self.assertEqual(completion['entry_date'], w['date'])
            # Actual logging timestamp recorded in alpha_events (not spoofed to scheduled date)
            event = con.execute(
                "SELECT body_json, created_at FROM alpha_events WHERE owner_id=1 AND kind='actual_sets_saved' ORDER BY id DESC LIMIT 1"
            ).fetchone()
            self.assertIsNotNone(event)
            self.assertEqual(json.loads(event['body_json'])['date'], w['date'])
            self.assertTrue(event['created_at'])
            self.assertNotEqual(event['created_at'][:10], w['date'])
            # Completed workout records both scheduled date and real creation timestamp
            cw = con.execute(
                'SELECT completed_on, create_at FROM completed_workouts WHERE user_id=1 AND workout_id=?',
                (w['id'],),
            ).fetchone()
            self.assertIsNotNone(cw)
            self.assertEqual(cw['completed_on'], w['date'])
            self.assertTrue(cw['create_at'])
            self.assertNotEqual(cw['create_at'][:10], w['date'])

    def test_simulated_week_review_and_continuation_with_safety_checks(self):
        self.prepare()
        plan = self.accepted(self.imported(horizon=1))
        today = date(2026, 12, 12)
        self.assertGreater(date.fromisoformat(plan['effective_until']), today)

        # Before logging: evidence requirements hold both manual_review and continuation
        review_before = self.service.manual_review()
        self.assertTrue(review_before['incomplete_performance_evidence'])
        self.assertFalse(review_before['block_complete'])
        with closing(self.store.connect()) as con:
            with self.assertRaisesRegex(ValueError, 'continuation_unknown'):
                continuation.assess(self.service, con, self.service.state(con), today)

        # Log the entire simulated week (all future scheduled workouts) on TODAY
        self._log_all_at_today(plan, today)

        # Safety check preserved: unresolved concern still blocks continuation
        with patch('coaching.private_alpha.service.current_day', return_value=today):
            concern = self.service.save_observation(
                {
                    'schema_version': 1,
                    'observed_on': today.isoformat(),
                    'recovery': 'poor',
                    'limitations': {'status': 'active', 'avoid_exercises': []},
                },
                'early-week-concern-0001',
            )
            with closing(self.store.connect()) as con:
                with self.assertRaisesRegex(ValueError, 'needs individual review'):
                    continuation.assess(self.service, con, self.service.state(con), today)

            # Resolve concern with follow-up observation
            followup = self.service.save_observation(
                {
                    'schema_version': 1,
                    'observed_on': today.isoformat(),
                    'recovery': 'good',
                    'limitations': {'status': 'none', 'avoid_exercises': []},
                },
                'early-week-followup-0002',
            )
            self.service.resolve_concern(
                concern['id'],
                {
                    'evidence_report_id': followup['id'],
                    'confirm_resolution': True,
                    'review_reference': 'Reviewed synthetic concern resolution before continuation.',
                },
            )

        # Calendar gate removed: complete block passes continuation.assess even though effective_until > today
        review_after = self.service.manual_review()
        self.assertTrue(review_after['block_complete'])
        self.assertEqual(review_after['action'], 'hold')
        with closing(self.store.connect()) as con:
            self.assertIsNone(continuation.assess(self.service, con, self.service.state(con), today))

        # Mocked weekly check-in & review allow future week_end for private alpha accepted plan
        import weekly_review
        with self.store.scope(), \
             patch('progress_storage.current_day', return_value=today), \
             patch('coaching.private_alpha.cohort.training_enabled', return_value=True):
            saved = weekly_review.save_weekly_checkin(
                1,
                {
                    'week_end': plan['effective_until'],
                    'hunger': 'manageable',
                    'energy': 'good',
                    'recovery': 'good',
                    'difficulty': 'manageable',
                    'food_logging': 'complete',
                    'plan_following': 'mostly',
                    'technique': 'confident',
                    'notes': 'Simulated week completed early for private alpha verification.',
                },
            )
            self.assertEqual(saved['week_end'], plan['effective_until'])
            result = weekly_review.get_weekly_review(1, plan['effective_until'])
            self.assertEqual(result['end'], plan['effective_until'])
            self.assertIsNotNone(result['feedback'])

        # Non-alpha review_date still rejects future dates
        with patch('progress_storage.current_day', return_value=today):
            with self.assertRaisesRegex(ValueError, 'Choose today or an earlier check-in date.'):
                weekly_review.review_date(plan['effective_until'])

        # Mocked continuation candidate import/review/accept succeeds for next week start
        next_start = (date.fromisoformat(plan['effective_until']) + timedelta(days=1)).isoformat()
        packet = self.packet(horizon=1, start=next_start)
        r = self.request('POST', 'import', {'request_key': 'synthetic-continuation-0002', 'raw_bundle': json.dumps(packet)})
        self.assertEqual(r.status_code, 201, r.json)
        self.assertEqual(r.json['status'], 'validated_pending_human_review', r.json.get('validation'))
        next_plan = self.accepted(r.json)
        self.assertEqual(next_plan['effective_from'], next_start)


if __name__ == '__main__':
    unittest.main()
