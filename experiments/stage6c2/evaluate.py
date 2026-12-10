"""Fresh worker offline evaluation. Every disposition and full candidate retained."""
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
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6c.evaluate import peak_rss
from experiments.stage6c2.cases import rows,historical


def sources():return {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(__file__).parent.iterdir() if p.is_file()}


def worker(a):
    a.output.mkdir(parents=True,exist_ok=False);row=deepcopy(next(r for r in rows(a.suite) if r['case']==a.worker))
    (a.output/'input.json').write_text(json.dumps(row,indent=2)+'\n',encoding='utf-8',newline='\n')
    start=time.perf_counter();before=peak_rss()
    with ExitStack() as guards:
        for t in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guards.enter_context(patch(t,side_effect=AssertionError('Stage6C.2 OFFLINE ONLY')))
        from experiments.stage6c2.engine import optimise
        if row['operation']=='review':
            from coaching.adapters.bootstrap import default_registry
            from coaching.adapters.provider import MockProvider
            from coaching.contracts import Owner
            from coaching.planning import PlanningService
            from scripts.evaluate_coaching_lifecycle import ArtifactRepository
            ctx=deepcopy(row['input']);ctx['_lifecycle_enabled']=True
            decision=PlanningService(default_registry(),ArtifactRepository(a.output/'review',row['current'])).review(Owner(1),ctx,'',MockProvider(lambda _:(_ for _ in ()).throw(AssertionError('No provider task'))))
            r={'status':'existing_programme_maintained' if decision['action']=='maintain' else 'awaiting_qualitative_review','existing_lifecycle_result':decision,'solver_called':False,'accepted':False,'ready_for_acceptance':False,'interpretation':'Existing lifecycle executed independently; inspect its retained decision, not a fresh prescription or accepted progression.'}
        else:
            retained=None
            if a.retained:
                retained=historical(row['case'])
            r=optimise(row['input'],strategy_input=row.get('strategy'),seconds=a.seconds,nodes=a.nodes,preparation=a.preparation,options=a.options,retained=retained)
        r.update(case=a.worker,suite=a.suite,synthetic=True,live_ai=False,paid_calls=0,input_sha256=hashlib.sha256(json.dumps(row['input'],sort_keys=True).encode()).hexdigest(),
            strategy_sha256=hashlib.sha256(json.dumps(row.get('strategy'),sort_keys=True).encode()).hexdigest(),source_sha256=sources(),
            parameters={**vars(a),'output':str(a.output)},worker_wall_seconds=time.perf_counter()-start,process_peak_rss_bytes=peak_rss(),incremental_peak_bytes=max(0,peak_rss()-before))
    (a.output/'result.json').write_text(json.dumps(r,indent=2,default=str)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'case':a.worker,'status':r['status'],'independent_valid':r.get('independent_valid'),'seconds':r['worker_wall_seconds']}),flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True,type=Path);p.add_argument('--worker');p.add_argument('--suite',choices=('frozen','regression','holdout','hybrid','invalid'),default='frozen');p.add_argument('--cases',nargs='*');p.add_argument('--seconds',type=float,default=8);p.add_argument('--nodes',type=int,default=100);p.add_argument('--preparation',choices=('sequenced','conservative'),default='sequenced');p.add_argument('--options',choices=('standard','supported_variation'),default='standard');p.add_argument('--retained',action='store_true');a=p.parse_args()
    if a.worker:return worker(a)
    a.output.mkdir(parents=True,exist_ok=False);initial=sources();results=[]
    for row in rows(a.suite):
        case=row['case']
        if a.cases and case not in a.cases:continue
        folder=a.output/case;cmd=[sys.executable,'-B',str(Path(__file__).resolve()),'--worker',case,'--suite',a.suite,'--output',str(folder),'--seconds',str(a.seconds),'--nodes',str(a.nodes),'--preparation',a.preparation,'--options',a.options]
        if a.retained:cmd.append('--retained')
        try:
            run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=90)
            console=run.stdout+run.stderr;r=json.loads((folder/'result.json').read_text(encoding='utf-8')) if (folder/'result.json').exists() else {'case':case,'status':'worker_failed','returncode':run.returncode}
        except subprocess.TimeoutExpired as e:r={'case':case,'status':'worker_timeout'};console=str(e)
        (a.output/(case+'-console.txt')).write_text(console,encoding='utf-8',newline='\n');results.append(r)
        (a.output/'summary.json').write_text(json.dumps({'synthetic':True,'live_ai':False,'paid_calls':0,'runs':results,'counts':dict(Counter(r['status'] for r in results)),'source_sha256':initial},indent=2,default=str)+'\n',encoding='utf-8',newline='\n')
        print(case,r['status'],flush=True)
    if sources()!=initial:raise RuntimeError('Source changed during evaluation; retain as nonfinal and investigate.')
    if any(r['status'] in ('worker_failed','worker_timeout') for r in results):raise SystemExit(1)


if __name__=='__main__':main()
