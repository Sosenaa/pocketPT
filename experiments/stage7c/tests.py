"""Explicit receipt for new/adversarial tests and optional retained regression."""
from .evidence import OUT,save,verify
from experiments.stage7b2.evaluate import guard
from contextlib import ExitStack
from unittest.mock import patch
import io,sys,time,unittest
def run(label,existing=False):
    names=['experiments.stage7c.test_review','experiments.stage7c.test_budget','experiments.stage7c.test_outcomes']
    if existing:
        from experiments.stage7b2.regressions import NAMES
        names=list(NAMES)+names
    stream=io.StringIO();start=time.perf_counter()
    with ExitStack() as g:
        guard(g);g.enter_context(patch('experiments.stage7b.historical_regressions.OUT',OUT/'guard-regressions'))
        r=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    save(OUT/'tests'/(label+'.json'),{'tests':r.testsRun,'failures':len(r.failures),'errors':len(r.errors),'skips':len(r.skipped),
        'seconds':time.perf_counter()-start,'suites':names,'output':stream.getvalue(),'live_calls':0,'paid_usd':0})
    print(stream.getvalue());verify();raise SystemExit(0 if r.wasSuccessful() else 1)
if __name__=='__main__':run(sys.argv[1],len(sys.argv)>2 and sys.argv[2]=='all')
