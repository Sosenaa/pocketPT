"""Retain a diagnostic rerun, with all paid/network/database I/O blocked."""
from contextlib import ExitStack
from unittest.mock import patch
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e1.evaluate import scenario,write
from experiments.stage6e1.pipeline import run
from experiments.stage6e1.fixtures import provider
from experiments.stage6c2.engine import optimise
dest=ROOT/'.training-evaluation/stage6e1-regional-diagnostic';dest.mkdir(exist_ok=False)
def forbidden(*a,**k):raise AssertionError('Offline diagnostic')
def recorded(*a,**k):
    r=optimise(*a,**k);write(dest/'complete-construction.json',r);return r
with ExitStack() as g:
    for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):g.enter_context(patch(target,side_effect=forbidden))
    ctx,d,response=scenario('REGIONAL__regional');r=run(ctx,provider(response),synthetic=True,constructor=recorded);write(dest/'pipeline-result.json',r)
    c=json.loads((dest/'complete-construction.json').read_text());print('chosen',c.get('purposes'));print('expected',r['provider_records'][0]['compiled_strategy']['raw_strategy_v2']['session_purposes']);print('status',c['status'])
