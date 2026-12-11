"""Offline regressions with disposable startup state, no live SDK/network access."""
import argparse
from contextlib import ExitStack
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
from types import SimpleNamespace
import uuid
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))


def main():
    p=argparse.ArgumentParser();p.add_argument('suite',choices=['backend','prototypes']);a=p.parse_args()
    disposable=ROOT/'.training-evaluation'/('stage6d-'+a.suite+'-startup-'+uuid.uuid4().hex);disposable.mkdir(exist_ok=False);os.chdir(disposable)
    temporary=disposable/'tmp';temporary.mkdir();tempfile.tempdir=str(temporary)
    original=sqlite3.connect
    def isolated(database,*args,**kwargs):
        if str(database)!=':memory:':
            path=Path(database).resolve()
            permitted=path.is_relative_to(disposable) or path.is_relative_to(ROOT/'backend') and any(part.startswith(('.tracking-tests-','.shopping-tests-','.diet-tests-')) for part in path.parts)
            if not permitted:raise AssertionError('Non-disposable SQLite access blocked in regression runner.')
        return original(database,*args,**kwargs)
    with ExitStack() as guards:
        def forbidden(*args,**kwargs):raise AssertionError('Stage6D offline regressions forbid provider requests and network')
        class OfflineClient:
            """Legacy routes eagerly construct a client before rejecting bad input.
            Permit a harmless stub construction; ANY endpoint call still fails.
            This is not an actual SDK client and has no transport or credentials.
            """
            def __init__(self,*args,**kwargs):
                self.responses=SimpleNamespace(create=forbidden);self.chat=SimpleNamespace(completions=SimpleNamespace(create=forbidden))
        if a.suite=='backend':guards.enter_context(patch('openai.OpenAI',OfflineClient))
        else:guards.enter_context(patch('openai.OpenAI.__init__',side_effect=forbidden))
        for target in ('socket.socket.connect','socket.socket.connect_ex'):guards.enter_context(patch(target,side_effect=forbidden))
        guards.enter_context(patch('dotenv.load_dotenv',return_value=False));guards.enter_context(patch('sqlite3.connect',side_effect=isolated))
        if a.suite=='backend':suite=unittest.defaultTestLoader.discover(str(ROOT/'backend'),pattern='test_*.py')
        else:suite=unittest.defaultTestLoader.loadTestsFromNames(['experiments.stage6c.test_optimizer','experiments.stage6c1.test_refinement','experiments.stage6c2.test_policy','experiments.stage6d.test_sandbox','experiments.stage6d.test_runtime'])
        result=unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__=='__main__':main()
