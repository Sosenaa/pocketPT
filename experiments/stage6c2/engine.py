"""Offline quality-gated deterministic construction, fixed inherited objective."""
from copy import deepcopy
import hashlib
import json
import time
from experiments.stage6c import optimizer as base
from experiments.stage6c1 import optimizer as previous
from experiments.stage6c1.suitability import reduce_candidates
from experiments.stage6c1.strategy import validate_strategy as strategy_v1
from experiments.stage6c1.solver import solve
from experiments.stage6c.roadmap import make_roadmap,frozen_contract
from . import policy
from .strategy import validate,default,availability
from .calibration import reuse,history

STATUSES=('independently_invalid','numerically_feasible','coaching_revision_required','awaiting_qualitative_review',
    'essential_information_required','constraint_policy_conflict','search_exhausted','existing_programme_maintained')


def build(context,entries,strategy,*,preparation='sequenced',options='standard'):
    if preparation not in ('sequenced','conservative') or options not in ('standard','supported_variation'):raise ValueError('Explicit supported domain required.')
    ranks={e['key']:max(-3,min(3,strategy['exercise_rankings'].get(e['key'],0)+(1 if e['pattern'] in strategy['preferred_families'] else 0))) for e in entries}
    old_strategy=strategy_v1({'version':1,'exercise_rankings':ranks,'single_exercise_justifications':{d:'Supported exact-variant calibration context validated by Stage6C.2.' for d in strategy['single_sessions']}},context)
    _,reduction=reduce_candidates(entries,context,strategy['focus'],1000);old_strategy['ranking_data']=reduction['rankings']
    model_context=deepcopy(context)
    model_context['recent_results']=[r for r in context.get('recent_results',[]) if history(context,r.get('prescription',{}).get('exercise_key'))['status']=='recent_exact']
    m,choices,parts,obj,info=previous.build(model_context,entries,old_strategy,shared_preparation=preparation=='sequenced')
    # Replace ONLY the preceding experiment's template layer, not frozen base
    # safety/coverage constraints. Named template indices make removal explicit.
    template=set(info['template_variables']);removed=[i for i,r in enumerate(m.rows) if set(r)&template]
    m.rows=[r for i,r in enumerate(m.rows) if i not in removed];m.bounds=[b for i,b in enumerate(m.bounds) if i not in removed]
    for i in template:m.upper[i]=0
    by_key={e['key']:e for e in entries};times=availability(context);active={n[1]:i for i,n in enumerate(m.names) if n[0]=='active'}
    envelopes={};purposes={};option_changes=[]
    for day in context['profile']['available_days']:
        time_index=next(i for i,r in enumerate(m.rows) if r.get(active[day])==240)
        row=m.rows[time_index];m.bounds[time_index]=(m.bounds[time_index][0],times[day]['hard_seconds'])
        for (d,key,k),(s,z,old,w) in list(choices.items()):
            if d!=day:continue
            option=old
            if options=='supported_variation':
                e=by_key[key];compound=e['pattern'] in ('squat','hinge','horizontal_push','vertical_push','horizontal_pull','vertical_pull','hip_extension')
                option=(6,8,180 if e['lumbar_demand']=='higher' or e['systemic_demand']=='higher' else old[2],max(3,old[3])) if compound and context['workload_budget']['phase']=='build' else (old[0],min(old[1],12),old[2],max(3,old[3]))
            if option!=old:
                row[s]+=(option[1]-old[1])*3+option[2]-old[2];row[z]-=option[2]-old[2]
                choices[d,key,k]=(s,z,option,w);option_changes.append({'day':day,'key':key,'before':old,'after':option})
            envelope=policy.dose_envelope(by_key[key],context,option);envelopes[day+':'+key]=envelope
            m.add({s:1,z:-envelope['routine_upper']},hi=0)
        local=[]
        for purpose in strategy['session_purposes'][day]:
            v=m.var(('quality_purpose',day,purpose));purposes[day,purpose]=v;local.append(v)
            for required in policy.purpose_requirements(purpose,strategy['focus']):
                zs=[z for (d,key,k),(s,z,o,w) in choices.items() if d==day and by_key[key]['pattern'] in required]
                m.add({**{z:1 for z in zs},v:-1},lo=0)
            if purpose=='regional':
                primary=[z for (d,key,k),(s,z,o,w) in choices.items() if d==day and set(by_key[key]['primary'])&set(strategy['focus']['regions'])]
                major=[z for (d,key,k),(s,z,o,w) in choices.items() if d==day and by_key[key]['pattern'] in policy.MAJOR_LOWER|policy.MAJOR_PUSH|policy.MAJOR_PULL]
                m.add({**{z:1 for z in primary},v:-1},lo=0);m.add({**{z:1 for z in major},v:-1},lo=0)
        m.add({**{v:1 for v in local},active[day]:-1},lo=0,hi=0)
        lumbar={s:1 for (d,key,k),(s,z,o,w) in choices.items() if d==day and by_key[key]['lumbar_demand']=='higher'}
        m.add(lumbar,hi=4 if context['workload_budget']['phase'] in ('calibration','recovery') else 6)
        m.add({z:1 for (d,key,k),(s,z,o,w) in choices.items() if d==day},hi=policy.change_limit(min(times[day]['target_minutes'],times[day]['hard_minutes'])))
        for pattern in {e['pattern'] for e in entries if e['pattern'].startswith('core') or e['pattern']=='calf_raise'}:
            m.add({z:1 for (d,key,k),(s,z,o,w) in choices.items() if d==day and by_key[key]['pattern']==pattern},hi=1)
    def compatible(key,purpose,day):
        pattern=by_key[key]['pattern']
        if purpose=='calibration':return key==strategy['single_sessions'][day]['exercise_key']
        if pattern.startswith('core'):return True
        if purpose in ('full','regional','restricted'):return True
        if purpose=='upper':return pattern in previous.PUSH|previous.PULL
        if purpose=='lower':return pattern in previous.LOWER
        if purpose=='push':return pattern in previous.PUSH
        return pattern in previous.PULL
    for (day,key,k),(s,z,o,w) in choices.items():
        allowed=[v for (d,purpose),v in purposes.items() if d==day and compatible(key,purpose,day)]
        m.add({z:1,**{v:-1 for v in allowed}},hi=0)
        if day in strategy['single_sessions']:m.add({z:1},hi=int(key==strategy['single_sessions'][day]['exercise_key']))
    for required in policy.weekly_requirements(context,strategy,entries):
        zs=[z for (d,key,k),(s,z,o,w) in choices.items() if by_key[key]['pattern'] in required]
        m.add({z:1 for z in zs},lo=1)
    obj += [0]*(len(m.names)-len(obj))
    return m,choices,obj,{'old_template_rows_removed':removed,'old_template_variables_disabled':sorted(template),
        'quality_policy':policy.VERSION,'envelopes':envelopes,'purpose_variables':[(d,p,v) for (d,p),v in purposes.items()],
        'time_contract':times,'preparation':preparation,'option_domain':options,'option_changes':option_changes,'weekly_quality_requirements':policy.weekly_requirements(context,strategy,entries),
        'objective':'Unchanged Stage6C.1 weighted coefficients; validated strategy ranks only. No weight search.'}


