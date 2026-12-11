"""Read-only Stage6E.5 evidence analysis: no transport, solve, repair or DB."""
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
import hashlib, json, re, shutil, sys

ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage6e5_operator import OUT as OP, IDENTITY, OLD, verify, history_check, read, sha
from experiments.stage6e2.ledger import Ledger, LIVE_ROOT
from experiments.stage6e2.schedule import plan
from experiments.stage6e2.manifest import implementation
from experiments.stage6e2.config import usage_cost
from experiments.stage6d.contracts import fingerprint
from export_stage6e4 import semantic
from resistance_policy import count_groups
from exercise_catalogue import BY_KEY

OUT=ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11'
def save(n,v):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    with open(p,'x',encoding='utf-8',newline='\n') as f:json.dump(v,f,indent=2);f.write('\n')
def text(n,v):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    with open(p,'x',encoding='utf-8',newline='\n') as f:f.write(v)
def working(e):return sum(t['repeat'] for t in e['typed_prescription']['sets'] if t['set_type']=='working')
def metrics(c):
    if not c or not c.get('block'):return {'status':(c or {}).get('status'),'programme_present':False}
    return {'status':c['status'],'working_sets':sum(working(e) for s in c['block']['weeks'][0]['workouts'] for e in s['exercises']),
            'groups':count_groups(c['block']['weeks'][0]['workouts']), 'regional':c['quality']['regional'],
            'minutes':c['actual_minutes'],'purposes':c['purposes'],
            'order':{s['day_name']:[e['exercise_key'] for e in s['exercises']] for s in c['block']['weeks'][0]['workouts']},
            'existing_contextual_issues':c['quality']['issues'],'constructor_seconds':c.get('runtime_seconds')}
def render(c,title,availability,mode):
    lines=['# '+title,'',mode+'. Synthetic athlete; unaccepted and unpublished. All qualitative and qualified-coach assessments pending.','',
           'The inherited constructor assessment may say OFFLINE prototype: that describes its experimental origin, not the provenance of the strategy. Exact raw labels are retained.','']
    for w in c['block']['weeks']:
        lines+=['## Week '+str(w['week']),'',str(w['intent']),'']
        for s in w['workouts']:
            d=s['day_name'];lines+=['### '+d+' — '+s['focus'],'']
            if not s['exercises']:lines+=['Rest.',''];continue
            a=availability.get(d,{})
            lines += [f"Calculated duration {c['actual_minutes'][d]} min; requested {a.get('target_minutes','see athlete')} min; hard limit {a.get('hard_minutes','see athlete')} min.",'',
                      '| Order | Exercise / identity | Role | Set type | Sets × reps | RIR | Rest s | Load |',
                      '| --- | --- | --- | --- | --- | ---: | ---: | --- |']
            for i,e in enumerate(s['exercises'],1):
                for t in e['typed_prescription']['sets']:
                    lines.append(f"| {i} | {BY_KEY[e['exercise_key']]['name']} / {e['exercise_key']} | {e['role']} | {t['set_type']} | {t['repeat']} × {t['reps_min']}–{t['reps_max']} | {t['rir']} | {t['rest_seconds']} | {'unknown; calibrate' if t['load_kg'] is None else str(t['load_kg'])+'kg'} |")
            lines += ['']
    lines+=['## Workload','', 'Direct/supporting/equivalent sets are software credit approximations, not measured muscle stimulus. Direct frequency is counted separately.','',
            '| Muscle | Direct | Supporting | Equivalent | Direct days |','| --- | ---: | ---: | ---: | ---: |']
    for k,v in count_groups(c['block']['weeks'][0]['workouts']).items():lines.append(f"| {k} | {v['direct_sets']} | {v['supporting_sets']} | {v['equivalent_sets']} | {v['frequency']} |")
    for title,data in [('Regional coverage and frozen findings',c['quality']['regional']),('Existing contextual issues',c['quality']['issues']),
                       ('Warmup preparation',c.get('warmup_plan')),('Calibration',c['calibration']),('Roadmap',c['roadmap']),('Progression',c['block']['strategy']['progression'])]:
        lines+=['','## '+title,'','```json',json.dumps(data,indent=2),'```']
    lines+=['','Unknown loads stay unknown. Bodyweight/assistance units need appropriate logging. Hold incomplete actual results; no automatic increase from completion or calendar advancement.','']
    return '\n'.join(lines)

