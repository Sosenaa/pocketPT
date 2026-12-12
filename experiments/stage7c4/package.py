"""Verified standalone export of offline preparation only."""
from .evidence import ROOT,OUT,read,save,sha,verify
from .manifest import Manifest
import io,json,re,tarfile,zipfile,gzip
FIX=ROOT/'docs/fixtures/stage7c4'
TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage7C4_Tool_Assisted_Coaching_Readiness_Technical_Review.zip'

def run():
    verify();r=read(OUT/'tests/final.json');assert r['failures']==r['errors']==r['skips']==0
    for e in ('low','medium'):Manifest(read(OUT/'frozen'/(e+'-manifest.json')))
    entries={}
    def add(n,b):
        assert n not in entries and not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        entries[n]=b
    previous=TARGET.parent/'PocketPT_Stage7C3_Live_AI_Led_Prescription_Benchmark_Technical_Review.zip'
    assert sha(previous.read_bytes())=='a8b3a91bc1f137977e9898a0940a98d68db893e0d2874434aa89beaf652b2b93'
    add('historical/PocketPT_Stage7C3_Technical_Review.zip',previous.read_bytes())
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage7c4/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True);archive=FIX/'complete-offline-readiness.tar.gz'
    with tarfile.open(archive,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(archive,'r:gz') as t:assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in Path(__file__).parent.iterdir():
        if p.is_file():add('source/experiments/stage7c4/'+p.name,p.read_bytes())
    for p in (ROOT/'docs').glob('STAGE7C4_*.md'):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_7C_4_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_7C_4_INSTRUCTIONS.txt').read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage7C.4 -- OFFLINE tool-assisted revision readiness
No paid requests. No private alpha activation. Hypertrophy gate CLOSED.
Read reports/STAGE7C4_READINESS.md, tool/interface contract, spending proposal and
PRIVATE_ALPHA_GAPS. source/ contains the isolated adapter, strict schemas, trusted
authority, paired durable ledger and tests. stage7c4/frozen/ contains exact proposed
first requests, manifests and UNGRANTED approval templates. Second request content
is conditionally bound to the exact real tool call/result and complete returned
reasoning items; it cannot be invented in advance. No live approvals or key lookup.

Four original Stage7C3 REJECTED B initials only: Balanced/Lower Low and Medium.
No valid Regional or clarification case added. Original source/raw hashes unchanged.
One diagnostic function call plus one final response, maximum2paid requests/attempt.
No parallel tools, retries, recursive revisions, hidden repairs or optimiser.
Check results do not accept a programme; final choices are revalidated independently.
Incomplete screening permits research drafts only and blocks alpha activation.

Spending proposal: full USD0.598125/request and USD1.19625/pair before dispatch.
Guarantee all4pairs: USD2.3925Low +USD2.3925Medium =USD4.785combined, UNGRANTED.
USD1.50target cannot guarantee complete interactions. Do not lower reservations
or reuse residual/historical caps. No payment, deployment, migration, push or Expo.

stage7c4/demonstrations/ are AUTHORED MOCKS, not real AI tool usage or coaching
effectiveness. Successful final fixtures use retained A controls and are not
supplied in proposed live requests. One fixture changes a favourable draft to an
invalid final, proving fresh final checks. All original bad inputs remain intact.
Test failures/repairs, logs and simulated journals are retained. Production DB
blocked; a narrowly validated disposable tracking DB is permitted only by the
backend regression runner. No real-user records or application data exported.

Neutral reviewer material and complete original live programmes/dependencies are
in the BYTE-IDENTICAL historical Stage7C3 archive. No historical approval is valid
here. Do not execute old senders/reset ledgers/rerun occupied write-once operators.
Review proposed new identities/caps before any separately authorised live run.
Actual Linux hosting and physical owner-alpha journey are not demonstrated.

SHA256SUMS.json covers every other entry; CRC, payload/retention hashes and recursive
credential/path exclusions are verified. No keys, .env files, DBs or real-user data.
''')
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----');audited=0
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
                for m in t.getmembers():assert m.isfile() or m.isdir();audit(m.name,t.extractfile(m).read() if m.isfile() else b'')
        elif n.endswith('.gz'):audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    sums={n:sha(b) for n,b in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(sums,indent=2)+'\n').encode())
    with zipfile.ZipFile(TARGET,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(TARGET) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        assert all(sha(z.read(n))==h for n,h in sums.items())
    digest=sha(TARGET.read_bytes());TARGET.with_suffix('.zip.sha256').write_text(digest+'  '+TARGET.name+'\n',encoding='utf-8');verify()
    receipt={'archive':str(TARGET),'sha256':digest,'bytes':TARGET.stat().st_size,'members':len(entries),'payload_hashes':len(sums),
             'crc_and_all_sha256_verified':True,'recursive_members_audited':audited,'retained_files':len(hashes),
             'retention_tar_sha256':sha(archive.read_bytes()),'paid_calls':0,'gate':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

from pathlib import Path
if __name__=='__main__':run()
