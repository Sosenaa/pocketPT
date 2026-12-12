"""One unchanged weighted construction, with an explicitly versioned catalogue.

No K/R/T refinement, no global patch, no production route. Independent checking
re-derives eligible metadata; it does not receive the constructor's entry list.
"""
from copy import deepcopy
from types import FunctionType
import time
from . import catalogue,policy
from .materialisation import materialise_and_validate
from experiments.stage6c import optimizer as base
from experiments.stage6c2 import engine as frozen
from experiments.stage6c2.strategy import validate,availability
from experiments.stage6c2.calibration import reuse
from experiments.stage6c.roadmap import make_roadmap,frozen_contract
from experiments.stage6c1.solver import solve
from experiments.stage6e2.schedule import compile_for_plan
from experiments.stage6d.contracts import fingerprint
from resistance_policy import credits

def contextual_build(context,entries,strategy,version):
    # Byte-for-byte original build implementation; only its policy dependency is
    # bound privately to the identical policy with the one stale lookup fixed.
    if version==catalogue.LEGACY:return frozen.build(context,entries,strategy)
    from .strategy_v1 import validate_strategy
    bound=FunctionType(frozen.build.__code__,{**frozen.build.__globals__,'policy':policy,
        'strategy_v1':lambda raw,c:validate_strategy(raw,c,version)},'build',frozen.build.__defaults__)
    bound.__kwdefaults__=frozen.build.__kwdefaults__
    return bound(context,entries,strategy)

def preparation(raw,context,entries):
    """Independent recalculation using unchanged reservation/order/options rules."""
    by_key={e['key']:e for e in entries}
    # The retained builder reserves using exact history, not a constructor flag.
    from experiments.stage6c2.calibration import history
    known={r.get('prescription',{}).get('exercise_key') for r in context.get('recent_results',[]) if
        history(context,r.get('prescription',{}).get('exercise_key'))['status']=='recent_exact' and r.get('is_complete') and
        any(s.get('completed') and s.get('weight') is not None for s in r.get('sets',[]))}
    findings=[]
    for day,session in raw['workouts'].items():
        prepared=set();muscles=set();keys=[e['exercise_key'] for e in session['exercises']]
        def order(k):
            e=by_key[k]
            return (not any(credits(k)[g]==1 and spec['priority'] for g,spec in context['workload_budget']['groups'].items()),e['pattern'] not in catalogue.COMPOUNDS,e['skill']!='higher',k)
        if keys!=sorted(keys,key=order):raise ValueError('Exercise order differs from retained deterministic preparation contract.')
        for item in session['exercises']:
            e=by_key[item['exercise_key']];compound=e['pattern'] in catalogue.COMPOUNDS
            reservation=base.warmup_reservation(e,context['profile'],known)
            reused=e['pattern'] in prepared or not compound and set(e['primary'])<=muscles
            expected=0 if reused else reservation
            actual=sum(t['repeat'] for t in item['sets'] if t['set_type']=='warmup')
            if actual!=expected:raise ValueError('Preparation does not match independently recalculated reservation/reuse.')
            allowed=base.prescription_options(e,context['workload_budget']['phase'])
            for t in item['sets']:
                if t['set_type']=='working' and (t['reps_min'],t['reps_max'],t['rest_seconds'],t['rir']) not in allowed:raise ValueError('Prescription option differs from retained catalogue/phase domain.')
                if t['set_type']=='warmup' and (t['reps_min'],t['reps_max'],t['rest_seconds'],t['rir'],t['load_kg'])!=(5,5,60,5,None):raise ValueError('Unverified warmup prescription.')
            findings.append({'day':day,'key':e['key'],'reserved':reservation,'actual':actual,'preparation_reused':reused})
            prepared.add(e['pattern']);muscles.update(e['primary']);muscles.update(e['supporting'])
    return findings