def analyse(c,p):
    entries={e['key']:e for e in p['domain'].construction_entries};sessions={}
    for s in c['block']['weeks'][0]['workouts']:
        d=s['day_name'];patterns={};rows=[];role_sets={};rep_rest=[]
        for e in s['exercises']:
            key=e['exercise_key'];meta=entries[key];n=working(e);patterns.setdefault(meta['pattern'],[]).append(key)
            role_sets[e['role']]=role_sets.get(e['role'],0)+n
            ts=[t for t in e['typed_prescription']['sets'] if t['set_type']=='working']
            rep_rest.extend({'exercise':key,'reps':[t['reps_min'],t['reps_max']],'rir':t['rir'],'rest_seconds':t['rest_seconds']} for t in ts)
            rows.append({'exercise':key,'working_sets':n,**{k:meta.get(k) for k in ('pattern','primary','supporting','systemic_demand','lumbar_demand','stability','skill')}})
        a=p['domain'].facts['availability'][d] if hasattr(p['domain'],'facts') and d in p['domain'].facts.get('availability',{}) else None
        sessions[d]={'exercise_order':rows,'role_working_sets':role_sets,'repetition_effort_rest':rep_rest,
                     'repeated_pattern_candidates':{k:v for k,v in patterns.items() if len(v)>1},
                     'fatigue_metadata_status':'Engineering heuristics only; not measured fatigue or a qualified coaching judgement.'}
    return sessions

