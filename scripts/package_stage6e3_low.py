"""Standalone read-only evidence packaging; no SDK, execution or reconciliation."""
from pathlib import Path
import gzip,hashlib,io,json,re,sys,tarfile,zipfile
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e2.manifest import Manifest,implementation
OUT=ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11'
def sha(b):return hashlib.sha256(b).hexdigest()

def main():
    s=json.loads((OUT/'summary.json').read_text());m=Manifest(json.loads((ROOT/'docs/fixtures/stage6e2/low-manifest.json').read_text()));assert implementation()==s['implementation_sha256']
    ledger=ROOT/'.training-evaluation/stage6e2-luna-live-ledger/ledger.jsonl';assert sha(ledger.read_bytes())==s['ledger_sha256']
    target=ROOT/'.training-evaluation/exports/PocketPT_Stage6E3_Luna_Low_Live_Review.zip';assert not target.exists();entries={}
    def add(name,data):
        assert not name.startswith('/') and '..' not in Path(name).parts
        if name in entries:assert entries[name]==data,name
        entries[name]=data
    for p in sorted(OUT.iterdir()):
        if p.is_file():add('live-results/'+p.name,p.read_bytes())
    with tarfile.open(OUT/'complete-live-evidence.tar.gz') as t:
        for item in t.getmembers():
            if item.isfile():add('live-evidence/'+item.name,t.extractfile(item).read())
    for p in (ROOT/'docs').glob('STAGE6E3*.md'):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_6E_3_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_6E_3_INSTRUCTIONS.txt').read_bytes())
    for name in ('preflight_stage6e3_low.py','run_stage6e3_low.py','audit_stage6e3_low.py','package_stage6e3_low.py'):add('source/scripts/'+name,(ROOT/'scripts'/name).read_bytes())
    # Retain the exact prior reviewed implementation/dependencies rather than
    # reconstructing/tuning any engine or producing a post-stop workout.
    prior=ROOT/'.training-evaluation/exports/PocketPT_Stage6E2_Readiness_Review.zip';assert sha(prior.read_bytes())=='998fe911a8f6c85aa84c673e08b169783d55d6e7328994ec51aec2a9b8338968'
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        for n in z.namelist():
            if n.startswith('source/'):add(n,z.read(n))
            elif n.startswith('readiness/'):add('retained-'+n,z.read(n))
            elif n.startswith('reports/'):add('retained-stage6e2/'+n,z.read(n))
        old=z.read('unchanged-dependency-and-history/PocketPT_Stage6E1_Technical_Review.zip');assert sha(old)=='7dd3d3bb0774b879f94c7d39290dea17bea506a07ee32b1d4caac428a160fcd7'
    with zipfile.ZipFile(io.BytesIO(old)) as z:
        assert z.testzip() is None
        for n in z.namelist():
            if n.startswith('source/'):add(n,z.read(n))
            elif n.startswith('stage6e1-evidence/'):add('source/docs/fixtures/stage6e1/'+n.split('/',1)[1],z.read(n))
    for n,h in m.data['protected_source_sha256'].items():
        b=(ROOT/n).read_bytes();assert sha(b)==h;add('source/'+n,b)
    neutral=ROOT/'docs/fixtures/stage6c2/neutral-reviewer-packets.tar.gz';add('original-neutral-packets/original-twelve.tar.gz',neutral.read_bytes())
    with tarfile.open(neutral) as t:
        for item in t.getmembers():
            if item.isfile():add('original-neutral-packets/expanded/'+item.name,t.extractfile(item).read())
    for name in ('stage6e2-backend-tests.log','stage6e2-tests-release.log'):add('retained-readiness/test-logs/'+name,(ROOT/'.training-evaluation'/name).read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage6E.3 REAL Luna Low pilot - STOPPED, 11 December2026

One BALANCED-r1 API request completed on gpt-6-luna, low reasoning, then the frozen
accounting guard rejected nonzero30-minute cache-write TTL details. Seven UNRUN.
NO live programme, retry, repair, continuation, model fallback or Medium execution.
No implementation changes. Gate CLOSED; all qualitative review remains pending.

Read reports/STAGE6E3_LUNA_LOW_LIVE_RESULTS_2026-12-11.md, then the comparison.
live-results/ includes full slot outcomes, actual token metadata, exact athlete,
original strategy text/raw response, baseline comparison and blank neutral packet.
live-evidence/ expands exact request/response, consumed approval, five-event journal,
fresh preflight and actual operator scripts/markers. These are EVIDENCE ONLY.
Do not run historical operator scripts, edit/reset a ledger or reuse approval.

Usage3649 input:3646 writes at30m,0cached,3ordinary;194output includes0reasoning.
Post-stop standard-rate arithmetic is USD0.00055305, NOT ledger reconciliation or
invoice. The frozen ledger still holds USD0.309375 reservation against USD0.50 cap.
Its approval is consumed/stopped. No unused allowance authorises another run.

post-stop-offline-audit.json is pure validation/compiler replay of ORIGINAL text,
with SDK/network/database/constructor blocked. It is NOT a live first-pass result,
repair, renewed execution or accepted programme. No numerical solve followed stop.
Readable old programmes are marked RETAINED OFFLINE / NOT LIVE. The matching
authored upper-first control is not substituted for a Luna-generated prescription.
Repeated-generation quality and Medium comparison were never tested.

source/ is the exact frozen pipeline plus local static dependency/evidence closure,
new evidence-only operator/export scripts and the original211 protected files.
retained-readiness/ holds original low/medium UNGRANTED templates/manifests, prior
offline evidence and actual368/218 logs; those logs predate this unchanged live run.
Separate consumed approval is in live-evidence/. New strategy-only neutral reviewer
packet is unassessed; keep mapping separate. Original12 packets remain unchanged.

The accounting compatibility gap needs separate review; no fix is included here.
Defer Medium and any further paid run pending owner review and new authorisation.
No production replacement, push, deployment, DB migration, Expo or new sports.

SHA256SUMS.json covers every other archive member. CRC, per-member SHA256 and nested
credential/env/database exclusions verified; adjacent hash covers the ZIP. No keys,
credentials, environment files, application DBs or real-user information included.
No professional certification or physical effectiveness is claimed.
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
    receipt={'archive':str(target),'sha256':sha(target.read_bytes()),'bytes':target.stat().st_size,'members':len(entries),'recursive_entries_audited':checked,'crc_sha256_verified':True,'additional_provider_calls':0,'post_stop_optimisations':0};(OUT/'export-integrity.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n')
    assert sha(ledger.read_bytes())==s['ledger_sha256'] and implementation()==s['implementation_sha256'];print(target);print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
