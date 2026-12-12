"""Complete offline review archive; exact source, programmes and retained failures."""
import gzip,io,json,re,tarfile,zipfile
from .evidence import ROOT,OUT,read,save,sha,verify
FIX=ROOT/'docs/fixtures/stage7b'
TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage7B_Contextual_Hypertrophy_Review.zip'
PREVIOUS='2f87b3e2e8d3e591c69f09074d45e42a622540b4b68fe3667eb1e1d1eb9ab6aa'

def main():
    verify();assert not TARGET.exists(),'Write-once archive'
    summary=read(OUT/'review/summary.json');assert summary['first_outcomes']==225 and summary['repeats']==9
    corrections=read(OUT/'cap-reference-correction/summary.json');assert len(corrections['outcomes'])==6
    for n,h in read(OUT/'cap-reference-correction/manifest.json')['source_sha256'].items():
        assert sha((OUT/'cap-reference-correction/source-as-run'/n).read_bytes())==h,n
    entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    prior=TARGET.parent/'PocketPT_Stage7A_Hypertrophy_Coaching_Quality_Review.zip'
    assert sha(prior.read_bytes())==PREVIOUS
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        assert all(sha(z.read(n))==h for n,h in json.loads(z.read('SHA256SUMS.json')).items())
        for n in z.namelist():add('historical-stage7a/'+n if n in ('START_HERE.txt','SHA256SUMS.json') else n,z.read(n))
    # All actual inputs, outputs, failed attempts, tests and analysis stay readable
    # directly inside the ZIP. The Git retention archive is an additional exact copy.
    evidence_hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();add('stage7b/'+n,b);evidence_hashes[n]=sha(b)
    FIX.mkdir(parents=True,exist_ok=True)
    bundle=FIX/'evaluation-evidence.tar.gz';assert not bundle.exists()
    with tarfile.open(bundle,'x:gz') as t:
        for n in evidence_hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(bundle,'r:gz') as t:
        for m in t.getmembers():
            assert m.isfile() and sha(t.extractfile(m).read())==evidence_hashes[m.name]
    save(FIX/'evidence-sha256.json',evidence_hashes)
    for p in sorted((ROOT/'docs').glob('STAGE7B_*.md')):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_7B_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_7B_INSTRUCTIONS.txt').read_bytes())
    for p in sorted((ROOT/'experiments/stage7b').iterdir()):
        if p.is_file():add('source/experiments/stage7b/'+p.name,p.read_bytes())
    for n in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md'):
        add('stage7b-context/'+n,(ROOT/n).read_bytes())
    add('stage7b-context/evidence-sha256.json',(FIX/'evidence-sha256.json').read_bytes())
    start='''PocketPT Stage7B -- CATALOGUE SEMANTICS AND CONTEXTUAL HYPERTROPHY COVERAGE
12 December 2026. Bounded offline specialist experiment. Acceptance gate CLOSED.

READ IN ORDER
1 reports/STAGE7B_FINDINGS_AND_NEXT_SCOPE.md -- actual outcomes, programme-level
  trade-offs and remaining limitations; no metric-only coaching acceptance.
2 reports/STAGE7B_ARCHITECTURE_AND_SEMANTICS.md -- versioned CAT01/CAT02,
  canonical/materialiser incompatibilities and downstream effects.
3 reports/STAGE7B_COVERAGE_CONTRACT.md -- intent,600 soft weight, matched volume
  cap, contextual deferrals, omission uncertainty and exact ordered preparation.
4 reports/STAGE7B_EVALUATION_PROTOCOL.md -- exact controls/cohort/resource regime.
5 reports/STAGE7B_VERIFICATION.md -- actual tests, failures and preservation.
6 reports/STAGE7B_QUALIFIED_REVIEW_GUIDE.md -- six-class independent review.

FOURTEEN REQUESTED DELIVERABLES
1 Versioned catalogue corrections: source/experiments/stage7b/catalogue.py.
2 Metadata/consumer differences: stage7b/review/metadata-and-consumers.json.
3 Candidate investigation: every run's candidate_reduction + review/comparisons.json.
4 Contextual intent: coverage contract + coverage.py + review observations.
5 Coverage-aware construction: engine.py, exact objective/cap and named models.
6 Narrow order/preparation: engine.py, full typed sets/timing in every outcome.
7 Historical/unseen comparisons: manifest.json, runs/, comparisons.json.
8 Full readable programmes: stage7b/review/programmes/; original historical full
  inputs/strategies/prescriptions also remain in stage6e5/,stage6e6/ and stage7a/.
9 Independent validation/regressions: every result + actual regression logs.
10 Variability/count/runtime: review/performance.json, repeat-comparisons.json,
  named model fingerprints/diffs and raw attempts/gaps; optima not assumed.
11 Omissions/concerns: all review/*-observations.json + findings report.
12 Neutral qualified packets: stage7b/review/neutral/Pxx/; blank professional fields.
13 Next focused scope: findings report; proposal only, no further authority.
14 This standalone ZIP with verified SHA256SUMS.json and adjacent .zip.sha256.

EXACT INPUTS / COMPLETE OUTCOMES
Manifest frozen BEFORE solving:45 contexts x5 configurations +9 selected repeats.
A frozen engine;B local semantics/compatibility quarantine;C targeted candidates;
D soft coverage + matched total-working-set cap;E narrow ordered preparation.
Fresh6s/1000nodes per case; original12s live evidence retained separately.
No AI strategies regenerated. Original sixteen live strategies, five manual
controls, sixteen Stage7A contexts and eight new authored synthetic cases retained.
All failed/infeasible/search-limited/clarification/hold/dependency outcomes remain.
No automatic retry, repair, target relaxation, arbitrary volume addition or acceptance.

SEPARATE CORRECTION / DO NOT SUBSTITUTE FOR FIRST-PASS RESULTS
cap-reference-correction/ records a predeclared follow-up after discovering that
v1 used fresh A/C caps without always including a lower original before total.
The v2 rule takes the minimum of ALL valid references. Six affected D/E results
pass within57/55/65sets; all original225 outcomes and9 repeats remain untouched.
That directory includes exact inputs/source-as-run snapshot/model/validator data,
full readable programmes, neutral before/after packets and correction review.
210 valid numerical outcomes are retained in total, not210 distinct athletes.
V1 remains a frozen study artifact; use the v2 reference contract in any future
separately approved experiment. No objective/target/validator tuning occurred.

Full exact raw/materialised prescriptions include week/day schedules, exercise
identities, order, warmups, working sets, reps, RIR, rest, load calibration, group
and regional ledgers, selected purposes, days, calculated duration, independent
and contextual findings and solver status/gap/runtime. Software credits are not
measured biological stimulus. Region/parent totals must not be summed.

COMPATIBILITY / REVIEW CAUTIONS
Corrected close-grip compound roles are rejected by the unchanged materialiser;
that path stays quarantined, never projected into old isolation roles. Seated
curls normally stay blocked by first-stage candidate policy; real authored
preference/familiarity can make them compatible. No preference is invented.
Incline preservation is optional, not a mandatory movement list. No new hard
regional minima, physiological credit weights, numeric-domain, AI schema/prompt,
progression or shared catalogue/validator changes.

Neutral X/Y mappings are SEPARATE in review/neutral-mapping-SEPARATE.json; do not
send mapping or engineering judgments to a reviewer intended to work independently.
Exact focus/wording may reveal construction origins, so perfect blinding is not
claimed. Qualified fields are unfilled; no professional assessment/credentials
or physiological effectiveness is fabricated. Keep genuine disagreements.

SOURCE / FAILED EVIDENCE / SAFE USE
source/ contains the exact frozen pipeline/dependencies and new isolated tools.
stage7b/baseline.json binds1375 original tracked files + two journals; unchanged.
unit-first.log and test-first.py retain initial two test-fixture assertion failures;
prototype-regressions-first.log retains the current-date265-test run with1failure
and42errors caused by frozen11December preflight fixtures. A TEST-ONLY historical
clock preserves265 original assertions, while separate12December tests confirm
that stale mini/Luna approvals are rejected before consumption/reservation.
The helper cannot target operating journals; no clock/guard/source/journal change
is applied to production. Temporal-helper fixture root/ID failures and source
versions are retained. The final clean logs distinguish historical compatibility,
current-date guards and current Stage7B evidence. All other actual failures
and original Stage6/7A evidence remain, not relabelled as new passes.
Git evidence tar and manifest are a separate exact retention copy; raw outcomes
are directly readable here, no tar extraction required to inspect programmes.

DO NOT execute historical live senders, reuse approvals, call APIs, activate any
programme, migrate databases or deploy while reviewing. No paid calls, model or
production changes, branch pushes, Expo or new disciplines. Luna Low remains only
provisional development preference. Gate CLOSED. Application/qualified acceptance
and any further implementation require appropriate separate owner authorisation.

INTEGRITY
SHA256SUMS.json covers EVERY other current ZIP member. Historical manifests under
historical-stage7a/ and earlier directories are old-package evidence only.
CRC and all current payload hashes are verified; adjacent .zip.sha256 binds bytes.
Post-export receipt is excluded from its own payload to avoid circular hashing.
Credentials,environment files,DBs and real athlete data excluded using path/secret
checks plus known synthetic input lineage; no general privacy guarantee implied.
'''
    add('START_HERE.txt',start.encode())
    checked=0;secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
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
        assert all(sha(z.read(n))==h for n,h in sums.items())
    digest=sha(TARGET.read_bytes());TARGET.with_suffix('.zip.sha256').write_text(digest+'  '+TARGET.name+'\n',encoding='utf-8')
    verify();receipt={'archive':str(TARGET),'sha256':digest,'bytes':TARGET.stat().st_size,'members':len(entries),'hashed_payloads':len(sums),
        'recursive_members_audited':checked,'crc_and_sha256_verified':True,'original_source_and_journals_unchanged':True,
        'evidence_tar_sha256':sha(bundle.read_bytes()),'evidence_tar_files':len(evidence_hashes),'paid_calls':0,'gate':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
