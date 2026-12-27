"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""
from copy import deepcopy
from decimal import Decimal
from math import ceil
from types import FunctionType,SimpleNamespace
from .wire import obj,array,enum,text,fingerprint,parse
from .materialise import raw_from_wire
from exercise_catalogue import BY_KEY
from training_audit import MUSCLES
from resistance_policy import count_groups
from resistance_structure import session_seconds
calculations=SimpleNamespace(count_groups=count_groups,session_seconds=session_seconds)
VERSION='hypertrophy-simplified-experimental-8.1'
NAME='check_programme_draft'

def schema(a):
    a.verify();entries=a.base.data['matched_catalogue']
    target=obj({'repeat':{'type':'integer','minimum':1,'maximum':30},'reps_min':{'type':'integer','minimum':1,'maximum':100},
        'reps_max':{'type':'integer','minimum':1,'maximum':100},'rest_seconds':{'type':'integer','minimum':0,'maximum':3600},'rir':{'type':'integer','minimum':0,'maximum':10}})
    exercise=obj({'exercise_key':enum([e['key'] for e in entries]),'role':enum(['primary_compound','secondary_compound','isolation','accessory']),
        'reason':{**text(1000),'minLength':1},'working':array(target,30)})
    return obj({'version':enum(['stage8.prescription.1']),'authority_fingerprint':enum([a.token]),'catalogue_fingerprint':enum([fingerprint(a.base.data['catalogue_contract'])]),
        'decision':enum(['programme','needs_information','no_suitable_programme']),'assessment':{**text(3000),'minLength':1},'questions':array(text(500),3),
        'sessions':obj({d:obj({'purpose':enum(a.base.data['purposes'][d]),'reason':{**text(120),'minLength':1},'exercises':array(exercise,15)}) for d in a.times})})

def tool(a):return {'type':'function','name':NAME,'strict':True,'description':'Calculate your complete draft independently: workload, preparation, duration, mandatory safeguards and coaching observations. Read-only; no replacement prescription or acceptance.',
    'parameters':obj({'draft':schema(a)})}

def project(a,w,units=None,*,repeat_plan=None):
    """Disclosed mechanical projection only; preserve every AI working choice/order."""
    raw,prep,calibration=raw_from_wire(a.base,w,units,repeat_plan=repeat_plan);sessions=[]
    for day,s in raw['workouts'].items():
        exercises=[]
        for e in s['exercises']:
            targets=[{k:v for k,v in t.items() if k!='rir'}|{'seconds':None,'distance_m':None} for t in e.get('accepted_targets',e['sets'])]
            exercises.append({'exercise_key':e['exercise_key'],'name':BY_KEY[e['exercise_key']]['name'],'kind':'resistance','role':e['role'],
                'selection_reason':e['selection_reason'],'instructions':e['selection_reason'],'load_reference':e['load_reference'],'optional':e.get('optional',False),'targets':targets,
                'typed_prescription':{'schema':'resistance.sets','version':1,'sets':deepcopy(e['sets'])}})
        sessions.append({'day_name':day,'focus':s['focus'],'optional':False,'session_type':'training' if exercises else 'rest','exercises':exercises})
        seconds=calculations.session_seconds(sessions[-1])
        sessions[-1].update(duration_seconds=seconds,duration_minutes=seconds/60)
        if exercises and 'preferred_minutes' in a.times[day]:
            sessions[-1]['preferred_duration_minutes']=a.times[day]['preferred_minutes']
        elif not exercises and not getattr(a,'initial_contract',False):
            sessions[-1]['preferred_duration_minutes']=0
    block={'decision':'programme','plan_name':'Stage8 research week','assessment':w['assessment'],'questions':[],
        'weeks':[{'week':1,'intent':a.base.data['roadmap']['phases'][0]['purpose'],'workouts':sessions}]}
    return block,prep,calibration

