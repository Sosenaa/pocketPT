"""Existing backend regression suite with isolated startup DB and no providers."""
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
import os,sys,tempfile,unittest
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
def forbidden(*a,**k):raise AssertionError('No SDK/network during backend regression')
with tempfile.TemporaryDirectory(prefix='isolated-backend-',dir=ROOT/'.training-evaluation/stage6e6-preparation-2026-12-11') as tmp,ExitStack() as g:
    os.chdir(tmp)  # Legacy startup users.db is disposable, never the owner's DB.
    # Some routes instantiate a harmless client before their downstream provider
    # is mocked. Deny transport rather than constructor evaluation, using no real
    # credential; this keeps the existing application tests semantically intact.
    g.enter_context(patch.dict(os.environ,{'OPENAI_API_KEY':'offline-stage6e6-not-a-credential'}))
    for n in ('httpx.Client.send','httpx.AsyncClient.send','socket.socket.connect','socket.socket.connect_ex'):g.enter_context(patch(n,side_effect=forbidden))
    g.enter_context(patch('dotenv.load_dotenv',return_value=False))
    try:
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover(str(ROOT/'backend'),pattern='test_*.py'))
    finally:
        os.chdir(ROOT)  # Windows cannot remove a directory while it is the CWD.
raise SystemExit(0 if result.wasSuccessful() else 1)
