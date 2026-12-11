"""Explicit caller-owned day commitments, not a new scheduling/workload policy."""
from copy import deepcopy
from experiments.stage6d.contracts import SandboxError,fingerprint
from experiments.stage6e1.domain import Domain
from experiments.stage6e1.compiler import compile_strategy
from experiments.stage6e1.bridge import construct

WEEK=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')

def plan(input_context,contract):
    if input_context.get('previous_programme'):
        from training_review_policy import hold_without_evidence,constraints_changed
        if hold_without_evidence(input_context) or not input_context.get('_new_programme_requested') and not constraints_changed(input_context):raise SandboxError('existing_programme_maintained','Hold existing prescription; missing logs alone never justify a provider call.')
    fields={'version','available_days','requested_sessions','mandatory_days','optional_days','selected_days','source'}
    if not isinstance(contract,dict) or set(contract)!=fields or contract['version']!=1 or type(contract['version']) is not int:raise SandboxError('schedule_invalid','Closed day commitment v1 required.')
    c=deepcopy(contract)
    for k in ('available_days','mandatory_days','optional_days','selected_days'):
        v=c[k]
        if not isinstance(v,list) or any(d not in WEEK for d in v) or len(v)!=len(set(v)):raise SandboxError('schedule_invalid','Actual unique weekday identities required: '+k)
    available=set(c['available_days']);selected=set(c['selected_days']);mandatory=set(c['mandatory_days']);optional=set(c['optional_days'])
    n=c['requested_sessions']
    if type(n) is not int or not 1<=n<=len(available) or mandatory&optional or mandatory|optional!=available:raise SandboxError('schedule_conflict','Contradictory frequency or mandatory/optional partition.')
    if not isinstance(c['source'],str) or len(c['source'].strip())<10:raise SandboxError('schedule_invalid','Explicit independent source for scheduling intentions required.')
    if list(input_context['profile']['available_days'])!=c['available_days']:raise SandboxError('schedule_conflict','Do not relabel saved availability.')
    if not selected and len(available)!=n:raise SandboxError('schedule_clarification_required','Select the requested subset explicitly outside V3; no invented selection.')
    if len(selected)!=n or not mandatory<=selected or not selected<=available:raise SandboxError('schedule_conflict','Selected days must match requested frequency and include mandatory days.')
    # Ephemeral request projection, never a saved-profile/history mutation. Shared
    # policy derives constraints normally from the explicitly selected schedule.
    projected=deepcopy(input_context);days=[d for d in c['available_days'] if d in selected]
    projected['profile']['available_days']=days
    projected['profile']['weekly_minutes']=len(days)*projected['profile']['session_minutes']
    for key in ('session_time_limits','_experimental_availability'):
        if key in projected:projected[key]={d:v for d,v in projected[key].items() if d in selected}
    d=Domain(projected)
    return {'version':1,'source_input_sha256':fingerprint(input_context),'original_input':deepcopy(input_context),'contract':c,'projected_input':projected,'projection_sha256':fingerprint(projected),'committed_days':days,'selected_rest_days':[d for d in c['available_days'] if d not in selected],'outside_availability_rest_days':[d for d in WEEK if d not in available],'domain':d}

def frozen_contract(context):
    days=deepcopy(context['profile']['available_days'])
    return {'version':1,'available_days':days,'requested_sessions':len(days),'mandatory_days':days,'optional_days':[],'selected_days':days,'source':'Explicit synthetic evaluation protocol: one requested session on each named frozen training day; not inferred real-user intent.'}

def compile_for_plan(p,response):
    result=compile_strategy(p['domain'],response)
    return {'version':'stage6e2.scheduled-v3','schedule':deepcopy(p['contract']),'source_input_sha256':p['source_input_sha256'],'projection_sha256':p['projection_sha256'],'compiled':result,'accepted':False}

def construct_for_plan(p,compiled,*,constructor=None):
    expected=compile_for_plan(p,compiled['compiled']['original_response'])
    if fingerprint(compiled)!=fingerprint(expected):raise SandboxError('schedule_changed','Scheduled compilation changed after validation.')
    try:r=construct(p['projected_input'],compiled['compiled'],constructor=constructor)
    except SandboxError as e:
        if not hasattr(e,'retained_construction'):raise
        return {'status':'construction_conflict','conflict':{'kind':'committed_training_days','message':str(e),'details':e.bridge_details},'construction':e.retained_construction,'scheduled_compilation':compiled,'accepted':False,'ready_for_acceptance':False,'publication':None,'paid_calls':0}
    actual=[d for d,s in (r.get('construction') or {}).get('raw',{}).get('workouts',{}).items() if s.get('exercises')]
    if (r.get('construction') or {}).get('raw') and set(actual)!=set(p['committed_days']):return {'status':'construction_conflict','conflict':{'kind':'actual_session_days','actual':actual,'committed':p['committed_days']},'construction':r['construction'],'scheduled_compilation':compiled,'accepted':False,'ready_for_acceptance':False,'publication':None,'paid_calls':0}
    return {**r,'scheduled_compilation':compiled,'day_contract':'Every selected day is mandatory; absent/extra sessions conflict. Availability alone never obliges a session.'}
