"""Fixed synthetic sandbox worker; no inherited provider/database credentials."""
import argparse
from contextlib import ExitStack
import json
from pathlib import Path
import subprocess
import sys
import time
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))


def main():
    p=argparse.ArgumentParser();p.add_argument('--payload',type=Path,required=True);p.add_argument('--result',type=Path,required=True);a=p.parse_args()
    root=(ROOT/'.training-evaluation').resolve()
    if not a.payload.resolve().is_relative_to(root) or a.payload.parent!=a.result.parent:raise ValueError('Disposable owned input/output only.')
    item=json.loads(a.payload.read_text(encoding='utf-8'));mode=item.get('mode','pipeline')
    if item.get('synthetic') is not True:raise ValueError('Synthetic payload required.')
    with ExitStack() as guard:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guard.enter_context(patch(target,side_effect=AssertionError('Stage6D mock worker: network/provider/database forbidden')))
        if mode=='sleep':time.sleep(60)
        elif mode=='crash':raise RuntimeError('Intentional synthetic worker failure')
        elif mode=='spawn_child':
            child=subprocess.Popen([sys.executable,'-B','-c','import time;time.sleep(60)'])
            (a.result.parent/'child.json').write_text(json.dumps({'child_pid':child.pid}),encoding='utf-8');time.sleep(60)
        elif mode in ('pipeline','cold_warm_probe'):
            import_start=time.perf_counter()
            from experiments.stage6d.pipeline import Sandbox
            from experiments.stage6d.fixtures import strategy_provider,critique_provider
            import_seconds=time.perf_counter()-import_start
            execution_start=time.perf_counter()
            result=Sandbox(strategy_provider(item['strategy']),critique_provider(item['critique'])).run(item['context'],synthetic=True,current=item.get('current'),revision_provider=strategy_provider(item['revision_strategy']) if item.get('revision_strategy') else None)
            first_seconds=time.perf_counter()-execution_start
            if mode=='cold_warm_probe':
                warm_start=time.perf_counter()
                second=Sandbox(strategy_provider(item['strategy']),critique_provider(item['critique'])).run(item['context'],synthetic=True,current=item.get('current'))
                result['cold_warm_probe']={'cold_namespace_import_seconds':import_seconds,'first_pipeline_seconds':first_seconds,'warm_pipeline_seconds':time.perf_counter()-warm_start,'warm_status':second['status'],'warm_result':second,'scope':'Same fresh process; import excludes Python startup and guard imports; warm execution includes assessment and a new solver run.'}
            a.result.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n');return
        elif mode=='solver_deadline_probe':
            from experiments.stage6c2.engine import optimise
            result=optimise(item['context'],seconds=.001,nodes=1)
            result.update(publication=None,scope='Actual deliberately tiny solver budget, separate from frozen main integration configuration.')
            a.result.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n');return
        else:raise ValueError('Unknown fixed synthetic worker mode.')
        a.result.write_text(json.dumps({'status':'mock_complete','accepted':False,'ready_for_acceptance':False,'publication':None}),encoding='utf-8')


if __name__=='__main__':main()
