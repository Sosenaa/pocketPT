"""Offline isolated-profile evaluation; no live/provider/database option."""
import argparse
from collections import Counter
from contextlib import ExitStack
from copy import deepcopy
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))


def peak_rss():
    if sys.platform=='win32':
        import ctypes
        from ctypes import wintypes
        class Counters(ctypes.Structure):
            _fields_=[('cb',wintypes.DWORD),('PageFaultCount',wintypes.DWORD)]+[(k,ctypes.c_size_t) for k in
                ('PeakWorkingSetSize','WorkingSetSize','QuotaPeakPagedPoolUsage','QuotaPagedPoolUsage','QuotaPeakNonPagedPoolUsage','QuotaNonPagedPoolUsage','PagefileUsage','PeakPagefileUsage')]
        c=Counters();c.cb=ctypes.sizeof(c)
        kernel=ctypes.WinDLL('kernel32',use_last_error=True);api=ctypes.WinDLL('psapi',use_last_error=True)
        kernel.GetCurrentProcess.argtypes=[];kernel.GetCurrentProcess.restype=wintypes.HANDLE
        api.GetProcessMemoryInfo.argtypes=[wintypes.HANDLE,ctypes.POINTER(Counters),wintypes.DWORD]
        api.GetProcessMemoryInfo.restype=wintypes.BOOL
        if not api.GetProcessMemoryInfo(kernel.GetCurrentProcess(),ctypes.byref(c),c.cb):raise ctypes.WinError(ctypes.get_last_error())
        return int(c.PeakWorkingSetSize)
    import resource
    return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)*(1 if sys.platform=='darwin' else 1024)


def scenarios():
    from scripts.evaluate_coaching_lifecycle import cases
    rows=deepcopy(cases(17,['ALL']));base=deepcopy(next(c['input'] for c in rows if c['case']=='H02'))
    alterations=[('REGIONAL_REAR',{'specific_focus':'Rear delts'}),('REGIONAL_SIDE',{'specific_focus':'Side delts'}),
        ('COMPETING_PRIORITIES',{'specific_focus':'Chest and Back'}),('ADJACENT_DAYS',{'available_days':['Monday','Tuesday','Wednesday','Thursday']}),
        ('SHORT_BUILD',{'session_minutes':10,'available_days':['Monday','Thursday']}),
        ('SHORT_CALIBRATION',{'session_minutes':10,'available_days':['Monday','Thursday'],'experience':'beginner','baseline':'not sure'}),
        ('KNOWN_TOLERANCE',{'baseline':'12 chest sets per week, 10 back sets per week, good reported recovery.'}),
        ('UNKNOWN_LOADS',{'baseline':'not sure'}),('EXCLUSIONS',{}),('DAY_LIMIT',{})]
    for name,changes in alterations:
        ctx=deepcopy(base);ctx['profile'].update(changes)
        ctx['profile']['weekly_minutes']=len(ctx['profile']['available_days'])*ctx['profile']['session_minutes']
        if name=='EXCLUSIONS':ctx['exercise_preferences']={'avoid':['deadlift','barbell_bench'],'prefer':['machine_chest_press']}
        if name=='DAY_LIMIT':ctx['session_time_limits']={'Monday':20}
        rows.append({'case':name,'operation':'propose','input':ctx,'synthetic_adversarial':True})
    # Search ordering/reproducibility uses a deterministic node limit and generous
    # wall guard. These are additional OFFLINE runs, not extra frozen profiles.
    rows.extend([{'case':'DETERMINISM_'+str(i),'operation':'propose','input':deepcopy(base),
        'determinism':True,'reverse_candidates':bool(i)} for i in (0,1)])
    return rows


