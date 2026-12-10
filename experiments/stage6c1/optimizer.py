"""Coaching-aware OFFLINE refinement. Frozen core and Stage6C stay unchanged."""
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
import math
import time

from experiments.stage6c import optimizer as base
from experiments.stage6c.roadmap import make_roadmap,criteria,frozen_contract
from .focus import parse_focus,regional_findings,PARENT
from .suitability import reduce_candidates
from .strategy import default_strategy,validate_strategy,structures
from .solver import solve

DAYS=base.DAYS
LOWER={'squat','hinge','knee_extension','knee_flexion','hip_extension','calf_raise'}
PUSH={'horizontal_push','vertical_push','chest_adduction','shoulder_abduction','elbow_extension'}
PULL={'horizontal_pull','vertical_pull','reverse_fly','elbow_flexion'}
CORE={'core_flexion','core_anti_extension','core_rotation'}


def _add_cost(cost,i,v):cost[i]=cost.get(i,0)+v


def build(context,entries,strategy,*,exception_review=False,shared_preparation=False,use_tolerance=False,configuration='weighted'):
    m,choices,deviation=base.build(context,entries);by_key={e['key']:e for e in entries};focus=strategy['canonical_focus'];days=sorted(context['profile']['available_days'],key=DAYS.index)
    zday={d:[z for (day,k,o),(s,z,opt,w) in choices.items() if day==d] for d in days}
    active={n[1]:i for i,n in enumerate(m.names) if n[0]=='active'}
    # A proposal for evidence-based exceptions is not a target edit: remove only
    # strict coverage lower rows in this separate experiment; ceilings stay intact.
    relaxed=[]
    if exception_review:
        for group,spec in context['workload_budget']['groups'].items():
            coeff={s:int(base.credits(key)[group]*10) for (d,key,k),(s,z,o,w) in choices.items() if base.credits(key)[group]}
            lo=max(0,math.ceil(Fraction(str(spec['target_sets']))*10-5));hi=math.floor(Fraction(str(spec['max_sets']))*10)
            indices=[i for i,(r,b) in enumerate(zip(m.rows,m.bounds)) if r==coeff and b==(lo,hi)]
            if len(indices)!=1:raise ValueError('Coverage-row identity is ambiguous; do not relax a different constraint.')
            m.bounds[indices[0]]=(0,hi);relaxed.append(group)
    # Optional broader domain accounts for the SAME construction preparation,
    # not less rest or omitted rehearsal. All earlier selected order is explicit.
    if shared_preparation or use_tolerance:
        order=sorted(entries,key=lambda e:(not any(base.credits(e['key'])[g]==1 and spec['priority'] for g,spec in context['workload_budget']['groups'].items()),
            e['pattern'] not in ('squat','hinge','horizontal_push','horizontal_pull','vertical_push','vertical_pull','hip_extension'),e['skill']!='higher',e['key']))
        for day in days:
            expected={active[day]:240}
            for (d,key,k),(s,z,(lo,hi,rest,rir),w) in choices.items():
                if d==day:expected[s]=hi*3+rest;expected[z]=60-rest+w*75
            row_indices=[i for i,r in enumerate(m.rows) if r=={i:v for i,v in expected.items() if v}]
            if len(row_indices)!=1:raise ValueError('Timing row must be identified without changing an unrelated bound.')
            if use_tolerance:
                lo,hi=m.bounds[row_indices[0]]
                m.bounds[row_indices[0]]=(lo,math.floor(hi*6/5))
            if not shared_preparation:continue
            timing=m.rows[row_indices[0]];earlier=[]
            for e in order:
                key=e['key'];s,z,option,w=choices[day,key,0]
                if not w:earlier.append(e);continue
                flag=m.var(('warmup_needed',day,key));m.add({flag:1,z:-1},hi=0)
                compound=e['pattern'] in ('squat','hinge','horizontal_push','horizontal_pull','vertical_push','vertical_pull','hip_extension')
                if compound:
                    prev=[choices[day,p['key'],0][1] for p in earlier if p['pattern']==e['pattern']]
                    m.add({flag:1,z:-1,**{i:1 for i in prev}},lo=0)
                    for i in prev:m.add({flag:1,i:1},hi=1)
                else:
                    prepared=[]
                    for muscle in e['primary']:
                        prev=[choices[day,p['key'],0][1] for p in earlier if muscle in set(p['primary'])|set(p['supporting'])]
                        b=m.var(('prepared',day,key,muscle));prepared.append(b)
                        m.add({b:1,**{i:-1 for i in prev}},hi=0)
                        for i in prev:m.add({b:1,i:-1},lo=0)
                        m.add({flag:1,z:-1,b:1},lo=0)
                    m.add({flag:1,**{b:1 for b in prepared}},hi=len(prepared))
                timing[z]-=w*75;timing[flag]=w*75;earlier.append(e)
    library=[s for s in structures(days) if s['kind'] in strategy['session_structures']]
    if not library:raise ValueError('No permitted session structure is represented by this experimental library.')
    template=[m.var(('weekly_structure',i,s['kind'])) for i,s in enumerate(library)];m.add({i:1 for i in template},lo=1,hi=1)
    def compatible(pattern,purpose):
        if pattern.startswith('core'):return True
        return purpose=='full' or pattern in (LOWER if purpose=='lower' else PUSH|PULL if purpose=='upper' else PUSH if purpose=='push' else PULL)
    for (day,key,k),(s,z,o,w) in choices.items():m.add({z:1,**{i:-1 for i,t in zip(template,library) if compatible(by_key[key]['pattern'],t['purposes'][day])}},hi=0)
    for day in days:
        if day not in strategy['single_exercise_justifications']:m.add({**{z:1 for z in zday[day]},active[day]:-2},lo=0)
        for index,t in zip(template,library):
            purpose=t['purposes'][day]
            needed=[LOWER,PUSH|PULL] if purpose=='full' else [PUSH,PULL] if purpose=='upper' else [LOWER] if purpose=='lower' else [PUSH] if purpose=='push' else [PULL]
            for families in needed:
                zs=[z for (d,key,k),(s,z,o,w) in choices.items() if d==day and by_key[key]['pattern'] in families]
                m.add({**{z:1 for z in zs},active[day]:-1,index:-1},lo=-1)
    coherence={};suit={};recovery={};distance={};tie={}
    for i,name in enumerate(m.names):
        kind=name[0]
        if kind=='exercise_dose_peak':coherence[i]=200
        elif kind=='redundancy':coherence[i]=80
        elif kind=='single':coherence[i]=200
        elif kind=='active':coherence[i]=-30
        elif kind=='peak':recovery[i]=10
        elif kind=='adjacent_local':recovery[i]=100
        elif kind=='selected':
            day,key,k=name[1:];rank=strategy['ranking_data'][key]['cost']-strategy['exercise_rankings'].get(key,0)
            coherence[i]=30;suit[i]=50*max(0,rank+3)
            if by_key[key]['lumbar_demand']=='higher':recovery[i]=30
            if by_key[key]['systemic_demand']=='higher':_add_cost(recovery,i,50)
            tie[i]=(i+1)*.0001
        elif kind=='sets':
            key=name[2];rank=strategy['ranking_data'][key]['cost']-strategy['exercise_rankings'].get(key,0)
            suit[i]=10*max(0,rank+3)
            if focus['regions'] and set(by_key[key]['primary'])&{r for r,g in PARENT.items() if g in {PARENT[f] for f in focus['regions']}} and not set(by_key[key]['primary'])&set(focus['regions']):suit[i]+=50
    for i,weight in deviation:distance[i]=10*weight
    complements=[]
    full=context['body_details'].get('trainingEnvironment')=='full_gym'
    available_patterns={e['pattern'] for e in entries}
    wanted=[]
    if full:
        wanted.extend((('horizontal_pull',{'horizontal_pull'}),('vertical_pull',{'vertical_pull'}),('pressing',{'horizontal_push'})))
        if context['profile']['experience']!='beginner' or 'hamstrings' in focus['groups']:wanted.extend((('hamstring_hip_extension',{'hinge'}),('knee_flexion',{'knee_flexion'})))
    if 'quads' in focus['groups']:wanted.append(('squat',{'squat'}))
    for label,patterns in wanted:
        keys={e['key'] for e in entries if e['pattern'] in patterns}
        if not keys:continue
        missing=m.var(('contextual_complement',label));coherence[missing]=5000
        zs=[z for (d,key,k),(s,z,o,w) in choices.items() if key in keys]
        m.add({**{z:1 for z in zs},missing:1},lo=1);complements.append(label)
    for region in focus['regions']:
        keys={e['key'] for e in entries if region in e['primary']}
        m.add({z:1 for (d,key,k),(s,z,o,w) in choices.items() if key in keys},lo=1)
        # Experimental semantics, proposed for separate review: within a single
        # requested parent, requested direct work exceeds each unrequested region.
        # Supporting credits and all existing group budgets are UNCHANGED.
        for other,parent in PARENT.items():
            if parent!=PARENT[region] or other in focus['regions']:continue
            coeff={s:int(region in by_key[key]['primary'])-int(other in by_key[key]['primary']) for (d,key,k),(s,z,o,w) in choices.items()}
            m.add({i:v for i,v in coeff.items() if v},lo=1)
    for day in days:
        excessive=m.var(('excessive_changes',day),hi=10);coherence[excessive]=500
        m.add({**{z:1 for z in zday[day]},active[day]:-6,excessive:-1},hi=0)
    def vector(coeff):return [coeff.get(i,0) for i in range(len(m.names))]
    components={'coherence':vector(coherence),'suitability':vector(suit),'target_distance':vector(distance),'recovery':vector(recovery),'tie':vector(tie)}
    factors={'coherence':2 if configuration=='coherence_heavy' else 1,'suitability':2 if configuration=='rank_heavy' else 1,'target_distance':1,'recovery':1,'tie':1}
    objective=[sum(factors[k]*values[i] for k,values in components.items()) for i in range(len(m.names))]
    return m,choices,components,objective,{'templates':library,'template_variables':template,'complement_preferences':complements,
        'relaxed_coverage_groups_for_review':relaxed,'preparation_domain':'sequencing-aware, same construction policy' if shared_preparation else 'conservative reservation',
        'time_domain':'existing 20% tolerance once on smallest session/day limit; requested minutes remain target' if use_tolerance else 'strict requested target'}


