"""Preservation and write-once synthetic evidence only."""
from pathlib import Path
import hashlib,json,sys,subprocess
ROOT=Path(__file__).resolve().parents[2];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
OUT=ROOT/'.training-evaluation/stage7b1-programme-selection'
OLD=ROOT/'.training-evaluation/stage7b-contextual-coverage'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,indent=2,allow_nan=False);f.write('\n')
def seal():
    OUT.mkdir(exist_ok=False);old=read(OLD/'baseline.json')
    master='docs/POCKETPT_MASTER_SPECIFICATION.txt';assert sha((ROOT/master).read_bytes())==old['sha256'][master]
    names=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')
    save(OUT/'baseline.json',{'starting_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'sha256':{n:sha((ROOT/n).read_bytes()) for n in names if n and n not in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md') and (ROOT/n).is_file()},
        'journals':{n:sha((ROOT/n).read_bytes()) for n in old['journals']},'gate':'CLOSED','paid_calls':0})
def verify():
    b=read(OUT/'baseline.json')
    for key in ('sha256','journals'):
        for n,h in b[key].items():assert sha((ROOT/n).read_bytes())==h,n
    return b
if __name__=='__main__':seal() if sys.argv[1]=='seal' else (verify(),print('Original sources/evidence and both journals unchanged.'))