def worker(case_id,folder,seconds,nodes):
    with ExitStack() as guard:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):
            guard.enter_context(patch(target,side_effect=AssertionError('Stage6C offline only')))
        from coaching.adapters.bootstrap import default_registry
        from coaching.adapters.provider import MockProvider
        from coaching.contracts import Owner,Request
        from coaching.planning import PlanningService
        from scripts.evaluate_coaching_lifecycle import ArtifactRepository
        from experiments.stage6c.optimizer import optimise
        row=next(c for c in scenarios() if c['case']==case_id);ctx=deepcopy(row['input'])
        folder.mkdir(exist_ok=False,parents=True);(folder/'input.json').write_text(json.dumps(row,indent=2)+'\n',encoding='utf-8')
        started=time.perf_counter();before=peak_rss()
        if row['operation']=='review':
            ctx['_lifecycle_enabled']=True
            service=PlanningService(default_registry(),ArtifactRepository(folder/'existing-review',row['current']))
            outcome=service.review(Owner(1),ctx,'',MockProvider(lambda _:(_ for _ in ()).throw(AssertionError('No model task'))))
            result={'status':'existing_lifecycle_review','decision':outcome,'solver_called':False,'accepted':False}
        else:
            kwargs={}
            if row.get('determinism'):
                from coaching.disciplines.hypertrophy_catalogue import candidates
                constraints=default_registry().resolve('hypertrophy').constraints(Request('hypertrophy',ctx));pool=candidates(constraints)
                kwargs['candidate_order']=list(reversed(pool)) if row['reverse_candidates'] else pool
            result=optimise(ctx,seconds=30 if row.get('determinism') else seconds,nodes=20 if row.get('determinism') else nodes,**kwargs)
        result.update(case=case_id,synthetic=True,live_ai=False,paid_calls=0,source='isolated offline prototype',
            input_sha256=hashlib.sha256(json.dumps(row['input'],sort_keys=True).encode()).hexdigest(),
            worker_wall_seconds=time.perf_counter()-started,process_peak_rss_bytes=peak_rss(),process_rss_before_solver_bytes=before,
            memory_scope='Fresh worker peak RSS including interpreter, imports, SciPy/HiGHS and validation; not solver-only allocation.')
        (folder/'result.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'case':case_id,'status':result['status'],'seconds':result['worker_wall_seconds'],'peak_rss_bytes':result['process_peak_rss_bytes']}))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);p.add_argument('--worker')
    p.add_argument('--seconds',type=float,default=10);p.add_argument('--nodes',type=int,default=100)
    args=p.parse_args()
    if args.worker:return worker(args.worker,args.output,args.seconds,args.nodes)
    args.output.mkdir(exist_ok=False,parents=True);results=[]
    for row in scenarios():
        folder=args.output/row['case'];cmd=[sys.executable,'-B',str(Path(__file__).resolve()),'--worker',row['case'],'--output',str(folder),'--seconds',str(args.seconds),'--nodes',str(args.nodes)]
        run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=120)
        (args.output/(row['case']+'-console.txt')).write_text(run.stdout+run.stderr,encoding='utf-8')
        if run.returncode:
            results.append({'case':row['case'],'status':'worker_failed','returncode':run.returncode})
        else:results.append(json.loads((folder/'result.json').read_text(encoding='utf-8')))
        print(json.dumps({'case':row['case'],'status':results[-1]['status']}),flush=True)
        summary={'method':'OFFLINE optimiser prototype; synthetic inputs, no professional or physiological validation.',
            'paid_calls':0,'cases':results,'counts':dict(Counter(r['status'] for r in results)),
            'code_sha256':{p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_text(encoding='utf-8').encode()).hexdigest()
                for p in Path(__file__).resolve().parent.glob('*.py')}}
        (args.output/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    pair=[r for r in results if r['case'].startswith('DETERMINISM_')]
    summary['determinism']={'node_limit':20,'wall_guard_seconds':30,'hashes':[r.get('programme_sha256') for r in pair],
        'identical_programmes':len(pair)==2 and all(r['status']=='feasible_found' for r in pair) and pair[0]['programme_sha256']==pair[1]['programme_sha256'],
        'scope':'Observed same-machine, single-worker, canonical model, node-budget comparison; wall-clock truncation may remain nondeterministic.'}
    (args.output/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    if any(r['status'] in ('worker_failed','validation_failed') for r in results):raise SystemExit(1)


if __name__=='__main__':main()