def coaching_findings(raw,block,context,focus,strategy):
    regional=regional_findings(block,focus);flags=[]
    for day,s in raw['workouts'].items():
        if len(s['exercises'])==1 and day not in strategy['single_exercise_justifications']:flags.append({'issue':'unjustified_single_exercise_day','day':day})
        if len(s['exercises'])>8:flags.append({'issue':'many_exercise_changes','day':day})
        for e in s['exercises']:
            rank=strategy['ranking_data'][e['exercise_key']]
            if any('Externally tracked' in r['reason'] or 'Full-gym calibrated' in r['reason'] for r in rank['reasons']) and rank['cost']>0:
                flags.append({'issue':'contextual_loadability_review','day':day,'key':e['exercise_key']})
    for r in regional['missing_requested_direct_exposure']:flags.append({'issue':'missing_regional_exposure','region':r})
    for c in regional['regional_emphasis_conflicts']:flags.append({'issue':'regional_emphasis_conflict',**c})
    patterns={base.BY_KEY[e['exercise_key']]['pattern'] for s in raw['workouts'].values() for e in s['exercises']}
    for label,families in (('horizontal_pull',{'horizontal_pull'}),('vertical_pull',{'vertical_pull'}),('hamstring_hip_extension',{'hinge'}),('knee_flexion',{'knee_flexion'})):
        if context['body_details'].get('trainingEnvironment')=='full_gym' and (context['profile']['experience']!='beginner' or label in ('horizontal_pull','vertical_pull')) and not patterns&families:
            flags.append({'issue':'contextual_complement_review','complement':label})
    for day,s in raw['workouts'].items():
        for e in s['exercises']:
            n=sum(t['repeat'] for t in e['sets'] if t['set_type']=='working')
            if n>6:flags.append({'issue':'concentrated_exercise_dose_review','day':day,'key':e['exercise_key'],'sets':n})
    return {'flags':flags,'regional':regional,'professional_validation':False,'meaning':'Experimental observable review flags, not physiological or qualified-coach approval.'}


