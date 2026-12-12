from .evidence import OUT,save,verify
from experiments.stage7b2.evaluate import guard
from experiments.stage7b2.regressions import NAMES
from contextlib import ExitStack
from unittest.mock import patch
import io,unittest,time
def run():
    names=list(NAMES)+['experiments.stage7c.test_review','experiments.stage7c.test_budget','experiments.stage7c.test_outcomes',
        'experiments.stage7c1.test_benchmark','experiments.stage7c1.test_outcomes']
    start=time.perf_counter();stream=io.StringIO()
    with ExitStack() as g:
        guard(g);g.enter_context(patch('experiments.stage7b.historical_regressions.OUT',OUT/'guard-regressions'))
        result=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    save(OUT/'tests/final.json',{'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),
        'seconds':time.perf_counter()-start,'suites':names,'output':stream.getvalue(),'paid_calls':0})
    print(stream.getvalue());verify();raise SystemExit(0 if result.wasSuccessful() else 1)
if __name__=='__main__':run()
