"""Relevant retained suites plus current contract tests; no paid/network/real DB."""
from .evidence import ROOT,OUT,save,verify
from .evaluate import guard
from contextlib import ExitStack
from unittest.mock import patch
import io,time,unittest

NAMES=['experiments.stage6c2.test_policy','experiments.stage7a.test_review','experiments.stage7b.test_experiment','experiments.stage7b.test_outcomes',
    'experiments.stage7b.verify_comparisons','experiments.stage7b.cap_correction.CapReferenceTests',
    'experiments.stage7b.historical_regressions.CurrentDateRejection','experiments.stage7b1.test_selection',
    'experiments.stage7b1.test_comparison_adversaries','experiments.stage7b1.test_reuse','experiments.stage7b1.test_evidence',
    'experiments.stage7b2.test_contract','experiments.stage7b2.test_outcomes']
def run():
    start=time.perf_counter();s=io.StringIO()
    with ExitStack() as g:
        guard(g);g.enter_context(patch('experiments.stage7b.historical_regressions.OUT',OUT/'guard-regressions'))
        result=unittest.TextTestRunner(stream=s,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(NAMES))
    receipt={'suites':NAMES,'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),
        'seconds':time.perf_counter()-start,'output':s.getvalue(),'paid_calls':0,'gate':'CLOSED'}
    save(OUT/'tests/final-regressions-v4.json',receipt);print(s.getvalue());verify()
    raise SystemExit(0 if result.wasSuccessful() else 1)
if __name__=='__main__':run()
