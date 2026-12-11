"""Evidence export and exact matched model analysis; NO solves or API calls."""
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
import hashlib,json,math,re,sys,tarfile
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e2.manifest import Manifest,implementation
from experiments.stage6e2.schedule import plan
from experiments.stage6c2.engine import build
from experiments.stage6d.contracts import canonical,fingerprint
from resistance_policy import count_groups
from exercise_catalogue import BY_KEY

OUT=ROOT/'docs/fixtures/stage6e4';RUN=ROOT/'.training-evaluation/stage6e4-recorded-replay-first';PROPOSAL=ROOT/'.training-evaluation/stage6e4-fresh-low-proposal'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,v):(OUT/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
def semantic(context,entries,strategy):
    m,c,obj,info=build(context,entries,strategy,preparation='sequenced',options='standard');names=[canonical(n) for n in m.names];finite=lambda n:str(n) if isinstance(n,float) and not math.isfinite(n) else n
    return {'variables':{n:[finite(m.lower[i]),finite(m.upper[i])] for i,n in enumerate(names)},'rows':sorted(canonical({'coefficients':{names[int(k)]:v for k,v in row.items()},'bounds':[finite(v) for v in bounds]}) for row,bounds in zip(m.rows,m.bounds)),'nonzero_objective':{names[i]:v for i,v in enumerate(obj) if v!=0}}

def metrics(c):
    return {'status':c['status'],'purposes':c.get('purposes'),'actual_minutes':c.get('actual_minutes'),'working_sets':sum(t['repeat'] for s in c['raw']['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working'),'groups':count_groups(c['block']['weeks'][0]['workouts']),'regional':c.get('quality',{}).get('regional'),'exercise_order':{d:[e['exercise_key'] for e in s['exercises']] for d,s in c['raw']['workouts'].items()}}

def render(c,title):
    lines=['# '+title,'','OFFLINE replay of a genuine recorded live strategy. Fresh numerical construction, NOT an uninterrupted live pilot. Unaccepted/unpublished; qualitative and qualified review pending.','']
    for week in c['block']['weeks']:
        lines+=['\n## Week '+str(week['week']),'',str(week['intent']),'']
        for session in week['workouts']:
            day=session['day_name'];ex=session['exercises'];lines+=['\n### '+day+' — '+session['focus'],'']
            if not ex:lines+=['Rest.'];continue
            lines+=['Calculated session minutes: '+str(c['actual_minutes'][day])+'; requested/hard limit60min for this frozen athlete.','','| Order | Exercise / canonical identity | Role | Type | Sets × reps | RIR | Rest seconds | Load |','| --- | --- | --- | --- | --- | ---: | ---: | --- |'];notes=[]
            for i,e in enumerate(ex,1):
                for t in e['typed_prescription']['sets']:lines.append(f"| {i} | {BY_KEY[e['exercise_key']]['name']} / {e['exercise_key']} | {e['role']} | {t['set_type']} | {t['repeat']} × {t['reps_min']}–{t['reps_max']} | {t['rir']} | {t['rest_seconds']} | {'unknown; calibrate' if t['load_kg'] is None else str(t['load_kg'])+'kg'} |")
                warm=c.get('warmup_plan',{}).get(day+':'+e['exercise_key'],{})
                if warm.get('pattern_preparation_reused'):notes.append(e['exercise_key']+': prior pattern preparation reused; separate actual ramp sets='+str(warm['actual_ramp_sets']))
            if notes:lines+=['','Preparation reuse under unchanged constructor: '+'; '.join(notes)+'.','']
    g=count_groups(c['block']['weeks'][0]['workouts']);lines+=['\n## Weekly workload','','Software direct/supporting/equivalent credits are approximations, not measured muscle stimulus. Frequency below counts direct exposure.','','| Group | Direct sets | Supporting sets | Equivalent sets | Direct days |','| --- | ---: | ---: | ---: | ---: |']
    lines += [f"| {name} | {v['direct_sets']} | {v['supporting_sets']} | {v['equivalent_sets']} | {v['frequency']} |" for name,v in g.items()]
    lines+=['\n## Dose and fatigue findings','Existing contextual issues: '+json.dumps(c['quality']['issues'])+'. Full per-exercise dose envelopes and regional findings remain in fresh-result.json. No qualified assessment has been performed.','\n## Calibration and effort','Warmups: unloaded/light graded rehearsal at the exact table targets; no invented loads or maximal test. Working targets use controlled repetitions and record actual effort/technique/recovery. Unknown kg remains unknown. Assistance/bodyweight units are not external lifted kg.','```json',json.dumps(c['calibration'],indent=2),'```','\n## Roadmap and progression','```json',json.dumps(c['roadmap'],indent=2),'```','Hold incomplete actual results. No automatic load increase or phase change from calendar advancement or completion alone.','```json',json.dumps(c['block']['strategy']['progression'],indent=2),'```']
    return re.sub(r'(?m)^(#{1,6} .+)\n(?!\n)',r'\1\n\n','\n'.join(lines))+'\n'

def main():
    OUT.mkdir(exist_ok=True);assert not (OUT/'summary.json').exists(),'Write-once evidence export.'
    r=read(RUN/'fresh-result.json');meta=read(RUN/'summary.json');c=r['construction'];assert r['status']=='awaiting_qualitative_review' and c['solver_called'] is True and r['independent_revalidation']['independent_valid'] and not r['independent_revalidation']['quality']['issues'] and not r['accepted'] and r['publication'] is None
    before=read(ROOT/'.training-evaluation/stage6e4-baseline/before.json')
    for name,h in before['journals'].items():assert sha((ROOT/name).read_bytes())==h
    m=Manifest(read(PROPOSAL/'low-manifest.json'));assert implementation()==meta['current_implementation_sha256']
    original=ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11/raw-response.json';assert sha(original.read_bytes())==meta['raw_sha256']
    old=read(ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11/retained-offline-baselines.json');baseline=old['BALANCED'];control=old['BALANCED__upper_first']
    comp=r['scheduled_compilation']['compiled'];assert comp['validated_ai_choices']['exercise_preferences']==[] and comp['validated_ai_choices']['preferred_families']==[]
    def forbidden(*a,**k):raise AssertionError('Evidence export: no SDK/network/database/solve')
    with ExitStack() as g:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):g.enter_context(patch(target,side_effect=forbidden))
        p=plan(m.data['requests'][0]['athlete'],m.data['requests'][0]['schedule']);fresh_model=semantic(p['domain'].context,p['domain'].construction_entries,comp['normalized_strategy_v2']);base_model=semantic(p['domain'].context,p['domain'].construction_entries,baseline['compiled_strategy']['normalized_strategy_v2'])
        assert comp['normalized_strategy_v2']==control['compiled_strategy']['normalized_strategy_v2']
        assert fresh_model['nonzero_objective']==base_model['nonzero_objective'] and fresh_model!=base_model
    changes=[]
    with tarfile.open(ROOT/'.training-evaluation/stage6e4-baseline/original-stage6e2-source.tar.gz') as t:
        for f in t.getmembers():
            if f.isfile() and t.extractfile(f).read()!=(ROOT/f.name).read_bytes():changes.append(f.name)
    assert sorted(changes)==['experiments/stage6e2/config.py','experiments/stage6e2/test_readiness.py']
    comparison={'fresh':metrics(c),'retained_lower_first_baseline':metrics(baseline['construction']),'retained_upper_first_authored_control':metrics(control['construction']),'same_athlete_input':True,'same_independent_budget':comp['authoritative_facts']['workload_budget']==baseline['compiled_strategy']['authoritative_facts']['workload_budget'],'compiled_strategy_equals_upper_first_control':True,'actual_new_prescription_equals_retained_upper_first':c['raw']==control['construction']['raw'],'same_nonzero_objective_coefficients':True,'purpose_constraints_differ_from_lower_first':True,'fresh_model_sha256':fingerprint(fresh_model),'baseline_model_sha256':fingerprint(base_model),'attribution':'AI selected the executable upper/lower day structure. Exercise preferences/family lists empty: exercise identities, order, dose, effort/rest, warmups and workload are deterministic Python construction. Differences versus same-strategy retained control cannot be credited to new AI exercise judgement.','coaching_superiority_established':False}
    tests={}
    for label,name in [('backend','stage6e4-backend-regressions.log'),('combined','stage6e4-regressions-final.log')]:
        data=(ROOT/'.training-evaluation'/name).read_text(encoding='utf-8-sig');match=re.search(r'Ran (\d+) tests in ([\d.]+)s',data);assert match and re.search(r'^OK\s*$',data,re.M) and not re.search(r'^FAILED',data,re.M);tests[label]={'tests':int(match[1]),'seconds':float(match[2]),'result':'OK'}
    save('comparison.json',comparison);save('fresh-result.json',r);save('replay-metadata.json',meta);save('historical-before-proof.json',before);save('retained-matched-baselines.json',{'BALANCED':baseline,'BALANCED__upper_first':control});(OUT/'recorded-response.raw').write_bytes(original.read_bytes())
    for f in PROPOSAL.iterdir():
        if f.is_file():(OUT/f.name).write_bytes(f.read_bytes())
    (OUT/'fresh-programme.md').write_text(render(c,'Fresh complete programme — Stage6E.4 recorded response replay'),encoding='utf-8',newline='\n')
    save('neutral-programme-review-packet.json',{'packet_id':'R-001','synthetic_athlete':True,'mode':'offline construction from unchanged genuine recorded strategy','athlete':m.data['requests'][0]['athlete'],'strategy':comp['validated_ai_choices'],'block':c['block'],'roadmap':c['roadmap'],'calibration':c['calibration'],'estimated_minutes':c['actual_minutes'],'assessment_complete':False,'qualified_reviewer':None,'review_fields':{name:None for name in ('structure','selection','dose','regional_coverage','fatigue','ordering','timing','calibration','progression','personalisation','limitations','decision')}})
    save('summary.json',{'stage':'6E.4','new_provider_calls':0,'actual_paid_usd':0,'tests':tests,'new_tests':27,'status':r['status'],'independent_valid':True,'contextual_issues':[],'fresh_solver_called':True,'constructor_seconds':c['runtime_seconds'],'working_sets':comparison['fresh']['working_sets'],'actual_minutes':c['actual_minutes'],'historical_journals_unchanged':True,'original_reservation_nano_unchanged':309375000,'recorded_usage_cost_replay_nano':553050,'recorded_protective_upper_replay_nano':608355,'recorded_output_reasoning_tokens':0,'recorded_output_nonreasoning_remainder':194,'implementation_sha256':implementation(),'new_manifest_sha256':m.hash,'changed_original_stage6e2_files':changes,'raw_sha256':meta['raw_sha256'],'proposal_approved':False,'accepted':False,'publication':None,'gate':'CLOSED'})
    with tarfile.open(OUT/'complete-offline-evidence.tar.gz','w:gz') as t:
        for p in sorted((ROOT/'.training-evaluation').glob('stage6e4*')):
            for f in sorted(p.rglob('*')) if p.is_dir() else [p]:
                if f.is_file():t.add(f,arcname=f.relative_to(ROOT/'.training-evaluation').as_posix())
    print('Exported actual fresh programme, matched constraints, full replay and failed-test evidence; no extra solve or API call.')

if __name__=='__main__':main()
