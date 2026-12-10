"""Benchmark UNCHANGED frozen Stage 6C before objective refinement. No AI/DB."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True);parser.add_argument('--worker');parser.add_argument('--seconds',type=float);parser.add_argument('--nodes',type=int);args=parser.parse_args()
    if args.worker:
        sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
        from experiments.stage6c import optimizer as base
        from experiments.stage6c.evaluate import worker
        from unittest.mock import patch
        import time
        original=base.Model.solve;telemetry=[]
        def instrument(m,objective,seconds,nodes):
            start=time.perf_counter();r=original(m,objective,seconds,nodes)
            telemetry.append({'objective':float(r.fun) if getattr(r,'fun',None) is not None else None,
                'bound':float(r.mip_dual_bound) if getattr(r,'mip_dual_bound',None) is not None else None,
                'elapsed':time.perf_counter()-start,'callback_available':False,'exact_first_feasible':None,'exact_preferred_quality':None})
            return r
        with patch.object(base.Model,'solve',instrument):worker(args.worker,args.output,args.seconds,args.nodes)
        p=args.output/'result.json';r=json.loads(p.read_text(encoding='utf-8'));r['observed_solver_telemetry']=telemetry
        p.write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8');return
    args.output.mkdir(parents=True,exist_ok=False)
    source=ROOT/'experiments/stage6c';hashes={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_text(encoding='utf-8').encode()).hexdigest() for p in source.glob('*.py')}
    frozen=json.loads((ROOT/'docs/fixtures/stage6c/summary.json').read_text(encoding='utf-8'))
    assert all(frozen['canonical_lf_source_sha256'][name]==h for name,h in hashes.items())
    runs=[]
    for case in ('H02','H03','H06','H11','CF_PRIORITY','REGIONAL_SIDE'):
        for seconds,nodes in ((2,20),(8,100),(20,1000)):
            key=f'{case}-{seconds}s-{nodes}n';folder=args.output/key
            cmd=[sys.executable,'-B',str(Path(__file__).resolve()),'--worker',case,'--output',str(folder),'--seconds',str(seconds),'--nodes',str(nodes)]
            completed=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=100)
            (args.output/(key+'-console.txt')).write_text(completed.stdout+completed.stderr,encoding='utf-8')
            result=json.loads((folder/'result.json').read_text(encoding='utf-8')) if (folder/'result.json').exists() else None
            runs.append({'id':key,'case':case,'seconds_limit':seconds,'node_limit':nodes,'returncode':completed.returncode,'result':result,
                'time_to_first_feasible_exact_seconds':None,'time_to_first_feasible_observed_upper_seconds':result['worker_wall_seconds'] if result and result['status']=='feasible_found' else None,
                'telemetry_limit':'Public scipy.optimize.milp has no incumbent callback. Checkpoint completion is an upper bound, not exact time-to-first solution.'})
            report={'method':'UNCHANGED Stage 6C formulation and objective; only resource budget varies. OFFLINE synthetic evidence.',
                'source_sha256':hashes,'paid_calls':0,'runs':runs}
            (args.output/'summary.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
            print(json.dumps({'id':key,'status':result['status'] if result else 'worker_failed'}),flush=True)
    assert all(hashlib.sha256((ROOT/n).read_text(encoding='utf-8').encode()).hexdigest()==h for n,h in hashes.items())
    if any(r['returncode'] for r in runs):raise SystemExit(1)


if __name__=='__main__':main()
