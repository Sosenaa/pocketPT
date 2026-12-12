"""Three bounded alternatives with one fixed new reference-relative preference."""
from copy import deepcopy
import json,time
from .evidence import ROOT,sha
from .demand import add_relative_preference,observe
from experiments.stage7b.catalogue import pool
from experiments.stage7b.coverage import intent,add_preferences,review
from experiments.stage7b.engine import named_model
from experiments.stage6c import optimizer as base
from experiments.stage6c2 import engine as frozen
from experiments.stage6c2.strategy import validate
from experiments.stage6c2.calibration import reuse
from experiments.stage6c1.solver import solve
VERSION='stage7b1-selection-1.1-metadata';TYPES=('K','R','T');SECONDS=6;NODES=1000

def build(input_context,strategy_input,kind,cap,reference):
    if kind not in TYPES:raise ValueError('Closed candidate type required.')
    module=base.default_registry().resolve('hypertrophy');context=module.constraints(base.Request('hypertrophy',deepcopy(input_context)))
    if '_experimental_availability' in input_context:context['_experimental_availability']=deepcopy(input_context['_experimental_availability'])
    strategy=validate(strategy_input,context,base.candidates(context));contract=intent(input_context,context)
    entries,reduction=pool(context,strategy['focus'],True)
    m,choices,obj,info=frozen.build(context,entries,strategy,preparation='sequenced',options='standard')
    if cap is not None and (kind=='K' or not contract['coverage_preference_active']):m.add({s:1 for s,z,o,w in choices.values()},hi=cap)
    coverage=add_preferences(m,choices,obj,entries,contract,cap) if kind in ('R','T') else {'active':False}
    demand=add_relative_preference(m,choices,obj,entries,reference) if kind=='T' else {'active':False}
    return m,choices,obj,info,context,strategy,entries,reduction,contract,coverage,demand

def construct(input_context,*,strategy_input,kind,cap,reference=None,equivalent=None,seconds=12,nodes=1000,preparation='sequenced',options='standard'):
    start=time.perf_counter();m,choices,obj,info,ctx,strategy,entries,reduction,contract,cov,dem=build(input_context,strategy_input,kind,cap,reference)
    identity=named_model(m,obj)
    if equivalent and equivalent.get('named_model',{}).get('sha256')==identity['sha256']:
        result=deepcopy(equivalent);result['equivalent_model_reuse']={'source_type':equivalent['experiment']['kind'],'no_new_solve':True,'model_sha256':identity['sha256']}
        result['solver_called']=False;result['source_attempts']=deepcopy(equivalent.get('source_attempts',equivalent.get('attempts',[])));result['attempts']=[]
        result['reused_constructor_seconds']=result.get('runtime_seconds');result['runtime_seconds']=time.perf_counter()-start
        result['experiment']={'version':VERSION,'kind':kind,'coverage':cov,'demand':dem,'set_cap':cap};return result
    solved=solve(m,obj,SECONDS,NODES,engine='highs');values=m.exact_incumbent(solved)
    result={'accepted':False,'ready_for_acceptance':False,'solver_called':True,'paid_calls':0,'strategy':strategy,'budget':deepcopy(ctx['workload_budget']),
        'candidate_reduction':reduction,'named_model':identity,'experiment':{'version':VERSION,'kind':kind,'coverage':cov,'demand':dem,'set_cap':cap},'attempts':[]}
    a={'kind':'single_bounded_candidate','raw_status':int(solved.status),'message':str(solved.message),'gap':getattr(solved,'mip_gap',None),'telemetry':solved.telemetry,
        'model_info':info,'variable_names':m.names,'values':values,'seconds_limit':SECONDS,'node_limit':NODES}
    if values is None:result['status']='constraint_policy_conflict' if solved.status==2 else 'search_exhausted'
    else:
        raw,warmups=base.construct(ctx,entries,choices,values);purposes={d:p for d,p,v in info['purpose_variables'] if values[v]}
        for d,s in raw['workouts'].items():
            if s['exercises']:s['focus']='Hypertrophy '+purposes[d]+' candidate'
        calibration=reuse(raw,ctx);judged=frozen.assess(raw,ctx,strategy,entries,purposes)
        result.update(judged,calibration=calibration,warmup_plan=warmups,programme_sha256=sha(json.dumps(raw,sort_keys=True).encode()))
        a['result']=judged
        if judged.get('block'):result.update(coverage_review=review(judged['block'],ctx,entries,contract),demand_review=observe(judged['block'],ctx))
    result['attempts'].append(a);result['runtime_seconds']=time.perf_counter()-start
    return result
