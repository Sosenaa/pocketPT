"""Retain/export the completed Stage8.4 paid evidence; no transport or app writes."""
from pathlib import Path
import sys,io,json,zipfile,tarfile,re
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
import stage83_binding as b
from stage84_review import OUT,EXPECTED,IDENTITY,preserve

FIX=ROOT/'docs/fixtures/stage84'
ZIP=ROOT/'.training-evaluation/exports/PocketPT_Stage8_4_Focused_Live_Coaching_Benchmark_Technical_Review.zip'

def run():
    protected=preserve();assert b.read(OUT/'review/focused-evidence-verification.json')['passed'] is True
    ledger=b.Ledger();state,events,tip=ledger.load();assert events==70 and state['runs'][IDENTITY]['status']=='complete_awaiting_review'
    assert b.fingerprint(b.build())==EXPECTED
    entries={}
    def add(n,data):assert n not in entries;entries[n]=data
    previous=ZIP.parent/'PocketPT_Stage8_3_Focused_Coaching_Readiness_Technical_Review.zip'
    assert b.sha(previous.read_bytes())=='13430e6a226f2ce6add2e3549ed36d92ebc30dfbda042018a4ac8b6c74322d1f'
    add('historical/PocketPT_Stage8_3_Technical_Review.zip',previous.read_bytes())
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();data=p.read_bytes();hashes[n]=b.sha(data);add('stage84/'+n,data)
    FIX.mkdir(parents=True,exist_ok=True);retention=FIX/'complete-live-benchmark-evidence.tar.gz'
    with tarfile.open(retention,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(retention,'r:gz') as t:
        assert len(t.getmembers())==len(hashes) and all(m.isfile() and b.sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    b.save(FIX/'evidence-sha256.json',hashes)
    for p in (ROOT/'docs').glob('STAGE84_*.md'):add('reports/'+p.name,p.read_bytes())
    for p in (ROOT/'scripts').glob('stage84_*.py'):add('source/scripts/'+p.name,p.read_bytes())
    for n in ('stage82_review.py','stage7c5_review.py','stage7c3_review.py'):add('source/scripts/'+n,(ROOT/'scripts'/n).read_bytes())
    add('frozen/stage83-execution-manifest.json',(b.OUT/'frozen/execution-manifest.json').read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage8.4 -- focused LIVE coaching benchmark
12Dec2026. Four real paid Luna Low requests, two Python diagnostics, no retries.
Two first-pass drafts and two finals independently valid; ALL remain unaccepted.
Read in order:
1 reports/STAGE84_COMPLETE_WORKOUTS.md -- all four actual readable prescriptions.
2 reports/STAGE84_PROGRAMME_COMPARISON.md -- exact Stage8.2 versus8.4 muscle/duration
  ledgers, set distribution, programme changes and draft-to-final differences.
3 reports/STAGE84_COACHING_ASSESSMENT.md -- qualitative gains AND remaining concerns.
4 reports/STAGE84_LIVE_VERIFICATION.md and STAGE84_REQUEST_ACCOUNTING.md.

stage84/canonical-live-journal-snapshot contains the exact paid journal and NEW scope
  grant, initial/dynamic final requests, raw provider envelopes, raw draft tool args,
  exact diagnostic results, final text and independent results. Approval consumed.
stage84/canonical-before.jsonl is the byte-identical46event original prefix; the
  journal now70events. Old scope states/files preserved. No journal reset/reuse.
stage84/review/full has exact synthetic inputs/authorities/roadmaps and complete
  Stage8.2 AND8.4 draft/final wires/results. stage82-reference has readable old weeks.
stage84/review/request-measurements.json and accounting-summary.json retain full
  usage, latency, independent cost arithmetic. Usage-derived USD0.012855350;
  conservative accounted USD0.014140886, not invoices. New capUSD2.3925 consumed.
stage84/review/replay-verification.json matches both recorded interactions offline;
  focused-evidence-verification.json checks96rendered exercise rows, all unknown
  loads, exact duration and evidence integrity. No provider/DB/solver during review.
stage84/pre-execution.json retains same-day public/source/environment/key-availability
  checks without credentials. operator-result/external-validation-timings retain
  actual live wall timings. No callback/function/data replacement for profiling.

historical/ is BYTE-IDENTICAL Stage8.3 readiness package, including all321 frozen
  pipeline Python files, reference policies, exact original/revised brief and
  athlete inputs, focused tests and failed first harness/first ungranted freeze.
source/scripts contains only new one-use operator/evidence/export tools and the
  existing render/comparison helpers they reuse. No application/engine changes.
frozen/ exact approved manifest identity is SHA256 of canonical sorted JSON, as
  defined by the frozen fingerprint() function, not a differently formatted file:
  5f378ffbab7a7039356b22d07628688adcb82f5360ad331fd6cae48a93207245.

Balanced50->71sets and broader direct coverage; Lower51->69sets/8->14direct quads.
  More sets alone are NOT success: Balanced8exercise upper day and partial broader
  leg specialisation remain concerns. Both mandatory pass rates were already100%.
  No scoring, professional certification or physiological effect is claimed.
Balanced final replaces3set chin-ups with3set assisted pull-ups, same working dose;
  mechanical preparation adds18seconds. Lower clinical choices unchanged.
  All screening remains incomplete; loads/performance/recovery unknown.
Both gates CLOSED. No production integration, migration, model/policy/validator
  change, optimiser, push, deployment or Expo. No additional paid authority.
  A reviewed isolated private alpha is recommended, NOT implemented or activated.

The old Stage8.3 cold whole-journal-hash archival guard is stale after the authorised
  append. It was not modified or bypassed by seeding a cache. Post-run review verifies
  exact original prefix/old states and rebuilds the full manifest/source identity.
  See report for this retained limitation; never reset/backdate or rerun live scope.
Review layout, not an app installer. Do not invoke the live operator to inspect data.
SHA256SUMS.json covers every other ZIP member. CRC/all payload hashes, retention and
  nested archive/path/credential exclusions verified. No .env, keys, DBs or real users.
''')
    audited=0;secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    def audit(n,data):
        nonlocal audited
        audited+=1
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n and not re.match(r'^[A-Za-z]:',n),n
        assert not any(x.lower().startswith('.env') for x in n.split('/')),n
        assert n.rsplit('.',1)[-1].lower() not in ('db','sqlite','sqlite3','pem','key'),n
        if n.endswith('.zip'):
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                assert z.testzip() is None
                for name in z.namelist():audit(name,z.read(name))
        else:assert not secret.search(data),n
    for n,data in entries.items():audit(n,data)
    sums={n:b.sha(data) for n,data in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(sums,indent=2)+'\n').encode())
    with zipfile.ZipFile(ZIP,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,data in entries.items():z.writestr(n,data)
    with zipfile.ZipFile(ZIP) as z:assert z.testzip() is None and all(b.sha(z.read(n))==h for n,h in sums.items())
    digest=b.sha(ZIP.read_bytes());ZIP.with_suffix('.zip.sha256').write_text(digest+'  '+ZIP.name+'\n',encoding='utf-8')
    preserve();assert b.sha(ledger.path.read_bytes())==b.read(OUT/'journal-seal.json')['sha256']
    receipt={'archive':str(ZIP),'sha256':digest,'bytes':ZIP.stat().st_size,'members':len(entries),'payload_hashes':len(sums),
        'recursive_members_audited':audited,'retained_files':len(hashes),'retention_sha256':b.sha(retention.read_bytes()),
        'crc_and_all_payload_sha256_verified':True,'manifest':EXPECTED,'preservation':protected,'paid_requests_in_scope':4,
        'new_provider_calls_during_export':0,'approval_consumed':True,'gates':'CLOSED'}
    b.save(FIX/'export-integrity.json',receipt);print(json.dumps(receipt,indent=2))

if __name__=='__main__':run()