def main():
    m=verify();proof=read(OP/'preflight.json');state,n,head=history_check(proof);run=state['runs'][IDENTITY]
    assert run['status']!='active' and (OP/'operator-end.json').exists()
    assert not OUT.exists(),'Write-once evidence; do not overwrite failed exports.'
    OUT.mkdir(parents=True)
    save('execution-state.json',run);save('manifest.json',m.data)
    save('historical-preservation.json',{'original_five_events_byte_identical':True,'old_run_state_and_folder_unchanged':True,'old_held_reservation_nano':309375000,
         'new_approval_id':IDENTITY,'canonical_journal':'Append-only new scope events; original full five-event journal sealed separately.','events_after':n,'head_after':head})
    for f in OP.iterdir():
        if f.is_file():shutil.copyfile(f,OUT/('operator-'+f.name))
    (OUT/'canonical-journal-after.jsonl').write_bytes((LIVE_ROOT/'ledger.jsonl').read_bytes())
    for f in (LIVE_ROOT/IDENTITY).iterdir():
        if f.is_file():shutil.copyfile(f,OUT/f.name)
    baselines=read(ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11/retained-offline-baselines.json')
    save('matched-authored-baselines.json',baselines)
    rows=[];comparisons={};analysis={};mapping={};results={};modeldetails={}
    def forbidden(*a,**k):raise AssertionError('Evidence-only: no SDK/network/DB/solve')
    with ExitStack() as guards:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):
            guards.enter_context(patch(target,side_effect=forbidden))
        for i,row in enumerate(m.data['requests']):
            slot=row['slot'];profile=slot.split('-r')[0];paid=next((x for x in run['requests'] if x['slot']==slot),None)
            summary={'slot':slot,'executed':paid is not None,'final_status':'UNRUN','repair_attempts':0}
            if paid:
                summary.update(paid);summary['final_status']=paid['status']
                if 'cost' in paid:assert paid['cost']==usage_cost(paid['reported_usage'],'low')
                rp=OUT/(slot+'-result.json')
                if rp.exists():
                    r=read(rp);results[slot]=r;c=r.get('construction');summary['final_status']=r['status']
                    summary['schema_and_semantics']='passed; compiled artifact retained'
                    summary['independent_valid']=(r.get('independent_revalidation') or {}).get('independent_valid')
                    summary['coaching_issues']=(r.get('independent_revalidation') or {}).get('quality',{}).get('issues')
                    if c and c.get('block'):
                        assert r['accepted'] is False and r['ready_for_acceptance'] is False and r['publication'] is None
                        p=plan(row['athlete'],row['schedule']);comp=r['scheduled_compilation']['compiled'];base=baselines[profile];bc=base['compiled_strategy']
                        availability=comp['authoritative_facts']['availability']
                        summary['constructor_seconds']=c.get('runtime_seconds')
                        actual=[d for d,v in c['raw']['workouts'].items() if v['exercises']]
                        summary['committed_days_match']=set(actual)==set(row['schedule']['selected_days'])
                        summary['duration_limits']={d:{**availability[d],'actual_minutes':c['actual_minutes'][d]} for d in actual}
                        assert comp['input_sha256']==bc['input_sha256'] and comp['domain_sha256']==bc['domain_sha256']
                        comparisons[slot]={'same_athlete':comp['input_sha256']==bc['input_sha256'],'baseline_provenance':'Retained manually authored OFFLINE strategy and actual deterministic C2 result; not another paid generation.',
                           'same_workload_budget':comp['authoritative_facts']['workload_budget']==bc['authoritative_facts']['workload_budget'],
                           'live':metrics(c),'baseline':metrics(base['construction']),
                           'same_raw_prescription':c['raw']==base['construction']['raw'],
                           'live_choices':comp['validated_ai_choices'],'baseline_choices':bc['validated_ai_choices'],'coaching_superiority_established':False}
                        lm=semantic(p['domain'].context,p['domain'].construction_entries,comp['normalized_strategy_v2'])
                        bm=semantic(p['domain'].context,p['domain'].construction_entries,bc['normalized_strategy_v2'])
                        lo=lm['nonzero_objective'];bo=bm['nonzero_objective'];keys=set(lo)|set(bo)
                        changes={k:{'live':lo.get(k,0),'baseline':bo.get(k,0)} for k in sorted(keys) if lo.get(k,0)!=bo.get(k,0)}
                        modeldetails[slot]={'live_model_sha256':fingerprint(lm),'baseline_model_sha256':fingerprint(bm),
                            'same_variable_bounds':lm['variables']==bm['variables'],'same_constraint_rows':lm['rows']==bm['rows'],
                            'same_nonzero_objective':lo==bo,'changed_objective_coefficients':changes,
                            'live_constraint_rows_only':sorted(set(lm['rows'])-set(bm['rows'])),
                            'baseline_constraint_rows_only':sorted(set(bm['rows'])-set(lm['rows'])),
                            'method':'Build named model without solve; compare canonical variable bounds/rows/objective; no positional-order confounding.'}
                        chosen={k for v in metrics(c)['order'].values() for k in v}
                        preferences=comp['validated_ai_choices']['exercise_preferences']
                        analysis[slot]={'sessions':analyse(c,p),'regional':c['quality']['regional'],
                            'groups':metrics(c)['groups'],'validated_ai_choices':comp['validated_ai_choices'],
                            'preference_selection_observation':[{'option_id':v['option_id'],'rank':v['rank'],'selected':v['option_id'].split(':',1)[1] in chosen} for v in preferences],
                            'attribution':'AI supplies session purposes and optional soft rankings/families/rationale. Python owns budgets, catalogue eligibility, identities/order/dose/warmups/effort/rest/calibration/roadmap; optional ranks can affect its objective. Rationale alone has no executable effect. Selection does not prove causal benefit.',
                            'observations_only':True,'new_mandatory_thresholds_added':False}
                        text('programmes/'+slot+'.md',render(c,slot+' complete live programme',availability,'Live initial AI strategy through frozen deterministic constructor'))
                        packet='N'+str(i+1).zfill(2);mapping[packet]=slot
                        save('neutral/'+packet+'.json',{'packet_id':packet,'synthetic_athlete':True,'athlete':row['athlete'],'schedule':row['schedule'],
                            'programme':c['block'],'roadmap':c['roadmap'],'calibration':c['calibration'],'warmup_plan':c.get('warmup_plan'),
                            'estimated_minutes':c['actual_minutes'],'workload':metrics(c)['groups'],'regions':c['quality']['regional']['regions'],
                            'assessment_complete':False,'qualified_reviewer':None,'review_fields':{k:None for k in ('specificity','selection','volume','regional_coverage','ordering','fatigue','repetitions_rest_effort','calibration','progression','roadmap','duration','personalisation','concerns','decision')}})
            rows.append(summary)
        for profile in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
            b=baselines[profile];a=b['compiled_strategy']['authoritative_facts']['availability']
            text('baselines/'+profile+'.md',render(b['construction'],profile+' retained manual baseline',a,'Retained OFFLINE manually authored strategy; not a new solve'))
    repeats={}
    for name in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
        pair=[name+'-r1',name+'-r2']
        if all(s in results and results[s].get('construction',{}).get('block') for s in pair):
            a,b=[results[s] for s in pair];repeats[name]={'two_programmes_available':True,
                'identical_raw_prescription':a['construction']['raw']==b['construction']['raw'],
                'identical_validated_choices':a['scheduled_compilation']['compiled']['validated_ai_choices']==b['scheduled_compilation']['compiled']['validated_ai_choices'],
                'metrics':{s:metrics(results[s]['construction']) for s in pair},'quality_consistency':'Requires human assessment beyond structural/numerical checks.'}
        else:repeats[name]={'two_programmes_available':False,'assessment':'Not assessable; no extra run authorised.'}
    standard=sum(r.get('cost',{}).get('standard_usage_derived_nano',0) for r in run['requests'])
    upper=sum(r['accounted_nano'] for r in run['requests'])
    summary={'stage':'6E.5','approval_id':IDENTITY,'run_status':run['status'],'stop_reason':run['stop_reason'],
        'executed_requests':len(run['requests']),'constructed_programmes':sum(bool(r.get('construction',{}).get('block')) for r in results.values()),
        'awaiting_qualitative_review':sum(r['status']=='awaiting_qualitative_review' for r in results.values()),
        'unrun_slots':[r['slot'] for r in rows if not r['executed']],
        'standard_usage_derived_usd':standard/1e9,'conservative_accounted_usd':upper/1e9,
        'cap_usd':.50,'actual_invoice_usd':None,'cap_respected':upper<=500000000,
        'repairs_retries_critique_fallback_calls':0,'implementation_sha256':implementation(),'manifest_sha256':m.hash,
        'original_run_records_unchanged':True,'source_and_environment_verified':True,
        'accepted':False,'publication':None,'qualified_assessment_performed':False,'gate':'CLOSED'}
    save('summary.json',summary);save('slot-outcomes.json',rows);save('comparisons.json',comparisons)
    save('coaching-observations.json',analysis);save('named-model-effectiveness.json',modeldetails);save('repeat-comparisons.json',repeats);save('neutral-mapping.json',mapping)
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
