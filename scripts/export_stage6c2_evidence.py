"""Synthetic offline Stage 6C.2 evidence/neutral-review export; no app mutation."""
from collections import Counter
from copy import deepcopy
from contextlib import ExitStack
import gzip
import hashlib
import io
import json
from pathlib import Path
import random
import statistics
import subprocess
import sys
import tarfile
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))


def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,x):p.write_text(json.dumps(x,indent=2,default=str)+'\n',encoding='utf-8',newline='\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    from scripts.export_stage6c1_evidence import programme,measurements
    from experiments.stage6c2.cases import rows,historical
    from experiments.stage6c2.engine import assess,build
    from experiments.stage6c2.strategy import validate,default
    from experiments.stage6c2.calibration import reuse
    from experiments.stage6c2.policy import VERSION
    from coaching.adapters.bootstrap import default_registry
    from coaching.contracts import Request
    from coaching.disciplines.hypertrophy_catalogue import candidates
    from experiments.stage6c1.suitability import reduce_candidates
    out=ROOT/'docs/fixtures/stage6c2';out.mkdir(exist_ok=True)
    if (out/'summary.json').exists():raise RuntimeError('Refuse overwriting retained final evidence.')
    protected=read(ROOT/'docs/fixtures/stage6c1/protected-source-proof.json')['canonical_lf_sha256']
    old_bytes=read(ROOT/'docs/fixtures/stage6c1/source-and-input-proof.json')['byte_sha256']
    for name,h in protected.items():assert hashlib.sha256((ROOT/name).read_text(encoding='utf-8').encode()).hexdigest()==h,name
    for name,h in old_bytes.items():assert sha(ROOT/name)==h,name
    old_artifacts=read(ROOT/'docs/fixtures/stage6c1/checksum-manifest.json')
    for name,h in old_artifacts.items():assert sha(ROOT/'docs/fixtures/stage6c1'/name)==h,name
    save(out/'protected-history-proof.json',{'canonical_lf_sha256':protected,'stage6c1_byte_sha256':old_bytes,'stage6c1_evidence_byte_sha256':old_artifacts})
    protocol=read(ROOT/'.training-evaluation/stage6c2-final-protocol.json');assert sha(ROOT/'experiments/stage6c2/holdouts.json')==protocol['holdout_bytes_sha256']
    suites={s:read(ROOT/'.training-evaluation'/('stage6c2-final-'+s)/'summary.json')['runs'] for s in ('frozen','regression','hybrid','invalid','holdout')}
    mapping={s:{r['case']:r for r in rows(s)} for s in suites};validation=[];numerical={};compatibility=[];module=default_registry().resolve('hypertrophy')
    with ExitStack() as guards:
        for t in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guards.enter_context(patch(t,side_effect=AssertionError('OFFLINE evidence replay')))
        for suite,runs in suites.items():
            for r in runs:
                inp=mapping[suite][r['case']]
                assert r['input_sha256']==hashlib.sha256(json.dumps(inp['input'],sort_keys=True).encode()).hexdigest()
                assert r['accepted'] is False and r['ready_for_acceptance'] is False
                if not r.get('raw'):continue
                request=Request('hypertrophy',inp['input']);ctx=module.constraints(request)
                if '_experimental_availability' in inp['input']:ctx['_experimental_availability']=deepcopy(inp['input']['_experimental_availability'])
                pool=candidates(ctx);s=default(ctx,pool) if not inp.get('strategy') else validate(inp['strategy'],ctx,pool)
                purpose=r.get('purposes') or {d:p for d,p,v in r['attempts'][-1]['model_info']['purpose_variables'] if r['attempts'][-1]['values'][v]}
                judged=assess(deepcopy(r['raw']),ctx,s,pool,purpose,r['roadmap'])
                validation.append({'suite':suite,'case':r['case'],'recorded':r['status'],'replayed':judged['status'],'independent_valid':judged.get('independent_valid'),'issues':judged.get('quality',{}).get('issues'),'consistent':r['status']==judged['status']})
                assert r['status']==judged['status'],(suite,r['case'],judged.get('quality'))
                # Post-matrix calibration correction: exact fresh-output replay,
                # not an unlabelled second solver generation or rewritten output.
                raw=deepcopy(r['raw'])
                for w in raw['workouts'].values():
                    for e in w['exercises']:
                        e['load_reference']=None
                        for target in e['sets']:target['load_kg']=None
                reuse(raw,ctx);same=raw==r['raw']
                if not r.get('independent_valid'):
                    compatibility.append({'suite':suite,'case':r['case'],'calibration_output_identical':same,'status':'historical_rejection_retained; defective identity must be separately regenerated','final_independent_disposition':judged['status']})
                    continue
                assert same,(suite,r['case'],'calibration replay changed a valid output')
                attempt=r['attempts'][-1]
                if 'model_info' not in attempt:
                    compatibility.append({'suite':suite,'case':r['case'],'calibration_output_identical':same,'status':'Retained existing candidate passes final independent/quality review; no new solver vector exists.'})
                    numerical[suite+':'+r['case']]=measurements(r);continue
                entries,_=reduce_candidates(pool,ctx,s['focus']);m,choices,obj,info=build(ctx,entries,s,preparation=attempt['model_info']['preparation'],options=attempt['model_info']['option_domain'])
                from types import SimpleNamespace
                exact=m.exact_incumbent(SimpleNamespace(x=attempt['values']))
                assert exact is not None,(suite,r['case'],'final-source constraint replay failed')
                old_env=attempt['model_info']['envelopes'];new_env=info['envelopes']
                assert {k:v['routine_upper'] for k,v in old_env.items()}=={k:v['routine_upper'] for k,v in new_env.items()}
                compatibility.append({'suite':suite,'case':r['case'],'calibration_output_identical':same,'exact_final_source_incumbent_constraints':'passed','contextual_envelopes_unchanged':True,'interpretation':'Final-source deterministic replay, not a new stochastic/search sample.'})
                numerical[suite+':'+r['case']]=measurements(r)
    save(out/'independent-validation-and-disposition-replay.json',validation);save(out/'final-source-compatibility-replay.json',compatibility)
    # Explicit old exception controls: do not alter targets or issue validity.
    controls=[]
    with tarfile.open(ROOT/'docs/fixtures/stage6c1/complete-evaluation-evidence.tar.gz') as t:
        for case in ('CF_TIME','H08','SHORT_BUILD','SHORT_CALIBRATION'):
            prefix='stage6c1-restricted-exceptions/'+case+'/'
            old=json.load(t.extractfile(prefix+'result.json'));inp=json.load(t.extractfile(prefix+'input.json'))['input'];ctx=module.constraints(Request('hypertrophy',inp));pool=candidates(ctx)
            purposes=old.get('selected_structure',{}).get('purposes',{})
            judged=assess(deepcopy(old['raw']),ctx,default(ctx,pool),pool,purposes,old['roadmap'])
            from coaching.disciplines.hypertrophy_programming import materialise
            from resistance_structure import session_seconds
            review_block=materialise(deepcopy(old['raw']),Request('hypertrophy',inp),old['roadmap'],ctx)
            judged['derived_review_only_block']=review_block
            judged['derived_actual_minutes']={s['day_name']:session_seconds(s)/60 for s in review_block['weeks'][0]['workouts']}
            controls.append({'case':case,'old_recorded_status':old['status'],'new_quality_disposition':judged['status'],'result':judged,'synthetic_input':inp})
    assert next(c for c in controls if c['case']=='CF_TIME')['new_quality_disposition']=='independently_invalid'
    assert all(c['new_quality_disposition']=='coaching_revision_required' for c in controls if c['case']!='CF_TIME')
    save(out/'unchanged-exception-control-replays.json',controls)
    old_path=ROOT/'.training-evaluation/stage6c1-final-frozen/summary.json'
    if old_path.exists():old_runs=read(old_path)['runs']
    else:
        with tarfile.open(ROOT/'docs/fixtures/stage6c1/complete-evaluation-evidence.tar.gz') as t:old_runs=json.load(t.extractfile('stage6c1-final-frozen/summary.json'))['runs']
    old_frozen={r['case']:r for r in old_runs}
    comparisons=[];complete=['# Full Stage 6C.2 synthetic programme comparisons\n\nOffline, not professional validation. First evaluations and later diagnostics remain separate.']
    for suite in ('frozen','regression','holdout','hybrid'):
        for r in suites[suite]:
            case=r['case'];complete+=['## '+suite+' / '+case]
            if suite in ('frozen','regression'):
                before=old_frozen[case] if suite=='frozen' else historical(case)
                complete+=['### Retained Stage 6C.1',programme(before)]
                comparisons.append({'suite':suite,'case':case,'before':measurements(before),'after':measurements(r)})
            complete+=['### Stage 6C.2',programme(r),'Strategy:\n```json\n'+json.dumps(r.get('strategy'),indent=2)+'\n```',
                'Disposition/quality:\n```json\n'+json.dumps({'status':r['status'],'quality':r.get('quality'),'calibration':r.get('calibration'),'conflict':r.get('conflict'),'assessment':r.get('assessment')},indent=2)+'\n```']
    complete+=['## Later diagnostic runs — excluded from first-evaluation denominators']
    for folder in ('stage6c2-postfix-identity','stage6c2-posterior-conservative','stage6c2-posterior-variation'):
        for r in read(ROOT/'.training-evaluation'/folder/'summary.json')['runs']:complete+=['### '+folder+' / '+r['case'],programme(r)]
    for p in sorted((ROOT/'.training-evaluation/stage6c2-explicit-flex').glob('*.json')):
        item=read(p);complete+=['### Explicit flexible availability / '+p.stem,'Synthetic assessment: '+json.dumps(item['input']['_experimental_availability']),programme(item['result'])]
    (out/'complete-programmes-and-comparisons.md').write_text('\n\n'.join(complete)+'\n',encoding='utf-8',newline='\n')
    save(out/'before-after-metrics.json',comparisons);save(out/'numerical-programme-metrics.json',numerical)
    hybrid=[]
    for name in ('BALANCED','LOWER','REGIONAL','SHORT','CALIBRATION','ESTABLISHED'):
        pair=[next(r for r in suites['hybrid'] if r['case']==name+'_'+v) for v in ('JOINT','AUTHORED')]
        assert pair[0]['input_sha256']==pair[1]['input_sha256']
        signatures=[]
        for r in pair:
            signatures.append({d:[(e['exercise_key'],[(t['repeat'],t['reps_min'],t['reps_max'],t['rest_seconds'],t['rir'],t['load_kg']) for t in e['sets']]) for e in w['exercises']] for d,w in r.get('raw',{}).get('workouts',{}).items()})
        hybrid.append({'profile':name,'same_athlete_input':True,'statuses':[r['status'] for r in pair],'different_complete_numerical_prescriptions':signatures[0]!=signatures[1],
            'purposes':[r.get('purposes') for r in pair],'strategies':[r.get('strategy') for r in pair],'meaning':'Difference is not evidence of superiority; a conflict is not a successful alternative programme.'})
    save(out/'manual-hybrid-strategy-comparisons.json',hybrid)
    # Select informative cases, not every repeat/configuration, for neutral review.
    lookup={(suite,r['case']):r for suite,runs in suites.items() for r in runs}
    selected=[('frozen','H01'),('frozen','H06'),('frozen','H11'),('frozen','H05'),('frozen','REGIONAL_SIDE'),('frozen','REGIONAL_REAR'),
        ('regression','HO_POSTERIOR_3DAY'),('regression','HO_LATS_HOME'),('regression','HO_NEW_CHEST'),('hybrid','EXACT_SINGLE_CALIBRATION'),('holdout','N_GLUTE_3')]
    neutral=ROOT/'.training-evaluation/reviewer-stage6c2';neutral.mkdir(exist_ok=False);rng=random.Random(602);masked=[]
    for index,(suite,case) in enumerate(selected):
        label=f'P{index+1:02d}';folder=neutral/label;folder.mkdir();r=lookup[suite,case];inp=mapping[suite][case]
        save(folder/'athlete-and-strategy.json',{'synthetic':True,'athlete':inp['input'],'intended_strategy':r.get('strategy')})
        pair=[('stage6c2',r)]
        if suite=='regression' and case=='HO_POSTERIOR_3DAY':pair.append(('stage6c1',historical(case)))
        rng.shuffle(pair)
        for i,(origin,item) in enumerate(pair):
            name='Programme-'+chr(65+i);block=deepcopy(item.get('block'))
            if block:block.get('strategy',{}).pop('quality_report',None)
            save(folder/(name+'.json'),{'prescription':item.get('raw'),'complete_block':block,'roadmap':item.get('roadmap'),'actual_minutes':item.get('actual_minutes'),'calibration':item.get('calibration'),'constraint_information':item.get('conflict'),'explicit_exceptions':item.get('raw',{}).get('exceptions',[])})
            masked.append({'packet':label,'programme':name,'suite':suite,'case':case,'origin':origin})
        save(folder/'review-form.json',{'reviewer':None,'qualifications':None,'date':None,'decision':None,'critical_issues':[],'rationale':None,'status':'pending qualified assessment',
            'questions':['Does the complete week serve the stated athlete goal and actual availability?','Are exercise selection, working/preparation dose, regional coverage, effort and rest defensible?','Are shared/local demands, recovery and scheduling practical?','Is calibration/progression justified by the actual evidence?','What conflicts, missing evidence or critical revisions should block use?']})
    cf=next(c for c in controls if c['case']=='CF_TIME');folder=neutral/'P12';folder.mkdir();item=cf['result'];display=deepcopy(item['derived_review_only_block']);display.get('strategy',{}).pop('quality_report',None)
    save(folder/'athlete-and-strategy.json',{'synthetic':True,'athlete':cf['synthetic_input'],'intended_strategy':{'objective':'hypertrophy','exception_requests':item['raw']['exceptions']}})
    save(folder/'Programme-A.json',{'prescription':item['raw'],'complete_block':display,'roadmap':item['roadmap'],'actual_minutes':item['derived_actual_minutes'],'explicit_exceptions':item['raw']['exceptions']})
    save(folder/'review-form.json',{'reviewer':None,'qualifications':None,'decision':None,'critical_issues':[],'rationale':None,'status':'pending qualified assessment','questions':['Is this week worthwhile and practical for the actual time?','Are the exception claims justified and what useful work or alternatives remain?']})
    masked.append({'packet':'P12','programme':'Programme-A','suite':'legacy_exception_control','case':'CF_TIME','origin':'stage6c1'})
    save(neutral/'README.json',{'scope':'12 representative synthetic athlete packets, not every repeated configuration; all forms blank. No developer quality verdict or origin mapping supplied in packets. Neutral aid, not guaranteed double blinding.'})
    with tarfile.open(out/'neutral-reviewer-packets.tar.gz','w:gz') as t:
        for p in neutral.rglob('*'):
            if p.is_file():t.add(p,arcname=p.relative_to(neutral).as_posix())
    with gzip.open(out/'mapping-keep-separate.json.gz','wt',encoding='utf-8') as f:json.dump(masked,f,indent=2)
    # Retain every failed/unsolved/revision attempt with complete synthetic inputs.
    files=[]
    for p in (ROOT/'.training-evaluation').glob('stage6c2-*'):
        files.extend([p] if p.is_file() else [f for f in p.rglob('*') if f.is_file()])
    with tarfile.open(out/'complete-offline-evidence.tar.gz','w:gz') as t:
        for p in sorted(set(files)):
            assert p.suffix in ('.json','.txt','.gz'),p
            t.add(p,arcname=p.relative_to(ROOT/'.training-evaluation').as_posix())
    sourcefiles=[p for p in (ROOT/'experiments/stage6c2').iterdir() if p.is_file()]+[ROOT/n for n in protected]+[ROOT/n for n in old_bytes]+[Path(__file__).resolve()]
    with tarfile.open(out/'prototype-and-protected-source.tar.gz','w:gz') as t:
        for p in sorted(set(sourcefiles)):t.add(p,arcname=p.relative_to(ROOT).as_posix())
    save(out/'source-and-input-proof.json',{'final_source_byte_sha256':{p.relative_to(ROOT).as_posix():sha(p) for p in sourcefiles},'final_protocol':protocol,
        'input_sha256':{s:{r['case']:r['input_sha256'] for r in runs} for s,runs in suites.items()},'generation_source_hashes':'Retained separately in every worker result; final-source replay is explicitly distinguished.'})
    summary={'date':'2026-12-10','offline':True,'synthetic':True,'paid_calls':0,'quality_policy':VERSION,'suite_counts':{s:dict(Counter(r['status'] for r in runs)) for s,runs in suites.items()},
        'generation_runs':sum(map(len,suites.values())),'prescription_candidates_independently_replayed':len(validation),'replay_consistent':all(v['consistent'] for v in validation),
        'qualified_assessments':0,'neutral_reviewer_packets':len(selected)+1,'gate':'closed','production_changes':False,
        'runtime':{s:{'median_worker_seconds':statistics.median(r['worker_wall_seconds'] for r in runs),'max_peak_rss_bytes':max(r['process_peak_rss_bytes'] for r in runs)} for s,runs in suites.items()},
        'local_source_commit_before_export':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()}
    save(out/'summary.json',summary)
    save(out/'checksum-manifest.json',{p.name:sha(p) for p in out.iterdir() if p.is_file() and p.name!='checksum-manifest.json'})
    for p in out.glob('*.tar.gz'):
        with tarfile.open(p) as t:
            for m in t.getmembers():
                assert not m.name.startswith('/') and '..' not in Path(m.name).parts
                if m.isfile():t.extractfile(m).read()
    print(json.dumps(summary,indent=2))


if __name__=='__main__':main()
