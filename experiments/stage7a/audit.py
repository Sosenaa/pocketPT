"""Whole-programme and catalogue observations; no accept/reject policy or solves."""
from contextlib import ExitStack
from unittest.mock import patch
from collections import Counter,defaultdict
from copy import deepcopy
import ast,json,sys
from .baseline import ROOT,OUT,read,save,verify,sha
sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from exercise_catalogue import BY_KEY,EXERCISES,available
from coaching.disciplines.hypertrophy_catalogue import enrich,candidates
from resistance_policy import count_groups
from experiments.stage6c1.focus import regional_findings
from experiments.stage6e2.schedule import plan
from export_stage6e5 import render,metrics

def working(e):return sum(t['repeat'] for t in e['typed_prescription']['sets'] if t['set_type']=='working')
def observations(c):
    sessions={};patterns_by_day={};role_sets=Counter();all_options=Counter()
    for s in c['block']['weeks'][0]['workouts']:
        d=s['day_name'];rows=[];by_pattern=defaultdict(list);core_before=[]
        for i,e in enumerate(s['exercises']):
            key=e['exercise_key'];meta=enrich(BY_KEY[key]);n=working(e);role_sets[e['role']]+=n
            by_pattern[meta['pattern']].append(key)
            if meta['pattern'].startswith('core'):
                later=[x['exercise_key'] for x in s['exercises'][i+1:] if not BY_KEY[x['exercise_key']]['pattern'].startswith('core')]
                if later:core_before.append({'core':key,'later':later})
            for t in e['typed_prescription']['sets']:
                if t['set_type']=='working':all_options[str((t['reps_min'],t['reps_max'],t['rir'],t['rest_seconds']))]+=t['repeat']
            rows.append({'position':i+1,'key':key,'role':e['role'],'working_sets':n,**{k:meta[k] for k in ('pattern','primary','supporting','equipment','stability','skill','lumbar_demand','systemic_demand','grip','angle')},
                'typed_sets':deepcopy(e['typed_prescription']['sets'])})
        sequence=[r['key'] for r in rows]
        hinges=[r['position'] for r in rows if r['pattern']=='hinge'];squats=[r['position'] for r in rows if r['pattern']=='squat']
        sessions[d]={'exercises':rows,'repeated_patterns':{p:ks for p,ks in by_pattern.items() if len(ks)>1},
            'core_before_later_work':core_before,'hinge_before_squat':bool(hinges and squats and min(hinges)<min(squats)),
            'minutes':c['actual_minutes'][d],'sequence':sequence}
        if sequence:patterns_by_day[d]=sequence
    same=[{'days':[a,b],'sequence':patterns_by_day[a]} for a in patterns_by_day for b in patterns_by_day if a<b and patterns_by_day[a]==patterns_by_day[b]]
    fingerprints=[sha(json.dumps([{'day':s['day_name'],'focus':s['focus'],'exercises':s['exercises']} for s in w['workouts']],sort_keys=True).encode()) for w in c['block']['weeks']]
    regions=regional_findings(c['block'],{'regions':[]})['regions']
    return {'metrics':metrics(c),'sessions':sessions,'role_sets':dict(role_sets),'working_option_sets':dict(all_options),
        'identical_day_sequences':same,'all_weeks_reviewed':len(fingerprints),'unique_prescription_weeks':len(set(fingerprints)),
        'regional':regions,'calibration_statuses':dict(Counter(r['status'] for r in c.get('calibration',[]))),
        'review_status':'Observations only, not a coaching acceptance/rejection; qualified review pending.','new_mandatory_rule':False}

def historical():
    result=[];low=ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11';medium=ROOT/'docs/fixtures/stage6e6-medium-live-2026-12-11'
    manifest=read(low/'manifest.json')
    for origin,folder in [('LOW',low),('MEDIUM',medium)]:
        for row in manifest['requests']:
            r=read(folder/(row['slot']+'-result.json'))
            result.append({'id':origin+'_'+row['slot'],'origin':origin,'source':str((folder/(row['slot']+'-result.json')).relative_to(ROOT)),
                'input':row['athlete'],'schedule':row['schedule'],'compiled':r['scheduled_compilation']['compiled'],'construction':r['construction']})
    base=read(low/'matched-authored-baselines.json')
    for name,r in base.items():
        profile='BALANCED' if name.startswith('BALANCED__') else name
        row=next(x for x in manifest['requests'] if x['slot']==profile+'-r1')
        result.append({'id':'MANUAL_'+name,'origin':'MANUAL_OFFLINE','source':str((low/'matched-authored-baselines.json').relative_to(ROOT))+'#'+name,
            'input':row['athlete'],'schedule':row['schedule'],'compiled':r['compiled_strategy'],'construction':r['construction']})
    return result