def optimise(input_context,*,seconds=8.,nodes=100,engine='highs',configuration='weighted',reduce=True,shared_preparation=False,use_tolerance=False,exception_review=False,strategy_input=None):
    started=time.perf_counter();ctx=deepcopy(input_context);module=base.default_registry().resolve('hypertrophy');request=base.Request('hypertrophy',ctx)
    goal={'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}}
    ready=module.assess(request,goal)
    if ready['status']!='ready':return {'status':'readiness_review_required','assessment':ready,'accepted':False,'solver_called':False}
    from training_review_policy import hold_without_evidence,constraints_changed
    if ctx.get('previous_programme'):
        held=hold_without_evidence(ctx)
        if held:return {'status':'maintain_existing','assessment':held,'accepted':False,'solver_called':False}
        if not ctx.get('_new_programme_requested') and not constraints_changed(ctx):return {'status':'existing_lifecycle_review_required','accepted':False,'solver_called':False}
    context=module.constraints(request);strategy=default_strategy(context) if strategy_input is None else validate_strategy(strategy_input,context)
    if strategy['canonical_focus']['unsupported_detail']:return {'status':'focus_clarification_required','assessment':strategy['canonical_focus'],'accepted':False,'solver_called':False}
    eligible=base.candidates(context);entries,reduction=reduce_candidates(eligible,context,strategy['canonical_focus'],2 if reduce else 1000)
    strategy['ranking_data']=reduction['rankings'];m,choices,parts,objective,model_info=build(context,entries,strategy,exception_review=exception_review,shared_preparation=shared_preparation,use_tolerance=use_tolerance,configuration=configuration)
    def preferred(v):
        # Observable engineering screen, NOT independent or professional quality.
        for day in context['profile']['available_days']:
            chosen=[(key,v[s]) for (d,key,k),(s,z,o,w) in choices.items() if d==day and v[z]]
            if chosen and (len(chosen)>8 or (len(chosen)==1 and day not in strategy['single_exercise_justifications'])):return False
            if any(n>6 or strategy['ranking_data'][key]['cost']>=6 for key,n in chosen):return False
        return not any(v[i] for i,name in enumerate(m.names) if name[0]=='contextual_complement')
    stages=[];values=None
    for index in range(2 if configuration=='staged' else 1):
        obj=parts['coherence'] if configuration=='staged' and index==0 else objective
        result=solve(m,obj,seconds/2 if configuration=='staged' else seconds,nodes,engine=engine,hint=values,preferred=preferred)
        chosen=m.exact_incumbent(result)
        stages.append({'stage':index+1,'raw_status':int(result.status),'message':str(result.message),'gap':getattr(result,'mip_gap',None),
            'telemetry':result.telemetry,'values':chosen,'objective':sum(a*b for a,b in zip(obj,chosen)) if chosen else None,
            'complete_raw_candidate':base.construct(context,entries,choices,chosen)[0] if chosen else None})
        if chosen is None:break
        values=chosen
        if configuration=='staged' and index==0:m.add({i:v for i,v in enumerate(obj) if v},hi=sum(v*n for v,n in zip(obj,values)))
    outcome={'status':'search_exhausted','accepted':False,'solver_called':True,'stages':stages,'configuration':configuration,'engine':engine,
        'budget':deepcopy(context['workload_budget']),'canonical_focus':strategy['canonical_focus'],'candidate_reduction':reduction,
        'model_info':model_info,'model_variables':len(m.names),'model_constraints':len(m.rows),'strategy':strategy,'paid_calls':0}
    outcome['variable_names']=m.names
    if values is None:
        outcome['status']='infeasible_under_model' if stages[-1]['raw_status']==2 else 'search_exhausted'
        outcome['runtime_seconds']=time.perf_counter()-started;return outcome
    raw,warm=base.construct(context,entries,choices,values);roadmap=make_roadmap(context)
    chosen_template=next((t for i,t in zip(model_info['template_variables'],model_info['templates']) if values[i]),None)
    for day,s in raw['workouts'].items():
        if s['exercises']:s['focus']=chosen_template['purposes'][day].title()+' body — prototype strategy'
    outcome.update(raw=raw,roadmap=roadmap,warmup_plan=warm,selected_structure=chosen_template,status='independent_validation_failed')
    try:
        module.validate_roadmap(request,goal,context,roadmap);block=base.materialise(raw,request,roadmap,context)
        if exception_review:
            from coaching.disciplines.hypertrophy_programming import quality_issues
            _,issues=quality_issues(block,context);requests=[]
            for issue in issues:
                phase=context['workload_budget']['phase'];limitation=phase if phase in ('calibration','recovery') else 'time'
                reason=f'{issue["scope"]}: proposed offline {limitation} review under {context["profile"]["session_minutes"]}-minute availability; actual candidate arithmetic and remaining useful-set feasibility require independent validation.'
                requests.append({'issue_id':issue['id'],'limitation':limitation,'proposed_sets':issue['proposed_sets'],'reference_sets':issue['reference_sets'],
                    'evidence_refs':['policy.phase'] if limitation!='time' else ['profile.session_minutes'],
                    'reason':reason,'alternatives_considered':['reallocate_sets','change_schedule'],'review_trigger':'Review actual tolerance, technique, recovery and the explicit scheduling conflict before progression.'})
            raw['exceptions']=requests;block=base.materialise(raw,request,roadmap,context)
        module.validate_block(request,roadmap,context,block)
    except (ValueError,KeyError,TypeError) as error:
        outcome['independent_failure']={'type':type(error).__name__,'message':str(error),'issues':getattr(error,'issues',None)}
    else:
        findings=coaching_findings(raw,block,context,strategy['canonical_focus'],strategy)
        outcome.update(status='feasible_found',block=block,coaching_findings=findings,
            independent_deterministic_validation='passed',experimental_regional_validation='passed' if not findings['regional']['missing_requested_direct_exposure'] and not findings['regional']['regional_emphasis_conflicts'] else 'failed',
            qualitative_critique='not performed; explicit acceptance and qualified assessment pending',contract_token=frozen_contract(block,roadmap),
            actual_minutes={s['day_name']:base.session_seconds(s)/60 for s in block['weeks'][0]['workouts']})
    outcome['programme_sha256']=hashlib.sha256(json.dumps(raw,sort_keys=True).encode()).hexdigest();outcome['runtime_seconds']=time.perf_counter()-started
    outcome['component_values']={k:sum(v*n for v,n in zip(vs,values)) for k,vs in parts.items()}
    return outcome
