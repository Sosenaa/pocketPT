"""Allowlisted OFFLINE evidence export. No provider or construction calls."""
from pathlib import Path
import gzip,hashlib,io,json,re,sys,tarfile,zipfile
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e2.manifest import Manifest,implementation
from experiments.stage6e1.domain import verify_baseline
OUT=ROOT/'docs/fixtures/stage6e2';PREP=ROOT/'.training-evaluation/stage6e2-release-manifests';RUN=ROOT/'.training-evaluation/stage6e2-offline-final'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
def main():
    OUT.mkdir(exist_ok=True);assert not (OUT/'summary.json').exists(),'Retained exports must not be overwritten.'
    tests={}
    for label,name in [('backend','stage6e2-backend-tests.log'),('combined','stage6e2-tests-release.log')]:
        data=(ROOT/'.training-evaluation'/name).read_text(encoding='utf-8-sig');m=re.search(r'Ran (\d+) tests in ([\d.]+)s',data);assert m and re.search(r'^OK\s*$',data,re.M) and not re.search(r'^FAILED',data,re.M);tests[label]={'tests':int(m[1]),'seconds':float(m[2]),'result':'OK'}
    verify_baseline()
    with tarfile.open(ROOT/'docs/fixtures/stage6e-live-2026-12-11/live-evidence.tar.gz') as t:old=t.extractfile('ledger.jsonl').read()
    assert old==(ROOT/'.training-evaluation/stage6e-live-ledger/ledger.jsonl').read_bytes()
    assert not (ROOT/'.training-evaluation/stage6e2-luna-live-ledger').exists(),'Offline preparation must not create a live journal.'
    scopes={}
    for effort in ('low','medium'):
        m=Manifest(read(PREP/(effort+'-manifest.json')));assert m.data['implementation_sha256']==implementation();scopes[effort]={'scope':m.data['scope'],'manifest_sha256':m.hash,'requests':8,'output_limit':25000,'proposed_cap_usd':.5,'per_request_reserve_usd':.309375}
    for p in PREP.iterdir():
        if p.is_file():(OUT/p.name).write_bytes(p.read_bytes())
    evaluation=read(RUN/'summary.json');assert evaluation['transport_free_initial_paths']==16 and evaluation['new_subset_disposition']=='awaiting_qualitative_review' and not evaluation['new_model_quality_established']
    # The only later source changes were console-error sanitisation and its test.
    with tarfile.open(ROOT/'.training-evaluation/stage6e2-217-tests-and-replay-source.tar.gz') as t:
        compared=[]
        for m in t.getmembers():
            if m.isfile() and Path(m.name).name not in ('cli.py','test_readiness.py'):
                assert t.extractfile(m).read()==(ROOT/m.name).read_bytes(),m.name;compared.append(m.name)
    summary={'stage':'6E.2','tests':tests,'new_tests':47,'scopes':scopes,'implementation_sha256':implementation(),'replay_implementation_sha256':evaluation['source_sha256'],'unchanged_replay_pipeline_files':compared,'replay_note':'16 transport-free paths at retained source; only subsequent CLI console sanitisation and its test differ. Adapter, ledger, config, schedule, compiler and prescription path are byte-identical. Frozen request bodies are unchanged.','evaluation':evaluation,'paid_calls':0,'actual_paid_usd':0,'original_live_journal_unchanged':True,'original_live_journal_sha256':sha(old),'hypertrophy_gate':'CLOSED','qualified_review':None,'production_changed':False,'approval_granted':False}
    save(OUT/'summary.json',summary)
    # Render complete targeted fresh prescription plus unresolved old construction.
    from scripts.export_stage6c1_evidence import programme
    fresh=read(RUN/'five-available-three-requested-result.json');rejected=read(RUN/'regional-original-conflict.json')
    (OUT/'targeted-programmes.md').write_text('# Targeted OFFLINE schedule programmes\n\nNo Luna-generated or accepted prescription.\n\n## Explicit five available / three requested\n\n'+programme(fresh['construction'])+'\n\n## Original regional/full conflict retained\n\n'+json.dumps(rejected['conflict'],indent=2)+'\n\n'+programme(rejected['construction'])+'\n',encoding='utf-8',newline='\n')
    artifact=OUT/'complete-offline-evidence.tar.gz'
    with tarfile.open(artifact,'w:gz') as t:
        for p in sorted((ROOT/'.training-evaluation').glob('stage6e2*')):
            for q in sorted(p.rglob('*')) if p.is_dir() else [p]:
                if q.is_file():t.add(q,arcname=q.relative_to(ROOT/'.training-evaluation').as_posix())
    package()

