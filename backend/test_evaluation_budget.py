import os
from unittest.mock import patch
import unittest
from evaluation_budget import EvaluationBudget, BudgetExceeded
from training_models import training_model, output_token_limit


class BudgetTests(unittest.TestCase):
    def test_owner_mini_policy_cannot_be_silently_overridden(self):
        with patch.dict(os.environ,{'OPENAI_MODEL':'gpt-4.1','TRAINING_PLAN_MODEL':'gpt-4.1','TRAINING_REVIEW_MODEL':'gpt-4.1'}):
            self.assertEqual(training_model('plan'),'gpt-4o-mini')
            self.assertEqual(training_model('review'),'gpt-4o-mini')
        self.assertEqual(output_token_limit(20000),16000)

    def test_in_flight_reservations_count_toward_cap(self):
        budget=EvaluationBudget(.002)
        options={'model':'gpt-4o-mini','input':'small prompt','max_output_tokens':1000}
        first=budget.reserve(options)
        with self.assertRaises(BudgetExceeded): budget.reserve(options)
        budget.finish(first,usage={'input_tokens':100,'output_tokens':100,'input_tokens_details':{'cached_tokens':0}})
        second=budget.reserve(options)
        self.assertGreater(second,0)
        self.assertLessEqual(budget.spent+budget.pending,budget.maximum)

    def test_unknown_error_keeps_reservation_and_other_models_never_dispatch(self):
        budget=EvaluationBudget(.01)
        options={'model':'gpt-4o-mini','input':'small','max_output_tokens':1000}
        reservation=budget.reserve(options); budget.finish(reservation,error=TimeoutError())
        self.assertEqual(budget.spent,reservation)
        with self.assertRaisesRegex(ValueError,'gpt-4o-mini only'):
            budget.reserve({**options,'model':'gpt-4.1'})

    def test_malformed_usage_cannot_release_unaccounted_credit(self):
        for usage in ({},{'input_tokens':True,'output_tokens':1},{'input_tokens':-1,'output_tokens':2},
            {'input_tokens':10,'output_tokens':2,'input_tokens_details':{'cached_tokens':11}}):
            budget=EvaluationBudget(.02);options={'model':'gpt-4o-mini','max_output_tokens':100,'input':'synthetic'}
            reserved=budget.reserve(options);budget.finish(reserved,usage=usage)
            self.assertEqual(budget.spent,reserved);self.assertTrue(budget.summary()['accounting_issues'])
            with self.assertRaises(BudgetExceeded):budget.reserve(options)

    def test_invalid_token_limits_and_duplicate_finish_fail_closed(self):
        budget=EvaluationBudget(.02);options={'model':'gpt-4o-mini','input':'synthetic'}
        for value in (-10,0,True,16001,None):
            with self.assertRaises(ValueError):budget.reserve({**options,'max_output_tokens':value})
        reserved=budget.reserve({**options,'max_output_tokens':100});budget.finish(reserved)
        with self.assertRaises(ValueError):budget.finish(reserved)


if __name__=='__main__': unittest.main()
