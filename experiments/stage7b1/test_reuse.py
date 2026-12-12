"""No-cosmetic-candidate metadata; no fresh solve is permitted in this test."""
import unittest
from unittest.mock import patch
from .evidence import OUT,read
from .engine import construct

class ReuseTests(unittest.TestCase):
    def test_equivalent_model_does_not_claim_new_solver_execution(self):
        k=read(OUT/'runs/Q12-K.json');candidate=k['result']['construction']
        with patch('experiments.stage7b1.engine.solve',side_effect=AssertionError('Equivalent model must not solve again')):
            r=construct(k['input'],strategy_input=k['compiled']['compiled']['raw_strategy_v2'],kind='R',cap=k['cap'],equivalent=candidate)
        self.assertTrue(r['equivalent_model_reuse']['no_new_solve'])
        self.assertFalse(r['solver_called']);self.assertEqual(r['programme_sha256'],candidate['programme_sha256'])

if __name__=='__main__':unittest.main(verbosity=2)
