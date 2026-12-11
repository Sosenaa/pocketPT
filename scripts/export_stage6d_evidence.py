"""Allowlisted synthetic Stage6D evidence/package export. No AI client or app DB."""
import argparse
import ast
from collections import Counter
from contextlib import ExitStack
from copy import deepcopy
import hashlib
import importlib.metadata
import json
from pathlib import Path
import re
import statistics
import sys
import tarfile
from unittest.mock import patch
import zipfile
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
OUT=ROOT/'docs/fixtures/stage6d'


def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):p.write_text(json.dumps(x,indent=2,default=str)+'\n',encoding='utf-8',newline='\n')
def text(p,s):p.write_text(s+'\n',encoding='utf-8',newline='\n')


def source_closure(initial):
    """Static local Python imports, no execution of imported modules."""
    found=set();todo=list(initial)
    while todo:
        p=todo.pop()
        if p in found or not p.is_file():continue
        found.add(p)
        if p.suffix!='.py':continue
        for n in ast.walk(ast.parse(p.read_text(encoding='utf-8-sig'))):
            names=[a.name for a in n.names] if isinstance(n,ast.Import) else [n.module] if isinstance(n,ast.ImportFrom) and n.level==0 and n.module else []
            for name in names:
                parts=name.split('.')
                for base in (ROOT/'backend',ROOT):
                    for i in range(1,len(parts)+1):
                        stem=base.joinpath(*parts[:i])
                        for q in (stem.with_suffix('.py'),stem/'__init__.py'):
                            if q.is_file() and q not in found:todo.append(q)
    return sorted(found)


