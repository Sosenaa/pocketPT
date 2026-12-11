"""Historical prototype suites plus adversarial history checks; transport-free."""
import sys,unittest
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
def forbidden(*a,**k):raise AssertionError('No SDK/network/database in offline prototype regression')
with ExitStack() as g:
    for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):g.enter_context(patch(n,side_effect=forbidden))
    g.enter_context(patch('dotenv.load_dotenv',return_value=False))
    names=['experiments.stage6c.test_optimizer','experiments.stage6c1.test_refinement','experiments.stage6c2.test_policy','experiments.stage6d.test_sandbox','experiments.stage6d.test_runtime','experiments.stage6e.test_readiness','experiments.stage6e1.test_interface','experiments.stage6e2.test_readiness','experiments.stage6e4.test_accounting','experiments.stage6e6.test_ledger_history']
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
raise SystemExit(0 if result.wasSuccessful() else 1)