def assess(raw,context,strategy,entries,purposes,roadmap=None):
    request=base.Request('hypertrophy',context);module=base.default_registry().resolve('hypertrophy');roadmap=roadmap or make_roadmap(context)
    candidate={'raw':deepcopy(raw),'roadmap':deepcopy(roadmap),'accepted':False,'ready_for_acceptance':False,'numerically_feasible':True}
    try:
        module.validate_roadmap(request,{'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}},context,roadmap)
        block=base.materialise(raw,request,roadmap,context);module.validate_block(request,roadmap,context,block)
    except (ValueError,KeyError,TypeError) as e:
        candidate.update(status='independently_invalid',independent_valid=False,failure={'type':type(e).__name__,'message':str(e),'issues':getattr(e,'issues',None)})
    else:
        report=policy.findings(raw,block,context,strategy,entries,purposes,availability(context))
        candidate.update(status='coaching_revision_required' if report['issues'] else 'awaiting_qualitative_review',independent_valid=True,
            block=block,quality=report,purposes=purposes,actual_minutes={s['day_name']:base.session_seconds(s)/60 for s in block['weeks'][0]['workouts']},
            contract_token=frozen_contract(block,roadmap))
    return candidate


def optimise(input_context,*,strategy_input=None,seconds=8,nodes=100,preparation='sequenced',options='standard',retained=None):
    started=time.perf_counter();ctx=deepcopy(input_context);result={'accepted':False,'ready_for_acceptance':False,'solver_called':False,'paid_calls':0,'attempts':[],'quality_policy':policy.VERSION}
    if not isinstance(seconds,(int,float)) or isinstance(seconds,bool) or not 0<seconds<=60 or type(nodes) is not int or not 1<=nodes<=10000:raise ValueError('Explicit bounded offline resource budget required.')
    module=base.default_registry().resolve('hypertrophy');request=base.Request('hypertrophy',ctx)
    ready=module.assess(request,{'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}})
    if ready['status']!='ready':return {**result,'status':'essential_information_required','assessment':ready}
    from training_review_policy import hold_without_evidence,constraints_changed
    if ctx.get('previous_programme'):
        held=hold_without_evidence(ctx)
        if held or not ctx.get('_new_programme_requested') and not constraints_changed(ctx):return {**result,'status':'existing_programme_maintained','assessment':held or 'Continue the existing lifecycle; no routine regeneration.'}
    context=module.constraints(request)
    if '_experimental_availability' in ctx:context['_experimental_availability']=deepcopy(ctx['_experimental_availability'])
    eligible=base.candidates(context)
    try:strategy=default(context,eligible) if strategy_input is None else validate(strategy_input,context,eligible)
    except ValueError as e:return {**result,'status':'essential_information_required','input_failure':str(e)}
    if strategy['focus']['unsupported_detail']:return {**result,'status':'essential_information_required','assessment':strategy['focus']}
    missing={r:{'primary':[e['key'] for e in eligible if r in e['primary']],'supporting':[e['key'] for e in eligible if r in e['supporting']]} for r in strategy['focus']['regions'] if not any(r in e['primary'] for e in eligible)}
    if missing:return {**result,'status':'constraint_policy_conflict','conflict':{'kind':'regional_catalogue_semantics','regions':missing,'explanation':'Current catalogue lacks direct-region representation. This does not establish physiological inability; review metadata/goal/equipment separately.'},'strategy':strategy}
    entries,reduction=reduce_candidates(eligible,context,strategy['focus']);result.update(strategy=strategy,budget=deepcopy(context['workload_budget']),candidate_reduction=reduction)
    if retained and retained.get('raw'):
        old_purposes=retained.get('selected_structure',{}).get('purposes',{})
        reviewed=assess(deepcopy(retained['raw']),context,strategy,eligible,old_purposes,retained.get('roadmap'))
        result['attempts'].append({'kind':'retained_historical_candidate','result':reviewed,'historical_output_modified':False})
        if reviewed['status']=='awaiting_qualitative_review':return {**result,**reviewed,'solver_called':False}
    elif retained is not None:
        result['attempts'].append({'kind':'retained_nonprescription_outcome','historical_status':retained.get('status'),'candidate':None,'historical_output_modified':False})
    m,choices,obj,info=build(context,entries,strategy,preparation=preparation,options=options)
    solved=solve(m,obj,seconds,nodes,engine='highs');values=m.exact_incumbent(solved);result['solver_called']=True
    meta={'kind':'bounded_quality_reoptimisation' if retained else 'quality_constrained_generation','raw_status':int(solved.status),'message':str(solved.message),
        'telemetry':solved.telemetry,'gap':getattr(solved,'mip_gap',None),'model_info':info,'variable_names':m.names,'values':values,'seconds_limit':seconds,'node_limit':nodes}
    if values is None:
        status='constraint_policy_conflict' if solved.status==2 else 'search_exhausted'
        result.update(status=status,conflict={'kind':'finite_quality_domain' if solved.status==2 else 'bounded_search','explanation':'Targets and quality requirements retained. No acceptable candidate established; not a universal physiological impossibility.'})
    else:
        raw,warmups=base.construct(context,entries,choices,values);purposes={d:p for d,p,v in info['purpose_variables'] if values[v]}
        for day,s in raw['workouts'].items():
            if s['exercises']:s['focus']={'full':'Full body','upper':'Upper push and pull','lower':'Lower body','push':'Push emphasis','pull':'Pull emphasis','regional':'Regional priority with complementary work','restricted':'Restricted-time major movements','calibration':'Exact-variant calibration'}[purposes[day]]
        calibration=reuse(raw,context);candidate=assess(raw,context,strategy,entries,purposes)
        meta['result']=candidate;result.update(candidate,calibration=calibration,warmup_plan=warmups)
        result['programme_sha256']=hashlib.sha256(json.dumps(raw,sort_keys=True).encode()).hexdigest()
    result['attempts'].append(meta);result['runtime_seconds']=time.perf_counter()-started
    return result
