"""Relevant unchanged-policy/history suites plus new focused tests, transport-free."""
from contextlib import ExitStack
from unittest.mock import patch
import unittest
from .evidence import ROOT,OUT,verify

def run():
    def forbidden(*a,**k):raise AssertionError('Offline regression forbids SDK/network/DB')
    names=['experiments.stage6c2.test_policy','experiments.stage7a.test_review','experiments.stage7b.test_experiment','experiments.stage7b.test_outcomes',
        'experiments.stage7b.verify_comparisons','experiments.stage7b.cap_correction.CapReferenceTests',
        'experiments.stage7b.historical_regressions.CurrentDateRejection','experiments.stage7b1.test_selection',
        'experiments.stage7b1.test_comparison_adversaries','experiments.stage7b1.test_reuse','experiments.stage7b1.test_evidence']
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo','sqlite3.connect'):g.enter_context(patch(n,side_effect=forbidden))
        g.enter_context(patch('dotenv.load_dotenv',return_value=False))
        # Keep newly created synthetic guard-lock directories out of old evidence.
        g.enter_context(patch('experiments.stage7b.historical_regressions.OUT',OUT/'guard-regressions'))
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    verify();raise SystemExit(0 if result.wasSuccessful() else 1)

if __name__=='__main__':run()
