"""Standalone review export, inherited evidence hash-verified, no execution."""
from .evidence import ROOT,OUT,read,save,sha,verify
import gzip,io,json,re,tarfile,zipfile
FIX=ROOT/'docs/fixtures/stage7b2'
TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage7B2_Catalogue_Contract_Technical_Review.zip'
PRIOR='0110fe05e1c1a52b0d43d230ac3a3aa8b9402d7c8a4f678311b857fb326e592d'
def run():
    verify();tests=read(OUT/'tests/final-regressions-v4.json')
    assert tests['failures']==tests['errors']==0
    assert len(read(OUT/'final-review/reviewer-packet-audit.json'))==7
    entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        if n in entries:assert entries[n]==b,n
        entries[n]=b
    prior=TARGET.parent/'PocketPT_Stage7B1_Programme_Selection_Technical_Review.zip'
    assert sha(prior.read_bytes())==PRIOR
    with zipfile.ZipFile(prior) as z:
        assert z.testzip() is None
        assert all(sha(z.read(n))==h for n,h in json.loads(z.read('SHA256SUMS.json')).items())
        for n in z.namelist():
            add('historical-stage7b1/'+n if n in ('START_HERE.txt','SHA256SUMS.json') else n,z.read(n))
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage7b2/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True)
    retained=FIX/'complete-offline-evidence-v2.tar.gz'
    with tarfile.open(retained,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(retained,'r:gz') as t:
        assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256-v2.json',hashes)
    for p in sorted((ROOT/'experiments/stage7b2').iterdir()):
        if p.is_file():add('source/experiments/stage7b2/'+p.name,p.read_bytes())
    for p in sorted((ROOT/'docs').glob('STAGE7B2_*.md')):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_7B_2_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_7B_2_INSTRUCTIONS.txt').read_bytes())
    for n in ('AGENTS.md','docs/IMPLEMENTATION_ROADMAP.md'):add('stage7b2-context/'+n,(ROOT/n).read_bytes())
    start='''PocketPT Stage7B.2 -- Catalogue Contract Alignment and Coaching Review Gate
12 December 2026. OFFLINE ONLY. Hypertrophy acceptance gate CLOSED.

READING ORDER / ELEVEN DELIVERABLES
1 reports/STAGE7B2_VERIFICATION.md: actual compatibility outcomes and failures.
2 reports/STAGE7B2_CATALOGUE_CONTRACT.md: explicit versioned interpretation,
   consumer differences, independent materialisation and isolation boundaries.
3 stage7b2/final-review/metadata-and-consumer-differences.json: exact metadata,
   roles, options, preparation, time and unchanged credit component probes.
4 source/experiments/stage7b2/: complete local implementation/tests/operators.
   Shared original materialisation, catalogue, allocation, validators and numeric
   construction dependencies are retained under source/backend/ and source/
   experiments/stage6c*,stage6e*,stage7a,stage7b,stage7b1 from the verified archive.
5 stage7b2/final-runs/: exact synthetic inputs, frozen V3 compilation, raw full
   prescriptions, roadmaps, validators, workload audits, actual timing and solves.
6 stage7b2/final-review/complete-programmes/: all complete readable programmes;
   complete-comparisons.json compares full affected weeks, not selected highlights.
7 stage7b2/tests/final-regressions-v4.json: actual final test output/suite list.
8 reports/STAGE7B2_REVIEW_GATE.md + stage7b2/final-review/neutral/P01..P07:
   SAME seven existing packets, byte-identical originals plus factual constraint/
   coverage supplements. Original blank professional forms remain unassessed.
9 Same report: evidence-bound mocked comparison's remaining semantic/live limits.
10 Same report: next decision only after genuine qualified coaching feedback.
11 This ZIP, SHA256SUMS.json, adjacent .zip.sha256 and integrity receipt.

IMPORTANT PROVENANCE
manifest.json/source-first-attempt/runs/ retain the original pre-solver aligned
ranking failure. manifest-v2/source-second-attempt/corrected-runs/review/ retain
the intermediate uncapped catalogue comparison and its175 passing tests.
The final audit found that the local wrapper omitted the preserved v2 matched
volume-reference cap. Four aligned candidates exceeded their valid before
reference. This was corrected WITHOUT new weights, targets or athlete inputs.
manifest-v3/final-runs/final-review and final-regressions-v4 are authoritative for
the completed deliverable. Complete uncapped and failed evidence remains visible.
complete.py reuses already valid within-cap outcomes and repeats only four
over-cap aligned constructions. It neither invents a reference for a conflict
nor changes dates to claim exact historical matches. No automatic paid run exists.
source-final-construction binds exact final generation code. A retained178-test
run found one mistaken test expectation (requiring primary rather than the valid
secondary compound role after prior same-pattern preparation). The final test
checks exact day-specific primary/secondary roles. Only the outcome test and
test receipt filename changed after construction; hashes/reason are retained in
post-construction-test-correction.json. No numerical/source validator changed.

Historical Stage7B/7B.1 K/R/T and all older evidence remain intact. Their old
reports/START_HERE/manifests describe HISTORICAL stages, not new acceptance or
current execution authority. No K/R/T winner or production default is promoted.
Legacy catalogue preserves old prescriptions. Aligned catalogue is unregistered.

NEUTRAL REVIEW
Keep neutral-mapping-SEPARATE.json and engineering reports separate from a blinded
reviewer's folders. No new large neutral cohort. New aligned programmes are in
the full comparisons, not disguised as the old blinded candidates. Synthetic
observations are not evidence of growth, fatigue reduction or real-world safety.

INTEGRITY / EXCLUSIONS
SHA256SUMS.json covers every other CURRENT ZIP member. Historical checksum files
are retained only as historical evidence. CRC, duplicate paths, payload hashes,
retention tar and recursive secret/path exclusions are checked before completion.
No credentials, .env files, databases or real-user records are included. Exact
synthetic lineage and inherited archive hashes underpin that exclusion.

SAFE USE
Read only; do not execute historical paid senders, reuse spent approvals, change
system time, activate/publish a prescription, migrate, push, deploy or release Expo.
No new model, paid call, live critique, shared-policy change, strength/endurance
module or production integration is authorised. Source files are review material;
this ZIP is not an installable app or production-ready checkout. Dependencies and
evidence-root paths remain those of the isolated development environment.
'''
    add('START_HERE.txt',start.encode())
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    checked=0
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
            except tarfile.ReadError:
                audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    sums={n:sha(b) for n,b in sorted(entries.items())}
    add('SHA256SUMS.json',(json.dumps(sums,indent=2)+'\n').encode())
    with zipfile.ZipFile(TARGET,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(TARGET) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        assert set(sums)==set(z.namelist())-{'SHA256SUMS.json'}
        assert all(sha(z.read(n))==h for n,h in sums.items())
    digest=sha(TARGET.read_bytes())
    TARGET.with_suffix('.zip.sha256').write_text(digest+'  '+TARGET.name+'\n',encoding='utf-8')
    verify()
    receipt={'archive':str(TARGET),'sha256':digest,'bytes':TARGET.stat().st_size,'members':len(entries),'hashed_payloads':len(sums),
        'recursive_members_audited':checked,'crc_and_sha256_verified':True,'prior_stage7b1_archive_sha256':PRIOR,
        'retention_tar_sha256':sha(retained.read_bytes()),'retention_files':len(hashes),'paid_calls':0,'gate':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))
if __name__=='__main__':run()
