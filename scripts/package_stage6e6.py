"""Standalone Medium/Low evidence package with exact dependencies and checksums."""
from pathlib import Path
import gzip,hashlib,io,json,re,sys,tarfile,zipfile
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage6e6_operator import OUT as OP,read,verify_medium,history_check,sha
from experiments.stage6e2.manifest import Manifest
OUT=ROOT/'docs/fixtures/stage6e6-medium-live-2026-12-11'

def main():
    m=Manifest(read(OUT/'manifest.json'));verify_medium(m);history_check(read(OP/'preflight.json'))
    s=read(OUT/'summary.json');assert s['status']!='active' and s['gate']=='CLOSED'
    target=ROOT/'.training-evaluation/exports/PocketPT_Stage6E6_Luna_Medium_Comparison_Technical_Review.zip'
    assert not target.exists(),'Write-once package'
    entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in Path(n).parts
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    for f in sorted(OUT.rglob('*')):
        if f.is_file() and f.name!='export-integrity.json':add('stage6e6/'+f.relative_to(OUT).as_posix(),f.read_bytes())
    reg=ROOT/'docs/fixtures/stage6e6-ledger-regression'
    for f in reg.iterdir():
        if f.is_file():add('ledger-regression/'+f.name,f.read_bytes())
    for n in ('STAGE6E6_LEDGER_REGRESSION_CORRECTION.md','STAGE6E6_MEDIUM_LIVE_RESULTS_2026-12-11.md','STAGE6E6_LOW_MEDIUM_COACHING_COMPARISON.md','STAGE6E6_REVIEW_PROPOSALS.md','POCKETPT_STAGE_6E_6_INSTRUCTIONS.txt'):
        add('reports/'+n,(ROOT/'docs'/n).read_bytes())
    prior=ROOT/'.training-evaluation/exports/PocketPT_Stage6E5_Luna_Low_Technical_Review.zip'
    assert sha(prior.read_bytes())=='eb4f620983db240e19544e3e687e027be995861456d201a07b80ac0a750294ea'
    changed='source/experiments/stage6e4/test_accounting.py'
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        for n in z.namelist():
            if n==changed:add('historical-stage6e5/'+n,z.read(n))
            elif n.startswith(('source/','stage6e5/')):add(n,z.read(n))
            elif n!='SHA256SUMS.json':add('historical-stage6e5/'+n,z.read(n))
    add(changed,(ROOT/'experiments/stage6e4/test_accounting.py').read_bytes())
    for f in (ROOT/'experiments/stage6e6').iterdir():
        if f.is_file():add('source/experiments/stage6e6/'+f.name,f.read_bytes())
    for n in ('verify_stage6e6_regressions.py','verify_stage6e6_backend.py','stage6e6_operator.py','export_stage6e6.py','verify_stage6e6_evidence.py','finalize_stage6e6_evidence.py','package_stage6e6.py'):
        add('source/scripts/'+n,(ROOT/'scripts'/n).read_bytes())
    for n,h in m.data['protected_source_sha256'].items():
        b=(ROOT/n).read_bytes();assert sha(b)==h;add('source/'+n,b)
    start=f'''PocketPT Stage6E.6 -- CONTROLLED LUNA MEDIUM / LOW COMPARISON

Read reports in this order:
1. STAGE6E6_LEDGER_REGRESSION_CORRECTION.md: narrow test-only correction,
   original failing source/result, unchanged ledger and adversarial verification.
2. STAGE6E6_MEDIUM_LIVE_RESULTS_2026-12-11.md: actual run, slots, costs,
   latency, reasoning usage, stop outcomes and complete regression results.
3. STAGE6E6_LOW_MEDIUM_COACHING_COMPARISON.md: matched individual programme
   review, AI/Python attribution, finite-search variation and recommendation.
4. STAGE6E6_REVIEW_PROPOSALS.md: prioritised proposals ONLY, not implemented.
5. stage6e6/programmes/ and stage6e5/programmes/: complete prescriptions.

ACTUAL MEDIUM OUTCOME
Status {s['status']}; initial request attempts {s['attempted_requests']};
constructed programmes {s['constructed_programmes']}; awaiting qualitative review
{s['awaiting_qualitative_review']}. Standard usage-derived USD{s['standard_usage_derived_usd']:.9f};
conservative accounted USD{s['conservative_accounted_usd']:.9f}; cap USD0.50.
Invoice not verified. No Low rerun, retry, repair, fallback or paid critique.
Read unsuccessful/interrupted/UNRUN outcomes explicitly; never infer missing passes.

CURRENT EVIDENCE
stage6e6/ holds exact Medium requests/raw responses/compilations/results,
independent validation, contextual findings, solver attempts/gaps, roadmap,
warmups, working sets, reps, RIR, rests, calibration and complete programmes.
slot-outcomes.json and summary.json distinguish actual dispositions.
comparisons.json matches each available Medium programme to its exact Low
counterpart and original authored manual baseline. named-model-effectiveness.json
compares canonical variable bounds, constraints/objectives without new solves.
coaching-observations.json and repeat-comparisons.json retain workload/regions,
order, role/effort/fatigue metadata and repeat evidence, without certification.

NEUTRAL REVIEW
stage6e6/neutral/Cxx/ contains A/B complete JSON/readable Low-Medium comparison
variants, full athlete requirements and BLANK professional reviewer assessments.
Keep stage6e6/neutral-mapping.json separate when distributing blind packets.
Only pairs with actual constructed Medium programmes exist. Review independently;
neither AI reasoning level nor validation pass is professional approval.

HISTORY / SOURCE
stage6e5/ retains exact Low evidence and complete matched manual baseline files.
ledger-regression/ preserves original failed test/source, all actual preflight
regression logs (including harness failures), sealed47-event checkpoint and hashes.
stage6e6/preparation-* and operator-* retain preparation, approval/manifest,
same-day public/key-presence preflight, actual console, timing and evidence checks.
canonical-journal-after.jsonl preserves the completed/stopped new scope append.
Original five events,47-event Low checkpoint, old run states, approvals and held
USD0.309375 reservation remain intact. No old reconciliation or ledger reset.

source/ contains exact pipeline/dependencies, optimiser, workload/catalogue/timing,
independent validators, prompts/schema, frozen adapter/accounting and new test-only
helpers. The old test is separately historical; only its obsolete whole-private-
file expectation was corrected. No live ledger/engine/production modification.
historical-stage6e5/ preserves Low reports and all earlier failed/accounting/replay
evidence, old source and unassessed original reviewer packets. Original archives
are kept and recursively audited, not mislabelled as new Medium results.

INTERPRETATION / SAFE REVIEW
Different programme hashes are not AI superiority. Time-limited feasible results
are not proved optima. No universal new direct-set requirement was added. Discussed
policy proposals are unimplemented and need separate owner scope. Successful
programmes await qualitative/qualified assessment; hypertrophy gate CLOSED.
Do NOT execute historical operator scripts, reset/restore/reuse approval journals,
call APIs or activate anything while reviewing. Approval is single-use and consumed.
No production integration/model replacement, deployment/push/Expo/migration or
strength/endurance work. No credentials,environment files,application DBs or real
users included. SHA256SUMS.json covers all other members; CRC and every checksum
verified. The adjacent .zip.sha256 covers this archive. Public preflight11Dec2026.
'''
    add('START_HERE.txt',start.encode())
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
    hashes={n:sha(b) for n,b in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(hashes,indent=2)+'\n').encode())
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(target) as z:
        assert len(z.namelist())==len(set(z.namelist())) and z.testzip() is None
        assert all(sha(z.read(n))==h for n,h in hashes.items())
    digest=sha(target.read_bytes());target.with_suffix('.zip.sha256').write_text(digest+'  '+target.name+'\n',encoding='utf-8',newline='\n')
    receipt={'archive':str(target),'sha256':digest,'bytes':target.stat().st_size,'members':len(entries),'hashed_payload_members':len(hashes),
             'recursive_members_audited':checked,'crc_sha256_verified':True,'frozen_source_verified':True,'credentials_environment_db_excluded':True,
             'new_paid_calls_during_export':0,'gate':'CLOSED'}
    (OUT/'export-integrity.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n')
    history_check(read(OP/'preflight.json'));verify_medium(m);print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