def evidence():
    from experiments.stage6d.pipeline import verify_baseline
    from experiments.stage6d.cases import cases
    from experiments.stage6c2 import engine
    from experiments.stage6c2.strategy import validate
    from coaching.adapters.bootstrap import default_registry
    from coaching.contracts import Request
    from coaching.disciplines.hypertrophy_catalogue import candidates
    from scripts.export_stage6c1_evidence import programme
    verify_baseline();matrix=ROOT/'.training-evaluation/stage6d-matrix-final';runtime=ROOT/'.training-evaluation/stage6d-runtime-tree';matched=ROOT/'.training-evaluation/stage6d-matched-final'
    runs=read(matrix/'summary.json')['runs'];rt=read(runtime/'summary.json');lookup={r['case']:r for r in cases()};checks=[];render=['# Stage 6D complete synthetic hybrid programmes','Manually authored mock strategies/critiques. Unaccepted, unpublished; qualified review pending. Exact complete inputs and every returned week/target remain in the companion evidence archive.'];module=default_registry().resolve('hypertrophy')
    assert len(runs)==25 and rt['all_checks_passed'] and len(rt['checks'])==15
    expected={name:'awaiting_qualitative_review' for name in ('BALANCED','LOWER','REGIONAL','POSTERIOR','BEGINNER','ADVANCED','HOME','EXACT_LOAD','BOUNDED_REVISION')}
    expected.update(HARD_TIME='constraint_policy_conflict',LATS_CONFLICT='constraint_policy_conflict',SYMPTOMS='essential_information_required',MISSING_ACTUALS='existing_programme_maintained',ADAPTATION='lifecycle_proposal_awaiting_review',PROVIDER_FAILURE='strategy_provider_failure',MALFORMED_CRITIQUE='critique_response_rejected',STALE_CRITIQUE='critique_response_rejected',CRITIQUE_REVISION='coaching_revision_required',FAVOURABLE_CANNOT_OVERRIDE='coaching_revision_required',SEARCH_EXHAUSTION='search_exhausted',INDEPENDENT_REJECTION='independently_invalid')
    expected.update({n:'strategy_response_rejected' for n in ('NUMERIC_OVERRIDE','CONTRADICTORY_PRIORITY','UNSUPPORTED_REFERENCE','DUPLICATE_DAY')})
    assert {r['case']:r['status'] for r in runs}==expected
    for name,h in rt['source_byte_sha256'].items():assert sha(ROOT/name)==h
    tests={}
    for label,name in [('backend','stage6d-backend-tests-final.txt'),('combined_prototypes','stage6d-prototype-tests-final.txt'),('focused','stage6d-focused-tests-tree.txt')]:
        data=(ROOT/'.training-evaluation'/name).read_text(encoding='utf-8-sig');match=re.search(r'Ran (\d+) tests in ([\d.]+)s',data)
        assert match and re.search(r'^OK\s*$',data,re.M) and not re.search(r'^FAILED \(',data,re.M),name
        tests[label]={'tests':int(match[1]),'seconds':float(match[2]),'result':'OK','log':name}
    save(OUT/'regression-results.json',tests)
    with ExitStack() as guard:
        for t in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guard.enter_context(patch(t,side_effect=AssertionError('Evidence export only')))
        for r in runs:
            assert r['accepted'] is False and r['ready_for_acceptance'] is False and r['publication'] is None and r['current_state_unchanged'],r['case']
            render+=['\n## '+r['case'],'Final disposition: '+r['status'],'Exact synthetic athlete:\n```json\n'+json.dumps(lookup[r['case']]['context'],indent=2)+'\n```']
            if not r['attempts']:render+=['No construction: '+json.dumps(r.get('assessment',r.get('failure',r.get('lifecycle_decision',r.get('conflict')))),indent=2)]
            for attempt in r['attempts']:
                c=attempt['construction'];render+=['\n### Construction '+str(attempt['iteration']),programme(c)]
                if c.get('raw'):
                    ctx=module.constraints(Request('hypertrophy',lookup[r['case']]['context']))
                    if '_experimental_availability' in lookup[r['case']]['context']:ctx['_experimental_availability']=deepcopy(lookup[r['case']]['context']['_experimental_availability'])
                    pool=candidates(ctx);s=validate({k:v for k,v in c['strategy'].items() if k not in ('focus','authority')},ctx,pool);purposes=c.get('purposes') or {d:p for d,p,v in c['attempts'][-1]['model_info']['purpose_variables'] if c['attempts'][-1]['values'][v]}
                    judged=engine.assess(deepcopy(c['raw']),ctx,s,pool,purposes,c['roadmap']);prior=attempt.get('independent_revalidation',{}).get('status')
                    checks.append({'case':r['case'],'iteration':attempt['iteration'],'recorded_revalidation':prior,'replayed':judged['status'],'consistent':prior==judged['status'],'independent_valid':judged.get('independent_valid'),'quality':judged.get('quality')});assert checks[-1]['consistent']
                if attempt.get('critique'):render+=['Mock critique (not professional assessment):\n```json\n'+json.dumps(attempt['critique'],indent=2)+'\n```']
                if attempt.get('explanation'):render+=['Roadmap explanation:\n```json\n'+json.dumps(attempt['explanation'],indent=2)+'\n```']
    text(OUT/'complete-programmes.md','\n\n'.join(render));save(OUT/'independent-replay.json',checks)
    eligible=[r for r in runs if r['attempts'] and r['attempts'][0]['construction'].get('solver_called') is not False and r['case'] not in ('INDEPENDENT_REJECTION','FAVOURABLE_CANNOT_OVERRIDE')]
    summary={'synthetic':True,'live_ai':False,'paid_calls':0,'tests':tests,'matrix_outcomes':len(runs),'expected_routes_checked':25,'counts':dict(Counter(r['status'] for r in runs)),'actual_constructor_cases':len(eligible),'constructor_rounds_actual':sum(len(r['attempts']) for r in eligible),'controlled_constructor_cases':['SEARCH_EXHAUSTION','INDEPENDENT_REJECTION','FAVOURABLE_CANNOT_OVERRIDE'],'independent_replays':len(checks),'independent_replays_consistent':all(c['consistent'] for c in checks),'runtime_checks':rt['checks'],'runtime_all_passed':rt['all_checks_passed'],'runtime_platform':rt['platform'],'linux_verified':False,'qualified_coach_assessments':0,'neutral_packets_preserved':12,'hypertrophy_gate':'CLOSED','actual_constructor_worker_wall_median_seconds':statistics.median(r['worker_wall_seconds'] for r in eligible),'maximum_matrix_worker_peak_rss_bytes':max(r['peak_rss_bytes'] for r in runs),'max_sampled_aggregate_rss_bytes':rt['max_sampled_aggregate_rss_bytes'],'cold_warm_probe':{k:v for k,v in rt['jobs']['recovery']['result']['cold_warm_probe'].items() if k!='warm_result'},'matched':read(matched/'summary.json')}
    save(OUT/'summary.json',summary)
    save(OUT/'field-effects.json',read(ROOT/'.training-evaluation/stage6d-field-effects-final.json'));save(OUT/'linux-discovery.json',read(ROOT/'.training-evaluation/stage6d-linux-discovery.json'))
    save(OUT/'saved-focus-effects.json',read(ROOT/'.training-evaluation/stage6d-saved-focus-effects.json'))
    save(OUT/'research-environment.json',{'python':sys.version,'platform':sys.platform,'packages':{n:importlib.metadata.version(n) for n in ('scipy','numpy','openai','Flask','gunicorn')},'production_dependencies_changed':False})
    for path in ('complete-offline-evidence.tar.gz','final-source.tar.gz'):
        if (OUT/path).exists():raise RuntimeError('Refuse rewriting final archive: '+path)
    with tarfile.open(OUT/'complete-offline-evidence.tar.gz','w:gz') as t:
        for folder in (matrix,runtime,matched):t.add(folder,arcname=folder.name)
        for name in ('stage6d-final-matrix','stage6d-runtime-final','stage6d-runtime-repaired','stage6d-jobobject-smoke','stage6d-initial-matrix-source.tar.gz','stage6d-before-tree-memory-source.tar.gz','stage6d-failed-runtime-observation.json','stage6d-runtime-repaired-console.txt','stage6d-runtime-tree-console.txt','stage6d-regression-runner-first.py.txt'):
            p=ROOT/'.training-evaluation'/name
            if p.exists():t.add(p,arcname='retained-investigation/'+name)
        for p in sorted((ROOT/'.training-evaluation').glob('stage6d-*-tests*.txt')):t.add(p,arcname='tests/'+p.name)
    initial=[ROOT/n for n in verify_baseline()['source_byte_sha256']]+list((ROOT/'experiments/stage6d').glob('*'))+list((ROOT/'scripts').glob('*stage6d*.py'))+[ROOT/'scripts/export_stage6c1_evidence.py',ROOT/'requirements.txt']
    sources=source_closure(initial)
    with tarfile.open(OUT/'final-source.tar.gz','w:gz') as t:
        for p in sources:t.add(p,arcname=p.relative_to(ROOT).as_posix())
    save(OUT/'source-proof.json',{p.relative_to(ROOT).as_posix():sha(p) for p in sources})
    print(json.dumps(summary,indent=2))


