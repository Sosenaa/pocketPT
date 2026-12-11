"""Evidence-only standalone v3 review export. No provider/solver execution."""
from collections import Counter
import gzip,hashlib,io,json,re,tarfile,zipfile,sys,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e1.domain import verify_baseline
from experiments.stage6d.contracts import fingerprint
from scripts.export_stage6d_evidence import source_closure
from scripts.export_stage6c1_evidence import programme

OUT=ROOT/'docs/fixtures/stage6e1';RUN=ROOT/'.training-evaluation/stage6e1-evaluation-final';EFFECT=ROOT/'.training-evaluation/stage6e1-controlled-effects-final'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,x):p.write_text(json.dumps(x,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
def text(p,s):p.write_text(s+'\n',encoding='utf-8',newline='\n')

def main():
    proof=verify_baseline();assert not (OUT/'summary.json').exists(),'Never overwrite retained export';OUT.mkdir(exist_ok=True)
    with tarfile.open(ROOT/'docs/fixtures/stage6e-live-2026-12-11/live-evidence.tar.gz') as t:historical=t.extractfile('ledger.jsonl').read()
    current=(ROOT/'.training-evaluation/stage6e-live-ledger/ledger.jsonl').read_bytes();assert current==historical
    summary=read(RUN/'summary.json');effects=read(EFFECT/'comparisons.json');controlled=read(EFFECT/'constructed-comparison.json')
    source=read(RUN/'source-proof.json');assert all(sha((ROOT/n).read_bytes())==h for n,h in source.items())
    tests={}
    for label,name in [('backend','stage6e1-backend-regression.log'),('combined_prototypes','stage6e1-regression-final.log')]:
        data=(ROOT/'.training-evaluation'/name).read_text(encoding='utf-8-sig');m=re.search(r'Ran (\d+) tests in ([\d.]+)s',data);assert m and re.search(r'^OK\s*$',data,re.M) and not re.search(r'^FAILED',data,re.M);tests[label]={'tests':int(m[1]),'seconds':float(m[2]),'result':'OK','log':name}
    expected={'BALANCED':'awaiting_qualitative_review','LOWER':'awaiting_qualitative_review','REGIONAL':'awaiting_qualitative_review','BEGINNER':'awaiting_qualitative_review','BALANCED__upper_first':'awaiting_qualitative_review','BALANCED__rank':'awaiting_qualitative_review','BALANCED__family':'awaiting_qualitative_review','BALANCED__rationale':'awaiting_qualitative_review','REGIONAL__regional':'construction_bridge_rejected','BALANCED__saved_preferences':'awaiting_qualitative_review','HARD_TIME':'constraint_policy_conflict','EXACT_SPECIAL__special':'awaiting_qualitative_review','RECOVERY':'search_exhausted'}
    # Outcome differences must be investigated, not relabelled to fit this export.
    actual={x['case']:x['status'] for x in summary['runs']};assert actual==expected,(actual,expected)
    payloads=[];render=['# Complete Stage 6E.1 authored synthetic programmes','Offline fixtures, not AI/live output; no accepted programme and no qualified assessment. Full exact materialised weeks, raw sets, roadmaps, inputs and independent findings are retained in evidence.']
    from experiments.stage6d.provider import prepare,request_options as old_options
    from experiments.stage6e1.domain import Domain
    for name in expected:
        folder=RUN/name;r=read(folder/'result.json');ctx=read(folder/'input.json');c=r.get('construction') or {};d=read(folder/'domain.json')
        if r.get('independent_revalidation'):assert r['independent_revalidation'].get('independent_valid') and not r['independent_revalidation']['quality']['issues']
        assert not r['accepted'] and not r['ready_for_acceptance'] and r['publication'] is None and r['paid_calls']==0
        if name in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
            domain=Domain(ctx);old,oldsize=old_options(prepare(domain.context,domain.entries));newsize=read(folder/'request-measurements.json');save(OUT/(name+'-v2-request.json'),old);save(OUT/(name+'-v3-schema.json'),read(folder/'prepared-request.json')['text']['format']['schema'])
            payloads.append({'profile':name,'same_input':True,'old_v2_request_bytes':oldsize['json_bytes'],'new_v3_request_bytes':newsize['json_bytes'],'reduction_percent':100*(oldsize['json_bytes']-newsize['json_bytes'])/oldsize['json_bytes'],'full_eligible_count':len(d['entries']),'unchanged_modelled_count':len(d['construction_entries']),'schema_metrics':newsize['local_schema_metrics'],'tokens_measured':False,'paid_calls':0})
        render+=['\n## '+name,'Exact synthetic input:\n```json\n'+json.dumps(ctx,indent=2)+'\n```','Chosen strategy and authoritative compiler:\n```json\n'+json.dumps(read(folder/'compiled.json'),indent=2)+'\n```',programme(c) if c else 'No constructed programme. '+json.dumps(r.get('failure')),'Full independent/contextual result:\n```json\n'+json.dumps(r.get('independent_revalidation') or {'status':r['status'],'failure':r.get('failure'),'construction_status':c.get('status')},indent=2)+'\n```']
    save(OUT/'request-size-comparison.json',payloads);text(OUT/'complete-programmes.md','\n'.join(render));save(OUT/'regression-results.json',tests);save(OUT/'matched-effects.json',{'semantic_comparisons':effects,'controlled_constructions':controlled})
    result={'stage':'6E.1','offline':True,'runs':summary['runs'],'outcome_counts':dict(Counter(actual.values())),'tests':tests,'new_interface_tests':43,'paid_calls':0,'source_sha256':source,'unchanged_baseline_files':len(proof['sha256']),'original_live_ledger_unchanged':True,'ledger_sha256':sha(current),'original_live_approval':'consumed/stopped; no reuse','gate':'CLOSED','qualified_review':None,'model_configured':'gpt-4o-mini','controlled_effects':controlled}
    save(OUT/'summary.json',result)
    # Archive all developmental failures and exact source at each evaluation.
    artifact=OUT/'complete-offline-evidence.tar.gz';assert not artifact.exists()
    with tarfile.open(artifact,'w:gz') as t:
        for p in sorted((ROOT/'.training-evaluation').glob('stage6e1*')):
            if p.is_dir():
                for q in sorted(p.rglob('*')):
                    if q.is_file():t.add(q,arcname=q.relative_to(ROOT/'.training-evaluation').as_posix())
            elif p.is_file():t.add(p,arcname=p.name)
    # Exact new unassessed packets, mapping kept separately.
    packets={}
    for i,name in enumerate(expected,1):
        folder=RUN/name;r=read(folder/'result.json');identifier=f'V3-{i:02d}'
        packets[identifier]={'synthetic':True,'qualified_assessment':None,'athlete':read(folder/'input.json'),'strategy':read(folder/'compiled.json'),'programme':(r.get('construction') or {}).get('block'),'raw_prescription':(r.get('construction') or {}).get('raw'),'outcome':r['status'],'failure':r.get('failure'),'review_form':{k:None for k in ('goal_specificity','exercise_suitability','complementary_patterns','volume','regional_coverage','fatigue','recovery','timing','calibration','progression','explanation','material_concerns','reviewer_qualification','decision')}}
    save(OUT/'neutral-packets.json',packets);save(OUT/'mapping-keep-separate.json',{f'V3-{i:02d}':n for i,n in enumerate(expected,1)})
    build_package()

def build_package():
    target=ROOT/'.training-evaluation/exports/PocketPT_Stage6E1_Technical_Review.zip';assert not target.exists();entries={}
    def add(n,b):
        assert not n.startswith('/') and '..' not in Path(n).parts
        if n in entries:assert entries[n]==b
        entries[n]=b
    for p in OUT.iterdir():
        if p.is_file():add('stage6e1-evidence/'+p.name,p.read_bytes())
    with tarfile.open(OUT/'complete-offline-evidence.tar.gz') as t:
        for m in t.getmembers():
            if m.isfile() and not m.name.endswith('model-representation.json'):add('expanded-evidence/'+m.name,t.extractfile(m).read())
    # Frozen static pipeline source and all new isolated source, no runtime imports.
    proof=verify_baseline();initial=[ROOT/n for n in proof['sha256'] if (ROOT/n).suffix in ('.py','.json','.txt')]
    initial+=list((ROOT/'experiments/stage6e1').glob('*.py'))+[ROOT/'scripts'/n for n in ('verify_stage6e1_regressions.py','freeze_stage6e1.py','analyse_stage6e1_effects.py','investigate_stage6e1_regional.py','export_stage6e1_review.py')]
    sources=source_closure(initial)
    for p in sources:add('source/'+p.relative_to(ROOT).as_posix(),p.read_bytes())
    for n in proof['sha256']:add('source/'+n,(ROOT/n).read_bytes())
    add('source/experiments/stage6e1/frozen-baseline.json',(ROOT/'experiments/stage6e1/frozen-baseline.json').read_bytes())
    for p in sorted((ROOT/'docs').glob('STAGE6E1*.md')):add('reports/'+p.name,p.read_bytes())
    for n in ('POCKETPT_STAGE_6E_1_INSTRUCTIONS.txt','POCKETPT_MASTER_SPECIFICATION.txt','STAGE6E_LIVE_PILOT_2026-12-11.md','STAGE6E_LIVE_PROGRAMME_COMPARISON_2026-12-11.md','STAGE6C2_COACHING_POLICY.md','STAGE6D_ARCHITECTURE.md','STAGE6D_RUNTIME.md'):
        add('reports/'+n,(ROOT/'docs'/n).read_bytes())
    for p in (ROOT/'docs/fixtures/stage6e-live-2026-12-11').iterdir():
        if p.is_file():add('original-stopped-live-evidence/'+p.name,p.read_bytes())
    for n in ('execution-manifest.json','matched-baselines.json','public-preflight.json','source-proof.json'):
        add('original-readiness/'+n,(ROOT/'docs/fixtures/stage6e'/n).read_bytes())
    neutral=ROOT/'docs/fixtures/stage6c2/neutral-reviewer-packets.tar.gz';add('original-neutral-packets/original-twelve.tar.gz',neutral.read_bytes())
    with tarfile.open(neutral) as t:
        for m in t.getmembers():
            if m.isfile():add('original-neutral-packets/expanded/'+m.name,t.extractfile(m).read())
    add('START_HERE.txt',b'''PocketPT Stage 6E.1 - isolated OFFLINE strategy interface v3
No paid requests, production changes, optimiser tuning or acceptance.
The configured model remains gpt-4o-mini. Hypertrophy gate CLOSED.

Read reports/STAGE6E1_VERIFICATION.md first, then ROOT_CAUSE,
AUTHORITY_SPECIFICATION, PROMPT_COMPARISON and STRATEGY_EFFECTIVENESS.
MODEL_COMPARISON_PROPOSAL and PROPOSED_LIVE_PROTOCOL are unapproved proposals.

stage6e1-evidence/ contains summary, all complete programmes, exact schemas,
request sizes, new neutral packets (unassessed) and a complete evidence tar.
expanded-evidence/ expands runs, inputs, domain, original authored responses,
compiler facts/choices, full C2 prescriptions/weeks, validation and runtime logs.
Large positional models remain in the tar; semantic controlled models are expanded.
Both first and final runs, failed tests, failed import and discarded grouped schema
are retained. First regional bridge failure lost its construction in the original
pipeline result; a separately labelled diagnostic recovered a new complete run.
Do not present that diagnostic as the original discarded programme.

Same-process semantic model comparisons remove unordered-row confounding in the
first positional comparisons. Rationale-only model is identical; bounded solver
incumbents may still vary. Actual changed selections do not prove better coaching.
New neutral packets are explicitly synthetic; keep mapping separate for blind review.
Original twelve C2 packets are preserved unchanged and still unassessed.

original-stopped-live-evidence/ preserves the rejected BALANCED-r1, raw response,
exact old request, consumed approval and stopped ledger. It was NOT repaired.
No workout was generated by that live request. Do not execute historical harnesses
or reuse historical approval. New v3 responses are authored fixtures, not live AI.
Original baseline programmes in original-readiness/ are offline C2/D outcomes.

source/ includes the isolated compiler/provider/domain/bridge, unchanged engine,
catalogue, policy, validators and static local import dependency closure.
The source package is for review, not production installation. Dependencies remain
development-only, no app imports or database migrations. Follow README commands
only in an isolated development environment. Never enable old live scripts.

SHA256SUMS.json covers all other ZIP members; CRC and SHA256 verified, with adjacent
archive hash. Credentials, .env, databases and real-user information are excluded
by allowlist and recursive scans. No clinical, physiological or professional
validation is claimed; qualified review and controlled application testing pending.
''')
    secret=re.compile(rb'(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----');checked=0
    def audit(n,b):
        nonlocal checked
        checked+=1
        assert not any(p.lower().startswith('.env') for p in Path(n).parts) and Path(n).suffix.lower() not in ('.db','.sqlite','.sqlite3','.pem','.key'),n
        if n.endswith('.gz'):
            try:
                with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as t:
                    for m in t.getmembers():
                        assert not m.issym() and not m.islnk()
                        if m.isfile():audit(n+'!/'+m.name,t.extractfile(m).read())
            except tarfile.ReadError:audit(n[:-3],gzip.decompress(b))
        else:assert not secret.search(b),n
    for n,b in entries.items():audit(n,b)
    hashes={n:sha(b) for n,b in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(hashes,indent=2)+'\n').encode());target.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None;assert all(sha(z.read(n))==h for n,h in hashes.items())
    target.with_suffix('.zip.sha256').write_text(sha(target.read_bytes())+'  '+target.name+'\n',encoding='utf-8',newline='\n')
    save(OUT/'export-integrity.json',{'archive':str(target),'sha256':sha(target.read_bytes()),'bytes':target.stat().st_size,'members':len(entries),'recursive_entries_audited':checked,'crc_sha256_verified':True,'source_files':len(sources),'paid_calls':0})
    print(target);print('Verified',len(entries),'members;',checked,'recursive entries audited')

if __name__=='__main__':main()
