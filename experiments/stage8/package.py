"""Standalone, write-once technical review export; no paid execution."""
from pathlib import Path
import io,json,tarfile,zipfile,gzip,re
from .policy import ROOT,OUT,read,save,sha,preserve
from .prepare import verify_manifest
FIX=ROOT/'docs/fixtures/stage8-simplified'
TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage8_Simplified_Hypertrophy_Benchmark_Review.zip'

def run():
    preserve();r=read(OUT/'tests/verified.json');assert r['failures']==r['errors']==r['skips']==0
    verify_manifest(read(OUT/'frozen/low-fresh-manifest.json'))
    entries={}
    def add(n,b):
        assert n not in entries and not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        entries[n]=b
    old=TARGET.parent/'PocketPT_Stage7C5_Low_Tool_Assisted_Coaching_Technical_Review.zip'
    assert sha(old.read_bytes())=='71bd246d8b3168d28ac0720aaafcb3a491bf137701e9600566bc1c0b8ecd32fa'
    add('historical/PocketPT_Stage7C5_Technical_Review.zip',old.read_bytes())
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();hashes[n]=sha(p.read_bytes());add('stage8/'+n,p.read_bytes())
    FIX.mkdir(parents=True,exist_ok=True);archive=FIX/'complete-offline-preparation.tar.gz'
    with tarfile.open(archive,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(archive,'r:gz') as t:assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in Path(__file__).parent.iterdir():
        if p.is_file():add('source/experiments/stage8/'+p.name,p.read_bytes())
    for p in (ROOT/'docs').glob('STAGE8_SIMPLIFIED_*.md'):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_8_SIMPLIFIED_BENCHMARK_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_8_SIMPLIFIED_BENCHMARK_INSTRUCTIONS.txt').read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage8: Simplified Hypertrophy Coaching Benchmark PREPARATION ONLY
Read reports/STAGE8_SIMPLIFIED_POLICY_AND_BRIEF.md and READINESS.md first.
No paid calls, Medium, scoring, optimiser, UI change or private-alpha implementation.
Latest simplified benchmark brief supersedes the interrupted earlier Stage8 scope.
No partial alpha code existed to revert. Both acceptance/activation gates CLOSED.

stage8/frozen/ contains FOUR exact fresh Luna Low requests, explicit authorities,
source/environment manifest and UNGRANTED scope proposal. No A/B workout is supplied
in the actual requests. Historical facts are preserved; the owner explicitly applies
NEW preferred-plus20percent duration scenarios here. Historical hard limits and
rejections remain intact. Explicit saved strict/day restrictions still win.

New separate policy removes reference total caps, exact equivalent-set minima,
fixed rep/rest/RIR tuples and routine per-exercise dose envelopes. Existing supported
numeric representation, eligibility, identities, readiness, direct/group review
ceilings and exact maximum duration remain mandatory. The existing20set ceilings
are engineering guardrails, not scientifically certified individual maxima.
No minimum duration, utilisation score or mathematical reward for additional sets.

Authored-mocks are retained A choices explicitly converted ONLY for transport-free
tests, not fresh AI programmes or good coaching claims. Complete readable fixtures,
working values, warmups, ledgers and all two-response/tool exchanges are supplied.
Initial failed tests and root-cause/source evidence remain separate from verified.
Do not compare relaxed numerical pass rates as model capability improvement.

The old paid adapter/ledger is revision-specific. This preparation has NO new live
sender and cannot execute using old grants. Small required next modification:
explicitly bind fresh request/diagnostic/final-assessor callbacks and new manifest
into a separately verified durable scope adapter. Retain old hashes/implementation.
No general orchestration redesign or new ledger is needed. Owner must review the
resulting frozen execution identity and separate cap before any dispatch.
Proposed Low order Balanced, Lower, Side-delt, Beginner; max8requests/4pairedchecks;
unchanged USD0.598125/request, USD1.19625pair beforefirst, USD4.785total capacity.
These are UNGRANTED conservative capacity bounds, not predicted invoice cost.

Historical ZIP is BYTE-IDENTICAL Stage7C5, including full previous source dependencies,
catalogue/policy/validation, original athlete inputs/workouts/AI responses, ledgers
and earlier nested archives. Consumed old approvals never permit another paid run.
No production source was edited; only new unregistered experiment/docs/evidence.

All neutral/professional reviews remain pending. No synthetic fixture or automated
test demonstrates physiological effectiveness. Future evaluation must retain full
weeks and compare selection, dosage, regional stimulus, productive time, sequencing,
fatigue and practical execution qualitatively, not through scores or pass counts.

SHA256SUMS.json covers every other member. CRC/full hashes, retention hashes and
recursive path/credential exclusions verified. No API keys, .env files, DBs or
real-user information. Re-execution is write-once: do not reset or overwrite evidence.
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
    with zipfile.ZipFile(TARGET,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(TARGET) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        assert all(sha(z.read(n))==h for n,h in sums.items())
    digest=sha(TARGET.read_bytes());TARGET.with_suffix('.zip.sha256').write_text(digest+'  '+TARGET.name+'\n',encoding='utf-8');preserve()
    receipt={'archive':str(TARGET),'sha256':digest,'bytes':TARGET.stat().st_size,'members':len(entries),'payload_hashes':len(sums),'recursive_members_audited':count,
        'retained_files':len(hashes),'retention_tar_sha256':sha(archive.read_bytes()),'crc_and_complete_hashes_verified':True,'paid_calls':0,'gates':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':run()
