"""Write-once synthetic evidence, preserving all preceding stages and journals."""
from pathlib import Path
import sys,json,hashlib,subprocess
ROOT=Path(__file__).resolve().parents[2];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
OUT=ROOT/'.training-evaluation/stage7c-qualitative-coaching'
OLD=ROOT/'.training-evaluation/stage7b2-catalogue-contract'
KRT=ROOT/'.training-evaluation/stage7b1-programme-selection'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,indent=2,allow_nan=False);f.write('\n')
def seal():
    OUT.mkdir(exist_ok=False)
    names=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')
    old=read(OLD/'baseline.json')
    save(OUT/'baseline.json',{'starting_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
        'sources':{n:sha((ROOT/n).read_bytes()) for n in names if n and n not in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md') and (ROOT/n).is_file()},
        'working':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for folder in (OLD,KRT) for p in folder.rglob('*') if p.is_file()},
        'journals':{n:sha((ROOT/n).read_bytes()) for n in old['journals']},'paid_calls':0,'gate':'CLOSED'})
def verify():
    b=read(OUT/'baseline.json')
    for group in ('sources','working','journals'):
        for n,h in b[group].items():
            if sha((ROOT/n).read_bytes())!=h:raise AssertionError('Historical source/evidence changed: '+n)
    return b
if __name__=='__main__':
    if sys.argv[1]=='seal':seal()
    else:verify();print('Prior sources, working evidence and both journals unchanged.')