def package():
    target=ROOT/'.training-evaluation/exports/PocketPT_Stage6E2_Readiness_Review.zip';assert not target.exists();entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in Path(n).parts
        if n in entries:assert entries[n]==b
        entries[n]=b
    for p in OUT.iterdir():
        if p.is_file():add('readiness/'+p.name,p.read_bytes())
    for p in (ROOT/'experiments/stage6e2').glob('*'):
        if p.is_file():add('source/experiments/stage6e2/'+p.name,p.read_bytes())
    for name in ('verify_stage6e2_regressions.py','export_stage6e2_readiness.py'):add('source/scripts/'+name,(ROOT/'scripts'/name).read_bytes())
    for p in (ROOT/'docs').glob('STAGE6E2*.md'):add('reports/'+p.name,p.read_bytes())
    for name in ('POCKETPT_STAGE_6E_2_INSTRUCTIONS.txt','POCKETPT_STAGE_6E_2_MODEL_AMENDMENT.md'):add('reports/'+name,(ROOT/'docs'/name).read_bytes())
    old=ROOT/'.training-evaluation/exports/PocketPT_Stage6E1_Technical_Review.zip';assert sha(old.read_bytes())=='7dd3d3bb0774b879f94c7d39290dea17bea506a07ee32b1d4caac428a160fcd7';add('unchanged-dependency-and-history/PocketPT_Stage6E1_Technical_Review.zip',old.read_bytes())
    with tarfile.open(OUT/'complete-offline-evidence.tar.gz') as t:
        for m in t.getmembers():
            if m.isfile():add('expanded-offline-evidence/'+m.name,t.extractfile(m).read())
    add('START_HERE.txt',b'''PocketPT Stage6E.2 OFFLINE readiness, 11 December2026
Read reports/STAGE6E2_READINESS.md, TRAINING_DAY_CONTRACT, MODEL_PREFLIGHT,
SPENDING_AND_EXECUTION_PROPOSAL and EVALUATION_AND_REVIEW_PROTOCOL.
Both Luna low/medium scopes are UNGRANTED. No paid call, production change or
acceptance. Proposed caps are $0.50 each,16 maximum initial calls total.

readiness/ contains exact final manifests, request identities, output-size examples,
public/local preflight, ungranted approval templates and full evidence tar.
expanded-offline-evidence/ retains all prior test runs, synthetic journals/raw
responses,16 constructor replays, one fresh three-session construction, rejected
regional construction and source snapshots. The16 paths are NOT Luna intelligence.
The later final source differs only by console-error sanitisation and its test;
core replay pipeline is byte-identical, checked during export.

source/ is the isolated new namespace and verification/export scripts. The unchanged
Stage6E1 review ZIP supplies full prior source/dependency closure, canonical
identities, raw failed live response, consumed old approval and unassessed packets.
To recreate the review source tree, overlay this source/ onto that ZIP's source/.
The historical harnesses/approvals are evidence ONLY: never execute/reuse them.

Readiness manifests/preflight are dated. Fresh same-day official checks and separate
owner scope/cap approval are mandatory before any future paid run. The verify CLI
does not send. The live entry handles one explicit scope; no automatic next scope,
retry, model fallback, paid critique or repair. Unknown usage/model/tier stops.
Original engine, policies, validators, schema and mock-only V3 provider are unchanged.

SHA256SUMS.json covers every other member; CRC and all hashes checked. Recursive
credential/env/database exclusions apply, including nested prior ZIP and tar files.
No real-user data. No qualified-coach or physical efficacy validation. Gate CLOSED.
''')
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----');checked=0
    def audit(n,b):
        nonlocal checked
        checked+=1;assert not any(x.lower().startswith('.env') for x in Path(n).parts) and Path(n).suffix.lower() not in ('.db','.sqlite','.sqlite3','.pem','.key'),n
        if n.endswith('.zip'):
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                assert z.testzip() is None
                for name in z.namelist():audit(n+'!/'+name,z.read(name))
        elif n.endswith('.gz'):
            try:
                with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:
                    for m in t.getmembers():
                        assert not m.issym() and not m.islnk()
                        if m.isfile():audit(n+'!/'+m.name,t.extractfile(m).read())
            except tarfile.ReadError:audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    hashes={n:sha(b) for n,b in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(hashes,indent=2)+'\n').encode())
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(target) as z:assert z.testzip() is None and all(sha(z.read(n))==h for n,h in hashes.items())
    target.with_suffix('.zip.sha256').write_text(sha(target.read_bytes())+'  '+target.name+'\n',encoding='utf-8',newline='\n');save(OUT/'export-integrity.json',{'archive':str(target),'sha256':sha(target.read_bytes()),'bytes':target.stat().st_size,'members':len(entries),'recursive_entries_audited':checked,'crc_sha256_verified':True,'paid_calls':0});print(target);print('Verified',len(entries),'members;',checked,'recursive entries checked.')

if __name__=='__main__':main()
