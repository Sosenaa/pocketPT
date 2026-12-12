"""Export actual Stage7C.3 evidence; no network, model call or coaching change."""
from stage7c3_review import ROOT,OUT,read,save,sha,preserve
from experiments.stage7c2.manifest import Manifest
from experiments.stage7c2.evidence import OUT as READY
from experiments.stage7c2.ledger import Ledger,LIVE
from experiments.stage6d.contracts import fingerprint
from pathlib import Path
import io,json,re,tarfile,zipfile,gzip

TARGET=ROOT/'.training-evaluation/exports/PocketPT_Stage7C3_Live_AI_Led_Prescription_Benchmark_Technical_Review.zip'
FIX=ROOT/'docs/fixtures/stage7c3'


def run():
    counts=preserve();state=Ledger().inspect();receipt=read(OUT/'completion-receipt.json')
    assert receipt['actual_provider_requests']==8 and receipt['clean_numerical_candidates']==1
    assert all(r['status']=='complete_awaiting_review' and len(r['requests'])==4 and all(q['status']=='completed' for q in r['requests']) for r in state['runs'].values())
    assert len(state['runs'])==2
    for e in ('low','medium'):Manifest(read(READY/'frozen'/(e+'-manifest.json')))
    assert (OUT/'canonical-live-journal-snapshot/ledger.jsonl').read_bytes()==(LIVE/'ledger.jsonl').read_bytes()
    checks=[]
    for path in (OUT/'review/neutral-final').glob('N*/qualified-review-blank.json'):
        form=read(path);assert form['professional_assessment_complete'] is False and form['reviewer'] is None and form['preferred_candidate'] is None
        checks.append(path.parent.name)
    assert len(checks)==4
    for path in (OUT/'review/phase-projections').glob('*.json'):
        p=read(path);assert p['accepted'] is False and all(w['sessions']==p['weeks'][0]['sessions'] for w in p['weeks'])
    save(OUT/'final-evidence-checks.json',{'provider_requests':8,'independent_replay_matches':8,'independent_decimal_cost_matches':8,
        'qualified_review_forms_blank':4,'neutral_clinical_session_masks_checked':12,
        'phase_projection_preserves_working_choices':True,'canonical_journal_snapshot_exact':True,
        'same_frozen_sources_manifests':True,'retained_history':counts,'application_changes':0,'additional_paid_requests':0,'gate':'CLOSED'})
    entries={}
    def add(n,b):
        assert n not in entries and not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        entries[n]=b
    old=TARGET.parent/'PocketPT_Stage7C2_AI_Led_Live_Readiness_Technical_Review.zip'
    assert sha(old.read_bytes())=='120d4c5263babaf86588d02d56fbd19b719e388417a1b7a1b1f82cc5deee3627'
    add('historical/PocketPT_Stage7C2_Technical_Review.zip',old.read_bytes())
    hashes={}
    for p in sorted(OUT.rglob('*')):
        if p.is_file():
            n=p.relative_to(OUT).as_posix();b=p.read_bytes();hashes[n]=sha(b);add('stage7c3/'+n,b)
    FIX.mkdir(parents=True,exist_ok=True)
    retention=FIX/'complete-live-evidence.tar.gz'
    with tarfile.open(retention,'x:gz') as t:
        for n in hashes:t.add(OUT/n,arcname=n,recursive=False)
    with tarfile.open(retention,'r:gz') as t:
        assert all(m.isfile() and sha(t.extractfile(m).read())==hashes[m.name] for m in t.getmembers())
    save(FIX/'evidence-sha256.json',hashes)
    for p in (ROOT/'scripts').glob('stage7c3_*.py'):add('source/scripts/'+p.name,p.read_bytes())
    for p in (ROOT/'docs').glob('STAGE7C3_*.md'):add('reports/'+p.name,p.read_bytes())
    add('reports/POCKETPT_STAGE_7C_3_INSTRUCTIONS.txt',(ROOT/'docs/POCKETPT_STAGE_7C_3_INSTRUCTIONS.txt').read_bytes())
    add('START_HERE.txt',b'''PocketPT Stage7C.3 -- ACTUAL live AI-led prescription benchmark
12 December2026. Acceptance CLOSED. No programme accepted or published.

READING ORDER
1 reports/STAGE7C3_LIVE_VERIFICATION_2026-12-12.md: actual first-pass results,
  complete-week coaching observations, exact rejection causes, contract gaps,
  limitations and evidence-supported recommendation (no architecture promotion).
2 reports/STAGE7C3_PROGRAMME_COMPARISON.md then stage7c3/review/programmes/:
  all actual original AI proposals INCLUDING rejected weeks and clarification
  questions, compared with the four retained fresh matched Python-led controls.
  Exact input/roadmap/requirements and all candidates in review/full/.
3 reports/STAGE7C3_COST_AND_LATENCY.md and review/slot-measurements.json:
  full provider/cache/reasoning usage, standard and protective costs, HTTP path,
  independent assessment and materialisation timings. Costs are NOT invoices.
4 review/rejections/: exact frozen failures and SEPARATE supplemental canonical
  arithmetic preserving invalid original text/order/dose. This is not a repair,
  revalidation or later successful programme. No cleaned-up validator executed.
5 canonical-live-journal-snapshot/: exact approved requests, raw HTTP responses,
  original prescription text, frozen results, unique consumed approvals, journal.
  Both scopes complete;8 calls,0 retries/repairs/critique. Low2rejections+2questions;
  Medium2rejections+1clean numerical candidate+1question. Five actual workouts,
  three information requests. No invented programmes for clarification outcomes.
6 review/phase-projections/: disclosed current-phase repetition of exact weekly
  choices, labelled REPORT PROJECTION, never new model output/accepted training.
7 review/neutral-final/N01..N04: actual X/Y/Z whole-profile comparisons with blank
  professional forms. Copy ONLY this folder for practical blinded coaching review.
  Identity mapping and mask audit remain SEPARATE under review/. All clinical
  working choices, order, rationales, preparation and questions are unchanged.
  One nonclinical provenance prefix masked; style may still reveal origin.
  Earlier neutral/ export is preserved, but use neutral-final for human assessment.
8 revision-proposal-UNGRANTED.json: four exact retained rejected B initials only,
  at most1future revision each, LowUSD0.75+MediumUSD0.75 PROPOSAL only. Not approved,
  not dispatchable. No residual initial money or historicalUSD5 approval reuse.
9 verification.json, final-evidence-checks.json, preservation-baseline.json:
 8 frozen-result replays,8 independent Decimal checks,12 exact neutral session
 comparisons,4 blank professional forms and preserved old sources/journals.
10 source/scripts/: thin execution timing and read-only analysis/export sources.
 historical/PocketPT_Stage7C2_Technical_Review.zip is the BYTE-IDENTICAL reviewed
 prior archive with all frozen source,8 requests/manifests,matched catalogue,
 policies/validators,404 offline tests and earlier benchmark/control dependencies.

ACTUAL OUTCOME / LIMITATIONS
One of8responses is independently valid,4workouts rejected,3screening clarifications.
Standard usage-derivedUSD0.028878150; protective accountedUSD0.031765966 vs
separateUSD0.75 caps. No guaranteed invoice/physiological benefit/professional review.
No repeats: cannot estimate population reliability or attribute every difference
to reasoning/architecture. The original controls are valid finite incumbents,
not proven best workouts. Some AI material allocation errors are unambiguous;
one missed interface bound is also real: prompt/wire sessionreason<=250 but shared
focus<=120. Do NOT silently shorten it or attribute that defect to coach quality.
Three clarifications respond to an unresolved readiness entry criterion, not
proved infeasibility. The valid regional week has only2direct side-delt sets and
7single-set choices. Neither it nor the controls have professional approval.

AUTHORITY / SAFETY
Both Stage7C3 grants CONSUMED, scopes terminal. Do not rerun the operator, retry,
reset/rename journals, transfer residual funds, send critique/revision or accept
plans. No production integration/model change,shared-policy/validator change,
migration,push,deployment/Expo or new sport. All historical gates remain CLOSED.
An export smoke error was corrected with explicit supplemental muscle arithmetic;
no invented strategy or numerical prescription was used to bypass validation.
No API keys,credentials,.env files,databases or real-user records included.
All athlete inputs are labelled synthetic. SHA256SUMS.json covers every other ZIP
entry. CRC,payload hashes,retention tar and recursive exclusions are verified.
''')
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')
    audited=0
    def audit(n,b):
        nonlocal audited
        audited+=1
        assert not n.startswith('/') and '..' not in n.split('/') and '\\' not in n,n
        assert not any(x.lower().startswith('.env') for x in n.split('/')),n
        assert n.rsplit('.',1)[-1].lower() not in ('db','sqlite','sqlite3','pem','key'),n
        if n.endswith('.zip'):
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                assert z.testzip() is None
                for name in z.namelist():audit(name,z.read(name))
        elif n.endswith('.tar.gz'):
            with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:
                for m in t.getmembers():
                    assert m.isfile() or m.isdir()
                    audit(m.name,t.extractfile(m).read() if m.isfile() else b'')
        elif n.endswith('.gz'):audit(n[:-3],gzip.decompress(b))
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
    preserve();result={'archive':str(TARGET),'sha256':digest,'bytes':TARGET.stat().st_size,'members':len(entries),
        'payload_hashes':len(sums),'crc_and_all_sha256_verified':True,'recursive_members_audited':audited,
        'retained_evidence_files':len(hashes),'retention_tar_sha256':sha(retention.read_bytes()),
        'actual_paid_initial_requests':8,'additional_paid_requests':0,'gate':'CLOSED'}
    save(FIX/'export-integrity.json',result);print(json.dumps(result,indent=2))


if __name__=='__main__':run()
