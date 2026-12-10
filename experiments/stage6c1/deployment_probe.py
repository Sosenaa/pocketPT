"""LOCAL Windows worker isolation/concurrency probe, never connects to Render."""
import argparse
from contextlib import ExitStack
import json
from pathlib import Path
import platform
import subprocess
import sys
import time
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,required=True);p.add_argument('--warm',action='store_true');a=p.parse_args()
    if a.warm:
        from experiments.stage6c.evaluate import scenarios,peak_rss
        from experiments.stage6c1.optimizer import optimise
        ctx=next(r['input'] for r in scenarios() if r['case']=='H06');rows=[]
        with ExitStack() as g:
            for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):
                g.enter_context(patch(target,side_effect=AssertionError('offline only')))
            for i in range(2):
                start=time.perf_counter();r=optimise(ctx,seconds=2,nodes=20,engine='highs')
                rows.append({'iteration':i,'seconds':time.perf_counter()-start,'peak_rss':peak_rss(),'result':r})
        a.output.write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8');return
    a.output.mkdir(parents=True,exist_ok=False);script=Path(__file__).with_name('evaluate.py')
    def cmd(name,seconds=3):return [sys.executable,'-B',str(script),'--worker','H06','--output',str(a.output/name),'--engine','highs','--seconds',str(seconds),'--nodes','100']
    started=time.perf_counter();processes=[subprocess.Popen(cmd('concurrent-'+str(i)),cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8') for i in range(2)]
    concurrent=[]
    for i,proc in enumerate(processes):
        out,err=proc.communicate(timeout=90);(a.output/f'concurrent-{i}-console.txt').write_text(out+err,encoding='utf-8')
        concurrent.append({'returncode':proc.returncode,'result':json.loads((a.output/f'concurrent-{i}/result.json').read_text(encoding='utf-8'))})
    concurrency_wall=time.perf_counter()-started
    proc=subprocess.Popen(cmd('cancelled',20),cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8');start=time.perf_counter()
    time.sleep(5)
    was_running=proc.poll() is None
    if was_running:proc.kill()
    out,err=proc.communicate(timeout=10);(a.output/'cancelled-console.txt').write_text(out+err,encoding='utf-8')
    cancellation={'running_at_cancellation':was_running,'elapsed_to_exit':time.perf_counter()-start,'exit_code':proc.returncode,
        'method':'Terminate isolated local worker process; native solver runs inside this process. Not HTTP/Gunicorn cancellation.'}
    recover=subprocess.run(cmd('recovery'),cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=90)
    (a.output/'recovery-console.txt').write_text(recover.stdout+recover.stderr,encoding='utf-8')
    warm=subprocess.run([sys.executable,'-B',str(Path(__file__).resolve()),'--warm','--output',str(a.output/'warm.json')],cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=90)
    (a.output/'warm-console.txt').write_text(warm.stdout+warm.stderr,encoding='utf-8')
    target=ROOT/'.training-evaluation/stage6c1-cpsat';wheels=ROOT/'.training-evaluation/stage6c1-linux-wheels'
    report={'scope':'Actual LOCAL Windows measurements only; no Linux/Gunicorn/Render runtime tested or accessed.',
        'python':sys.version,'platform':platform.platform(),'concurrent_wall_seconds':concurrency_wall,'concurrent':concurrent,
        'sum_individual_peak_rss_upper_not_simultaneous':sum(r['result']['process_peak_rss_bytes'] for r in concurrent),
        'cancellation':cancellation,'subsequent_worker_exit_code':recover.returncode,'warm_worker_exit_code':warm.returncode,
        'isolated_ortools_target_disk_bytes':sum(p.stat().st_size for p in target.rglob('*') if p.is_file()),
        'linux_downloaded_wheels':[{'path':p.relative_to(wheels).as_posix(),'bytes':p.stat().st_size} for p in wheels.rglob('*.whl')],
        'paid_calls':0}
    (a.output/'summary.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ('concurrent','linux_downloaded_wheels')}))
    if any(p.returncode for p in processes) or recover.returncode or warm.returncode or not was_running:raise SystemExit(1)


if __name__=='__main__':main()
