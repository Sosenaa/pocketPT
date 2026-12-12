"""Standalone Stage8.1 export. No provider execution or production writes."""
from pathlib import Path
import sys,io,json,tarfile,zipfile,gzip,re
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage81.binding import OUT,read,save,sha,preserve
from experiments.stage81.manifest import Manifest
FIX=ROOT/'docs/fixtures/stage81'
ZIP=ROOT/'.training-evaluation/exports/PocketPT_Stage8_1_Final_Live_Readiness_Technical_Review.zip'

def run():
    preserve();test=read(OUT/'tests/initial.json');assert test['failures']==test['errors']==test['skips']==0
    m=Manifest(read(OUT/'frozen/execution-manifest.json'));assert read(OUT/'frozen/approval-UNGRANTED.json')['approved'] is False
    entries={}
    def add(n,b):
        assert n not in entries and not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        entries[n]=b
    old=ZIP.parent/'PocketPT_Stage8_Simplified_Hypertrophy_Benchmark_Review.zip'
    assert sha(old.read_bytes())=='55c1d662a2106913806a3c86e1611a32fcea8d51eaa4fbcc1efa32648fa4aca9'
    add('historical/PocketPT_Stage8_Technical_Review.zip',old.read_bytes());hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage81/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True);archive=FIX/'complete-offline-readiness.tar.gz'
    with tarfile.open(archive,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(archive,'r:gz') as t:assert all(sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in (ROOT/'experiments/stage81').iterdir():
        if p.is_file():add('source/experiments/stage81/'+p.name,p.read_bytes())
    add('source/experiments/stage8/diagnostics.py',(ROOT/'experiments/stage8/diagnostics.py').read_bytes())
    add('source/scripts/stage81_package.py',Path(__file__).read_bytes())
    for p in (ROOT/'docs').glob('STAGE81_*.md'):add('reports/'+p.name,p.read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage8.1 -- FINAL LIVE EXECUTION READINESS, NO PAID EXECUTION
Read reports/STAGE81_READINESS.md and STAGE81_SCOPE.md. No production changes.
Corrected estimated duration is exact seconds/minutes, separate from preferred time.
Unchanged shared structural validator executes with a PRIVATE callback/global view;
integer minutes round up only there, already expanded limits receive NO further20%.
Final exact seconds reject72:01 while complete65--72minute outcomes can pass.
Historical code/evidence and the original athlete context remain unchanged.

Existing Stage7C4 receive/live sender, durable load/append and session guards are
REUSED. Narrow bindings only for fresh callbacks, four-case cardinality and separate
roots/grant identities. No new orchestration or ledger design. The old sender and
journals remain byte-identical. Recorded mock grants NEVER permit live execution.

stage81/frozen/ contains final exact requests/manifest and UNGRANTED template.
stage81/spending-proposal.json: Low only, Balanced/Lower/Side-delt/Beginner once,
max8requests/4checks, USD0.598125request, USD1.19625pair beforefirst, USD4.785total.
Same25,000output cap including reasoning. No Medium/retry/fallback/extra revision.
Final conditional request identity reconstructs from raw first response and exact
bound diagnostic result before dispatch; final assessment always recalculates.

stage81/tests and simulated-ledgers retain actual transport-free checks, raw mock
bytes, arguments/results, reservations, interruptions and exact request evidence.
No live AI quality/remote-schema acceptance or physiological efficacy is claimed.
Duration fixtures and operational synthetic programmes are NOT owner prescriptions.

Future operator: python -B -m experiments.stage81.cli check (no key/client).
Only after NEW explicit owner approval, same-day public preflight and secret-safe
key availability, execute with --approval <reviewed-file> --confirm-paid-execution.
No supplied template is approved. If date/source/environment changes, STOP for a
reviewed identity refresh; never backdate/reset/resume/reuse historical allowances.

The historical ZIP is byte-identical Stage8 including prior source, catalogue,
policies, failures, original inputs/programmes and nested earlier review evidence.
The Stage8 diagnostic pre-correction source and before outcomes are retained in
stage81/baseline.json and before-duration-integration.json. Only that experimental
file was updated; shared production files were not changed. No scoring, minimum
duration, artificial total cap, precise minima, fixed tuples or new optimisation.
Both acceptance gates CLOSED; no activation, push, deployment, migration or Expo.

SHA256SUMS.json covers every other member; CRC/full hashes/retention and recursive
credential/path exclusions checked. No keys, .env files, DBs or real-user data.
''')
    audited=0;secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    def audit(n,b):
        nonlocal audited
        audited+=1;assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        assert not any(x.lower().startswith('.env') for x in n.split('/')),n
        assert n.rsplit('.',1)[-1].lower() not in ('db','sqlite','sqlite3','pem','key'),n
        if n.endswith('.zip'):
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                assert z.testzip() is None
                for name in z.namelist():audit(name,z.read(name))
        elif n.endswith('.tar.gz'):
            with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:
                for member in t.getmembers():assert member.isfile() or member.isdir();audit(member.name,t.extractfile(member).read() if member.isfile() else b'')
        elif n.endswith('.gz'):audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    sums={n:sha(b) for n,b in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(sums,indent=2)+'\n').encode())
    with zipfile.ZipFile(ZIP,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(ZIP) as z:assert z.testzip() is None and all(sha(z.read(n))==h for n,h in sums.items())
    digest=sha(ZIP.read_bytes());ZIP.with_suffix('.zip.sha256').write_text(digest+'  '+ZIP.name+'\n',encoding='utf-8');preserve()
    receipt={'archive':str(ZIP),'sha256':digest,'bytes':ZIP.stat().st_size,'members':len(entries),'payload_hashes':len(sums),'recursive_members_audited':audited,
        'retained_files':len(hashes),'retention_tar_sha256':sha(archive.read_bytes()),'crc_and_complete_sha256_verified':True,'manifest':m.hash,'paid_calls':0,'gates':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':run()
