"""Combined prototype regressions, without provider/network/database access."""
from contextlib import ExitStack
from pathlib import Path
import sys,unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))

def main():
    names=['experiments.stage6c.test_optimizer','experiments.stage6c1.test_refinement','experiments.stage6c2.test_policy','experiments.stage6d.test_sandbox','experiments.stage6d.test_runtime','experiments.stage6e.test_readiness']
    with ExitStack() as guard:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guard.enter_context(patch(target,side_effect=AssertionError('Stage6E offline regression only')))
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    raise SystemExit(0 if result.wasSuccessful() else 1)

if __name__=='__main__':main()
