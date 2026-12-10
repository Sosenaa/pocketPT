"""ISOLATED OFFLINE MILP prototype, never imported by production.

Joint binary variant selection and integer working-set allocation. Fractional
credits become exact integer tenths; SciPy/HiGHS uses floating LP arithmetic, so
every incumbent is rechecked against integer constraints and unchanged validators.
No provider, database, production registration or automatic acceptance.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
import math
import re
import time
import warnings

from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_allocation import from_raw
from coaching.disciplines.hypertrophy_catalogue import candidates,enrich,LUMBAR_HIGH
from coaching.disciplines.hypertrophy_programming import materialise
from exercise_catalogue import BY_KEY,available
from resistance_policy import GROUPS,credits,count_groups
from resistance_structure import session_seconds
from .roadmap import make_roadmap,criteria,frozen_contract

DAYS=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')
SCALE=10
QUALITY={'adjacent_local':100,'daily_peak':10,'high_lumbar':20,'systemic':8,'exercise_change':100,
    'redundant_pattern':40,'single_working_set':200,'missing_pattern':20,'missing_region':15,
    'idle_available_day':15,'preferred':-10,'familiar':-3,'exercise_dose_peak':100,'canonical_tie':.0001}


def catalogue_audit(context):
    """Investigate coverage loss; do not change the production candidate policy."""
    entries=[enrich(e) for e in available(context)];kept={e['key'] for e in candidates(context)};buckets=defaultdict(list)
    for e in entries:
        signature=(e['pattern'],tuple(e['equipment']),e['angle'],e['stability'],e['unilateral'],e['grip'],e['systemic_demand'])
        buckets[signature].append(e)
    collisions=[]
    for rows in buckets.values():
        if len({(tuple(sorted(e['primary'])),tuple(sorted(e['supporting']))) for e in rows})>1:
            collisions.append([{'key':e['key'],'primary':e['primary'],'supporting':e['supporting'],'retained':e['key'] in kept} for e in rows])
    return {'coverage_collisions':collisions,'policy':'Prototype solves only with current validator-compatible candidates; no monkeypatch or taxonomy change.',
        'coverage_aware_signature_proposal':'Add primary/supporting coverage and allowed roles to any future deduplication signature.'}


def prescription_options(entry,phase):
    """Engineering option domain based on existing examples; not optimal dosing."""
    compound=entry['pattern'] in ('squat','hinge','horizontal_push','vertical_push','horizontal_pull','vertical_pull','hip_extension')
    reps=entry['prescription_preferences']['rep_examples'];rest=entry['prescription_preferences']['rest_example_seconds']
    # One explicit, realistic phase/catalogue option per exercise in the bounded
    # primary experiment. Initial two-option runs are retained separately.
    return [(8,12,rest,3) if compound and phase in ('recovery','calibration') else
            (reps[0],reps[1],rest,3 if phase in ('recovery','calibration') else 2)]


def warmup_reservation(entry,profile,known_load_keys=()):
    # Conservative model: reserve ramp-ups for every compound. Construction
    # reuses prior pattern preparation; it never needs more than this reservation.
    if entry['pattern'] in ('squat','hinge','horizontal_push','vertical_push','horizontal_pull','vertical_pull','hip_extension'):
        uncertain=entry['key'] not in known_load_keys
        return 2 if entry['skill']=='higher' or profile['experience']=='beginner' or uncertain else 1
    return 1 if entry['key'] not in known_load_keys or profile['experience']=='beginner' and entry['pattern']=='knee_flexion' else 0


class Model:
    def __init__(self):self.names=[];self.lower=[];self.upper=[];self.rows=[];self.bounds=[];self.cost=[]
    def var(self,name,lo=0,hi=1,cost=0):
        i=len(self.names);self.names.append(name);self.lower.append(lo);self.upper.append(hi);self.cost.append(cost);return i
    def add(self,coeff,lo=-math.inf,hi=math.inf):self.rows.append({i:v for i,v in coeff.items() if v});self.bounds.append((lo,hi))
    def solve(self,objective,seconds,nodes):
        import numpy as np
        from scipy.optimize import milp,Bounds,LinearConstraint
        from scipy.sparse import coo_array
        rr=[];cc=[];vv=[]
        for row,c in enumerate(self.rows):
            for col,value in c.items():rr.append(row);cc.append(col);vv.append(value)
        matrix=coo_array((np.array(vv,dtype=float),(np.array(rr,dtype=np.int32),np.array(cc,dtype=np.int32))),shape=(len(self.rows),len(self.names))).tocsc()
        with warnings.catch_warnings():
            warnings.filterwarnings('ignore',message='Unrecognized options detected.*',category=RuntimeWarning)
            return milp(np.array(objective,dtype=float),integrality=np.ones(len(self.names)),
                bounds=Bounds(self.lower,self.upper),constraints=LinearConstraint(matrix,[b[0] for b in self.bounds],[b[1] for b in self.bounds]),
                options={'time_limit':seconds,'node_limit':nodes,'mip_rel_gap':0.,'threads':1,'random_seed':0})
    def exact_incumbent(self,result):
        if result.x is None:return None
        values=[int(round(v)) for v in result.x]
        if any(abs(v-r)>1e-5 for v,r in zip(result.x,values)):return None
        if any(not lo<=v<=hi for lo,v,hi in zip(self.lower,values,self.upper)):return None
        if any(not lo<=sum(c*values[i] for i,c in row.items())<=hi for row,(lo,hi) in zip(self.rows,self.bounds)):return None
        return values


def build(context,entries):
    m=Model();p=context['profile'];days=sorted(p['available_days'],key=DAYS.index);budget=context['workload_budget'];choices={};selected={};sets={}
    preferred=set(context.get('exercise_preferences',{}).get('prefer',[]))
    familiar={r.get('prescription',{}).get('exercise_key') for r in context.get('recent_results',[])}
    known_load_keys={r.get('prescription',{}).get('exercise_key') for r in context.get('recent_results',[])
        if r.get('is_complete') and any(s.get('completed') and s.get('weight') is not None for s in r.get('sets',[]))}
    dose_peak=m.var(('exercise_dose_peak',),hi=30,cost=QUALITY['exercise_dose_peak'])
    for day in days:
        for e in sorted(entries,key=lambda e:e['key']):
            key=e['key'];options=prescription_options(e,budget['phase']);counts=[];switches=[]
            for k,option in enumerate(options):
                w=warmup_reservation(e,p,known_load_keys);cost=QUALITY['exercise_change']+(QUALITY['high_lumbar'] if key in LUMBAR_HIGH else 0)+(QUALITY['systemic'] if e['systemic_demand']=='higher' else 0)
                cost+=QUALITY['preferred'] if key in preferred else QUALITY['familiar'] if key in familiar else 0
                cost+=len(selected)*QUALITY['canonical_tie']
                z=m.var(('selected',day,key,k),cost=cost);s=m.var(('sets',day,key,k),hi=30-w)
                m.add({s:1,z:-(30-w)},hi=0);m.add({s:1,z:-1},lo=0)
                single=m.var(('single',day,key,k),cost=QUALITY['single_working_set']);m.add({single:1,z:-2,s:1},lo=0)
                choices[day,key,k]=(s,z,option,w);counts.append(s);switches.append(z)
                m.add({s:1,dose_peak:-1},hi=0)
            m.add({z:1 for z in switches},hi=1);selected[day,key]=switches;sets[day,key]=counts
    active={};group_day={};direct={};touched={};lumbar={}
    for day in days:
        active[day]=m.var(('active',day),cost=-QUALITY['idle_available_day'])
        zday=[z for (d,k),zs in selected.items() if d==day for z in zs]
        m.add({**{z:1 for z in zday},active[day]:-10},hi=0);m.add({**{z:1 for z in zday},active[day]:-1},lo=0)
        timecoeff={active[day]:240}
        for (d,key,k),(s,z,(lo,hi,rest,rir),w) in choices.items():
            if d==day:timecoeff[s]=hi*3+rest;timecoeff[z]=60-rest+w*(5*3+60)
        limit=min(p['session_minutes'],context.get('session_time_limits',{}).get(day,p['session_minutes']))
        m.add(timecoeff,hi=limit*60) # Requested time, not 1.2 * target.
        lumbar[day]=m.var(('lumbar',day))
        for e in entries:
            if e['key'] in LUMBAR_HIGH:
                for z in selected[day,e['key']]:m.add({lumbar[day]:1,z:-1},lo=0)
        for group in GROUPS:
            gd={s:int(credits(key)[group]*SCALE) for (d,key,k),(s,z,o,w) in choices.items() if d==day and credits(key)[group]}
            dd={s:1 for (d,key,k),(s,z,o,w) in choices.items() if d==day and credits(key)[group]==1}
            group_day[day,group]=gd;f=m.var(('direct_day',day,group));direct[day,group]=f
            m.add({**dd,f:-1},lo=0);m.add({**dd,f:-300},hi=0)
            h=m.var(('touched',day,group));touched[day,group]=h
            m.add({**gd,h:-1},lo=0);m.add({**gd,h:-3000},hi=0)
        for pattern in sorted({e['pattern'] for e in entries}):
            zs=[z for e in entries if e['pattern']==pattern for z in selected[day,e['key']]]
            excess=m.var(('redundancy',day,pattern),hi=10,cost=QUALITY['redundant_pattern']);m.add({**{z:1 for z in zs},excess:-1},hi=1)
    deviation=[]
    for group,spec in budget['groups'].items():
        coeff={i:v for day in days for i,v in group_day[day,group].items()}
        target=Fraction(str(spec['target_sets']))*SCALE;ceiling=math.floor(Fraction(str(spec['max_sets']))*SCALE)
        m.add(coeff,lo=max(0,math.ceil(target-SCALE//2)),hi=ceiling)
        delta=m.var(('deviation',group),hi=10000);m.add({**coeff,delta:-1},hi=float(target));m.add({**coeff,delta:1},lo=float(target))
        deviation.append((delta,2 if spec['priority'] else 1))
        if spec['priority']:m.add({direct[d,group]:1 for d in days},lo=min(2,len(days)))
        peak=m.var(('peak',group),hi=1000,cost=QUALITY['daily_peak'])
        for day in days:m.add({**group_day[day,group],peak:-1},hi=0)
    import training_audit
    requested=set(training_audit.focus_muscles(p))
    for region in ('side_delts','rear_delts','lats','upper_back'):
        zs=[z for e in entries if region in e['primary'] for day in days for z in selected[day,e['key']]]
        missing=m.var(('missing_region',region),hi=0 if region in requested and region in ('side_delts','rear_delts') else 1,cost=QUALITY['missing_region'])
        m.add({**{z:1 for z in zs},missing:1},lo=1)
    for pattern in sorted({e['pattern'] for e in entries}):
        zs=[z for e in entries if e['pattern']==pattern for day in days for z in selected[day,e['key']]]
        missing=m.var(('missing_pattern',pattern),cost=QUALITY['missing_pattern']);m.add({**{z:1 for z in zs},missing:1},lo=1)
    for day in days:
        other=DAYS[(DAYS.index(day)+1)%7]
        if other not in days:continue
        m.add({lumbar[day]:1,lumbar[other]:1},hi=1) # No fatigue-exception branch; not a new production ban.
        for group in GROUPS:
            overlap=m.var(('adjacent_local',day,other,group),cost=QUALITY['adjacent_local'])
            m.add({overlap:1,touched[day,group]:-1,touched[other,group]:-1},lo=-1)
    # Existing deadlift fatigue checks, without generating tolerance exceptions.
    for day in days:
        dead=selected.get((day,'deadlift'),[])
        for e in entries:
            if e['key']!='deadlift' and e['key'] in LUMBAR_HIGH:
                m.add({z:1 for z in dead+selected[day,e['key']]},hi=1)
        for e in entries:
            if e['pattern']=='squat' and dead:
                coeff={s:1 for s in sets[day,'deadlift']}
                for curl in entries:
                    if curl['pattern']=='knee_flexion':coeff.update({s:-1 for s in sets[day,curl['key']]})
                coeff.update({z:30 for z in dead+selected[day,e['key']]});m.add(coeff,hi=60)
    return m,choices,deviation


def construct(context,entries,choices,values):
    p=context['profile'];by_key={e['key']:e for e in entries};raw={'assessment':'OFFLINE constraint prototype; no AI or qualified-coach approval. Unknown loads require recorded calibration.',
        'split_rationale':'Joint selection and integer dose allocation prioritises independent coverage/ceilings before heuristic distribution and preference objectives.',
        'workouts':{},'exceptions':[]};warmups={}
    for day in DAYS:
        rows=[(key,values[s],option,w) for (d,key,k),(s,z,option,w) in choices.items() if d==day and values[z]]
        rows.sort(key=lambda r:(not any(credits(r[0])[g]==1 and spec['priority'] for g,spec in context['workload_budget']['groups'].items()),
            by_key[r[0]]['pattern'] not in ('squat','hinge','horizontal_push','horizontal_pull','vertical_push','vertical_pull','hip_extension'),
            by_key[r[0]]['skill']!='higher',r[0]))
        prepared=set();prepared_muscles=set();exercises=[]
        for key,n,(lo,hi,rest,rir),reserved in rows:
            e=by_key[key];role=e['role_options'][0] if len(e['role_options'])==1 else ('secondary_compound' if e['pattern'] in prepared and 'secondary_compound' in e['role_options'] else e['role_options'][0])
            compound=e['pattern'] in ('squat','hinge','horizontal_push','vertical_push','horizontal_pull','vertical_pull','hip_extension')
            reused=e['pattern'] in prepared or not compound and set(e['primary'])<=prepared_muscles
            w=0 if reused else reserved;prepared.add(e['pattern']);prepared_muscles.update(e['primary']);prepared_muscles.update(e['supporting'])
            target={'repeat':n,'reps_min':lo,'reps_max':hi,'rest_seconds':rest,'rir':rir,'load_kg':None,
                'effort':'Use controlled repetitions and record actual load, repetitions, technique and recovery.','set_type':'working'}
            targets=([{**target,'repeat':w,'reps_min':5,'reps_max':5,'rest_seconds':60,'rir':5,'set_type':'warmup',
                'effort':'Unloaded or light graded rehearsal; no invented load or maximal test.'}] if w else [])+[target]
            exercises.append({'exercise_key':key,'role':role,'selection_reason':'Selected jointly for available equipment, complementary coverage and the unchanged independent workload envelope.',
                'load_reference':None,'sets':targets})
            warmups[day+':'+key]={'reserved_ramp_sets':reserved,'actual_ramp_sets':w,'pattern_preparation_reused':w<reserved}
        raw['workouts'][day]={'focus':'Prototype hypertrophy prescription' if exercises else 'Rest and recovery',
            'duration_minutes':min(p['session_minutes'],context.get('session_time_limits',{}).get(day,p['session_minutes'])) if exercises else 0,'exercises':exercises}
    raw['allocation']=from_raw(raw['workouts'])
    return raw,warmups


def optimise(input_context,*,seconds=8.,nodes=10000,candidate_order=None):
    started=time.perf_counter();context=deepcopy(input_context);module=default_registry().resolve('hypertrophy');request=Request('hypertrophy',context)
    goal={'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}}
    readiness=module.assess(request,goal)
    if readiness['status']!='ready':
        from coaching.disciplines.hypertrophy_allocation import information_contract
        missing=information_contract(context)['essential_missing']
        status='essential_information_missing' if missing or 'pulling' in readiness['assessment'] else 'readiness_review_required'
        if readiness['assessment'].startswith('The workload cannot fit even optimistic'):status='infeasible_under_model'
        return {'status':status,'assessment':readiness,'solver_called':False,'accepted':False}
    from training_review_policy import hold_without_evidence,constraints_changed
    held=hold_without_evidence(context)
    if context.get('previous_programme') and held:
        return {'status':'maintain_existing','assessment':held,'solver_called':False,'accepted':False}
    if context.get('previous_programme') and not context.get('_new_programme_requested') and not constraints_changed(context):
        return {'status':'existing_lifecycle_review_required','solver_called':False,'accepted':False,
            'assessment':'Use the existing adaptive specialist for actuals/recovery review; do not regenerate a successful routine.'}
    context=module.constraints(request);entries=sorted(candidates(context) if candidate_order is None else candidate_order,key=lambda e:e['key'])
    assert {e['key'] for e in entries}=={e['key'] for e in candidates(context)},'Candidate order may change; eligibility may not.'
    m,choices,deviation=build(context,entries);objective=list(m.cost)
    for i,weight in deviation:objective[i]=1000*weight
    first=m.solve(objective,seconds,nodes);values=m.exact_incumbent(first)
    meta={'solver_status':int(first.status),'message':str(first.message),'variables':len(m.names),'constraints':len(m.rows),
        'mip_nodes':int(getattr(first,'mip_node_count',0) or 0),'mip_gap':float(first.mip_gap) if getattr(first,'mip_gap',None) is not None else None,
        'domain':'Finite realistic option domain; requested time, conservative warmup reservations and no generated exception. Not proof over all possible coaching prescriptions.',
        'objective_weights':QUALITY,'target_deviation_cost_per_tenth':1000,'target_deviation_priority_weight':2,
        'objective_order':'Hard unchanged coverage/ceilings first; weighted target distance then heuristic quality. Weighted trade-offs, not lexicographic optimality or physiological scores.',
        'source':'OFFLINE SciPy/HiGHS; no model or production integration'}
    result={'accepted':False,'solver_called':True,'metrics':meta,'budget':deepcopy(context['workload_budget']),'catalogue_audit':catalogue_audit(context)}
    if values is None:
        phase=context['workload_budget']['phase']
        result['status']=('exception_required' if phase in ('calibration','recovery') else 'infeasible_under_model') if first.status==2 else 'search_exhausted'
        result['exception_status']='No target was reduced or exception invented. Review current phase/equipment/time evidence using unchanged exception contracts.'
        meta['runtime_seconds']=time.perf_counter()-started;return result
    meta['target_objective']=sum(weight*values[i] for i,weight in deviation)
    meta['target_optimality_proven']=meta['target_objective']==0
    meta['weighted_objective_optimality_proven']=first.status==0
    raw,warmups=construct(context,entries,choices,values);roadmap=make_roadmap(context)
    result.update(raw=raw,roadmap=roadmap,warmup_plan=warmups,semantic_criteria=criteria(context),status='validation_failed')
    try:
        module.validate_roadmap(request,goal,context,roadmap)
        block=materialise(raw,request,roadmap,context)
        module.validate_block(request,roadmap,context,block)
    except (ValueError,TypeError,KeyError) as error:
        result['independent_failure']={'type':type(error).__name__,'message':str(error)}
    else:
        result.update(status='feasible_found',block=block,independent_deterministic_validation='passed',
            qualitative_critique='not performed; required before any acceptance',contract_token=frozen_contract(block,roadmap),
            actual_minutes={s['day_name']:session_seconds(s)/60 for s in block['weeks'][0]['workouts']})
    meta['runtime_seconds']=time.perf_counter()-started
    result['programme_sha256']=hashlib.sha256(json.dumps(raw,sort_keys=True).encode()).hexdigest()
    return result
