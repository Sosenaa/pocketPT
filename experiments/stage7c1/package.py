"""Standalone evidence export; no provider, construction or application access."""
from .evidence import ROOT,OUT,read,save,sha,verify
import io,json,gzip,re,tarfile,zipfile
FIX=ROOT/'docs/fixtures/stage7c1'
TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage7C1_AI_Led_Prescription_Benchmark_Technical_Review.zip'
PRIOR='750d1114eb1f456a0ef274bd10f8b403848476e7275f34383726fce7715d2fcc'
def run():
    verify();tests=read(OUT/'tests/final.json');assert tests['tests']==336 and tests['failures']==tests['errors']==0
    assert len(list((OUT/'revision-slots-final').glob('*.json')))==8
    entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    prior=TARGET.parent/'PocketPT_Stage7C_Qualitative_Coaching_Technical_Review.zip';assert sha(prior.read_bytes())==PRIOR
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        assert all(sha(z.read(n))==h for n,h in json.loads(z.read('SHA256SUMS.json')).items())
        for n in z.namelist():add('historical-stage7c/'+n if n in ('START_HERE.txt','SHA256SUMS.json') else n,z.read(n))
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage7c1/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True);archive=FIX/'complete-offline-evidence.tar.gz'
    with tarfile.open(archive,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(archive,'r:gz') as t:
        assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in sorted((ROOT/'experiments/stage7c1').iterdir()):
        if p.is_file():add('source/experiments/stage7c1/'+p.name,p.read_bytes())
    for p in sorted((ROOT/'docs').glob('STAGE7C1_*.md')):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_7C_1_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_7C_1_INSTRUCTIONS.txt').read_bytes())
    for n in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md'):add('stage7c1-context/'+n,(ROOT/n).read_bytes())
    start='''PocketPT Stage7C.1 -- AI-led prescription benchmark
12 December 2026. OFFLINE ONLY. Hypertrophy acceptance CLOSED.

FIFTEEN DELIVERABLES / READING ORDER
1 reports/STAGE7C1_ARCHITECTURES_AND_VALIDATION_AUDIT.md: architecture-neutral
 A existing hybrid, B complete prescription, C exact B initial +one revision.
2 Same audit: mandatory/constructor/contextual/uncertain requirements, exact local
 differences, actual-order preparation checks, matched vs proposed expanded domain.
3 source/experiments/stage7c1/prescription.py: closed versioned concise wire.
4 independent.py: preserved shared validation + independent actual-order arithmetic;
 no silent solver, sort, exercise replacement or working-dose repair for B/C.
5 authority.py + stage7c1/cohort.json/reference-audit.json: frozen original inputs,
 catalogue/phase/workload/time/evidence authority and before-reference minima.
6 protocol.py: exact-initial feedback, request/response-bound one revision only;
 ordinary candidate failure vs terminal provider/integrity/accounting failure.
7 stage7c1/A/,B-final/,C-final/ + review/programmes/: COMPLETE controls/authored
 proposals/revisions/rejections; no live AI or professional quality claim.
8 stage7c1/tests/final.json:336 actual passes; adversaries/ retains raw rejections.
9 cohort.json: four ORIGINAL6E profiles;141 independently valid before records,
 not141 distinct clinical programmes. Fresh A also enters v2 minimum (unchanged).
10 pilot/initial-low-frozen.json and initial-medium-frozen.json: exact requests,
 source/environment/cohort/preflight hashes; approved FALSE.
11 pilot/complete-measurements.json + reports/STAGE7C1_LIVE_READINESS_AND_REVIEW_PROTOCOL.md:
 request bytes, authored response sizes,25000 output/reasoning, strict reservations.
12 pilot/revision-template.json: SEPARATE conditional revision scope, not dispatchable
 until real initial hashes/feedback exist. Proposed initialUSD5 and separate
 optional revisionUSD5 are UNGRANTED. No currentUSD10 authority or live sender.
13 Same protocol + review/blind-final/F01..F04: four fixture-pair demonstrations,
 blank human fields; no winner, no-clear/all-unsuitable allowed. Keep model mapping
 and blinding audit SEPARATE. Original7 prioritised packets byte-identical under
 review/retained-seven/. Clinical weeks untouched by nonclinical source masking.
14 All reports: remaining blockers/limits; expanded numbers are proposal only;
 no physiological certainty, model superiority, qualified review or real outcomes.
15 This ZIP, SHA256SUMS.json and adjacent .zip.sha256; verified CRC/payload hashes.

IMPORTANT EVIDENCE DISTINCTIONS
stage7c1/ is CURRENT stage evidence. Historical Stage6-7C source/data/reports remain
intact; their old START_HERE and manifests are historical, not current authority.
No architecture is presumed best. Four fresh A controls reuse original bounded
Low strategies, aligned catalogue/options and existing optimiser. B examples are
AUTHORED fixtures derived from A with first-two exercise swaps, NOT independent AI
programme generation. C valid-initial outcome is B alias, not another programme.
Separate missing-day and duplicate-accounting B initials each receive at most one
C revision. Correction success/failed correction are transport demonstrations,
not live first-pass rates. A/B workload/time happen to match in these fixtures.

FAILED / INTERMEDIATE PROTOCOLS RETAINED
B/,C/,B-v2/,C-v2/ are intermediate prototypes. Their caller-label revision key
allowed alias reuse; investigation/source snapshots prove the defect. Do not
count those as valid one-revision benchmark results. Final B-final/C-final and
revision-slots-final bind authority +original request configuration +exact B
response, reject recursion/effort changes, and preserve eight DISTINCT rejected
initials. Earlier driver reused an invalid initial for both success/failure
examples; final examples have separately retained B inputs carried exactly to C.

Original54-test error on persisted option tuple/JSON-array equality remains in
tests/initial.json. Canonical FULL JSON fingerprint comparison fixes lossless
replay without dropping any identity value; altered data still fail. Actual A
generation source is retained in source-as-constructed/ with manifest hashes.
post-construction-changes.json records bounded later guards/protocol changes;
no A rerun, shared validator edit or objective tuning was used to hide failures.

SPENDING / SAFETY / INTEGRITY
No paid calls, SDK/key lookup, production access, live sender, migration, push,
deploy/Expo, new sport or automatic acceptance/publication. Stage7CUSD1.25
qualitative pilot is deferred/ungranted, not borrowed for this benchmark.
New accounting supports explicitly reviewed30m/12h dimensions in ISOLATED code;
old operating accounting and journals unchanged. Simulation records are labelled
transport_free_test, never real authorisation/billing. Future live execution needs
new explicit owner operation/effort/cap/slot/source/request/environment approval,
same-day public preflight and separately reviewed live sender/ledger integration.

Do not execute old live senders, reuse grants, reset slots/journals, erase failures,
change system time, rerun occupied write-once operators or activate experimental
plans. This is review material, not an installable app or production endpoint.
SHA256SUMS.json covers every other current ZIP entry. CRC, duplicate paths, all
payload hashes, retention tar and recursive secret/path exclusions verified.
Credentials, keys, .env files, DBs and real-user records excluded. Exact synthetic
lineage and inherited archive hashes bind prior material. Public API docs are
referenced/paraphrased, not copied in full. All scientific/clinical gates remain.
'''
    add('START_HERE.txt',start.encode())
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----');checked=0
    def audit(n,b):
        nonlocal checked
        checked+=1;parts=n.split('/')
        assert not n.startswith('/') and '..' not in parts and '\\' not in n,n
        assert not any(p.lower().startswith('.env') for p in parts),n
        assert n.rsplit('.',1)[-1].lower() not in ('db','sqlite','sqlite3','key','pem'),n
        if n.endswith('.gz'):
            try:
                with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:
                    for m in t.getmembers():
                        assert not m.issym() and not m.islnk()
                        if m.isfile():audit(n+'!/'+m.name,t.extractfile(m).read())
            except tarfile.ReadError:audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    sums={n:sha(b) for n,b in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(sums,indent=2)+'\n').encode())
    with zipfile.ZipFile(TARGET,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(TARGET) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        assert set(sums)==set(z.namelist())-{'SHA256SUMS.json'}
        assert all(sha(z.read(n))==h for n,h in sums.items())
    digest=sha(TARGET.read_bytes());TARGET.with_suffix('.zip.sha256').write_text(digest+'  '+TARGET.name+'\n',encoding='utf-8')
    verify();receipt={'archive':str(TARGET),'sha256':digest,'bytes':TARGET.stat().st_size,'members':len(entries),'hashed_payloads':len(sums),
        'recursive_members_audited':checked,'crc_and_all_sha256_verified':True,'prior_stage7c_archive_sha256':PRIOR,
        'retention_tar_sha256':sha(archive.read_bytes()),'retention_files':len(hashes),'paid_calls':0,'gate':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))
if __name__=='__main__':run()
