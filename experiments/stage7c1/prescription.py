"""Closed concise weekly prescription. AI owns selection, dose and actual order."""
from copy import deepcopy
from experiments.stage6d.contracts import obj,array,enum,text,fingerprint
from experiments.stage6e1.wire import parse
from experiments.stage6c import optimizer as base
from experiments.stage6c2.calibration import history,reuse
from experiments.stage7b2 import catalogue

def schema(authority):
    authority.verify();d=authority.data;keys=[e['key'] for e in d['matched_catalogue']]
    options=[o for rows in d['options'].values() for o in rows]
    target=obj({'repeat':{'type':'integer','minimum':1,'maximum':30},'reps_min':{'type':'integer','enum':sorted({o[0] for o in options})},
        'reps_max':{'type':'integer','enum':sorted({o[1] for o in options})},'rest_seconds':{'type':'integer','enum':sorted({o[2] for o in options})},
        'rir':{'type':'integer','enum':sorted({o[3] for o in options})}})
    exercise=obj({'exercise_key':enum(keys),'role':enum(['primary_compound','secondary_compound','isolation','accessory']),
        'reason':text(250),'working':array(target,8)})
    sessions={day:obj({'purpose':enum(choices),'reason':text(250),'exercises':array(exercise,10)}) for day,choices in d['purposes'].items()}
    return obj({'version':enum(['stage7c1.prescription.1']),'authority_fingerprint':enum([authority.token]),
        'catalogue_fingerprint':enum([fingerprint(d['catalogue_contract'])]),'decision':enum(['programme','needs_information','no_suitable_programme']),
        'assessment':text(600),'questions':array(text(250),3),'sessions':obj(sessions)})

def decode(authority,response):
    return parse(response,schema(authority))

def raw_from_wire(authority,wire):
    """Only disclosed mechanical preparation/calibration is derived. No solve/sort."""
    authority.verify();ctx=authority.context;d=authority.data;by_key={e['key']:e for e in d['matched_catalogue']}
    raw={'assessment':wire['assessment'],'split_rationale':'AI-authored complete weekly prescription within independently established requirements. No optimiser rewrite or automatic progression.',
        'workouts':{},'exceptions':[]};preparation=[]
    known={r.get('prescription',{}).get('exercise_key') for r in ctx.get('recent_results',[]) if
        history(ctx,r.get('prescription',{}).get('exercise_key'))['status']=='recent_exact' and r.get('is_complete') and any(s.get('completed') and s.get('weight') is not None for s in r.get('sets',[]))}
    for day in base.DAYS:
        session=wire['sessions'].get(day);exercises=[];patterns=set();muscles=set()
        for index,item in enumerate(session['exercises'] if session else []):
            e=by_key[item['exercise_key']];reserved=base.warmup_reservation(e,ctx['profile'],known)
            compound=e['pattern'] in catalogue.COMPOUNDS
            reused=e['pattern'] in patterns or not compound and set(e['primary'])<=muscles
            count=0 if reused else reserved
            work=[{**deepcopy(t),'load_kg':None,'effort':'Record actual repetitions, effort, technique and recovery; no automatic progression.','set_type':'working'} for t in item['working']]
            warm=([{'repeat':count,'reps_min':5,'reps_max':5,'rest_seconds':60,'rir':5,'load_kg':None,
                    'effort':'Unloaded or light graded rehearsal; load and technique need calibration.','set_type':'warmup'}] if count else [])
            exercises.append({'exercise_key':item['exercise_key'],'role':item['role'],'selection_reason':item['reason'],'load_reference':None,'sets':warm+work})
            preparation.append({'day':day,'order':index,'exercise_key':e['key'],'reserved':reserved,'actual_ramp_sets':count,
                'earlier_patterns':sorted(patterns),'earlier_prepared_muscles':sorted(muscles),'reused':reused})
            patterns.add(e['pattern']);muscles.update(e['primary']);muscles.update(e['supporting'])
        raw['workouts'][day]={'focus':session['reason'] if session else 'Rest and recovery',
            'duration_minutes':min(ctx['profile']['session_minutes'],ctx.get('session_time_limits',{}).get(day,ctx['profile']['session_minutes'])) if exercises else 0,'exercises':exercises}
    calibration=reuse(raw,ctx)
    return raw,preparation,calibration

def from_control(authority,raw,purposes,*,alternate_order=False):
    """Explicitly authored transport fixture derived from A, NOT live AI quality."""
    d=authority.data;wire={'version':'stage7c1.prescription.1','authority_fingerprint':authority.token,
        'catalogue_fingerprint':fingerprint(d['catalogue_contract']),'decision':'programme',
        'assessment':'Authored transport-free complete prescription demonstration derived from a retained construction. Not an independent AI or qualified-coach assessment.',
        'questions':[],'sessions':{}}
    for day in d['purposes']:
        s=raw['workouts'][day];items=[]
        for e in s['exercises']:
            items.append({'exercise_key':e['exercise_key'],'role':e['role'],'reason':e['selection_reason'],
                'working':[{k:t[k] for k in ('repeat','reps_min','reps_max','rest_seconds','rir')} for t in e['sets'] if t['set_type']=='working']})
        if alternate_order and len(items)>1:items[0],items[1]=items[1],items[0]
        wire['sessions'][day]={'purpose':purposes[day],'reason':'Authored session structure with preserved constraints and explicit actual exercise order.','exercises':items}
    return wire
