"""Retain every test invocation, including failures, with network/SDK/DB blocked."""
from contextlib import ExitStack
from .evidence import OUT, save, verify
from experiments.stage7b2.evaluate import guard
from unittest.mock import patch
import io, sys, time, unittest


def run(label, *, regression=False):
    names = ['experiments.stage7c2.test_readiness']
    if regression:
        from experiments.stage7b2.regressions import NAMES
        names = list(NAMES) + ['experiments.stage7c.test_review', 'experiments.stage7c.test_budget',
                'experiments.stage7c.test_outcomes', 'experiments.stage7c1.test_benchmark',
                'experiments.stage7c1.test_outcomes'] + names
    output = io.StringIO(); start = time.perf_counter()
    logpath = OUT / 'tests' / (label + '.log'); logpath.parent.mkdir(parents=True, exist_ok=True)
    class Tee:
        def write(self, value): output.write(value); log.write(value); log.flush()
        def flush(self): log.flush()
    with logpath.open('x', encoding='utf-8') as log, ExitStack() as g:
        guard(g)
        g.enter_context(patch('experiments.stage7b.historical_regressions.OUT', OUT / ('guard-' + label)))
        result = unittest.TextTestRunner(stream=Tee(), verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    save(OUT / 'tests' / (label + '.json'), {'tests': result.testsRun, 'failures': len(result.failures),
         'errors': len(result.errors), 'skips': len(result.skipped), 'seconds': time.perf_counter()-start,
         'suites': names, 'output': output.getvalue(), 'paid_calls': 0, 'transport': 'recorded_only'})
    print(output.getvalue()); verify()
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__ == '__main__': run(sys.argv[1], regression='--regression' in sys.argv)
