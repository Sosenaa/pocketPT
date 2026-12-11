"""Standalone evidence ZIP; no transport, solve, credentials or application data."""
from pathlib import Path
import gzip,hashlib,io,json,re,sys,tarfile,zipfile
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage6e5_operator import verify,history_check,read,OUT as OP,sha
OUT=ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11'

def main():
    m=verify();history_check(read(OP/'preflight.json'));summary=read(OUT/'summary.json')
    assert summary['executed_requests']==8 and summary['awaiting_qualitative_review']==8 and summary['gate']=='CLOSED'
    target=ROOT/'.training-evaluation/exports/PocketPT_Stage6E5_Luna_Low_Technical_Review.zip'
    assert not target.exists(),'Write-once standalone package'
    entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in Path(n).parts
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    for f in sorted(OUT.rglob('*')):
        if f.is_file() and f.name!='export-integrity.json':add('stage6e5/'+f.relative_to(OUT).as_posix(),f.read_bytes())
    for name in ('STAGE6E5_LUNA_LOW_LIVE_RESULTS_2026-12-11.md','STAGE6E5_COACHING_AND_BASELINE_REVIEW.md','POCKETPT_STAGE_6E_5_INSTRUCTIONS.txt'):
        add('reports/'+name,(ROOT/'docs'/name).read_bytes())
    for name in ('stage6e5_operator.py','export_stage6e5.py','verify_stage6e5_evidence.py','finalize_stage6e5_evidence.py','package_stage6e5.py'):
        add('source/scripts/'+name,(ROOT/'scripts'/name).read_bytes())
    prior=ROOT/'.training-evaluation/exports/PocketPT_Stage6E4_Technical_Review.zip'
    assert sha(prior.read_bytes())=='9edef969ed788fef99aefa9f8153150d4e94b3171001a269162317d8f2ae915b'
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        for n in z.namelist():
            if n.startswith('source/'):add(n,z.read(n))
            elif n!='SHA256SUMS.json':add('historical-stage6e4/'+n,z.read(n))
    # Verify exact current frozen dependencies against the source delivered for review.
    for n,h in m.data['protected_source_sha256'].items():
        b=(ROOT/n).read_bytes();assert sha(b)==h;add('source/'+n,b)
    for f in (ROOT/'experiments/stage6e2').glob('*.py'):add('source/experiments/stage6e2/'+f.name,f.read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage6E.5 -- CORRECTED LUNA LOW LIVE EVALUATION

READING ORDER
1. reports/STAGE6E5_LUNA_LOW_LIVE_RESULTS_2026-12-11.md -- actual scope,
   first-pass dispositions, usage, timing, solver limits and retained test failure.
2. reports/STAGE6E5_COACHING_AND_BASELINE_REVIEW.md -- observations, attribution,
   priorities, regional/arm coverage, ordering, fatigue and Medium recommendation.
3. stage6e5/programmes/ -- all eight full readable live prescriptions, every week,
   warmup/working sets, reps, RIR, rest, calibration, workload and roadmap.
4. stage6e5/baselines/ -- four complete retained manually authored OFFLINE controls.
5. stage6e5/neutral/ -- eight full JSON/readable neutral packets for a qualified
   reviewer. All review fields blank. Keep neutral-mapping.json separate if blind.
6. Raw execution evidence, comparisons, model effects and source below.

RESULT
Eight approved independent initial GPT-6 Luna LOW responses; eight programmes
awaiting qualitative review. Zero retries, repairs, fallbacks or paid critiques.
Standard usage-derived USD0.003713470; conservative ledger USD0.004084818 against
USD0.50 cap. Invoice not verified. Approval consumed/completed; no allowance reuse.
All original frozen mandatory checks passed. Gate CLOSED; no professional or
physiological validation, production activation, push or deployment occurred.

LIMITS / RETAINED FAILURES
All eight searches reached their existing time limits with valid incumbents;
none proved optimality. Programme differences are not evidence of AI improvement.
balanced-identical-model-control.json shows different feasible prescriptions from
the SAME compiled strategy/model. No new solve was used in that comparison.
The current historical accounting suite passed26/27 and FAILED its old whole-
private-journal hash check. That test/source remain unchanged. The canonical
append-only ledger grew from5 to47 events for the new approval; its original5
events, stopped run state/folder and held USD0.309375 reservation remain intact.
The original full journal is sealed separately, NOT retroactively reconciled.
The new12-check evidence suite passes. Two evidence-checker authoring failures,
their sources and logs are retained. Prior368backend/245prototype passes are
historical Stage6E.4 results, NOT a claim of fresh all-green regressions.

CONTENTS
stage6e5/summary.json; slot-outcomes.json; execution-state.json; manifest.json;
eight exact requests, raw provider envelopes, compiled choices and full results;
independent_revalidation and constructor.attempts inside each result preserve
actual findings, gaps and complete prescriptions. coaching-observations.json,
comparisons.json, named-model-effectiveness.json, repeat-comparisons.json,
matched-authored-baselines.json and solver-performance.json contain full analysis.
operator-* files preserve public/key-presence preflight, original journal prefix,
owner brief/approval, actual console and all test logs/failed checker sources.
canonical-journal-after.jsonl preserves all append-only events through completion.

source/ contains the exact frozen pipeline, prompts, schema, manifest generation,
strategy compiler, corrected accounting, ledger/adapter, deterministic optimiser,
catalogue, workload/timing/validators and prototype tests, plus evidence utilities.
No application modifications were made. historical-stage6e4/ preserves previous
accounting investigation, raw Stage6E.3 failure and old source, full tests/evidence,
recorded replay and original unassessed reviewer packets. Nested evidence archives
are retained and recursively audited; they are not live run outputs.

SAFETY / INTEGRITY
Do not execute operator scripts, restore/reset journals, reuse approvals, call an
API or activate the experimental engine during review. Review supplied outputs.
Only read-only consistency checks are intended for a properly reproduced local
environment; operational historical-file assertions can fail after later runs.
No API keys, credentials, environment files, application databases or real users.
SHA256SUMS.json covers every other member; verify hashes and ZIP CRCs. The adjacent
.zip.sha256 file covers the archive. Model/API docs checked11December2026; frozen
expiry is NOT continuing authority. Medium/repairs need separate owner approval.
''')
    checked=0;secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    def audit(n,b):
        nonlocal checked
        checked+=1
        assert not n.startswith('/') and '..' not in Path(n).parts
        assert not any(p.lower().startswith('.env') for p in Path(n).parts)
        assert Path(n).suffix.lower() not in ('.db','.sqlite','.sqlite3','.key','.pem'),n
        if n.endswith('.gz'):
            try:
                with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:
                    for item in t.getmembers():
                        assert not item.issym() and not item.islnk()
                        if item.isfile():audit(n+'!/'+item.name,t.extractfile(item).read())
            except tarfile.ReadError:audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    manifest={n:sha(b) for n,b in sorted(entries.items())}
    add('SHA256SUMS.json',(json.dumps(manifest,indent=2)+'\n').encode())
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(target) as z:
        assert len(z.namelist())==len(set(z.namelist())) and z.testzip() is None
        assert all(sha(z.read(n))==h for n,h in manifest.items())
    digest=sha(target.read_bytes())
    target.with_suffix('.zip.sha256').write_text(digest+'  '+target.name+'\n',encoding='utf-8',newline='\n')
    receipt={'archive':str(target),'sha256':digest,'bytes':target.stat().st_size,'members':len(entries),
             'hashed_payload_members':len(manifest),'recursive_members_audited':checked,
             'crc_sha256_verified':True,'source_manifest_verified':True,'credentials_env_db_excluded':True,
             'new_paid_calls_during_export':0,'gate':'CLOSED'}
    (OUT/'export-integrity.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n')
    history_check(read(OP/'preflight.json'));verify();print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
