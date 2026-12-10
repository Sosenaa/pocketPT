"""Explicit allowlisted standalone Stage6C.2 review export, no app operations."""
import hashlib
import json
from pathlib import Path
import re
import zipfile
ROOT=Path(__file__).resolve().parents[1]


def main():
    out=ROOT/'docs/fixtures/stage6c2'
    proof=json.loads((out/'source-and-input-proof.json').read_text(encoding='utf-8'))
    files=[ROOT/n for n in proof['final_source_byte_sha256']]
    files += [p for p in out.iterdir() if p.is_file()]+list((ROOT/'docs').glob('STAGE6C2_*.md'))
    files += [ROOT/n for n in ('AGENTS.md','docs/POCKETPT_MASTER_SPECIFICATION.txt','docs/POCKETPT_STAGE_6C_2_INSTRUCTIONS.txt',
        'docs/STAGE6C1_VERIFICATION.md','docs/STAGE6C1_COACHING_SPECIFICATION.md','scripts/package_stage6c2_review.py')]
    items={p.relative_to(ROOT).as_posix():p.read_bytes() for p in sorted(set(files))}
    for name,b in items.items():
        p=Path(name)
        if p.name.startswith('.env') or p.suffix in ('.db','.sqlite','.sqlite3','.pem','.key'):raise ValueError('Forbidden file '+name)
        if p.suffix in ('.py','.json','.txt','.md') and re.search(rb'sk-(?:proj-)?[A-Za-z0-9_-]{30,}',b):raise ValueError('Potential credential pattern requires review: '+name)
    items['START_HERE.txt']=('''PocketPT Stage 6C.2 — OFFLINE technical and coaching review
10 December 2026. Synthetic inputs only. No paid calls or deployment.
All acceptance gates remain CLOSED. No qualified review has occurred.

For neutral coaching review FIRST:
  docs/fixtures/stage6c2/neutral-reviewer-packets.tar.gz
  Twelve representative athlete packets have complete weeks, context, strategies,
  calibration, explicit exceptions and blank questions/forms. Source mapping is
  separate: do not open mapping-keep-separate.json.gz before independent judgment.
  This is a neutral aid, not a guaranteed blinded or professionally validated trial.

Engineering reading order:
  1. docs/STAGE6C2_VERIFICATION.md — actual results, failures and limitations.
  2. docs/STAGE6C2_COACHING_POLICY.md — exact contextual bands and uncertainty.
  3. docs/STAGE6C2_STRATEGY_AND_DISPOSITION.md — closed strategy/pipeline contract.
  4. docs/STAGE6C2_EXTREME_DOSE_AND_HYBRID_FINDINGS.md — full comparative findings.
  5. docs/STAGE6C2_REGIONAL_AND_TIME_PROPOSALS.md and LOAD_CALIBRATION.md.
  6. docs/STAGE6C2_DEPLOYMENT_PLAN.md and PROPOSED_LIVE_PROTOCOL.md.
  7. docs/fixtures/stage6c2/README.md — exact evidence/archive index.
  8. Complete programme tables, input/source proofs and independently replayed results.
  9. experiments/stage6c2 and preserved Stage6C/6C.1/backend source dependencies.

Actual checks: 368 backend tests and 59 combined prototype tests pass.
The 68 first outcomes include one independently rejected identity/load candidate,
conflicts, exhaustion and existing lifecycle routes. Later corrections remain
separate. Six of eight fresh synthetic holdouts await review, two conflict.
Forty-seven original candidate dispositions replay consistently; final-source
checks distinguish 45 model incumbents, a retained candidate and the rejected case.

IMPORTANT: The original generation source and its hashes are archived. Later
calibration-unit/identity corrections do not overwrite that matrix. Targeted reruns
and deterministic compatibility replays are NOT new independent search samples.
No zero-issue score is professional approval. Exact numeric review bands still
need qualified assessment; group credits do not measure physiological stimulus.

Standard tar/gzip opens nested evidence archives; no binary packages are bundled.
No API keys, environment files, application databases or real-user exports included.
CHECKSUMS.sha256 covers every other ZIP entry. External .sha256 covers this ZIP.
The proposed mini-only $0.05 live protocol is NOT permission to make a paid call.
''').encode('utf-8')
    items['CHECKSUMS.sha256']=''.join(hashlib.sha256(b).hexdigest()+'  '+name+'\n' for name,b in sorted(items.items())).encode('utf-8')
    folder=ROOT/'.training-evaluation/exports';folder.mkdir(parents=True,exist_ok=True);dest=folder/'PocketPT_Stage6C2_Technical_Review.zip'
    with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,b in sorted(items.items()):z.writestr(name,b)
    with zipfile.ZipFile(dest) as z:
        assert z.testzip() is None
        for line in z.read('CHECKSUMS.sha256').decode().splitlines():
            h,name=line.split('  ',1);assert hashlib.sha256(z.read(name)).hexdigest()==h
    h=hashlib.sha256(dest.read_bytes()).hexdigest();dest.with_suffix('.zip.sha256').write_text(h+'  '+dest.name+'\n',encoding='utf-8',newline='\n')
    report={'zip':str(dest),'bytes':dest.stat().st_size,'files':len(items),'sha256':h,'archive_crc_and_entry_checksums':'verified','credential_pattern_hits':0}
    (folder/'PocketPT_Stage6C2_Package_Verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(report,indent=2))


if __name__=='__main__':main()
