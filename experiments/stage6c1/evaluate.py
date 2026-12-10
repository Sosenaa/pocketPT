"""Fresh-process OFFLINE evaluation of unchanged frozen inputs and named holdouts."""
import argparse
from collections import Counter
from contextlib import ExitStack
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6c.evaluate import scenarios,peak_rss


def inputs(suite):
    if suite=='frozen':return scenarios()
    rows=json.loads((Path(__file__).with_name('holdouts.json')).read_text(encoding='utf-8'))
    return rows['cases'] if isinstance(rows,dict) else rows


def hashes():
    return {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_text(encoding='utf-8').encode()).hexdigest()
        for p in sorted(Path(__file__).parent.glob('*')) if p.suffix in ('.py','.json')}


def worker(a):
    started=time.perf_counter();before_import=peak_rss()
    a.output.mkdir(parents=True,exist_ok=False)
    row=deepcopy(next(r for r in inputs(a.suite) if r['case']==a.worker))
    (a.output/'input.json').write_text(json.dumps(row,indent=2)+'\n',encoding='utf-8')
    with ExitStack() as guards:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):
            guards.enter_context(patch(target,side_effect=AssertionError('Stage6C.1 OFFLINE ONLY')))
        from experiments.stage6c1.optimizer import optimise
        from coaching.adapters.bootstrap import default_registry
        from coaching.adapters.provider import MockProvider
        from coaching.contracts import Owner
        from coaching.planning import PlanningService
        from scripts.evaluate_coaching_lifecycle import ArtifactRepository
        import_ready=time.perf_counter();before=peak_rss()
        if row['operation']=='review':
            ctx=deepcopy(row['input']);ctx['_lifecycle_enabled']=True
            service=PlanningService(default_registry(),ArtifactRepository(a.output/'existing-review',row['current']))
            decision=service.review(Owner(1),ctx,'',MockProvider(lambda _:(_ for _ in ()).throw(AssertionError('No provider permitted'))))
            result={'status':'existing_lifecycle_review','decision':decision,'solver_called':False,'accepted':False}
        else:
            # Both frozen determinism inputs are preserved, but canonical sorted
            # construction means raw input order cannot influence this model.
            result=optimise(row['input'],seconds=a.seconds,nodes=a.nodes,engine=a.engine,configuration=a.configuration,
                reduce=not a.no_reduction,shared_preparation=a.shared_preparation,use_tolerance=a.use_tolerance,exception_review=a.exception_review)
        result.update(case=a.worker,suite=a.suite,synthetic=True,live_ai=False,paid_calls=0,
            input_sha256=hashlib.sha256(json.dumps(row['input'],sort_keys=True).encode()).hexdigest(),
            source_sha256=hashes(),parameters=vars(a)|{'output':str(a.output)},
            worker_wall_seconds=time.perf_counter()-started,import_seconds=import_ready-started,
            process_peak_rss_bytes=peak_rss(),peak_rss_before_import_bytes=before_import,process_rss_before_solver_bytes=before,
            incremental_peak_after_import_bytes=max(0,peak_rss()-before),
            memory_scope='Fresh Windows worker peak including interpreter, imports, native solver and validation; not solver-only allocation.')
    (a.output/'result.json').write_text(json.dumps(result,indent=2,default=str)+'\n',encoding='utf-8')
    print(json.dumps({'case':a.worker,'status':result['status'],'seconds':result['worker_wall_seconds']}),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);p.add_argument('--worker')
    p.add_argument('--suite',choices=('frozen','holdout'),default='frozen');p.add_argument('--cases',nargs='*')
    p.add_argument('--engine',choices=('highs','cpsat'),default='cpsat');p.add_argument('--configuration',choices=('weighted','staged','rank_heavy','coherence_heavy'),default='weighted')
    p.add_argument('--seconds',type=float,default=8);p.add_argument('--nodes',type=int,default=100)
    p.add_argument('--no-reduction',action='store_true');p.add_argument('--shared-preparation',action='store_true');p.add_argument('--exception-review',action='store_true');p.add_argument('--use-tolerance',action='store_true')
    a=p.parse_args()
    if a.seconds<=0 or a.nodes<1:p.error('Positive bounded resources required.')
    if a.worker:return worker(a)
    a.output.mkdir(parents=True,exist_ok=False);results=[];initial=hashes()
    for row in inputs(a.suite):
        case=row['case']
        if a.cases and case not in a.cases:continue
        folder=a.output/case
        cmd=[sys.executable,'-B',str(Path(__file__).resolve()),'--worker',case,'--suite',a.suite,'--output',str(folder),
            '--engine',a.engine,'--configuration',a.configuration,'--seconds',str(a.seconds),'--nodes',str(a.nodes)]
        for flag in ('no_reduction','shared_preparation','exception_review','use_tolerance'):
            if getattr(a,flag):cmd.append('--'+flag.replace('_','-'))
        try:
            r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=90+a.seconds*2)
            console=r.stdout+r.stderr
            result=json.loads((folder/'result.json').read_text(encoding='utf-8')) if (folder/'result.json').exists() else {'case':case,'status':'worker_failed','returncode':r.returncode}
        except subprocess.TimeoutExpired as e:
            result={'case':case,'status':'worker_timeout','timeout_seconds':90+a.seconds*2};console=str(e)
        (a.output/(case+'-console.txt')).write_text(console,encoding='utf-8');results.append(result)
        (a.output/'summary.json').write_text(json.dumps({'offline':True,'synthetic':True,'paid_calls':0,'source_sha256':initial,
            'counts':dict(Counter(x['status'] for x in results)),'runs':results},indent=2,default=str)+'\n',encoding='utf-8')
        print(json.dumps({'case':case,'status':result['status']}),flush=True)
    if hashes()!=initial:raise RuntimeError('Source changed during evaluation; retain as contaminated attempt, do not report as final.')
    if any(r['status'] in ('worker_failed','worker_timeout') for r in results):raise SystemExit(1)


if __name__=='__main__':main()