def validate_structural(a,block):
    """Private validation view: exact estimates retained, no second tolerance.

    The unchanged legacy code requires whole labelled minutes. Round UP only in
    this disclosed structural view; final timing uses exact seconds/authority.
    Bind its timing callback privately, never mutate a shared module or context.
    """
    from training_coach import validate_programme
    context=deepcopy(a.base.context);limits={d:ceil(Decimal(t['maximum_seconds'])/60) for d,t in a.times.items()}
    context['profile']={**context['profile'],'session_minutes':max(limits.values()),'weekly_minutes':sum(limits.values())}
    context.update(session_time_limits=limits,_block_horizon_weeks=1)
    view=deepcopy(block)
    for s in view['weeks'][0]['workouts']:s['duration_minutes']=ceil(Decimal(s['duration_seconds'])/60)
    def already_bounded(planned,available,allocated=None):return min(v for v in (planned,available,allocated) if v is not None)
    namespace={**validate_programme.__globals__,'estimated_limit_minutes':already_bounded}
    private=FunctionType(validate_programme.__code__,namespace,validate_programme.__name__,validate_programme.__defaults__,validate_programme.__closure__)
    private(view,context)
    return {'version':'stage81.duration-integration.1','exact_seconds_authoritative':True,'structural_minutes_rounded_up_only':True,
        'validation_only_day_ceilings':limits,'extra_tolerance_in_structural_validator':False,
        'original_athlete_context_modified':False,'shared_code_and_globals_modified':False}

