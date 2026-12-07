"""Offline checks for evidence gating, zero provider calls and unchanged history."""
from copy import deepcopy
from contextlib import closing
from unittest.mock import Mock, patch
import unittest
import training_audit as audit
import training_coach as coach
import training_review_policy as policy
from test_training_audit import fixture
import test_training_coach as workflow
from evaluate_training_coach import upgrade_scenarios


def context_with_history():
    context, programme = fixture()
    context.update(previous_programme=audit.attach_metadata(programme, context),
                   previous_programme_start='2026-12-07', effective_from='2026-12-14',
                   recent_results=[], checkins=[], scheduled_history=[], feedback='')
    return context


def complete_week(context):
    context['checkins'] = [{'week_end': '2026-12-13', 'energy': 'good', 'recovery': 'good',
                            'technique': 'confident', 'difficulty': 'manageable', 'notes': ''}]
    for day in ('2026-12-07', '2026-12-10'):
        context['scheduled_history'].append({'date': day, 'completed': True, 'optional': False,
                                             'required_exercise_ids': [1, 2]})
        for exercise_id in (1, 2):
            context['recent_results'].append({'date': day, 'exercise_id': exercise_id, 'is_complete': True,
                'prescription': {'kind': 'resistance'},
                'sets': [{'completed': True, 'weight': 0, 'reps': 10}]})


class EvidenceGateTests(unittest.TestCase):
    def test_no_results_holds_all_twenty_profiles_without_ai_or_mutating_context(self):
        for name, scenario in upgrade_scenarios():
            with self.subTest(name=name):
                context = context_with_history()
                context['profile'] = deepcopy(scenario['profile'])
                context['previous_programme']['coaching_metadata']['profile'] = deepcopy(context['profile'])
                # Contract coverage, not a claim that this fixture is appropriate
                # training for all sports or for clients reporting health concerns.
                before = deepcopy(context)
                client = Mock()
                held = coach.generate_validated(client, context)
                self.assertEqual(held['decision'], 'keep')
                self.assertEqual(held['weeks'], [])
                self.assertEqual(coach.validate_programme(held, context), held)
                self.assertEqual(context, before)
                self.assertEqual(client.mock_calls, [])

    def test_good_recovery_without_results_still_holds(self):
        context = context_with_history(); context['feedback'] = 'Good recovery'
        self.assertEqual(policy.hold_without_evidence(context)['decision'], 'keep')
        context['feedback'] = 'I did not record actual results this week.'
        self.assertEqual(policy.hold_without_evidence(context)['decision'], 'keep')
        context['feedback'] += ' Please do not infer loads or adherence from ticks or my schedule.'
        self.assertEqual(policy.hold_without_evidence(context)['decision'], 'keep')
        context['feedback'] += ' My knee hurts.'
        self.assertIsNone(policy.hold_without_evidence(context))

    def test_ticks_partial_results_and_stale_data_do_not_allow_progression(self):
        context = context_with_history(); complete_week(context)
        self.assertTrue(policy.sufficient_results(context))
        for change in ('tick_only', 'partial_set', 'missing_measurement', 'old_checkin', 'old_results'):
            with self.subTest(change=change):
                altered = deepcopy(context)
                if change == 'tick_only': altered['recent_results'] = []
                if change == 'partial_set': altered['recent_results'][0]['sets'][0]['completed'] = False
                if change == 'missing_measurement': altered['recent_results'][0]['sets'][0]['weight'] = None
                if change == 'old_checkin': altered['checkins'][0]['week_end'] = '2026-12-06'
                if change == 'old_results': altered['recent_results'][0]['date'] = '2026-12-06'
                self.assertFalse(policy.sufficient_results(altered))
                self.assertEqual(policy.hold_without_evidence(altered)['decision'], 'keep')

    def test_optional_sessions_and_exercises_are_not_missing_required_results(self):
        context = context_with_history(); complete_week(context)
        context['scheduled_history'].append({'date': '2026-12-12', 'completed': False, 'optional': True})
        self.assertTrue(policy.sufficient_results(context))
        self.assertIsNone(policy.hold_without_evidence(context))

    def test_endurance_measurements_are_not_resistance_loads(self):
        context = context_with_history(); complete_week(context)
        for record in context['recent_results']:
            record['prescription']['kind'] = 'running'
            record['sets'] = [{'completed': True, 'seconds': 1200, 'weight': None, 'reps': None}]
        self.assertTrue(policy.sufficient_results(context))
        context['recent_results'][0]['sets'][0]['seconds'] = None
        self.assertFalse(policy.sufficient_results(context))

    def test_reported_problems_and_changed_constraints_can_be_reviewed_without_logs(self):
        for report in ('My knee hurts.', 'Low energy and poor recovery.', 'The cable machine is unavailable.',
                       'Only 30 minutes per session now.', 'I cannot finish these reps.'):
            context = context_with_history(); context['feedback'] = report
            self.assertIsNone(policy.hold_without_evidence(context))
        context = context_with_history()
        context['checkins'] = [{'week_end': '2026-12-13', 'energy': 'low'}]
        self.assertIsNone(policy.hold_without_evidence(context))
        context = context_with_history(); context['profile']['session_minutes'] = 30
        self.assertIsNone(policy.hold_without_evidence(context))

    def test_initial_or_explicit_new_programme_is_not_a_no_op(self):
        context = context_with_history(); context['previous_programme'] = None
        self.assertIsNone(policy.hold_without_evidence(context))
        context = context_with_history(); context['_new_programme_requested'] = True
        self.assertIsNone(policy.hold_without_evidence(context))

    def test_keep_cannot_be_saved_as_an_empty_replacement_plan(self):
        context = context_with_history(); held = policy.hold_without_evidence(context)
        con = Mock()
        with self.assertRaisesRegex(ValueError, 'Only an actionable programme'):
            coach.save_programme(con, 1, held, context['effective_from'])
        con.execute.assert_not_called()


class HoldWorkflowTests(unittest.TestCase):
    setUp = workflow.CoachingTests.setUp
    tearDown = workflow.CoachingTests.tearDown
    connection = workflow.CoachingTests.connection
    client_for = workflow.CoachingTests.client_for
    profile = workflow.CoachingTests.profile
    provider = workflow.CoachingTests.provider
    generate = workflow.CoachingTests.generate
    plan = workflow.CoachingTests.plan

    def test_review_keeps_database_history_and_plan_without_calling_ai(self):
        import training_coach
        self.generate()
        with closing(self.connection()) as con:
            before = training_coach.state_token(con, 1)
        with patch('app.OpenAI') as provider:
            response = self.client.post('/api/trainingCoach/review', json={'feedback': ''})
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertIsNone(response.get_json()['id'])
        self.assertEqual(response.get_json()['programme']['decision'], 'keep')
        provider.return_value.responses.create.assert_not_called()
        with closing(self.connection()) as con:
            self.assertEqual(training_coach.state_token(con, 1), before)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM coaching_reviews').fetchone()[0], 0)


if __name__ == '__main__': unittest.main()
