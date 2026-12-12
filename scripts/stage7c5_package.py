"""Write-once evidence export; no provider or application mutation."""
from pathlib import Path
import sys,io,json,tarfile,zipfile,gzip,re
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'scripts'),str(ROOT),str(ROOT/'backend')]
from stage7c5_review import OUT,preserve,MANIFEST
from experiments.stage7c4.evidence import read,save,sha,OUT as READY
from experiments.stage7c4.manifest import Manifest
from experiments.stage7c4.ledger import Ledger

FIX=ROOT/'docs/fixtures/stage7c5'
ZIP=ROOT/'.training-evaluation/exports/PocketPT_Stage7C5_Low_Tool_Assisted_Coaching_Technical_Review.zip'

def run():
    preserve();assert Manifest(read(READY/'frozen/low-manifest.json')).hash==MANIFEST
    seal=read(OUT/'journal-seal.json');assert sha(Ledger().path.read_bytes())==seal['sha256']
    tests=read(OUT/'tests/final.json');assert tests['tests']==44 and tests['failures']==tests['errors']==tests['skips']==0
    assert len(read(OUT/'proposed-policy/duration-boundaries.json'))==8
    entries={}
    def add(n,b):
        assert n not in entries and not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        entries[n]=b
    old=ZIP.parent/'PocketPT_Stage7C4_Tool_Assisted_Coaching_Readiness_Technical_Review.zip'
    assert sha(old.read_bytes())=='eac5214298e1f41e80b6db6bf3b513231d501f4da49bb5ff859915b5544c7265'
    add('historical/PocketPT_Stage7C4_Technical_Review.zip',old.read_bytes())
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage7c5/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True);archive=FIX/'complete-low-pilot-and-review.tar.gz'
    with tarfile.open(archive,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(archive,'r:gz') as t:assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in (ROOT/'scripts').glob('stage7c5*.py'):add('source/scripts/'+p.name,p.read_bytes())
    for p in (ROOT/'docs').glob('STAGE7C5_*.md'):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_7C_5_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_7C_5_INSTRUCTIONS.txt').read_bytes())
    programmes=[]
    for slot in ('BALANCED','LOWER'):
        for phase in ('ORIGINAL','DRAFT','FINAL','PYTHON_CONTROL'):
            programmes.append((OUT/'review-v2/programmes'/(slot+'-'+phase+'.md')).read_text(encoding='utf-8'))
    add('COMPLETE_PROGRAMMES.txt',('\n\n'+'\n\n'.join(programmes)).encode())
    add('START_HERE.txt',b'''PocketPT Stage7C.5: ACTUAL Low tool-assisted revision benchmark
Four paid requests completed under one consumed exact Low approval; no retries.
Balanced: clarification, no final workout. Lower: rejected, clinical choices unchanged.
No programmes accepted/published/active. Medium ungranted. Public gate CLOSED.
No alpha implementation or activation, production/model/policy change or deployment.

READING ORDER
1 reports/STAGE7C5_LIVE_VERIFICATION.md: actual scope, results, cost and limitations.
2 COMPLETE_PROGRAMMES.txt: complete original/draft/final/A weeks, warmups, sets,
  reps, RIR/rest and reasons. Balanced final is a clarification, never filled in.
3 reports/STAGE7C5_COACHING_AND_ARCHITECTURE.md: whole-week assessment and direction.
4 stage7c5/review-v2/full/: exact synthetic inputs, authority, all prescriptions,
  phase blocks where materialised, complete diagnostics, changes and matched A.
5 stage7c5/canonical-live-journal-snapshot/: complete raw provider bytes, requests,
  arguments/results, fresh final validation, paid approval and durable spending chain.
6 stage7c5/review-v2/request-measurements.json and replay-verification.json: every
  token/cache/reasoning dimension, independent costs, latency and replay checks.
7 reports/STAGE7C5_CONSTRAINTS_AND_PROMPT_PROPOSAL.md and proposed-policy/ JSON:
  mandatory vs preference/context/experiment classification and future duration
  examples. They NEVER change current hard60,53/56 caps or any historical result.
8 reports/STAGE7C5_PRIVATE_ALPHA_SPECIFICATION.md: minimal implementation proposal,
  acceptance gate and rollback. Reviewed import first, paid generation disabled.
9 source/scripts/ and stage7c5/tests/: offline tooling, 44 final passes, all initial
  review/harness/export errors, source snapshots and failed evidence retained.

stage7c5/review/ is the RETAINED PARTIAL failed first offline review, not final.
stage7c5/review-v2/ is the completed canonically verified review.
Neutral packets in review-v2/neutral mask source labels, preserve clinical values
and have BLANK forms. Mapping files are separate. They are not professionally rated.

Historical archive is byte-identical Stage7C4, including prior Stage7C3 live inputs,
programmes, neutral packets and complete generation/validation source dependencies.
Its mock demonstrations and UNGRANTED templates remain historical preparation, NOT
these live outcomes or new spending authority. Do not run old senders/reset ledgers.
The current Low scope is consumed; its unused cap permits no additional request.

Actual standard usage-derived USD0.013685475; conservative accounted USD0.015054024,
not invoices. One check/two requests per profile. No A solution sent to the model.
Two revision profiles do not isolate causal tool benefit or fresh-generation quality.
Proposals/authorial judgements are not qualified-coach or physiological validation.

SHA256SUMS.json covers every other member. CRC/payload/retention hashes and recursive
credential/path exclusions verified. No API keys, .env files, DBs or real-user data.
''')
    count=0;secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    def audit(n,b):
        nonlocal count
        count+=1;assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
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
    with zipfile.ZipFile(ZIP,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(ZIP) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        assert all(sha(z.read(n))==h for n,h in sums.items())
    digest=sha(ZIP.read_bytes());ZIP.with_suffix('.zip.sha256').write_text(digest+'  '+ZIP.name+'\n',encoding='utf-8')
    preserve();assert sha(Ledger().path.read_bytes())==seal['sha256']
    receipt={'archive':str(ZIP),'sha256':digest,'bytes':ZIP.stat().st_size,'members':len(entries),'payload_hashes':len(sums),
        'crc_and_all_sha256_verified':True,'recursive_members_audited':count,'retained_files':len(hashes),'retention_tar_sha256':sha(archive.read_bytes()),
        'actual_live_requests':4,'extra_requests':0,'accepted_programmes':0,'medium_requests':0,'gate':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':run()
