"""Fresh-process hybrid evaluation, mock strategy/critique, frozen constructor."""
import argparse
from collections import Counter
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6c.evaluate import peak_rss
from experiments.stage6d.cases import cases,execute


def hashes():return {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(__file__).parent.iterdir() if p.is_file()}


def worker(a):
    a.output.mkdir(parents=True,exist_ok=False);row=next(r for r in cases() if r['case']==a.worker);start=time.perf_counter();before=peak_rss()
    (a.output/'input-and-fixtures.json').write_text(json.dumps(row,indent=2)+'\n',encoding='utf-8',newline='\n')
    with ExitStack() as guards:
        for t in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guards.enter_context(patch(t,side_effect=AssertionError('Stage6D mocked evaluation only')))
        result=execute(row)
    result.update(case=a.worker,worker_wall_seconds=time.perf_counter()-start,peak_rss_bytes=peak_rss(),incremental_peak_bytes=max(0,peak_rss()-before),source_byte_sha256=hashes(),input_fixture_sha256=hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest())
    (a.output/'result.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n');print(a.worker,result['status'],flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--worker');p.add_argument('--cases',nargs='*');a=p.parse_args()
    if a.worker:return worker(a)
    a.output.mkdir(parents=True,exist_ok=False);initial=hashes();runs=[]
    for row in cases():
        name=row['case']
        if a.cases and name not in a.cases:continue
        proc=subprocess.run([sys.executable,'-B',str(Path(__file__).resolve()),'--output',str(a.output/name),'--worker',name],cwd=ROOT,capture_output=True,text=True,encoding='utf-8',timeout=90)
        (a.output/(name+'-console.txt')).write_text(proc.stdout+proc.stderr,encoding='utf-8',newline='\n')
        r=json.loads((a.output/name/'result.json').read_text(encoding='utf-8')) if (a.output/name/'result.json').exists() else {'case':name,'status':'worker_failed','exit_code':proc.returncode}
        runs.append(r);(a.output/'summary.json').write_text(json.dumps({'synthetic':True,'live_ai':False,'paid_calls':0,'runs':runs,'counts':dict(Counter(r['status'] for r in runs)),'source_byte_sha256':initial},indent=2)+'\n',encoding='utf-8',newline='\n');print(name,r['status'],flush=True)
    if hashes()!=initial:raise RuntimeError('Sandbox source changed during evaluation; keep as nonfinal evidence.')
    if any(r['status']=='worker_failed' for r in runs):raise SystemExit(1)


if __name__=='__main__':main()