def package():
    out=ROOT/'.training-evaluation/exports/PocketPT_Stage6D_Technical_Review.zip'
    if out.exists():raise RuntimeError('Refuse overwriting final package.')
    entries={}
    def add(name,data):
        if name in entries and entries[name]!=data:raise ValueError('Duplicate archive name '+name)
        if name.startswith('/') or '..' in Path(name).parts or any(p.lower() in {'.env','.git','node_modules','.venv'} for p in Path(name).parts) or Path(name).suffix.lower() in ('.db','.sqlite','.sqlite3'):raise ValueError('Forbidden archive path '+name)
        entries[name]=data
    for p in sorted(OUT.iterdir()):
        if p.is_file():add('evidence/stage6d/'+p.name,p.read_bytes())
    for p in sorted((ROOT/'docs').glob('STAGE6D*.md')):add('docs/'+p.name,p.read_bytes())
    for name in ('STAGE6E_PRE_EXECUTION_PROTOCOL.md','POCKETPT_STAGE_6D_INSTRUCTIONS.txt','POCKETPT_MASTER_SPECIFICATION.txt','STAGE6C2_VERIFICATION.md','STAGE6C2_COACHING_POLICY.md','STAGE6C2_STRATEGY_AND_DISPOSITION.md','STAGE6C2_LOAD_CALIBRATION.md','STAGE6C2_REGIONAL_AND_TIME_PROPOSALS.md','STAGE6C2_DEPLOYMENT_PLAN.md'):
        add('docs/'+name,(ROOT/'docs'/name).read_bytes())
    for version in ('stage6c','stage6c1','stage6c2'):
        for p in sorted((ROOT/'docs/fixtures'/version).iterdir()):
            if p.is_file():add('evidence/prior/'+version+'/'+p.name,p.read_bytes())
    with tarfile.open(OUT/'final-source.tar.gz') as t:
        for m in t.getmembers():
            if m.isfile():add('source/'+m.name,t.extractfile(m).read())
    with tarfile.open(OUT/'complete-offline-evidence.tar.gz') as t:
        for m in t.getmembers():
            if m.isfile():add('evidence/expanded/'+m.name,t.extractfile(m).read())
    with tarfile.open(ROOT/'docs/fixtures/stage6c2/neutral-reviewer-packets.tar.gz') as t:
        for m in t.getmembers():
            if m.isfile():add('neutral-reviewer-packets/'+m.name,t.extractfile(m).read())
    add('START_HERE.txt',b'''PocketPT Stage 6D Technical Review - synthetic offline sandbox, 11 December 2026

Recommended reading order:
1. docs/STAGE6D_VERIFICATION.md: actual results and unverified gates.
2. docs/STAGE6D_ARCHITECTURE.md: orchestration, contracts, roadmap limitations.
3. docs/STAGE6D_FIELD_EFFECTIVENESS.md and evidence/stage6d/field-effects.json.
4. evidence/stage6d/complete-programmes.md, then exact athlete inputs, strategy/
   critique tasks, all weeks and failures in evidence/expanded/. All assessments
   in the sandbox are manually authored mocks, NOT professional opinions.
5. docs/STAGE6D_RUNTIME.md: actual Windows measurements; Linux is BLOCKED.
6. docs/STAGE6D_QUALIFIED_REVIEW_GUIDE.md and original neutral-reviewer-packets/.
   Leave mapping-keep-separate from prior evidence out of blinded assessment.
7. docs/STAGE6D_SHARED_POLICY_PROPOSALS.md: no shared-policy changes performed.
8. docs/STAGE6E_PRE_EXECUTION_PROTOCOL.md and frozen exact requests: NOT approved.
9. source/experiments/stage6d/README.md, source code/tests and unchanged dependency
   closure. No application entry point registers this sandbox.

Historical C/C1/C2 evidence is retained under evidence/prior/. Early probes retain
an import failure and earlier adapter versions separately from final results.
Complete raw JSON, unlike rendered first-week tables, contains every returned week
and observation. Prototype policies are not evidence of physiological effectiveness.

No paid API calls, model changes, production data, application integration, branch
push, deployment or release. No credentials, environment files or databases.
The hypertrophy acceptance gate remains CLOSED. Qualified human review and an
authorised controlled application journey remain outstanding.

Integrity: SHA256SUMS.json covers all other members. Recompute each member's SHA256
and compare; ZIP CRCs were also verified. The adjacent .sha256 file hashes the ZIP.
Reproduction requires a separate local checkout/reconstructed repository and the
research dependency pins; Linux compatibility has not been demonstrated.
''')
    secret=re.compile(rb'(?:sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|(?:postgres(?:ql)?|mysql)://[^\s\"\x27]+:[^\s\"\x27]+@)')
    for name,data in entries.items():
        if Path(name).suffix not in ('.gz','.zip') and secret.search(data):raise ValueError('Potential credential in '+name)
    manifest={n:hashlib.sha256(b).hexdigest() for n,b in sorted(entries.items())};add('SHA256SUMS.json',(json.dumps(manifest,indent=2)+'\n').encode())
    out.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n,b in entries.items():z.writestr(n,b)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(entries)
        assert all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in manifest.items())
    text(out.with_suffix('.zip.sha256'),sha(out)+'  '+out.name)
    save(OUT/'export-integrity.json',{'archive_name':out.name,'archive_sha256':sha(out),'archive_bytes':out.stat().st_size,'manifest_entries':len(manifest),'zip_members':len(entries),'crc_and_each_member_sha256_verified':True,'excluded':['credentials','API keys','environment files','application databases','real-user information']})
    print(str(out));print(sha(out))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['evidence','package']);a=p.parse_args()
    evidence() if a.mode=='evidence' else package()
