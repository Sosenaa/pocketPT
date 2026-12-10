"""Export synthetic Stage6C.1 research evidence only; no provider or database."""
from collections import Counter
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path
import random
import shutil
import statistics
import subprocess
import sys
import tarfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))


def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,data):p.write_text(json.dumps(data,indent=2,default=str)+'\n',encoding='utf-8',newline='\n')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def measurements(r):
    from resistance_policy import count_groups,credits
    from exercise_catalogue import BY_KEY
    raw=r.get('raw',{});sessions=raw.get('workouts',{});rows=[len(s['exercises']) for s in sessions.values() if s['exercises']]
    groups=count_groups(r['block']['weeks'][0]['workouts']) if r.get('block') else None
    doses=[sum(t['repeat'] for t in e['sets'] if t['set_type']=='working') for s in sessions.values() for e in s['exercises']]
    keys={e['exercise_key'] for s in sessions.values() for e in s['exercises']};patterns={BY_KEY[k]['pattern'] for k in keys}
    adjacent=0
    days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    if sessions:
        counts={d:{g:sum(sum(t['repeat'] for t in e['sets'] if t['set_type']=='working')*credits(e['exercise_key'])[g] for e in s['exercises']) for g in ('chest','back','shoulders','quads','hamstrings','glutes','biceps','triceps','calves','core')} for d,s in sessions.items()}
        adjacent=sum(min(counts[d][g],counts[days[(i+1)%7]][g]) for i,d in enumerate(days) for g in counts[d])
    return {'status':r['status'],'rows':rows,'singleton_days':sum(n==1 for n in rows),'max_rows':max(rows,default=0),
        'max_exercise_working_sets':max(doses,default=0),'weekly_working_sets':sum(doses),'keys':sorted(keys),'patterns':sorted(patterns),
        'groups':groups,'adjacent_min_credit_sum_descriptive_not_fatigue':adjacent,'minutes':r.get('actual_minutes'),
        'flags':r.get('coaching_findings',{}).get('flags'),'programme_sha256':r.get('programme_sha256'),
        'worker_wall_seconds':r.get('worker_wall_seconds'),'peak_rss_bytes':r.get('process_peak_rss_bytes')}


def programme(r):
    out=[f"Outcome: {r['status']}. Accepted: false. Synthetic/offline; professional assessment pending."]
    if not r.get('raw'):
        out.append('No prescription produced. '+json.dumps(r.get('assessment',r.get('independent_failure',{}))))
        return '\n\n'.join(out)
    out += ['| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |',
        '|---|---|---|---|---|---:|---|']
    for day,s in r['raw']['workouts'].items():
        if not s['exercises']:out.append(f'| {day} | Rest | — | — | — | — | — |')
        for e in s['exercises']:
            for t in e['sets']:
                out.append(f"| {day} | {e['exercise_key']} / {e['role']} | {t['set_type']} | {t['repeat']} × {t['reps_min']}–{t['reps_max']} | {t['rir']} | {t['rest_seconds']} | {t['load_kg'] if t['load_kg'] is not None else 'unknown'} |")
    out += ['','Calculated minutes: '+json.dumps(r.get('actual_minutes',{})),
        '\nRoadmap and progression (complete exact representation):\n```json\n'+json.dumps(r.get('roadmap'),indent=2)+'\n```',
        '\nWorkload distribution:\n```json\n'+json.dumps(measurements(r)['groups'],indent=2)+'\n```',
        '\nExceptions: '+json.dumps(r['raw'].get('exceptions',[])),
        '\nIndependent failure, if any: '+json.dumps(r.get('independent_failure'))]
    return '\n'.join(out)


