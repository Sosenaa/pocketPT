"""Read-only matched Medium/Low/manual evidence analysis, no new solves/calls."""
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
import json,random,shutil,sys
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage6e6_operator import OUT as OP,PREP,IDENTITY,read,history_check,verify_medium,sha
from experiments.stage6e2.manifest import Manifest,implementation
from experiments.stage6e2.ledger import LIVE_ROOT
from experiments.stage6e2.schedule import plan
from experiments.stage6e2.config import usage_cost
from experiments.stage6d.contracts import fingerprint
from export_stage6e5 import render,metrics,analyse
from export_stage6e4 import semantic
OUT=ROOT/'docs/fixtures/stage6e6-medium-live-2026-12-11'
LOW=ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11'
def save(n,v):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    with open(p,'x',encoding='utf-8',newline='\n') as f:json.dump(v,f,indent=2);f.write('\n')
def text(n,v):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    with open(p,'x',encoding='utf-8',newline='\n') as f:f.write(v)
def model_diff(a,b):
    ao=a['nonzero_objective'];bo=b['nonzero_objective'];ks=set(ao)|set(bo)
    return {'same_named_model':a==b,'same_variable_bounds':a['variables']==b['variables'],
            'same_constraint_rows':a['rows']==b['rows'],'same_objective':ao==bo,
            'a_model_sha256':fingerprint(a),'b_model_sha256':fingerprint(b),
            'changed_coefficients':{k:{'a':ao.get(k,0),'b':bo.get(k,0)} for k in sorted(ks) if ao.get(k,0)!=bo.get(k,0)},
            'a_only_rows':sorted(set(a['rows'])-set(b['rows'])),'b_only_rows':sorted(set(b['rows'])-set(a['rows'])),
            'method':'Canonical named model build, without solve. Differences are executable effects, not proof of improved coaching.'}
def packet(c,row,identifier):
    return {'variant':identifier,'synthetic_athlete':True,'athlete_requirements':row['athlete'],'schedule':row['schedule'],
        'programme':c['block'],'roadmap':c['roadmap'],'calibration':c['calibration'],'warmup_plan':c.get('warmup_plan'),
        'minutes':c['actual_minutes'],'workload':metrics(c)['groups'],'regions':c['quality']['regional'],
        'qualified_reviewer':None,'assessment_complete':False,'review_fields':{k:None for k in ('specificity','selection','volume','regional_coverage','direct_arms','ordering','fatigue','dose_rest_effort','calibration','progression','roadmap','duration','rationale','personalisation','decision')}}

