"""Standalone evidence export; no provider, construction or application access."""
from .evidence import ROOT,OUT,read,save,sha,verify
import io,json,gzip,re,tarfile,zipfile
FIX=ROOT/'docs/fixtures/stage7c'
TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage7C_Qualitative_Coaching_Technical_Review.zip'
PRIOR='d93b46aa2f8ea6443696af149991be460e1a9e1b6b612a7603ec9419d06177e0'
def run():
    verify();tests=read(OUT/'tests/final-corrected.json');assert tests['tests']==265 and tests['failures']==tests['errors']==0
    assert len(list((OUT/'revision-slots').glob('*.json')))==2
    entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    prior=TARGET.parent/'PocketPT_Stage7B2_Catalogue_Contract_Technical_Review.zip';assert sha(prior.read_bytes())==PRIOR
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        assert all(sha(z.read(n))==h for n,h in json.loads(z.read('SHA256SUMS.json')).items())
        for n in z.namelist():add('historical-stage7b2/'+n if n in ('START_HERE.txt','SHA256SUMS.json') else n,z.read(n))
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage7c/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True);archive=FIX/'complete-offline-evidence.tar.gz'
    with tarfile.open(archive,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(archive,'r:gz') as t:
        assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in sorted((ROOT/'experiments/stage7c').iterdir()):
        if p.is_file():add('source/experiments/stage7c/'+p.name,p.read_bytes())
    for p in sorted((ROOT/'docs').glob('STAGE7C_*.md')):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_7C_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_7C_INSTRUCTIONS.txt').read_bytes())
    for n in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md'):add('stage7c-context/'+n,(ROOT/n).read_bytes())
    start='''PocketPT Stage7C -- Qualitative Coaching Intelligence and Bounded Revision
12 December 2026. OFFLINE / AUTHORED / MOCK ONLY. Acceptance gate CLOSED.

READING ORDER / FOURTEEN DELIVERABLES
1 reports/STAGE7C_VERIFICATION_AND_RESULTS.md: actual results, failures and limits.
2 reports/STAGE7C_REVIEW_AND_REVISION_CONTRACT.md: version-aware factual adapter,
   closed qualitative decisions, evidence reference verification and actionable
   recommendation boundaries. source/experiments/stage7c/ has complete code.
3 stage7c/manifest.json + runs/: twelve exact retained contexts/programmes and
   authored main reviews. Engineering descriptions are not coaching ground truth.
4 stage7c/variants-manifest.json + variants/: seven authored effect probes over
   existing controls, not seven new candidate cohorts or extra constructions.
5 source/experiments/stage7c/revision.py + revision-slots/: two actual single-use
   constructions only (A01,A03), preserving originals and numeric authority.
6 stage7c/review/programmes/ + programme-index.json: complete original/revised
   weeks, exercises, working/warmup sets, reps/RIR/rest, timing, calibration,
   progression and roadmaps; duplicate original fingerprints are explicit aliases.
7 review/A01-complete-comparison.json, A03-complete-comparison.json: FULL pairs.
8 review/recommendation-effectiveness.json + authored-followups.json: actual
   strategic/objective/prescription effects and trade-offs; improvement unproved.
9 tests/final-corrected.json + adversaries/:265 actual passes and18 rejected
   retained authored adversaries. Initial and failed/provenance receipts retained.
10 reports/STAGE7C_REVIEW_GUIDE_AND_PILOT_PROPOSAL.md + review/neutral/P01..P07:
   SAME seven old neutral packets, all files/form fields byte-identical and blank.
11 All three reports: remaining semantic/coaching/implementation limitations.
12 pilot/*-prepared-request.json: exact future Luna Low prompt/schema/full inputs.
13 pilot/measurements.json, ungranted-proposal.json + guide: separate four-request
   USD1.25 MAXIMUM proposal, APPROVED FALSE. No live sender or execution authority.
14 This archive, SHA256SUMS.json and adjacent .zip.sha256; separate integrity receipt.

ACTUAL FINDINGS -- NOT A SUCCESS SCORE
Two validated different revisions are not established better coaching.
A01 deadlift5->0, but higher-demand-labelled union5->8. A03 deadlift2->6 while
total working sets stay55. These are prescribed engineering counts, not measured
fatigue. Original programmes retained; no acceptance/publication/activation.
The proposed four-slot live pilot first tests real review reliability over retained
controls. Actual revised-pair live review is a subsequent explicit scope decision,
not an automatic fifth call. Actual live reviews/professional assessments: ZERO.

SOURCE / FAILED EVIDENCE
construction-source.json and source-as-constructed/ bind exact generation code.
variants-first-failure.json retains a historical JSON-string translation failure,
before any variant construction. Current translator parses through unchanged V3.
The original two aligned compiled strategies and mathematical models match exactly
after that correction. No programme was regenerated/replaced to hide the failure.
post-construction-correction*.json name later bounded source/test changes. The
first265-test suite correctly flagged an unlisted test-runner hash; both failure
and corrected265-pass receipt remain. No independent validator was weakened.
Original P03 question text lower-body was an engineering description error;
actual profile is Side delts, and P02 is Legs. Explicit correction is in the
variants manifest; original input/question/evidence remain unchanged.

AUTHORED / NEUTRAL / HISTORICAL
Never present authored/mock decisions or followups as Luna or qualified feedback.
Neutral model/configuration mapping is SEPARATE and should not go to a blinded
reviewer. All old Stage6/7A/7B/7B.1/7B.2 source/evidence is inherited intact;
older START_HERE/manifests describe historical stages, not current authorisation.
Current stage7c/ data and reports take precedence for this stage's results.
Original source dependencies remain under source/backend and source/experiments.
Current application/production API/model/storage remain unchanged.

SPENDING / SAFE USE
No API keys, key lookup, SDK creation, paid call, production access, DB/migration,
push, deployment/Expo, new sport or automatic acceptance exists in Stage7C.
budget.py is TRANSPORT-FREE simulation only, separate from operational journals.
The future proposal needs new owner scope/cap approval, exact source/environment
and request binding, fresh same-day public preflight and separately reviewed
live ledger/sender/terminal-stop integration. Historical grants cannot be reused.
Do not execute old live senders, erase failures, reset approvals/slots, change
system time, rerun occupied write-once operators or activate experimental plans.
This is review material, not a self-installing app/production API. Dependency and
evidence-root paths are those of the isolated checkout; no new runtime dependency.

INTEGRITY / PRIVACY
SHA256SUMS.json covers every other current ZIP member; historical manifests are
retained evidence only. CRC, duplicate names, all payload hashes, retention tar
and recursive secret/path exclusions are checked. Credentials, keys, .env files,
application databases and real-user records are excluded. Synthetic lineage and
the prior archive hash bind inherited material. Research/API documentation is
referenced/paraphrased, not copied as full copyrighted articles. Public API docs
were checked12 December; this is readiness evidence, not paid execution permission.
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
        'recursive_members_audited':checked,'crc_and_all_sha256_verified':True,'prior_stage7b2_archive_sha256':PRIOR,
        'retention_tar_sha256':sha(archive.read_bytes()),'retention_files':len(hashes),'paid_calls':0,'gate':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))
if __name__=='__main__':run()
