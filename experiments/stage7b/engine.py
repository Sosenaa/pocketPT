"""Thin offline specialist composition over frozen C2; no shared monkeypatching."""
from copy import deepcopy
import hashlib,json,math,time
from collections import Counter
from .evidence import ROOT,sha
from .catalogue import pool
from .coverage import intent,add_preferences,review
from experiments.stage6c2 import engine as frozen
from experiments.stage6c import optimizer as base
from experiments.stage6c2.calibration import reuse
from experiments.stage6c2.strategy import validate,availability
from experiments.stage6c1.solver import solve
from coaching.disciplines.hypertrophy_allocation import from_raw
VERSION='stage7b-engine-1'
CONFIGS=('A','B','C','D','E')
SECONDS=6
NODES=1000

def named_model(m,obj):
    names=[json.dumps(n,separators=(',',':')) for n in m.names]
    variables={n:{'lower':m.lower[i],'upper':m.upper[i],'cost':obj[i]} for i,n in enumerate(names)}
    def bound(v):return str(v) if not math.isfinite(v) else v
    rows=[sha(json.dumps({'terms':sorted((names[i],v) for i,v in r.items()),'bounds':[bound(lo),bound(hi)]},sort_keys=True,separators=(',',':')).encode()) for r,(lo,hi) in zip(m.rows,m.bounds)]
    data={'variables':variables,'row_hash_multiset':dict(sorted(Counter(rows).items()))}
    return {'sha256':sha(json.dumps(data,sort_keys=True).encode()),'variables':len(names),'rows':len(rows),'named_data':data,
        'note':'Canonical names and row multisets ignore incidental variable/row positions. Objective tie coefficients still belong to the actual mathematical model.'}

def order_key(e,context,contract):
    focus=contract['focus'];regional=bool(set(e['primary'])&set(focus['regions']))
    priority=any(base.credits(e['key'])[g]==1 and s['priority'] for g,s in context['workload_budget']['groups'].items())
    core=e['pattern'].startswith('core') and 'core' not in focus['groups']
    # Only regional-first and nonpriority-core-later in physique build contexts.
    return (not regional,not priority,core,e['pattern'] not in ('squat','hinge','horizontal_push','horizontal_pull','vertical_push','vertical_pull','hip_extension'),e['skill']!='higher',e['key'])

def ordered_preparation(m,choices,context,entries,contract):
    """Replace conservative ramp reservations with exact same-policy ordered flags."""
    active={n[1]:i for i,n in enumerate(m.names) if n[0]=='active'}
    order=sorted(entries,key=lambda e:order_key(e,context,contract))
    for day in context['profile']['available_days']:
        expected={active[day]:240}
        for (d,key,k),(s,z,(lo,hi,rest,rir),w) in choices.items():
            if d==day:expected[s]=hi*3+rest;expected[z]=60-rest+w*75
        indices=[i for i,r in enumerate(m.rows) if r=={i:v for i,v in expected.items() if v}]
        if len(indices)!=1:raise ValueError('Cannot uniquely identify unchanged timing row.')
        timing=m.rows[indices[0]];earlier=[]
        for e in order:
            key=e['key'];s,z,option,w=choices[day,key,0]
            if not w:earlier.append(e);continue
            flag=m.var(('stage7b_warmup_needed',day,key));m.add({flag:1,z:-1},hi=0)
            if e['pattern'] in ('squat','hinge','horizontal_push','horizontal_pull','vertical_push','vertical_pull','hip_extension'):
                prev=[choices[day,p['key'],0][1] for p in earlier if p['pattern']==e['pattern']]
                m.add({flag:1,z:-1,**{i:1 for i in prev}},lo=0)
                for i in prev:m.add({flag:1,i:1},hi=1)
            else:
                prepared=[]
                for muscle in e['primary']:
                    prev=[choices[day,p['key'],0][1] for p in earlier if muscle in set(p['primary'])|set(p['supporting'])]
                    b=m.var(('stage7b_prepared',day,key,muscle));prepared.append(b)
                    m.add({b:1,**{i:-1 for i in prev}},hi=0)
                    for i in prev:m.add({b:1,i:-1},lo=0)
                    m.add({flag:1,z:-1,b:1},lo=0)
                m.add({flag:1,**{b:1 for b in prepared}},hi=len(prepared))
            timing[z]-=w*75;timing[flag]=w*75;earlier.append(e)

