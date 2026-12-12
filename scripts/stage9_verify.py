"""Focused regression runner. No network/providers; all DB writes use test fixtures."""
from pathlib import Path
import sys,io,json,time,unittest,importlib.abc
from unittest.mock import patch
from contextlib import ExitStack
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'backend'),str(ROOT)]

class ResearchBlocked(importlib.abc.MetaPathFinder):
    def find_spec(self,fullname,path=None,target=None):
        if fullname.split('.')[0] in ('experiments','scipy','numpy'):
            raise ImportError('Private alpha must not import research or solver dependencies: '+fullname)

def main():
    label=sys.argv[1];sys.meta_path.insert(0,ResearchBlocked())
    stream=io.StringIO();start=time.perf_counter()
    with ExitStack() as scope:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo'):
            scope.enter_context(patch(target,side_effect=AssertionError('Paid provider/network forbidden')))
        from coaching.private_alpha.authority import verify_frozen
        from coaching.private_alpha.http import create_preview
        verify_frozen()
        assert 'app' not in sys.modules,'Preview imports legacy application startup'
        suites=[unittest.defaultTestLoader.loadTestsFromName(name) for name in (
            'test_daily_tracking','test_training_adjustments','test_coaching_foundation','test_coaching_roadmap')]
        result=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.TestSuite(suites))
    receipt={'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),
        'seconds':time.perf_counter()-start,'output':stream.getvalue(),'paid_calls':0,'network_blocked':True,'research_imports_blocked':True}
    out=ROOT/'.training-evaluation/stage9-private-alpha/tests';out.mkdir(exist_ok=True,parents=True)
    with (out/(label+'.json')).open('x',encoding='utf-8') as f:json.dump(receipt,f,indent=2)
    print(stream.getvalue());raise SystemExit(0 if result.wasSuccessful() else 1)
if __name__=='__main__':main()
