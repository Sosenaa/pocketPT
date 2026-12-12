"""Write-once evidence and preservation boundary, including historical working outputs."""
from pathlib import Path
import hashlib,json,sys,subprocess
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
OUT=ROOT/'.training-evaluation/stage7b2-catalogue-contract'
PREVIOUS=ROOT/'.training-evaluation/stage7b1-programme-selection'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,value):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(value,f,indent=2,allow_nan=False);f.write('\n')
def seal():
    OUT.mkdir(exist_ok=False)
    old=read(PREVIOUS/'baseline.json')
    names=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')
    # These index files may receive the new stage link. The owner's unrelated edit
    # is sealed as found, rather than restored or silently included in a commit.
    names=[n for n in names if n and n not in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md') and (ROOT/n).is_file()]
    save(OUT/'baseline.json',{'starting_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'sources':{n:sha((ROOT/n).read_bytes()) for n in names},
        'historical_working':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in PREVIOUS.rglob('*') if p.is_file()},
        'journals':{n:sha((ROOT/n).read_bytes()) for n in old['journals']},'paid_calls':0,'gate':'CLOSED'})
def verify():
    b=read(OUT/'baseline.json')
    for group in ('sources','historical_working','journals'):
        for n,h in b[group].items():
            if sha((ROOT/n).read_bytes())!=h:raise AssertionError('Historical bytes changed: '+n)
    return b
if __name__=='__main__':
    if sys.argv[1]=='seal':seal()
    else:verify();print('Historical sources, working evidence and journals unchanged.')
