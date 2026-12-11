"""One-time baseline freeze for the offline interface investigation."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def main():
    prior=json.loads((ROOT/'docs/fixtures/stage6e/source-proof.json').read_text(encoding='utf-8'));files={ROOT/n for n in prior}
    for folder in ('experiments/stage6e','docs/fixtures/stage6e','docs/fixtures/stage6e-live-2026-12-11'):
        files.update(p for p in (ROOT/folder).iterdir() if p.is_file())
    files.add(ROOT/'docs/POCKETPT_MASTER_SPECIFICATION.txt')
    for n,h in prior.items():assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h,n
    dest=ROOT/'experiments/stage6e1/frozen-baseline.json';assert not dest.exists()
    dest.write_text(json.dumps({'base_commit':'b740c1f','paid_execution_authorised':False,'sha256':{p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}},indent=2)+'\n',encoding='utf-8',newline='\n');print(len(files),'frozen source/evidence files')

if __name__=='__main__':main()
