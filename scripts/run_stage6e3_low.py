"""Single-use owner-approved low-only operator handoff to frozen Stage6E2 CLI.

No implementation changes, request edits, retries, continuations or fallback.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,os,sys,time
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
OUT=ROOT/'.training-evaluation/stage6e3-low-live-2026-12-11'

def main():
    from dotenv import load_dotenv
    from experiments.stage6e2.manifest import Manifest,implementation,environment
    from experiments.stage6e2.cli import safe_main
    m=Manifest(json.loads((ROOT/'docs/fixtures/stage6e2/low-manifest.json').read_text()))
    proof=json.loads((OUT/'local-preflight-before-consumption.json').read_text())
    assert m.hash==proof['manifest_sha256'] and implementation()==proof['implementation_sha256'] and environment()==proof['environment']
    assert not (ROOT/'.training-evaluation/stage6e2-luna-live-ledger').exists(),'Do not resume/retry a consumed pilot.'
    load_dotenv(ROOT/'.env',override=False);assert bool(os.environ.get('OPENAI_API_KEY','').strip())
    started=datetime.now(timezone.utc);clock=time.perf_counter()
    with open(OUT/'operator-start.json','x',encoding='utf-8') as f:json.dump({'started_utc':started.isoformat(),'scope':'stage6e2-luna-low-v1','manifest_sha256':m.hash,'implementation_sha256':implementation(),'invocation':'Frozen experiments.stage6e2.cli live; max_retries0; no injected constructor or model/request changes'},f,indent=2)
    sys.argv=['stage6e2.cli','live','--manifest',str(ROOT/'docs/fixtures/stage6e2/low-manifest.json'),'--approval',str(OUT/'owner-approval.GRANTED.json')]
    try:safe_main()
    finally:
        with open(OUT/'operator-end.json','x',encoding='utf-8') as f:json.dump({'ended_utc':datetime.now(timezone.utc).isoformat(),'operator_wall_seconds':time.perf_counter()-clock,'implementation_sha256_after':implementation()},f,indent=2)

if __name__=='__main__':main()
