"""Focused, standalone review export; no provider or application side effects."""
from pathlib import Path
import sys,io,json,tarfile,zipfile,re
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
import stage83_binding as b

FIX=ROOT/'docs/fixtures/stage83'
ZIP=ROOT/'.training-evaluation/exports/PocketPT_Stage8_3_Focused_Coaching_Readiness_Technical_Review.zip'

def run():
    preservation=b.preserve();m=b.Manifest(b.read(b.OUT/'frozen/execution-manifest.json'))
    tests=b.read(b.OUT/'tests/corrected.json');assert tests['tests']==10 and tests['failures']==tests['errors']==tests['skips']==0
    assert b.read(b.OUT/'frozen/approval-UNGRANTED.json')['approved'] is False
    entries={}
    def add(n,data):
        assert n not in entries;entries[n]=data
    hashes={}
    for p in sorted(b.OUT.rglob('*')):
        if p.is_file() and p.name!='execution.lock':
            n=p.relative_to(b.OUT).as_posix();data=p.read_bytes();hashes[n]=b.sha(data);add('stage83/'+n,data)
    retention=FIX/'complete-offline-readiness.tar.gz'
    with tarfile.open(retention,'x:gz') as t:
        for n in hashes:t.add(b.OUT/n,arcname=n,recursive=False)
    with tarfile.open(retention,'r:gz') as t:
        assert len(t.getmembers())==len(hashes)
        assert all(member.isfile() and b.sha(t.extractfile(member).read())==hashes[member.name] for member in t.getmembers())
    b.save(FIX/'evidence-sha256.json',hashes)
    # Complete existing Python pipeline plus the three sealed new scripts.
    for n,h in m.data['source_sha256'].items():
        data=(ROOT/n).read_bytes();assert b.sha(data)==h;add('source/'+n,data)
    add('source/scripts/stage83_package.py',Path(__file__).read_bytes())
    for n in ('backend/training_evidence.json','backend/coaching/disciplines/hypertrophy_evidence.json',
        'backend/coaching/disciplines/hypertrophy_review_rubric.json','docs/POCKETPT_MASTER_SPECIFICATION.txt',
        'docs/POCKETPT_STAGE_8_3_INSTRUCTIONS.txt'):
        add('reference/'+n,(ROOT/n).read_bytes())
    for p in (ROOT/'docs').glob('STAGE83_*.md'):add('reports/'+p.name,p.read_bytes())
    for n in ('STAGE82_LIVE_VERIFICATION.md','STAGE82_COACHING_ASSESSMENT.md','STAGE82_REQUEST_ACCOUNTING.md','STAGE81_READINESS.md'):
        add('historical-reports/'+n,(ROOT/'docs'/n).read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage8.3 -- focused OFFLINE coaching brief refinement
NO paid execution or new model quality evidence. Both gates CLOSED.
Read reports/STAGE83_BRIEF_COMPARISON.md first: exact original/revised instructions.
Then reports/STAGE83_READINESS.md and STAGE83_EXECUTION_AND_SPENDING_PROPOSAL.md.

stage83/frozen/ contains the FINAL manifest, two exact initial requests and an
UNGRANTED approval template. Proposed Stage8.4: Balanced then Lower once, Luna Low,
max4requests, one draft/check/final per profile; USD0.598125/request, USD1.19625/pair,
USD2.3925 combined. No Medium/retry/fallback/extra tool. Output cap25K inclreasoning.
Only request instructions change substantively. Authority, input/catalogue/schema,
ceilings, workload credits, warmup/timing/validators,60preference/72max unchanged.
Neither a minimum time nor forced volume increases are introduced. More sets alone
are not a quality result. No physiological or professional validation claimed.

stage83/original-brief.txt, revised-brief.txt, brief.diff, brief-comparison.json retain
exact text and size/identity measures. stage83/tests/corrected.json has10passes;
initial.json has9passes/1harness error. failed-first-freeze retains initial source,
manifest, ungranted proposal and recorded-fixture evidence. Correction changes only
test expectation of the existing omitted-slot StopIteration and asserts terminal
stop/zero dispatch. Actual final manifest/source hashes differ for that test change;
neither manifest was approved. No runtime policy/adapter correction was made.

stage83/simulated-ledgers/ and recorded-compatibility.json use HISTORICAL Stage8.2
raw responses as offline fixtures. These are NOT new AI generations or proof that
the new brief improves quality. Synthetic test grants have no live authority.
stage83/stage82-reference has complete exact athlete/authority/roadmap comparisons,
four readable baseline draft/final workouts, raw responses and diagnostics for the
two selected profiles. Baseline proposals remain research-only and unaccepted.
historical-reports/ provides corresponding findings and original8.1 readiness.

source/ includes ALL321 frozen Python source files (318unchanged existing +3new
preparation/binding/test scripts), and export tooling. Original module functions/
globals are not patched: narrow private globals bind the same existing code objects.
reference/ retains evidence-policy JSON, authoritative master and this stage brief.
Full older benchmark archives remain unchanged in the owner's repository; hashes
are retained in stage83/baseline.json. This focused package does not duplicate those
large archives. It is a standalone technical REVIEW, not an app installer or a full
historical-checkout executable environment. Do not invoke live code to review it.

Future execution needs separate explicit scope/hash/cap approval, same-day public
preflight and exact source/environment/request/secret-safe key verification. The
frozen date is12Dec2026; any date/source change requires reviewed identity refresh,
never backdating. Do not use the old Stage8.1 CLI or historical grants. Existing
canonical journal is read-only here; only a future authorised new scope may append.
No production, migration, push, deployment, Expo or private-alpha activation.

SHA256SUMS.json covers every other ZIP entry. Payload hashes, ZIP CRC, retained
tar members and credential/path exclusions verified. No .env, keys, databases or
real-user data. All athlete information is explicitly synthetic.
''')
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    for n,data in entries.items():
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n and not re.match(r'^[A-Za-z]:',n),n
        assert not any(part.lower().startswith('.env') for part in n.split('/')),n
        assert n.rsplit('.',1)[-1].lower() not in ('db','sqlite','sqlite3','pem','key'),n
        assert not secret.search(data),n
    sums={n:b.sha(data) for n,data in sorted(entries.items())}
    add('SHA256SUMS.json',(json.dumps(sums,indent=2)+'\n').encode())
    with zipfile.ZipFile(ZIP,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,data in entries.items():z.writestr(n,data)
    with zipfile.ZipFile(ZIP) as z:assert z.testzip() is None and all(b.sha(z.read(n))==h for n,h in sums.items())
    digest=b.sha(ZIP.read_bytes());ZIP.with_suffix('.zip.sha256').write_text(digest+'  '+ZIP.name+'\n',encoding='utf-8')
    b.preserve();m.verify()
    receipt={'archive':str(ZIP),'sha256':digest,'bytes':ZIP.stat().st_size,'members':len(entries),'payload_hashes':len(sums),
        'retained_files':len(hashes),'retention_sha256':b.sha(retention.read_bytes()),'crc_and_complete_sha256_verified':True,
        'source_sha256_count':len(m.data['source_sha256']),'manifest_sha256':m.hash,'preservation':preservation,
        'paid_calls':0,'approval':'UNGRANTED','gates':'CLOSED'}
    b.save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':run()
