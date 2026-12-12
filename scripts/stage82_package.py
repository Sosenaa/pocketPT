"""Verified evidence export for the consumed live scope; no provider execution."""
from pathlib import Path
import sys, io, json, tarfile, zipfile, gzip, re
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage82_review import OUT, IDENTITY, MANIFEST, read, save, sha, preserve
from experiments.stage81.manifest import Manifest
from experiments.stage81.binding import OUT as READY
from experiments.stage81.ledger import Ledger
FIX=ROOT/'docs/fixtures/stage82'
ZIP=ROOT/'.training-evaluation/exports/PocketPT_Stage8_2_Live_Simplified_Hypertrophy_Benchmark_Technical_Review.zip'

def run():
    preservation=preserve();m=Manifest(read(READY/'frozen/execution-manifest.json'));assert m.hash==MANIFEST
    test=read(OUT/'review/focused-evidence-tests-2.json');assert test['tests']==8 and test['failures']==test['errors']==test['skips']==0
    ledger=Ledger();state,events,tip=ledger.load();seal=read(OUT/'journal-seal.json')
    assert state['runs'][IDENTITY]['status']=='complete_awaiting_review' and events==seal['events']==46 and tip==seal['chain_tip']
    assert sha(ledger.path.read_bytes())==seal['sha256']
    entries={}
    def add(n,b):
        assert n not in entries and not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        entries[n]=b
    previous=ZIP.parent/'PocketPT_Stage8_1_Final_Live_Readiness_Technical_Review.zip'
    assert sha(previous.read_bytes())=='68e1252b2201096a5a9f6cc29959852224a6409c7997941f87cd44878408d1d4'
    add('historical/PocketPT_Stage8_1_Final_Live_Readiness_Technical_Review.zip',previous.read_bytes())
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage82/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True);retention=FIX/'complete-live-benchmark-evidence.tar.gz'
    with tarfile.open(retention,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(retention,'r:gz') as t:
        assert len(t.getmembers())==len(hashes)
        assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in (ROOT/'docs').glob('STAGE82_*.md'):add('reports/'+p.name,p.read_bytes())
    for p in (ROOT/'scripts').glob('*stage82*.py'):add('source/scripts/'+p.name,p.read_bytes())
    add('frozen/stage81-execution-manifest.json',(READY/'frozen/execution-manifest.json').read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage8.2 -- LIVE SIMPLIFIED HYPERTROPHY BENCHMARK
12 December2026. Four synthetic athlete profiles; eight real paid responses.
All drafts and finals passed mandatory numerical safeguards, no accepted programme.
Read in order:
1 reports/STAGE82_COMPLETE_WORKOUTS.md: ALL actual draft/final workout tables,
  actual order, working sets, reps/rest/RIR, projected warmups, workload/durations.
2 reports/STAGE82_LIVE_VERIFICATION.md: actual first-pass outcomes, authority,
  integrity, latency, spending, replay/test results, retained analysis failures.
3 reports/STAGE82_COACHING_ASSESSMENT.md: straightforward qualitative concerns.
4 reports/STAGE82_PROGRAMME_COMPARISONS.md and STAGE82_RECENT_TOOL_COMPARISON.md:
  equivalent historical Python/AI-led proposals, original rejections/clarifications.
5 reports/STAGE82_REQUEST_ACCOUNTING.md and stage82/review/request-measurements.json.

stage82/canonical-live-journal-snapshot contains the exact paid journal, grant,
  each initial/dynamic final request, raw provider response, exact diagnostic
  arguments/result, final raw prescription and complete saved final assessment.
stage82/review/full contains complete exact synthetic athlete inputs, authority,
  frozen roadmap, drafts/finals, independent results, workload/duration ledgers,
  draft-to-final changes and corresponding historical complete proposals/results.
stage82/review/recent-historical-tool-comparisons.json retains Stage7C.5 evidence.
stage82/pre-execution.json is the dated public/source/environment preflight receipt.
stage82/external-validation-timings.json retains live profiler measurements.
stage82/operator-result.json records completed live execution, not an offline mock.
stage82/review/replay-verification*.json and focused-evidence-tests*.json retain
  offline verification including the first failed harness and corrected results.
stage82/analysis-failures.json and failed analysis source snapshots explain defects
  in evidence tooling without changing the frozen programme pipeline or policies.

Frozen manifest d82ac166f79414475fe2a0cf20e4a754fc3f56c698c9efe1520a5d0012cf8a88.
Exact consumed grant stage81-owner-stage82-low-20261212-01. Low gpt-6-luna only,
  eight requests, one check and one final response per profile, no retries/repairs.
  USD4.785 maximum; USD0.598125 individual/USD1.19625 pair reservations retained.
Usage-derived USD0.021467325; conservative accounted USD0.023614060, not invoices.
  Unused ceiling grants no further execution authority. No Medium requests.

historical/ is a BYTE-IDENTICAL Stage8.1 archive, recursively containing the complete
  frozen runtime source, independent validators, catalogue, policies, old prompts,
  source dependencies and historical successes/failures/reviewer material. Unzip
  each nested historical archive when reviewing those preceding stages. Historical
  approval templates/instructions are evidence ONLY; they do not grant execution.
source/scripts has the new READ-ONLY review/test/export tools; no runtime changes.
Both gates CLOSED; no screening invented, client activation, production integration,
  migration, push, deployment, Expo release, model/policy change or optimisation.
All workloads/durations are ENGINEERING estimates, not physiological/gym outcomes.
No scoring, professional certification or claim that the changed pass rate isolates
  improved model capability. Independent qualified-coach/real-world review pending.

SHA256SUMS.json covers every other archive member. ZIP CRC, all payload hashes,
  retention archive and recursively nested archives/credential/path exclusions
  verified. No API keys, environment files, databases or real-user information.
Offline verification in the original checkout: python -B scripts/test_stage82_evidence.py
  (uses retained .training-evaluation data; package paths are a portable review
  layout, not a standalone application installer). Never invoke the live CLI to
  inspect this evidence. A changed date/source requires review, not backdating.
''')
    audited=0;secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    def audit(n,b):
        nonlocal audited
        audited+=1
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n and not re.match(r'^[A-Za-z]:',n),n
        assert not any(x.lower().startswith('.env') for x in n.split('/')),n
        assert n.rsplit('.',1)[-1].lower() not in ('db','sqlite','sqlite3','pem','key'),n
        if n.endswith('.zip'):
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                assert z.testzip() is None
                for name in z.namelist():audit(name,z.read(name))
        elif n.endswith('.tar.gz'):
            with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:
                for member in t.getmembers():
                    assert member.isfile() or member.isdir(),member.name
                    audit(member.name,t.extractfile(member).read() if member.isfile() else b'')
        elif n.endswith('.gz'):audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    sums={n:sha(b) for n,b in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(sums,indent=2)+'\n').encode())
    with zipfile.ZipFile(ZIP,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(ZIP) as z:assert z.testzip() is None and all(sha(z.read(n))==h for n,h in sums.items())
    digest=sha(ZIP.read_bytes());ZIP.with_suffix('.zip.sha256').write_text(digest+'  '+ZIP.name+'\n',encoding='utf-8')
    preserve();m.verify();assert sha(ledger.path.read_bytes())==seal['sha256']
    receipt={'archive':str(ZIP),'sha256':digest,'bytes':ZIP.stat().st_size,'members':len(entries),'payload_hashes':len(sums),
        'recursive_members_audited':audited,'retained_files':len(hashes),'retention_tar_sha256':sha(retention.read_bytes()),
        'crc_and_complete_sha256_verified':True,'manifest':m.hash,'preservation':preservation,'paid_requests':8,
        'new_paid_requests_during_export':0,'approval_consumed':True,'gates':'CLOSED'}
    save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':run()