def run():
    verify();dest=OUT/'historical-audit';dest.mkdir(exist_ok=False);cases=historical();records=[];pools={}
    def forbidden(*a,**k):raise AssertionError('Audit forbids SDK/network/DB/solve')
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):g.enter_context(patch(n,side_effect=forbidden))
        for row in cases:
            c=row['construction'];o=observations(c);o.update(id=row['id'],origin=row['origin'],source=row['source'],source_sha256=sha((ROOT/row['source'].split('#')[0]).read_bytes()),
                synthetic=True,source_independent_valid=c.get('independent_valid'),athlete=row['input'],schedule=row['schedule'],
                original_workload_budget=row['compiled']['authoritative_facts']['workload_budget'],
                original_ai_or_authored_choices=row['compiled']['validated_ai_choices'],roadmap=c['roadmap'],calibration=c['calibration'])
            save(dest/(row['id']+'.json'),o);records.append(o)
            (dest/(row['id']+'.md')).write_text(render(c,row['id']+' complete retained programme',row['compiled']['authoritative_facts']['availability'],'Historical evidence; no new generation or solve'),encoding='utf-8',newline='\n')
            profile=row['id'].split('_',1)[1].split('-r')[0] if row['origin']!='MANUAL_OFFLINE' else row['id'].removeprefix('MANUAL_')
            if profile not in pools:
                p=plan(row['input'],row['schedule']);ctx=p['domain'].context
                base_keys={e['key'] for e in available(ctx)};overlay={e['key'] for e in candidates(ctx)};modelled={e['key'] for e in p['domain'].construction_entries}
                pools[profile]={'canonical_eligible':sorted(base_keys),'overlay_candidates':sorted(overlay),'construction_candidates':sorted(modelled),
                    'removed_by_overlay':sorted(base_keys-overlay),'removed_by_search_reduction':sorted(overlay-modelled),
                    'offered_side_rear_biceps':{region:[e['key'] for e in p['domain'].construction_entries if region in e['primary']] for region in ('side_delts','rear_delts','biceps')},
                    'ranking_details':p['domain'].reduction,'canonical_focus':row['compiled']['authoritative_facts']['canonical_focus']}
    save(OUT/'historical-coaching-audit.json',{'live_programmes':16,'manual_controls':5,'all_cases':records,'no_new_solve':True,'qualified_review':None,'gate':'CLOSED'})
    save(OUT/'candidate-pool-audit.json',pools)
    save(OUT/'catalogue-audit.json',{'all_canonical_entries':deepcopy(EXERCISES),'all_enriched_entries':[enrich(e) for e in EXERCISES],
        'keys_used_in_reviewed_programmes':sorted({e['key'] for r in records for s in r['sessions'].values() for e in s['exercises']}),
        'production_catalogue_modified':False,'metadata_status':'Canonical records versus engineering overlay, not validated biological stimulus measurements.'})
    names=['backend/resistance_policy.py','backend/exercise_catalogue.py','backend/coaching/disciplines/hypertrophy_catalogue.py',
        'backend/coaching/disciplines/hypertrophy_programming.py','backend/coaching/disciplines/hypertrophy.py',
        'backend/coaching/resistance/prescriptions.py','backend/coaching/resistance/progression.py',
        'experiments/stage6c/optimizer.py','experiments/stage6c/roadmap.py','experiments/stage6c1/optimizer.py','experiments/stage6c1/focus.py',
        'experiments/stage6c1/suitability.py','experiments/stage6c2/policy.py','experiments/stage6c2/engine.py','experiments/stage6c2/calibration.py',
        'experiments/stage6e1/domain.py','experiments/stage6e1/compiler.py','experiments/stage6e1/provider.py','experiments/stage6e1/schema.py',
        'experiments/stage6e2/config.py','experiments/stage6e2/schedule.py','experiments/stage6d/critique.py']
    source={}
    for name in names:
        p=ROOT/name
        if not p.exists():source[name]={'exists':False};continue
        tree=ast.parse(p.read_text(encoding='utf-8'));source[name]={'sha256':sha(p.read_bytes()),'functions':{n.name:n.lineno for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.ClassDef))}}
    save(OUT/'source-responsibility-index.json',source)
    verify();print('Reviewed all weeks in16live+5manual programmes; retained full prescriptions, candidate flow and catalogue/source observations. Zero calls/solves.')
if __name__=='__main__':run()