def main():
    out=ROOT/'docs/fixtures/stage6c1';out.mkdir(parents=True,exist_ok=False)
    base=read(ROOT/'docs/fixtures/stage6c/summary.json');proof={}
    for path,h in base['canonical_lf_source_sha256'].items():
        actual=hashlib.sha256((ROOT/path).read_text(encoding='utf-8').encode()).hexdigest()
        if actual!=h:raise RuntimeError('Protected source changed: '+path)
        proof[path]=actual
    save(out/'protected-source-proof.json',{'unchanged':True,'canonical_lf_sha256':proof})
    final=read(ROOT/'.training-evaluation/stage6c1-final-frozen/summary.json')['runs']
    hold=read(ROOT/'.training-evaluation/stage6c1-final-holdouts/summary.json')['runs']
    old=read(ROOT/'.training-evaluation/stage6c-matrix-final/summary.json')['cases']
    old_by={r['case']:r for r in old};final_by={r['case']:r for r in final}
    from experiments.stage6c.evaluate import scenarios
    frozen_inputs={r['case']:r for r in scenarios()}
    for r in final:
        expected=hashlib.sha256(json.dumps(frozen_inputs[r['case']]['input'],sort_keys=True).encode()).hexdigest()
        if r['input_sha256']!=expected:raise RuntimeError('Frozen input changed '+r['case'])
    protocol=read(ROOT/'.training-evaluation/stage6c1-final-protocol.json')
    if digest(ROOT/'experiments/stage6c1/holdouts.json')!=protocol['holdout_definition_sha256']:raise RuntimeError('Holdouts changed')
    # All independently validated prescriptions, including review-only candidates
    # from every experimental configuration, are rechecked with application code.
    from contextlib import ExitStack
    from unittest.mock import patch
    from coaching.adapters.bootstrap import default_registry
    from coaching.contracts import Request
    from coaching.disciplines.hypertrophy_programming import materialise
    validations=[];module=default_registry().resolve('hypertrophy')
    with ExitStack() as guards:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):
            guards.enter_context(patch(target,side_effect=AssertionError('OFFLINE evidence export')))
        worker_files=sorted((ROOT/'.training-evaluation').glob('stage6c1-*/**/result.json'))
        exploratory=sorted((ROOT/'.training-evaluation').glob('stage6c1-*-first.json'))
        for p in worker_files+exploratory:
            if 'cpsat' in p.parts or 'linux-wheels' in p.parts:continue
            r=read(p)
            if not r.get('raw') or not r.get('roadmap'):continue
            if p in exploratory:
                case=p.name.removeprefix('stage6c1-').removesuffix('-first.json')
                inp=frozen_inputs[case]
            else:inp=read(p.with_name('input.json'))
            request=Request('hypertrophy',inp['input']);ctx=module.constraints(request)
            error=None
            try:
                module.validate_roadmap(request,{'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}},ctx,r['roadmap'])
                b=materialise(deepcopy(r['raw']),request,deepcopy(r['roadmap']),ctx)
                module.validate_block(request,r['roadmap'],ctx,b)
            except (ValueError,KeyError,TypeError) as e:error={'type':type(e).__name__,'message':str(e)}
            expected=r['status']=='feasible_found'
            validations.append({'path':p.relative_to(ROOT).as_posix(),'declared_status':r['status'],'revalidation':'passed' if error is None else 'rejected','failure':error,'consistent':expected==(error is None)})
    save(out/'independent-revalidation.json',validations)
    if not all(v['consistent'] for v in validations):raise RuntimeError('Independent outcome mismatch; preserve and investigate')
    comparisons={r['case']:{'before':measurements(old_by[r['case']]),'after':measurements(r)} for r in final}
    save(out/'before-after-metrics.json',comparisons)
    regressions=[]
    def check(name,ok,details):regressions.append({'check':name,'passed':bool(ok),'details':details})
    for case in ('H02','H03','H11'):
        m=measurements(final_by[case]);check(case+' no unexplained singleton',m['singleton_days']==0,m)
    h=measurements(final_by['H06']);check('H06 contextual loadability and complements','bodyweight_squat' not in h['keys'] and {'hinge','horizontal_pull','vertical_pull','knee_flexion'}<=set(h['patterns']),h)
    p=measurements(final_by['CF_PRIORITY']);check('CF_PRIORITY practical exercise count',p['max_rows']<=8,p)
    for case,region in (('REGIONAL_SIDE','side_delts'),('REGIONAL_REAR','rear_delts')):
        data=final_by[case].get('coaching_findings',{}).get('regional',{});regions=data.get('regions',{})
        check(case+' meaningful regional emphasis',bool(regions) and all(regions[region]['direct_sets']>regions[other]['direct_sets'] for other in ('front_delts','side_delts','rear_delts') if other!=region),data)
    check('all final feasible pass unchanged validators',all(r.get('independent_deterministic_validation')=='passed' for r in final+hold if r['status']=='feasible_found'),{})
    check('all retain acceptance gate',all(r.get('accepted') is False for r in final+hold),{})
    save(out/'targeted-regressions.json',regressions)
    if not all(r['passed'] for r in regressions):raise RuntimeError('Targeted regression failed; do not weaken it')
    complete=['# Complete before-and-after frozen programmes\n\nSynthetic, offline. These are complete comparison outputs, not professional approval. Exact full inputs and per-run source hashes are retained in the archive.\n']
    for r in final:
        case=r['case'];complete += ['## '+case,'### Frozen Stage 6C',programme(old_by[case]),'### Stage 6C.1 frozen main configuration',programme(r)]
    (out/'complete-before-after-programmes.md').write_text('\n\n'.join(complete)+'\n',encoding='utf-8',newline='\n')
    (out/'complete-holdout-programmes.md').write_text('\n\n'.join(['# Separately defined synthetic holdouts']+['## '+r['case']+'\n\n'+programme(r) for r in hold])+'\n',encoding='utf-8',newline='\n')
    shutil.copyfile(ROOT/'docs/fixtures/stage6c/final-complete-runs.tar.gz',out/'frozen-before-complete-runs.tar.gz')
    # Neutral order deliberately has no algorithm names, objective scores or
    # developer judgement; mapping is kept in a distinct archive.
    neutral=ROOT/'.training-evaluation/stage6c1-neutral-packets';neutral.mkdir(exist_ok=False)
    mapping=[];rng=random.Random(6101)
    rubric=(ROOT/'docs/COACHING_COACH_REVIEW_WORKSHEET.md').read_text(encoding='utf-8')
    (neutral/'READ_FIRST.txt').write_text('All observations are synthetic. Review complete weeks independently. No qualified judgements have been supplied. Do not infer physiological outcomes. Source mapping is retained separately.\n',encoding='utf-8')
    (neutral/'review-worksheet.md').write_text(rubric,encoding='utf-8')
    for index,r in enumerate(final+hold):
        case=r['case'];label=f'R{index+1:03d}';folder=neutral/label;folder.mkdir()
        inp=frozen_inputs[case]['input'] if case in frozen_inputs else read(ROOT/'.training-evaluation/stage6c1-final-holdouts'/case/'input.json')['input']
        save(folder/'athlete.json',inp)
        pair=[('frozen_stage6c',old_by[case]),('stage6c1_main',r)] if case in old_by else [('stage6c1_holdout',r)]
        rng.shuffle(pair)
        for j,(origin,result) in enumerate(pair):
            name='Programme-'+chr(65+j)
            save(folder/(name+'.json'),{'synthetic':True,'assessment':result.get('assessment'),'prescription':result.get('raw'),'roadmap':result.get('roadmap'),'complete_block':result.get('block'),'independent_failure':result.get('independent_failure')})
            mapping.append({'review_id':label,'programme':name,'origin':origin,'case':case,'sha256':result.get('programme_sha256')})
        save(folder/'review-form.json',{'reviewer':None,'qualifications':None,'decision':None,'critical_issues':[],'rationale':None,'status':'pending independent qualified review'})
    with tarfile.open(out/'neutral-reviewer-packets.tar.gz','w:gz') as tar:
        for p in sorted(neutral.rglob('*')):
            if p.is_file():tar.add(p,arcname=p.relative_to(neutral).as_posix())
    with gzip.open(out/'mapping-keep-separate.json.gz','wt',encoding='utf-8') as f:json.dump(mapping,f,indent=2)
    # Whitelisted synthetic evaluation roots only, never environment/database files.
    roots=[p for p in (ROOT/'.training-evaluation').glob('stage6c1-*') if p.name not in ('stage6c1-cpsat','stage6c1-linux-wheels','stage6c1-neutral-packets')]
    files=[]
    for root in roots:
        files.extend([root] if root.is_file() else [p for p in root.rglob('*') if p.is_file()])
    allowed=[]
    for p in files:
        if p.suffix not in ('.json','.txt','.md'):raise RuntimeError('Unexpected evidence extension '+str(p))
        if p.name.startswith('.env') or any(w in p.name.lower() for w in ('credential','secret','database')):raise RuntimeError('Forbidden export filename '+str(p))
        allowed.append(p)
    with tarfile.open(out/'complete-evaluation-evidence.tar.gz','w:gz') as tar:
        for p in sorted(set(allowed)):tar.add(p,arcname=p.relative_to(ROOT/'.training-evaluation').as_posix())
    # Source dependencies are explicit known protected files + new research code.
    source_paths=[ROOT/n for n in proof]+list((ROOT/'experiments/stage6c1').glob('*'))+[Path(__file__).resolve(),ROOT/'scripts/package_stage6c1_review.py']
    with tarfile.open(out/'exact-prototype-and-protected-dependencies.tar.gz','w:gz') as tar:
        for p in sorted(set(p for p in source_paths if p.is_file())):tar.add(p,arcname=p.relative_to(ROOT).as_posix())
    stage_files={p.relative_to(ROOT).as_posix():digest(p) for p in (ROOT/'experiments/stage6c1').glob('*') if p.is_file()}
    save(out/'source-and-input-proof.json',{'byte_sha256':stage_files,'frozen_input_sha256':{r['case']:r['input_sha256'] for r in final},'protocol':protocol})
    status_counts={'frozen':dict(Counter(r['status'] for r in final)),'holdouts':dict(Counter(r['status'] for r in hold))}
    metrics={label:{'count':len([r for r in rs if r.get('solver_called')]),
        'median_worker_seconds':statistics.median(r['worker_wall_seconds'] for r in rs if r.get('solver_called')),
        'max_peak_rss_bytes':max(r.get('process_peak_rss_bytes',0) for r in rs)} for label,rs in [('before',old),('after',final),('holdouts',hold)]}
    save(out/'summary.json',{'date':'2026-12-10','offline':True,'synthetic':True,'paid_calls':0,'production_changes':False,
        'counts':status_counts,'metrics':metrics,'independent_revalidation_outcomes':dict(Counter(v['revalidation'] for v in validations)),
        'targeted_regressions':len(regressions),'targeted_regressions_passed':sum(v['passed'] for v in regressions),
        'remaining_review_flags':{r['case']:r.get('coaching_findings',{}).get('flags',[]) for r in final+hold if r.get('coaching_findings',{}).get('flags')},
        'neutral_review_forms':len(final+hold),'qualified_assessments':0,'acceptance_gate':'closed','source_commit_before_export':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()})
    save(out/'checksum-manifest.json',{p.name:digest(p) for p in out.iterdir() if p.is_file() and p.name!='checksum-manifest.json'})
    for p in out.glob('*.tar.gz'):
        with tarfile.open(p) as tar:
            for member in tar.getmembers():
                if member.isfile():tar.extractfile(member).read()
    print(json.dumps(read(out/'summary.json'),indent=2))


if __name__=='__main__':main()
