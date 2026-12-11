"""Seal and verify existing source/history without a provider or database."""
from pathlib import Path
import hashlib,json,subprocess
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'.training-evaluation/stage7a-quality-specification'
ALLOWED={'AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md'}
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    with open(p,'x',encoding='utf-8',newline='\n') as f:json.dump(v,f,indent=2);f.write('\n')
def prepare():
    OUT.mkdir(exist_ok=False)
    paths=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')
    tracked={n:sha((ROOT/n).read_bytes()) for n in paths if n and n not in ALLOWED and (ROOT/n).is_file()}
    journals={n:sha((ROOT/n).read_bytes()) for n in ('.training-evaluation/stage6e-live-ledger/ledger.jsonl','.training-evaluation/stage6e2-luna-live-ledger/ledger.jsonl')}
    save(OUT/'baseline.json',{'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'tracked_sha256':tracked,'journal_sha256':journals,'allowed_documentation_changes':sorted(ALLOWED),
        'application_policy_catalogue_prompt_schema_validator_changes_authorised':False,'paid_calls_authorised':False,'gate':'CLOSED'})
    print('Sealed',len(tracked),'existing tracked files and both operational journals; no API/DB access.')
def verify():
    b=read(OUT/'baseline.json')
    for kind in ('tracked_sha256','journal_sha256'):
        for n,h in b[kind].items():assert (ROOT/n).is_file() and sha((ROOT/n).read_bytes())==h,n
    return b

if __name__=='__main__':
    import sys
    prepare() if sys.argv[1]=='prepare' else (verify(),print('Existing source/history hashes unchanged.'))
