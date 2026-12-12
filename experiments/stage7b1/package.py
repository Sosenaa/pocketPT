"""Standalone exact-source/offline evidence archive, no inference or activation."""
import io,json,gzip,re,tarfile,zipfile
from .evidence import ROOT,OUT,OLD,read,save,sha,verify
FIX=ROOT/'docs/fixtures/stage7b1'
TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage7B1_Programme_Selection_Technical_Review.zip'
PRIOR='d9a861ae37205f2e1b42a8ae07dcf97ebd4c5a2b0dab47dd1c8011adc53f2d5b'

def main():
    verify();s=read(OUT/'review/summary.json');assert s['first_outcomes']==48 and s['controlled_repeats']==4
    for n,h in read(OUT/'manifest.json')['source_sha256'].items():assert sha((OUT/'source-as-constructed'/n).read_bytes())==h,n
    for n,h in read(OUT/'preserved-working-evidence.json')['sha256'].items():assert sha((OLD/n).read_bytes())==h,n
    assert not TARGET.exists(),'Write-once export';entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    prior=TARGET.parent/'PocketPT_Stage7B_Contextual_Hypertrophy_Review.zip';assert sha(prior.read_bytes())==PRIOR
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        assert all(sha(z.read(n))==h for n,h in json.loads(z.read('SHA256SUMS.json')).items())
        for n in z.namelist():add('historical-stage7b/'+n if n in ('START_HERE.txt','SHA256SUMS.json') else n,z.read(n))
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage7b1/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True);archive=FIX/'complete-offline-evidence.tar.gz';assert not archive.exists()
    with tarfile.open(archive,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(archive,'r:gz') as t:
        assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in sorted((ROOT/'docs').glob('STAGE7B1_*.md')):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_7B_1_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_7B_1_INSTRUCTIONS.txt').read_bytes())
    for p in sorted((ROOT/'experiments/stage7b1').iterdir()):
        if p.is_file():add('source/experiments/stage7b1/'+p.name,p.read_bytes())
    for n in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md'):add('stage7b1-context/'+n,(ROOT/n).read_bytes())
    add('stage7b1-context/evidence-sha256.json',(FIX/'evidence-sha256.json').read_bytes())
    start='''PocketPT Stage7B.1 -- STIMULUS, DEMAND AND PROGRAMME SELECTION
12 December2026. Offline/experimental. Hypertrophy acceptance gate CLOSED.

FOURTEEN DELIVERABLES / READING ORDER
1 reports/STAGE7B1_OBJECTIVE_INTERACTIONS.md + objective-interaction-audit.json:
 20 exact historical models/coefficients/incumbents, no solve; explicit erratum.
2 reports/STAGE7B1_EXERCISE_DEMAND_SPECIFICATION.md + demand.py: separate dimensions,
 no scientific ratio/threshold; fixed soft reference-relative preference.
3 reports/STAGE7B1_REGIONAL_EXPOSURE.md: binary/token exposure and open useful-dose
 questions; no universal isolation quota or direct-dose minimum.
4 reports/STAGE7B1_SELECTION_AND_FEASIBILITY_RESULTS.md: actual bounded K/R/T results.
5 Same report + review/performance.json: three-candidate feasibility, duplicates,
 runtime/search/memory and no automatic production selection.
6 reports/STAGE7B1_COMPARISON_CONTRACT.md + comparison.py/tests: four authored/mock
 outcomes, evidence binding and no invalid-candidate preference/acceptance.
7 reports/STAGE7B1_CATALOGUE_ALIGNMENT_PROPOSAL.md: exact CAT01/seated boundaries;
 proposal only, no shared alignment or migration.
8 stage7b1/review/programmes/: full readable first/repeat prescriptions/outcomes.
9 stage7b1/review/comparisons.json and COMPARISON_INDEX.md: complete matched weeks.
10 review/performance.json + raw attempts: actual costs/bounds/gaps/Windows memory.
11 reports/STAGE7B1_VERIFICATION.md + regressions-first.log:124 actual passes,
 failures/corrections/source preservation, not historical tests relabelled fresh.
12 reports/STAGE7B1_QUALIFIED_REVIEW_GUIDE.md + review/neutral/: seven prioritised
 packets, complete athlete requirements and blank professional assessment fields.
13 Results report's next focused scope: qualified review first, no extra authority.
14 This ZIP; SHA256SUMS.json and adjacent .zip.sha256 verified.

ACTUAL STUDY
16 frozen contexts:13 selected existing +3 genuinely unseen authored contexts.
48 first K/R/T outcomes, four selected repeats. K conservative; R fixed600 coverage;
T R plus one fixed600 soft cost for additional prescribed higher-union sets versus
a matched reference. Corrected v2 cap uses ALL valid before references and a
valid fresh K, never extra total volume. No coverage-weight sweep or broad225 rerun.
33 valid first outcome records include2 exact-model reuses;31 different raw
prescriptions within their own context are not31 proved meaningful clinical choices.
3 finite K conflicts;6 absent-reference dispositions;3 information;3 holds.
Four repeats match their named models/prescriptions. All unaccepted/unpublished.
34 actual first solves +4 repeat solves,6s/1000nodes each. Memory measured per
fresh Windows worker; not isolated solver/production guarantees. No paid AI calls.

QUALITY
T reduces higher-demand-labelled sets in5 matched cases, leaves5 unchanged and
increases1; single-working-set choices rise8->16. Useful dose and reference quality
remain open. Lower count is not measured fatigue reduction or professional approval.
N1 includes compatible synthetic80kg observations; no demographic load inference,
automatic increment or universal deadlift ban. More represented regions is not
a coaching score. Do not promote K/R/T, Stage7B D/E or a mocked preferred label.

SOURCE / COMPLETE EVIDENCE
stage7b1/runs/,repeats/,manifest.json retain exact input/strategy/compilation,
all numerical prescriptions, working/warmup sets, reps/RIR/rest, calibration,
roadmap, workload/regions, demands, order/time, validators, solver status/gap/value.
source-as-constructed/ binds exact original generation code from the manifest.
Current source/experiments/stage7b1/ includes later comparison-v2 and reuse-metadata
fixes; post-construction-corrections.json names old/new hashes. Numerical builder
unchanged; all original outcomes remain. Two reused records retain inherited
solver_called flags: their explicit no_new_solve marker and review diagnostics
correctly identify reuse. The current producer reports that provenance correctly.

objective-interaction-audit.json reconstructs20 old A-E models exactly. Stage7B
LowBalanced prose had conflated two conventional-deadlift sets with two RDL sets;
actual original data/aggregate audit stayed correct. New report explicitly corrects
the text WITHOUT modifying the old report. Old full Stage6/7A/7B evidence/source,
failed outcomes, v1 cap defect and separate v2 corrections remain intact here.

unit-first.log/test-first.py/investigation retain mistaken inherited reference
fixture; comparison-adversaries-first.* retain six discovered contract gaps and
duplicate test discovery; reuse-first.log retains metadata failure. Later logs
record26 contract tests then124 final relevant regressions passed. Old368 backend/
265 historical-clock passes are HISTORICAL, not fresh7B.1 results. All1404 original
tracked files and two operating journals unchanged;1101 old working hashes bound.

MOCK / QUALIFIED REVIEW
review/authored-contract-examples.json verifies four authored outcomes ONLY, not
live AI or qualified assessment. Deliberately invalid deep-copied fixture records
are retained separately as rejected-authored-fixture-records.json; they are not
actual constructed candidates, and cannot be preferred or published.
review/neutral/ has ONLY seven prioritised complete-programme packets. Do not give
the separate mapping/engineering opinions to a reviewer intended to be independent.
All qualifications/findings/preference/acceptance fields remain empty. Original
Low/Medium/C2 and7B packets remain historical, not new completed assessments.

SAFE REVIEW / INTEGRITY
Read, do not execute old live senders, reuse/reset approvals, change system time,
activate a programme, migrate/deploy/push or release Expo. No paid inference/model
change, shared policy/catalogue/validator weakening or new discipline. Luna Low
remains provisional development choice only; production unchanged. Gate CLOSED.
SHA256SUMS.json covers EVERY other current ZIP member. Historical manifests under
historical-stage7b/ and earlier paths are old evidence, not current checksums.
CRC and all hashes verified; adjacent .zip.sha256 binds archive bytes. A receipt
written after export is excluded from its own payload to avoid circular hashing.
Keys/credentials/environment files/DBs and actual user records excluded using
explicit synthetic lineage plus recursive path/secret checks, not a generic privacy
guarantee. Research references/paraphrases only, no full copyrighted articles.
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
        'recursive_members_audited':checked,'crc_sha256_verified':True,'original_source_and_journals_unchanged':True,'prior_stage7b_archive_sha256':PRIOR,
        'retention_tar_sha256':sha(archive.read_bytes()),'retention_files':len(hashes),'paid_calls':0,'gate':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()
