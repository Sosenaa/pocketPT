"""Assemble a standalone review ZIP from explicit synthetic/source allowlists."""
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT=Path(__file__).resolve().parents[1]


def main():
    fixtures=ROOT/'docs/fixtures/stage6c1'
    protected=json.loads((fixtures/'protected-source-proof.json').read_text(encoding='utf-8'))['canonical_lf_sha256']
    files=[ROOT/p for p in protected]
    files += [p for p in (ROOT/'experiments/stage6c1').iterdir() if p.is_file()]
    files += list((ROOT/'docs').glob('STAGE6C1_*.md'))
    files += [p for p in fixtures.iterdir() if p.is_file()]
    files += [ROOT/p for p in ('docs/POCKETPT_STAGE_6C_1_INSTRUCTIONS.txt','docs/POCKETPT_MASTER_SPECIFICATION.txt',
        'docs/STAGE6C_VERIFICATION.md','docs/STAGE6C_CONSTRAINT_SPECIFICATION.md','docs/COACHING_COACH_REVIEW_WORKSHEET.md',
        'AGENTS.md','scripts/export_stage6c1_evidence.py','scripts/package_stage6c1_review.py')]
    items={p.relative_to(ROOT).as_posix():p.read_bytes() for p in sorted(set(files))}
    hits=[]
    for name,data in items.items():
        path=Path(name)
        if path.name.startswith('.env') or path.suffix in ('.db','.sqlite','.sqlite3','.pem','.key'):raise ValueError('Forbidden review file '+name)
        if path.suffix in ('.py','.json','.md','.txt') and re.search(rb'sk-(?:proj-)?[A-Za-z0-9_-]{30,}',data):hits.append(name)
    if hits:raise ValueError('Potential credential pattern; review before export: '+repr(hits))
    items['START_HERE.txt']=('''PocketPT Stage 6C.1 — standalone OFFLINE technical review
Date: 10 December 2026. All observations and athlete profiles are synthetic.
No paid calls, production integration, push or deployment. Gate CLOSED.

For neutral coaching assessment FIRST:
  Open docs/fixtures/stage6c1/neutral-reviewer-packets.tar.gz and its worksheet.
  Do not open mapping-keep-separate.json.gz or developer comparisons first.
  All 38 forms are blank; no qualified-coach assessment has occurred.

For engineering assessment:
  1. docs/STAGE6C1_VERIFICATION.md — actual results, failures and recommendation.
  2. docs/STAGE6C1_ROOT_CAUSE.md — reproduced findings and proposed shared correction.
  3. docs/STAGE6C1_COACHING_SPECIFICATION.md — heuristics, constraints, exact weights.
  4. docs/STAGE6C1_ARCHITECTURE_AND_STRATEGY.md — pipeline and bounded AI seam.
  5. docs/STAGE6C1_SOLVER_BENCHMARKS.md — pre-refinement baseline and comparators.
  6. docs/STAGE6C1_RESTRICTED_TIME.md and STAGE6C1_DEPLOYMENT_FEASIBILITY.md.
  7. Complete before/after and holdout programme tables in docs/fixtures/stage6c1.
  8. experiments/stage6c1, frozen experiments/stage6c and backend dependencies.
  9. Evidence archives and source/input proofs indexed by fixtures/stage6c1/README.md.

Raw archived JSON retains exact full inputs, prescriptions, all attempts and traces.
Nested tar.gz archives use standard tar/gzip. No external numerical packages are
bundled; research setup is documented, not production adoption.

Actual tests: 368 backend +35 prototype passes; 9 targeted regressions.
Main 29 outcomes:22 validated proposals,4 strict infeasible,1 symptom clarification,
2 existing lifecycle reviews. First holdouts9:6 numerical passes including one
material concentration failure,3 strict infeasible. Later diagnostics are separate.
97 retained candidates revalidate; CF_TIME exception is correctly rejected.
Numerical feasibility, zero flags and synthetic outcomes do not certify coaching.

CHECKSUMS.sha256 covers every other ZIP entry. The external .sha256 covers the ZIP.
This package contains no environment files, API keys or application databases.
''').encode('utf-8')
    items['CHECKSUMS.sha256']=(''.join(hashlib.sha256(b).hexdigest()+'  '+name+'\n' for name,b in sorted(items.items()))).encode('utf-8')
    folder=ROOT/'.training-evaluation/exports';folder.mkdir(exist_ok=True,parents=True)
    dest=folder/'PocketPT_Stage6C1_Technical_Review.zip'
    with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in sorted(items.items()):z.writestr(name,data)
    with zipfile.ZipFile(dest) as z:
        assert z.testzip() is None
        for name,data in items.items():assert z.read(name)==data
    h=hashlib.sha256(dest.read_bytes()).hexdigest();dest.with_suffix('.zip.sha256').write_text(h+'  '+dest.name+'\n',encoding='utf-8',newline='\n')
    report={'zip':str(dest),'files':len(items),'bytes':dest.stat().st_size,'sha256':h,'zip_crc_and_all_entry_sha256':'verified','credential_pattern_hits':hits,
        'scope':'Explicit allowlist; excludes installed packages, wheels, environment files, databases and real-user exports.'}
    (folder/'PocketPT_Stage6C1_Package_Verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