def reorder(raw,warmups,entries,context,contract,choices):
    by={e['key']:e for e in entries}
    for day,session in raw['workouts'].items():
        session['exercises'].sort(key=lambda e:order_key(by[e['exercise_key']],context,contract))
        patterns=set();muscles=set()
        for e in session['exercises']:
            key=e['exercise_key'];meta=by[key];w=choices[day,key,0][3]
            compound=meta['pattern'] in ('squat','hinge','horizontal_push','horizontal_pull','vertical_push','vertical_pull','hip_extension')
            reused=meta['pattern'] in patterns or not compound and set(meta['primary'])<=muscles
            n=0 if reused else w;working=[t for t in e['sets'] if t['set_type']=='working']
            ramps=[{**working[0],'repeat':n,'reps_min':5,'reps_max':5,'rest_seconds':60,'rir':5,'set_type':'warmup',
                'effort':'Unloaded or light graded rehearsal; no invented load or maximal test.'}] if n else []
            e['sets']=ramps+working
            if compound:e['role']='secondary_compound' if meta['pattern'] in patterns else 'primary_compound'
            patterns.add(meta['pattern']);muscles.update(meta['primary']);muscles.update(meta['supporting'])
            warmups[day+':'+key]={'reserved_ramp_sets':w,'actual_ramp_sets':n,'pattern_preparation_reused':n<w}
    raw['allocation']=from_raw(raw['workouts'])
    return raw,warmups

def construct(input_context,*,strategy_input,configuration,set_cap=None,seconds=12,nodes=1000,preparation='sequenced',options='standard'):
    if configuration not in CONFIGS:raise ValueError('Closed Stage7B configuration required.')
    if configuration=='A':
        result=frozen.optimise(input_context,strategy_input=strategy_input,seconds=SECONDS,nodes=NODES,preparation=preparation,options=options)
        if result.get('solver_called'):
            module=base.default_registry().resolve('hypertrophy');ctx=module.constraints(base.Request('hypertrophy',deepcopy(input_context)))
            if '_experimental_availability' in input_context:ctx['_experimental_availability']=deepcopy(input_context['_experimental_availability'])
            from experiments.stage6c1.suitability import reduce_candidates
            entries,_=reduce_candidates(base.candidates(ctx),ctx,result['strategy']['focus'])
            m,choices,obj,info=frozen.build(ctx,entries,result['strategy'],preparation=preparation,options=options)
            result['named_model']=named_model(m,obj)
        return result
    started=time.perf_counter();module=base.default_registry().resolve('hypertrophy');request=base.Request('hypertrophy',deepcopy(input_context))
    context=module.constraints(request);original=base.candidates(context)
    if '_experimental_availability' in input_context:context['_experimental_availability']=deepcopy(input_context['_experimental_availability'])
    strategy=validate(strategy_input,context,original) # no new strategic authority
    contract=intent(input_context,context)
    entries,reduction=pool(context,strategy['focus'],configuration in ('C','D','E'))
    ordering=configuration=='E' and contract['coverage_preference_active']
    m,choices,obj,info=frozen.build(context,entries,strategy,preparation='conservative' if ordering else preparation,options=options)
    if ordering:ordered_preparation(m,choices,context,entries,contract);obj += [0]*(len(m.names)-len(obj))
    effect=add_preferences(m,choices,obj,entries,contract,set_cap) if configuration in ('D','E') else {'active':False}
    # Even review-only contexts retain the matched volume cap, when available.
    if configuration in ('D','E') and not effect['active'] and set_cap is not None:m.add({s:1 for s,z,o,w in choices.values()},hi=set_cap)
    identity=named_model(m,obj);solved=solve(m,obj,SECONDS,NODES,engine='highs');values=m.exact_incumbent(solved)
    result={'accepted':False,'ready_for_acceptance':False,'paid_calls':0,'solver_called':True,'attempts':[],
        'strategy':strategy,'budget':deepcopy(context['workload_budget']),'candidate_reduction':reduction,'named_model':identity,
        'experiment':{'version':VERSION,'configuration':configuration,'coverage_effect':effect,'ordering_changed':ordering,'seconds':SECONDS,'nodes':NODES}}
    attempt={'kind':'stage7b_single_offline_construction','raw_status':int(solved.status),'message':str(solved.message),'gap':getattr(solved,'mip_gap',None),
        'telemetry':solved.telemetry,'model_info':info,'variable_names':m.names,'values':values,'seconds_limit':SECONDS,'node_limit':NODES}
    if values is None:
        result['status']='constraint_policy_conflict' if solved.status==2 else 'search_exhausted'
    else:
        raw,warmups=base.construct(context,entries,choices,values)
        if ordering:raw,warmups=reorder(raw,warmups,entries,context,contract,choices)
        purposes={d:p for d,p,v in info['purpose_variables'] if values[v]}
        for day,s in raw['workouts'].items():
            if s['exercises']:s['focus']='Stage7B '+purposes[day]+' hypertrophy experiment'
        calibration=reuse(raw,context)
        # EXACT unmodified independent materialisation and specialist validation.
        judged=frozen.assess(raw,context,strategy,entries,purposes)
        result.update(judged,calibration=calibration,warmup_plan=warmups,programme_sha256=sha(json.dumps(raw,sort_keys=True).encode()))
        attempt['result']=judged
        if judged.get('block'):result['coverage_review']=review(judged['block'],context,entries,contract)
    result['attempts'].append(attempt);result['runtime_seconds']=time.perf_counter()-started
    return result
