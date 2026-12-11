"""Write-once standalone research export; no provider, database or solver use."""
from pathlib import Path,PurePosixPath
import gzip,io,json,re,tarfile,zipfile,shutil
from .baseline import ROOT,OUT,sha,read,verify

FIX=ROOT/'docs/fixtures/stage7a'
TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage7A_Hypertrophy_Coaching_Quality_Review.zip'
PRIOR_HASH='7b11608913e837e7a4e5e0e9d25db0a5a9bbcc3df1eaf695aecb5a3650d49708'


def main():
    verify();assert not TARGET.exists(),'Write-once export'
    assert not (FIX/'evidence').exists(),'Write-once evidence snapshot'
    shutil.copytree(OUT,FIX/'evidence')
    entries={}
    def add(n,b):
        assert '\\' not in n and not n.startswith('/') and '..' not in PurePosixPath(n).parts
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    prior=TARGET.parent/'PocketPT_Stage6E6_Luna_Medium_Comparison_Technical_Review.zip'
    assert sha(prior.read_bytes())==PRIOR_HASH
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        old=read_manifest=json.loads(z.read('SHA256SUMS.json'))
        assert all(sha(z.read(n))==h for n,h in old.items())
        for n in z.namelist():
            target='historical-stage6e6/'+n if n in ('START_HERE.txt','SHA256SUMS.json') else n
            add(target,z.read(n))
    for p in sorted(FIX.rglob('*')):
        if p.is_file() and p.name!='export-integrity.json':add('stage7a/'+p.relative_to(FIX).as_posix(),p.read_bytes())
    for pattern in ('STAGE7A_*.md','POCKETPT_STAGE_7A*'):
        for p in sorted((ROOT/'docs').glob(pattern)):add('reports/'+p.name,p.read_bytes())
    for p in sorted((ROOT/'experiments/stage7a').iterdir()):
        if p.is_file():add('source/experiments/stage7a/'+p.name,p.read_bytes())
    for n,v in read(OUT/'source-responsibility-index-v2.json').items():
        b=(ROOT/n).read_bytes();assert sha(b)==v['sha256'];add('source/'+n,b)
    for n in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md','docs/POCKETPT_MASTER_SPECIFICATION.txt','docs/COACHING_AUDIT_2026-12-08.md'):
        add('stage7a-context/'+n,(ROOT/n).read_bytes())
    start='''PocketPT Stage 7A -- HYPERTROPHY COACHING QUALITY SPECIFICATION
11 December 2026. Offline investigation only. Hypertrophy acceptance gate CLOSED.

READING ORDER / FOURTEEN DELIVERABLES
1 reports/STAGE7A_FINDINGS.md -- all sixteen live + five manual programmes,
  direct/supporting/regional comparisons and source-rooted findings.
2 reports/STAGE7A_COACHING_SPECIFICATION.md -- proposed H01-H18 principles.
3 reports/STAGE7A_EVIDENCE_REGISTER.md + stage7a/references.json -- exact sources,
  access limits, evidence/preferences/engineering/unknown classifications.
4 reports/STAGE7A_REGIONAL_COVERAGE.md -- why broad checks permit omissions.
5 reports/STAGE7A_CATALOGUE_AUDIT.md -- proposed metadata corrections/effects.
6 reports/STAGE7A_SELECTION_AND_ORDERING.md -- purposeful repetition vs overlap.
7 reports/STAGE7A_REPETITIONS_REST_EFFORT.md -- numeric domain and alternatives.
8 reports/STAGE7A_AI_AUTHORITY.md -- facts vs recommendations and field effects.
9 reports/STAGE7A_REVIEW_RUBRIC.md -- six finding classes, never a waiver.
10 reports/STAGE7A_CALIBRATION_AND_PROGRESSION.md -- practical/lifecycle gaps.
11 reports/STAGE7A_HOLDOUT_SPECIFICATION.md -- frozen contexts and conflicts.
12 reports/STAGE7A_QUALIFIED_COACH_GUIDE.md -- unperformed independent review.
13 reports/STAGE7A_STAGE7B_PROPOSAL.md -- A-H roadmap; NOT implementation approval.
14 This standalone archive, SHA256SUMS.json and adjacent .zip.sha256.
Also read reports/STAGE7A_VERIFICATION.md for actual checks and limitations.

COMPLETE PROGRAMMES / ATHLETE INPUTS
stage7a/evidence/historical-audit/ has readable full programmes and new structured
observations for all21 comparisons (37 materialised weeks; each case one unique
prescription week). stage6e5/ and stage6e6/ preserve exact raw AI responses,
requests, athlete inputs, compiled choices, schedules, full constructed blocks,
working/warmup sets, repetitions, RIR, rest, workload, calibration, roadmap,
independent/contextual findings, attempts and original costs. Five matched manual
controls are in stage6e5/matched-authored-baselines.json; not an expert gold standard.

stage7a/evidence/holdout-inputs.json froze16 NEW synthetic contexts before solving.
holdout-runs/ retains every first full result/attempt/failure and exact input;
holdout-reviews/ has all16 observation outcomes and11 full readable programmes.
11 awaiting qualitative review,3 finite-model conflicts,1 essential information,
1 existing-plan hold before strategy/solve. No retuning/repairs/relaxed constraints.
These are authored-strategy frozen-engine outcomes, NOT new AI generations or
evidence of physiological effectiveness. No proposed corrective policy was installed.

NEUTRAL / QUALIFIED REVIEW
stage7a/evidence/qualified-review/preserved-low-medium/ contains40 original A/B
files byte-identically. Do not distribute the separate model mapping to blinded
reviewers. original-c2-neutral-reviewer-packets.tar.gz is the exact original archive.
Blank qualified-review and disagreement forms have no credentials, findings or
acceptance invented. No professional assessment occurred. Retain legitimate
alternatives, uncertainty and genuine disagreement; never substitute AI for a coach.

SOURCE / PRESERVATION / FAILED EVIDENCE
source/ has complete retained generation dependencies and isolated stage7a review
tools/tests/package script. stage7a/evidence/source-responsibility-index-v2.json
binds precise existing code/functions. First index and correction remain explicit.
baseline.json seals1199 original tracked files and both journal hashes; existing
source/history remained unchanged (only AGENTS/roadmap documentation excluded).
review-tests-first.log + test-harness-first.py retain the import-path setup failure;
review-tests-second.log records16 actual passes after correcting that entry point.
historical-stage6e6/ retains previous overview/manifest; other historical-stage6e5/
evidence retains older failures. These historical logs are not fresh7A regressions.
stage7a-context/ provides the unchanged master/audit and current development records.

SAFE REVIEW / INTEGRITY
Do not execute historical live operators, restore/reuse approvals, call APIs, run
production migrations or activate a programme. No new paid requests, policy,
catalogue, prompt/schema, model or progression changes, push/deployment/Expo/sports.
Luna Low remains provisional development choice only; production unchanged.
Stage7B needs owner approval and unresolved qualified policy decisions.

SHA256SUMS.json covers EVERY other member in THIS archive. The manifest under
historical-stage6e6/ is retained old-package evidence, not this package checksum.
CRC and all hashes are verified. The adjacent .zip.sha256 covers archive bytes.
export-integrity.json is written after the archive and excluded to avoid a hash
cycle. Credentials/environment/DB/private keys are excluded; recursive compressed
payload checks and synthetic-fixture provenance were used, not a generic privacy
guarantee. Only source citations/paraphrases, no full copyrighted articles.
'''
    add('START_HERE.txt',start.encode())
    count=0
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    def audit(n,b):
        nonlocal count
        count+=1;parts=PurePosixPath(n).parts
        assert not n.startswith('/') and '..' not in parts and '\\' not in n,n
        assert not any(p.lower().startswith('.env') for p in parts),n
        assert PurePosixPath(n).suffix.lower() not in ('.db','.sqlite','.sqlite3','.key','.pem'),n
        if n.endswith('.gz'):
            try:
                with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:
                    for m in t.getmembers():
                        assert not m.issym() and not m.islnk(),m.name
                        if m.isfile():audit(n+'!/'+m.name,t.extractfile(m).read())
            except tarfile.ReadError:audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    hashes={n:sha(b) for n,b in sorted(entries.items())}
    add('SHA256SUMS.json',(json.dumps(hashes,indent=2)+'\n').encode())
    TARGET.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(TARGET,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(TARGET) as z:
        assert len(z.namelist())==len(set(z.namelist())) and z.testzip() is None
        assert all(sha(z.read(n))==h for n,h in hashes.items())
    digest=sha(TARGET.read_bytes())
    TARGET.with_suffix('.zip.sha256').write_text(digest+'  '+TARGET.name+'\n',encoding='utf-8',newline='\n')
    receipt={'archive':str(TARGET),'sha256':digest,'bytes':TARGET.stat().st_size,'members':len(entries),
        'hashed_payload_members':len(hashes),'recursive_members_audited':count,'crc_sha256_verified':True,
        'original_stage6e6_archive_sha256':PRIOR_HASH,'frozen_source_and_journals_verified':True,
        'paid_calls':0,'professional_assessment':None,'acceptance_gate':'CLOSED'}
    verify()
    with (FIX/'export-integrity.json').open('x',encoding='utf-8',newline='\n') as f:json.dump(receipt,f,indent=2);f.write('\n')
    print(json.dumps(receipt,indent=2))


if __name__=='__main__':main()
