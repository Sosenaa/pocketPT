"""Standalone Stage6E4 review ZIP; evidence/source only, no execution."""
from pathlib import Path
import gzip,hashlib,io,json,sys,tarfile,zipfile,re
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e2.manifest import Manifest,implementation
OUT=ROOT/'docs/fixtures/stage6e4'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    summary=json.loads((OUT/'summary.json').read_text());m=Manifest(json.loads((OUT/'low-manifest.json').read_text()));assert implementation()==summary['implementation_sha256']
    before=json.loads((OUT/'historical-before-proof.json').read_text())
    for n,h in before['journals'].items():assert sha((ROOT/n).read_bytes())==h
    target=ROOT/'.training-evaluation/exports/PocketPT_Stage6E4_Technical_Review.zip';assert not target.exists();entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in Path(n).parts
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    for p in OUT.iterdir():
        if p.is_file() and p.name!='export-integrity.json':add('stage6e4/'+p.name,p.read_bytes())
    for p in (ROOT/'docs').glob('STAGE6E4*.md'):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_6E_4_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_6E_4_INSTRUCTIONS.txt').read_bytes())
    prior=ROOT/'.training-evaluation/exports/PocketPT_Stage6E3_Luna_Low_Live_Review.zip';assert sha(prior.read_bytes())=='0ddc21d73a1aa38ca0189cd09a53f302fc1be8baad28f61f26a38ad24c1cdaf0'
    changed={'source/experiments/stage6e2/config.py','source/experiments/stage6e2/test_readiness.py'}
    with zipfile.ZipFile(prior) as z:
        for n in z.namelist():
            if n.startswith('source/'):
                if n in changed:add('historical-stage6e3/'+n,z.read(n))
                else:add(n,z.read(n))
            elif n.startswith('live-results/'):add('historical-stage6e3/'+n,z.read(n));add('source/docs/fixtures/stage6e3-low-live-2026-12-11/'+n.split('/',1)[1],z.read(n))
            elif n.startswith(('live-evidence/','reports/','original-neutral-packets/')):add('historical-stage6e3/'+n,z.read(n))
    for n in changed:add(n,(ROOT/n.removeprefix('source/')).read_bytes())
    for p in (ROOT/'experiments/stage6e4').iterdir():
        if p.is_file():add('source/experiments/stage6e4/'+p.name,p.read_bytes())
    for n in ('verify_stage6e4_regressions.py','prepare_stage6e4_low.py','export_stage6e4.py','package_stage6e4.py'):add('source/scripts/'+n,(ROOT/'scripts'/n).read_bytes())
    with tarfile.open(OUT/'complete-offline-evidence.tar.gz') as t:
        for item in t.getmembers():
            if item.isfile():add('expanded-offline-evidence/'+item.name,t.extractfile(item).read())
    add('START_HERE.txt',b'''PocketPT Stage6E.4 ACCOUNTING CORRECTION + RECORDED REPLAY, OFFLINE ONLY
Read reports/STAGE6E4_ACCOUNTING_CORRECTION.md, REPLAY_AND_PROGRAMME_REVIEW and
VERIFICATION_AND_NEXT_LOW_PROPOSAL.md, then stage6e4/fresh-programme.md.

The original genuine Luna response was replayed byte-for-byte through corrected
accounting and the recorded adapter. Actual SDK/network/DNS/database access blocked.
One FRESH default C2 construction, no injected baseline, passed independent,
contextual and committed-day checks. Unaccepted/unpublished; qualified review pending.
The fresh prescription equals the old authored upper-first control because the
compiled inputs match; it was independently solved, not substituted.

stage6e4/ contains full current programme, original recorded raw, compiled choices,
independent findings, comparisons, blank neutral packet, original journal proofs,
fresh ungranted Low-only manifest/template and complete evidence tar.
expanded-offline-evidence/ retains the actual recorded transport journal/request/
response, constructor output, all tests and first probe/export failures/sources.
Corrected accounting553050/608355nanoUSD belongs ONLY to disposable offline replay.
Original stopped real journal/approval/reservation309375000nanoUSD are unchanged.

source/ contains corrected config/test fixture plus exact remaining pipeline,
catalogue, workload, timing and validators. historical-stage6e3/ preserves old source,
raw pilot, rejected accounting, consumed approval and original unassessed packets.
Do not execute historical operator scripts or reset/reuse a real journal/approval.
The standalone replay script expects retained local pre-correction proof/journals;
review actual supplied output without restoring or editing operational state.

Only existing config.py and representative test fixture were edited. No provider,
model, prompt, V3 schema, C2 solver objective/budget/validator or production change.
Unknown/inconsistent TTLs and nonzero12h remain rejected. Full response guard passed.
27new+218old prototypes=245pass;368backend pass. First245run had one probe-shape
error (raw=null versus omitted), fixed without changing the actual adapter. First
renderer used legacy RIR location; fixed to typed sets without prescription edits.

Numerical success does NOT establish superior personalisation. No direct side/rear
delts or direct biceps, practical ordering, assistance units and provisional roadmap
remain coaching questions. Luna chose structure only; preferences were left empty.
Read complete workload/calibration/progression and assess independently.

Future Low proposal cap$0.50,8initial slots,25000output, reserve$0.309375 unchanged.
NEW owner approval required. No paid calls made, no Medium scope issued or executed,
no automatic retries/fallback/repairs, no production/push/deployment/DB/new sports.
Gate CLOSED. SHA256SUMS.json and ZIP CRCs verified; adjacent hash covers archive.
Recursive scans exclude keys, credentials, .env, application DBs and real-user data.
''')
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----');checked=0
    def audit(n,b):
        nonlocal checked
        checked+=1;assert not any(p.lower().startswith('.env') for p in Path(n).parts) and Path(n).suffix.lower() not in ('.db','.sqlite','.sqlite3','.pem','.key'),n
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
    with zipfile.ZipFile(target) as z:assert z.testzip() is None and all(sha(z.read(n))==h for n,h in hashes.items())
    target.with_suffix('.zip.sha256').write_text(sha(target.read_bytes())+'  '+target.name+'\n',encoding='utf-8',newline='\n')
    receipt={'archive':str(target),'sha256':sha(target.read_bytes()),'bytes':target.stat().st_size,'members':len(entries),'recursive_entries_audited':checked,'crc_sha256_verified':True,'new_provider_calls':0};(OUT/'export-integrity.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n');print(target);print(json.dumps(receipt,indent=2))
    for n,h in before['journals'].items():assert sha((ROOT/n).read_bytes())==h

if __name__=='__main__':main()