def assess(raw,context,strategy,purposes,version,envelope,roadmap=None,cap=None):
    result={'accepted':False,'ready_for_acceptance':False,'publication':None,'paid_calls':0,'raw':deepcopy(raw),'catalogue_contract':deepcopy(envelope)}
    try:
        entries=catalogue.verify(context,version,envelope)
        if cap is not None:
            if type(cap) is not int or cap<1:raise ValueError('Trusted positive integer volume reference required.')
            if sum(t['repeat'] for s in raw['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working')>cap:raise ValueError('Candidate exceeds the unchanged v2 matched volume-reference cap.')
        request=base.Request('hypertrophy',context);module=base.default_registry().resolve('hypertrophy');roadmap=roadmap or make_roadmap(context)
        module.validate_roadmap(request,{'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}},context,roadmap)
        block,audit=materialise_and_validate(raw,request,roadmap,context,version,envelope)
        prep=preparation(raw,context,entries)
        active={d for d,s in raw['workouts'].items() if s['exercises']}
        if active!=set(context['profile']['available_days']) or set(purposes)!=active:raise ValueError('Actual sessions do not preserve every committed training day.')
        if any(p not in strategy['session_purposes'][d] for d,p in purposes.items()):raise ValueError('Actual purpose exceeds unchanged V3 strategy authority.')
        report=(frozen.policy if version==catalogue.LEGACY else policy).findings(raw,block,context,strategy,entries,purposes,availability(context))
        result.update(status='coaching_revision_required' if report['issues'] else 'awaiting_qualitative_review',independent_valid=True,
            block=block,roadmap=roadmap,quality=report,preparation_verification=prep,audit=audit,
            actual_minutes={s['day_name']:base.session_seconds(s)/60 for s in block['weeks'][0]['workouts']},contract_token=frozen_contract(block,roadmap))
    except (ValueError,KeyError,TypeError) as exc:
        result.update(status='independently_invalid',independent_valid=False,failure={'type':type(exc).__name__,'message':str(exc),'issues':getattr(exc,'issues',None)})
    return result

def construct(p,compiled,version,cap=None):
    start=time.perf_counter()
    if fingerprint(compiled)!=fingerprint(compile_for_plan(p,compiled['compiled']['original_response'])):raise ValueError('Frozen scheduled V3 strategy changed.')
    context=deepcopy(p['domain'].context)
    # Strategy remains independently compiled against the original V3 domain.
    strategy=validate(compiled['compiled']['raw_strategy_v2'],context,base.candidates(context))
    if fingerprint(strategy)!=fingerprint(compiled['compiled']['normalized_strategy_v2']):raise ValueError('Strategy authority changed.')
    envelope=catalogue.contract(context,version);entries,reduction=catalogue.pool(context,strategy['focus'],version)
    m,choices,obj,info=contextual_build(context,entries,strategy,version)
    if cap is not None:
        if type(cap) is not int or cap<1:raise ValueError('Trusted positive integer volume reference required.')
        m.add({s:1 for s,z,o,w in choices.values()},hi=cap)
    solved=solve(m,obj,6,1000,engine='highs');values=m.exact_incumbent(solved)
    result={'version':'stage7b2-alignment-1','catalogue_contract':envelope,'budget':deepcopy(context['workload_budget']),
        'strategy':strategy,'compiled':deepcopy(compiled),'candidate_reduction':reduction,'modelled_keys':[e['key'] for e in entries],
        'accepted':False,'ready_for_acceptance':False,'publication':None,'paid_calls':0,'volume_reference_cap':cap,
        'attempt':{'status':int(solved.status),'message':str(solved.message),'seconds_limit':6,'node_limit':1000,'telemetry':solved.telemetry,
            'model_info':info,'variable_names':m.names,'values':values}}
    if values is None:result['status']='constraint_policy_conflict' if solved.status==2 else 'search_exhausted'
    else:
        raw,warmups=base.construct(context,entries,choices,values);purposes={d:purpose for d,purpose,v in info['purpose_variables'] if values[v]}
        reuse(raw,context)
        result.update(assess(raw,context,strategy,purposes,version,envelope,cap=cap),purposes=purposes,warmup_plan=warmups)
    result['runtime_seconds']=time.perf_counter()-start
    return result