def assess(a,response,units=None,*,repeat_plan=None):
    a.verify();base={'policy':VERSION,'authority':a.token,'accepted':False,'publication':None,'private_alpha_eligible':False,'screening':a.screen,'mandatory_failures':[],'coaching_observations':[]}
    try:w=parse(response,schema(a))
    except (ValueError,TypeError,KeyError) as e:return {**base,'status':'invalid_arguments_or_prescription','mandatory_failures':[{'id':'data_or_identity','message':str(e)}]}
    base.update(wire=w,draft_sha256=fingerprint(w))
    failures=base['mandatory_failures'];observations=base['coaching_observations']
    def fail(code,actual,permitted,location):failures.append({'id':code,'actual':actual,'permitted':permitted,'location':location})
    if not a.screen['diagnostic_draft_permitted']:fail('screening_restrictions',a.screen['status'],'Caller review before prescribing','/screening')
    if w['decision']!='programme':
        if any(s['exercises'] for s in w['sessions'].values()) or (w['decision']=='needs_information' and not w['questions']):fail('conflicting_decision',w['decision'],'No workouts; focused questions when needs_information','/decision')
        return {**base,'status':'mandatory_rejection' if failures else 'clarification_required' if w['decision']=='needs_information' else 'no_suitable_programme','ai_assertion_not_infeasibility_proof':True}
    if w['questions']:fail('questions_with_programme',w['questions'],[],'/questions')
    entries={e['key']:e for e in a.base.data['matched_catalogue']}
    for day,s in w['sessions'].items():
        if not s['exercises']:fail('missing_committed_day',0,'Nonempty committed session','/sessions/'+day)
        seen=set()
        for i,e in enumerate(s['exercises']):
            location=f'/sessions/{day}/exercises/{i}';key=e['exercise_key']
            if key in seen:fail('duplicate_identity',key,'Unique identity within session',location)
            seen.add(key)
            if e['role'] not in entries[key]['role_options']:fail('catalogue_role',e['role'],entries[key]['role_options'],location)
            if not e['working'] or sum(t['repeat'] for t in e['working'])>30:fail('representation_sets',e['working'],'1..30total repeated sets/exercise',location)
            for t in e['working']:
                if t['reps_min']>t['reps_max']:fail('rep_range',t,'min<=max',location)
    if failures:return {**base,'status':'mandatory_rejection'}
    block,prep,calibration=project(a,w,units,repeat_plan=repeat_plan);sessions=block['weeks'][0]['workouts']
    # Existing structural/numerical validator is reused unchanged. No target or
    # quality validator is falsely called/presented as passed under the new policy.
    structural=None
    try:structural=validate_structural(a,block)
    except ValueError as e:fail('existing_structural_validator',str(e),'Unchanged supported data and applicable timing safeguards','/programme')
    groups=calculations.count_groups(sessions)
    muscles={m:{'direct_sets':0,'supporting_sets':0,'equivalent_sets':0} for m in MUSCLES};details={};total=0
    for s in sessions:
        if not s['exercises']:continue
        day=s['day_name'];seconds=calculations.session_seconds(s)
        if Decimal(seconds)>Decimal(a.times[day]['maximum_seconds']):fail('maximum_duration',seconds,a.times[day]['maximum_seconds'],'/sessions/'+day)
        day_sets=0
        for e in s['exercises']:
            n=sum(t['repeat'] for t in e['targets'] if t['set_type']=='working');day_sets+=n
            meta=BY_KEY[e['exercise_key']]
            for m in meta['primary']:muscles[m]['direct_sets']+=n
            for m in meta['supporting']:muscles[m]['supporting_sets']+=n
        total+=day_sets
        details[day]={'calculated_seconds':seconds,'preferred_minutes':a.times[day]['preferred_minutes'],'maximum_seconds':a.times[day]['maximum_seconds'],
            'working_sets':day_sets,'exercise_order':[e['exercise_key'] for e in s['exercises']],
            'working_sets_per_exercise':[sum(t['repeat'] for t in e['targets'] if t['set_type']=='working') for e in s['exercises']],
            'demand_labels':[{k:entries[e['exercise_key']].get(k) for k in ('key','lumbar_demand','systemic_demand')} for e in s['exercises']]}
        observations.append({'id':'productive_time:'+day,'kind':'contextual_review_only','actual_seconds':seconds,'target_seconds':a.times[day]['preferred_minutes']*60,
            'question':'Consider productive, recoverable work and adequate rest; explain substantially shorter sessions. Calibration/recovery/unknown tolerance can justify less. No minimum duration or reward for extra sets.'})
    for g,r in groups.items():
        if r['equivalent_sets']>a.safeguards['group_maxima'][g]:fail('existing_group_ceiling:'+g,r['equivalent_sets'],a.safeguards['group_maxima'][g],'/workload/'+g)
    for m,r in muscles.items():
        r['equivalent_sets']=r['direct_sets']+.5*r['supporting_sets']
        if r['direct_sets']>a.safeguards['direct_muscle_maxima'][m]:fail('existing_direct_ceiling:'+m,r['direct_sets'],a.safeguards['direct_muscle_maxima'][m],'/muscles/'+m)
    from resistance_policy import GROUPS
    focus=a.base.p['domain'].base['focus']
    priorities=set(focus['regions']) if focus['regions'] else {m for g in focus['groups'] for m in GROUPS[g]}
    for m in sorted(priorities):
        if muscles[m]['direct_sets']==0:observations.append({'id':'priority_neglect:'+m,'kind':'material_coaching_concern','actual_direct_sets':0,'message':'Confirmed priority has no direct exposure; indirect credits cannot establish meaningful attention. Individual review required; no automatic acceptance.'})
    observations.append({'id':'whole_week_review','kind':'contextual_review_only','message':'Review regional balance, complementary versus redundant exercises, concentration, actual sequencing, local/systemic demand, beginner effort, practical setup and recoverability. No universal redundancy or fatigue score; missing recovery is unknown.'})
    return {**base,'status':'mandatory_rejection' if failures else 'valid_awaiting_qualitative_review','block':block,'preparation':prep,'calibration':calibration,'structural_duration_integration':structural,
        'measurements':{'weekly_working_sets':total,'artificial_total_cap':None,'groups':groups,'muscles':muscles,'sessions':details},
        'shared_old_quality_validator_executed':False,'meaning':'Separate experimental policy. Numerical representation/ceilings preserved; historical precise minima/tuple/dose/reference rules not claimed passed. No physiological or professional validation.'}

def check_programme_draft(a,args):
    value=parse(args,tool(a)['parameters']);return assess(a,value['draft'])
