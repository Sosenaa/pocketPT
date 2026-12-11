"""Strict deterministic v3 choices -> unchanged C2 strategy-v2 adapter."""
from copy import deepcopy
from .wire import schema,parse
from experiments.stage6c2.strategy import validate
from experiments.stage6d.contracts import SandboxError,fingerprint

def compile_strategy(domain,raw_response):
    domain.verify();wire=parse(raw_response,schema(domain));raw={k:deepcopy(v) for k,v in domain.base.items() if k not in ('focus','authority')};raw['exercise_rankings']={};raw['preferred_families']=deepcopy(wire['preferred_families']);raw['single_sessions']={};decisions=[]
    if len(raw['preferred_families'])!=len(set(raw['preferred_families'])):raise SandboxError('invalid_strategy_v3','Duplicate preferred movement family.')
    if len(wire['weekly_rationale'].strip())<10:raise SandboxError('invalid_strategy_v3','Explicit weekly reasoning required; no quality claim implied.')
    for day,choice in wire['sessions'].items():
        if len(choice['rationale'].strip())<10:raise SandboxError('invalid_strategy_v3','Session rationale must be explicit.')
        if 'special_option_id' in choice:
            item=deepcopy(domain.special[day][choice['special_option_id']]);raw['single_sessions'][day]=item;purpose='calibration'
            decisions.append({'day':day,'selected_option':choice['special_option_id'],'resolved_by_python':item})
        else:purpose=choice['purpose'];decisions.append({'day':day,'selected_purpose':purpose})
        raw['session_purposes'][day]=[purpose]
    if len(wire['preference_rationale'].strip())<10:raise SandboxError('invalid_strategy_v3','Explicit preference reasoning required; no forced preferences.')
    for row in wire['exercise_preferences']:
        option=domain.exercise_options[row['option_id']];key=option['exercise_key']
        if key in raw['exercise_rankings']:raise SandboxError('invalid_strategy_v3','Duplicate/contradictory exercise preference.')
        raw['exercise_rankings'][key]=row['rank'];decisions.append({'exercise_option_id':row['option_id'],'resolved_by_python':deepcopy(option),'selected_rank':row['rank']})
    requests=wire.get('review_requests',[]);categories=[v['category'] for v in requests]
    if len(categories)!=len(set(categories)) or any(len(v['rationale'].strip())<10 for v in requests):raise SandboxError('invalid_strategy_v3','Duplicate/empty strategic review request.')
    raw['exception_review_requests']=categories
    # All independently owned fields come from the same original C2 defaults.
    try:normalized=validate(raw,domain.context,domain.entries)
    except (ValueError,TypeError,KeyError) as e:raise SandboxError('invalid_compiled_strategy',str(e)) from e
    for field in ('priority_muscles','maintenance_muscles','objective','recovery','phase_objective','calibration_requirements'):
        if normalized[field]!=domain.base[field]:raise SandboxError('authority_changed','Compiler changed independent '+field)
    domain.verify()
    return {'version':'hypertrophy.strategy.compiled.v3','domain_sha256':domain.hash,'input_sha256':fingerprint(domain.input),'original_response':deepcopy(raw_response),'validated_ai_choices':wire,'authoritative_facts':deepcopy(domain.facts),'raw_strategy_v2':raw,'normalized_strategy_v2':normalized,'compilation_trace':decisions,'ai_rationale_trust':'Unverified coaching explanation, never athlete evidence or policy authority.','publication':None,'accepted':False}