def main():
    m=Manifest(read(OP/'medium-manifest.json'));verify_medium(m);state,seq,head=history_check(read(OP/'preflight.json'));run=state['runs'][IDENTITY]
    assert run['status']!='active' and (OP/'operator-end.json').exists() and not OUT.exists()
    OUT.mkdir(parents=True);save('execution-state.json',run);save('manifest.json',m.data)
    for source,prefix in [(OP,'operator-'),(PREP,'preparation-')]:
        for f in source.iterdir():
            if f.is_file():shutil.copyfile(f,OUT/(prefix+f.name))
    for f in (LIVE_ROOT/IDENTITY).iterdir():
        if f.is_file():shutil.copyfile(f,OUT/f.name)
    (OUT/'canonical-journal-after.jsonl').write_bytes((LIVE_ROOT/'ledger.jsonl').read_bytes())
    base=read(LOW/'matched-authored-baselines.json');save('matched-manual-baselines.json',base)
    outcomes=[];comp={};effects={};observations={};mapping={};results={};rng=random.Random(20261211)
    def forbidden(*a,**k):raise AssertionError('No SDK/network/DB/solve in evidence export')
    with ExitStack() as g:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):g.enter_context(patch(target,side_effect=forbidden))
        for i,row in enumerate(m.data['requests'],1):
            slot=row['slot'];name=slot.split('-r')[0];paid=next((r for r in run['requests'] if r['slot']==slot),None)
            record={'slot':slot,'request_attempted':paid is not None,'final_status':'UNRUN','retries_repairs':0}
            if paid:
                record.update(paid);record['final_status']=paid['status']
                if 'cost' in paid:assert usage_cost(paid['reported_usage'],'medium')==paid['cost']
                rp=OUT/(slot+'-result.json')
                if rp.exists():
                    r=read(rp);results[slot]=r;record['final_status']=r['status'];c=r.get('construction')
                    record['schema_semantic']='passed; exact compiled artifact retained'
                    record['independent_valid']=(r.get('independent_revalidation') or {}).get('independent_valid')
                    record['existing_contextual_issues']=(r.get('independent_revalidation') or {}).get('quality',{}).get('issues')
                    record['constructor_seconds']=(c or {}).get('runtime_seconds')
                    if c and c.get('block'):
                        low=read(LOW/(slot+'-result.json'));lc=low['construction'];bc=base[name]['construction']
                        mc=r['scheduled_compilation']['compiled'];ls=low['scheduled_compilation']['compiled'];bs=base[name]['compiled_strategy']
                        assert mc['input_sha256']==ls['input_sha256']==bs['input_sha256']
                        assert mc['domain_sha256']==ls['domain_sha256']==bs['domain_sha256']
                        assert mc['authoritative_facts']['workload_budget']==ls['authoritative_facts']['workload_budget']==bs['authoritative_facts']['workload_budget']
                        assert r['accepted'] is False and r['ready_for_acceptance'] is False and r['publication'] is None
                        days={d for d,s in c['raw']['workouts'].items() if s['exercises']}
                        record['committed_days_match']=days==set(row['schedule']['selected_days'])
                        record['duration_limits']={d:{**mc['authoritative_facts']['availability'][d],'actual_minutes':c['actual_minutes'][d]} for d in sorted(days)}
                        record['solver_attempts']=[{k:a.get(k) for k in ('kind','raw_status','message','gap','node_limit')} for a in c['attempts']]
                        comp[slot]={'same_input_domain_budget':True,'medium':metrics(c),'low':metrics(lc),'manual':metrics(bc),
                            'medium_choices':mc['validated_ai_choices'],'low_choices':ls['validated_ai_choices'],'manual_choices':bs['validated_ai_choices'],
                            'same_raw_as_low':c['raw']==lc['raw'],'same_raw_as_manual':c['raw']==bc['raw'],
                            'medium_low_same_normalized_strategy':mc['normalized_strategy_v2']==ls['normalized_strategy_v2'],
                            'coaching_superiority_established':False}
                        p=plan(row['athlete'],row['schedule']);d=p['domain']
                        models=[semantic(d.context,d.construction_entries,x['normalized_strategy_v2']) for x in (mc,ls,bs)]
                        effects[slot]={'medium_vs_low':model_diff(models[0],models[1]),'medium_vs_manual':model_diff(models[0],models[2])}
                        chosen={key for s in metrics(c)['order'].values() for key in s}
                        observations[slot]={'sessions':analyse(c,p),'groups':metrics(c)['groups'],'regional':c['quality']['regional'],
                            'preferences':[{'option_id':v['option_id'],'rank':v['rank'],'selected':v['option_id'].split(':',1)[1] in chosen} for v in mc['validated_ai_choices']['exercise_preferences']],
                            'observations_only':True,'no_new_acceptance_threshold':True,
                            'attribution':'AI purposes/soft ranks/families can alter constraints/objective; Python owns independent facts, budget, eligibility, identity construction/order/dose/warmups/calibration/roadmap. Visible rationale alone is not executable evidence.'}
                        text('programmes/'+slot+'.md',render(c,slot+' complete Medium programme',mc['authoritative_facts']['availability'],'Live initial strategy through frozen deterministic constructor; qualitative review pending'))
                        identifier='C'+str(i).zfill(2);variants=[('medium',c),('low',lc)];rng.shuffle(variants);mapping[identifier]={}
                        for label,(origin,con) in zip(('A','B'),variants):
                            mapping[identifier][label]={'source':origin,'slot':slot}
                            save('neutral/'+identifier+'/'+label+'.json',packet(con,row,label))
                            text('neutral/'+identifier+'/'+label+'.md',render(con,'Packet '+identifier+' variant '+label,mc['authoritative_facts']['availability'],'Synthetic programme for independent comparison'))
                        save('neutral/'+identifier+'/comparison-assessment.json',{'packet':identifier,'qualified_reviewer':None,'assessment_complete':False,'preferred_variant':None,'justification':None,'concerns_A':None,'concerns_B':None})
            outcomes.append(record)
    repeats={}
    for name in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
        pair=[name+'-r1',name+'-r2']
        if all(s in comp for s in pair):
            a,b=[results[s] for s in pair]
            repeats[name]={'two_programmes':True,'same_raw_prescription':a['construction']['raw']==b['construction']['raw'],
                'same_normalized_strategy':a['scheduled_compilation']['compiled']['normalized_strategy_v2']==b['scheduled_compilation']['compiled']['normalized_strategy_v2'],
                'metrics':{s:metrics(results[s]['construction']) for s in pair}}
        else:repeats[name]={'two_programmes':False,'assessment':'Not assessable; no extra execution authorised.'}
    standard=sum(r.get('cost',{}).get('standard_usage_derived_nano',0) for r in run['requests']);upper=sum(r['accounted_nano'] for r in run['requests'])
    summary={'stage':'6E.6','approval_id':IDENTITY,'status':run['status'],'stop_reason':run['stop_reason'],
        'attempted_requests':len(run['requests']),'raw_responses_retained':len(list(OUT.glob('*-response.raw'))),
        'constructed_programmes':len(comp),'awaiting_qualitative_review':sum(r['status']=='awaiting_qualitative_review' for r in results.values()),
        'unrun':[r['slot'] for r in outcomes if not r['request_attempted']],
        'standard_usage_derived_usd':standard/1e9,'conservative_accounted_usd':upper/1e9,'cap_usd':.50,'actual_invoice_usd':None,
        'additional_calls_retries_repairs_critique':0,'implementation_sha256':implementation(),'manifest_sha256':m.hash,
        'only_request_difference':'reasoning.effort low -> medium','historical_47_events_run_states_and_files_unchanged':True,
        'all_low_evidence_unchanged':True,'accepted':False,'publication':None,'qualified_review_performed':False,'gate':'CLOSED'}
    save('summary.json',summary);save('slot-outcomes.json',outcomes);save('comparisons.json',comp)
    save('named-model-effectiveness.json',effects);save('coaching-observations.json',observations);save('repeat-comparisons.json',repeats);save('neutral-mapping.json',mapping)
    save('low-reference-summary.json',read(LOW/'summary.json'));save('low-reference-slot-outcomes.json',read(LOW/'slot-outcomes.json'))
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
