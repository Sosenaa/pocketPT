"""LOCAL process/queue verification; Linux blocker is reported separately."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6d.runtime import ProcessQueue,alive
from experiments.stage6d.cases import cases
from experiments.stage6d.contracts import SandboxError


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();rows={r['case']:r for r in cases()}
    q=ProcessQueue(a.output,workers=2,capacity=3);state=Path(q.root)/'current-state.json';state.write_text(json.dumps({'synthetic':True,'revision':7,'programme':'unchanged','training_history':[1,2,3]}),encoding='utf-8');before=hashlib.sha256(state.read_bytes()).hexdigest();checks=[]
    def drain(limit=90):
        start=time.monotonic()
        while q.pending or q.active:
            q.poll()
            if time.monotonic()-start>limit:raise TimeoutError('Outer runtime probe watchdog exceeded.')
            time.sleep(.05)
    try:
        q.submit('balanced',rows['BALANCED']);q.submit('lower',rows['LOWER']);q.submit('intentional_crash',{'synthetic':True,'mode':'crash'})
        q.submit('balanced',rows['BALANCED']);checks.append({'check':'idempotent_duplicate','passed':len(q.jobs)==3})
        try:q.submit('overflow',{'synthetic':True,'mode':'sleep'})
        except SandboxError as e:checks.append({'check':'bounded_queue','passed':e.code=='queue_full'})
        try:q.submit('balanced',{'synthetic':True,'mode':'sleep'})
        except SandboxError as e:checks.append({'check':'duplicate_conflict','passed':e.code=='duplicate_conflict'})
        drain();checks.append({'check':'concurrent_real_generation','passed':all(q.jobs[k]['status']=='completed' and q.jobs[k]['result']['status']=='awaiting_qualitative_review' for k in ('balanced','lower'))})
        checks.append({'check':'cpu_affinity','passed':all(q.jobs[k]['affinity']['success'] for k in ('balanced','lower'))})
        checks.append({'check':'worker_failure','passed':q.jobs['intentional_crash']['status']=='worker_failed'})
        q.submit('recovery',{**rows['BALANCED'],'mode':'cold_warm_probe'},deadline=70);q.submit('outer_deadline',{'synthetic':True,'mode':'sleep'},deadline=.4);drain()
        checks.append({'check':'worker_recovery_real_generation','passed':q.jobs['recovery']['status']=='completed'})
        checks.append({'check':'cold_and_warm_real_execution','passed':q.jobs['recovery'].get('result',{}).get('cold_warm_probe',{}).get('warm_status')=='awaiting_qualitative_review'})
        checks.append({'check':'outer_deadline','passed':q.jobs['outer_deadline']['status']=='outer_deadline'})
        q.submit('descendants',{'synthetic':True,'mode':'spawn_child'},deadline=30);start=time.monotonic();child=None
        while child is None:
            q.poll();f=Path(q.jobs['descendants']['folder'])/'child.json'
            if f.exists():
                try:child=json.loads(f.read_text())['child_pid']
                except ValueError:pass
            if time.monotonic()-start>15:raise TimeoutError('Synthetic child did not become ready.')
            time.sleep(.05)
        parent=q.jobs['descendants']['pid'];q.cancel('descendants');time.sleep(.15)
        checks.append({'check':'cancellation_and_child_cleanup','passed':alive(parent) is False and alive(child) is False,'parent_pid':parent,'child_pid':child,'parent_alive':alive(parent),'child_alive':alive(child)})
        q.submit('low_memory',{'synthetic':True,'mode':'sleep'},memory_bytes=1);q.submit('solver_deadline',{'synthetic':True,'mode':'solver_deadline_probe','context':rows['BALANCED']['context']});drain()
        checks.append({'check':'polled_memory_limit','passed':q.jobs['low_memory']['status']=='memory_limit'})
        checks.append({'check':'actual_tiny_solver_budget','passed':q.jobs['solver_deadline']['status']=='completed' and q.jobs['solver_deadline']['result']['status']=='search_exhausted'})
        checks.append({'check':'existing_state_preserved','passed':hashlib.sha256(state.read_bytes()).hexdigest()==before})
        checks.append({'check':'aggregate_memory_sampled_concurrently','passed':any(len(s['active'])==2 and s['aggregate_rss_bytes']>0 for s in q.samples)})
        checks.append({'check':'actual_python_child_memory_included','passed':any(m and m['process_count']>=2 and m['rss_bytes']>64*1024**2 for s in q.samples for m in s['active'].values())})
    finally:q.close()
    report=q.snapshot();report.update(checks=checks,all_checks_passed=all(c['passed'] for c in checks),linux_verified=False,scope='Actual LOCAL Windows execution; no Linux/Gunicorn/Render runtime or publication.',max_sampled_aggregate_rss_bytes=max(s['aggregate_rss_bytes'] for s in q.samples),paid_calls=0,current_state_sha256_before=before,current_state_sha256_after=hashlib.sha256(state.read_bytes()).hexdigest())
    (q.root/'summary.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps({k:v for k,v in report.items() if k not in ('jobs','memory_samples')},indent=2))
    if not report['all_checks_passed']:raise SystemExit(1)


if __name__=='__main__':main()
