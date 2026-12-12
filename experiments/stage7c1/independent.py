"""Versioned actual-order assessment; shared validators remain unchanged."""
from copy import deepcopy
import json,re
from experiments.stage6d.contracts import fingerprint,canonical
from experiments.stage6c import optimizer as base
from experiments.stage6c2.strategy import validate as strategy_validate
from experiments.stage7b2.materialisation import interpreter
from experiments.stage7b2 import policy,catalogue
from .prescription import decode,raw_from_wire,schema

def issue(code,location,actual,permitted,category,reason):
    return {'code':code,'location':location,'actual_json':canonical(actual),'permitted_json':canonical(permitted),
        'category':category,'reason':reason,'actionable':True}
def unpack(raw):
    if not isinstance(raw,str):return deepcopy(raw)
    def pairs(rows):
        d={}
        for k,v in rows:
            if k in d:raise ValueError('Duplicate JSON key.')
            d[k]=v
        return d
    def invalid(_):raise ValueError('Nonfinite JSON.')
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=invalid)

def assess(authority,response):
    authority.verify();d=authority.data;ctx=authority.context
    result={'contract':'stage7c1.actual-order-validation.1','raw_response':deepcopy(response),'authority_fingerprint':authority.token,
        'accepted':False,'publication':None,'professional_review':None,'paid_calls':0,'diagnostics':[]}
    try:value=unpack(response)
    except (ValueError,TypeError) as e:return {**result,'status':'scope_stopping_failure','failure_kind':'malformed_or_ambiguous_json','failure':str(e)}
    if isinstance(value,dict) and (value.get('authority_fingerprint')!=authority.token or value.get('catalogue_fingerprint')!=fingerprint(d['catalogue_contract'])):
        return {**result,'status':'scope_stopping_failure','failure_kind':'integrity','failure':'Wrong caller-owned authority/catalogue identity.'}
    result['initial_response_fingerprint']=fingerprint(value)
    try:wire=decode(authority,value)
    except ValueError as e:
        # Extract actual schema path/allowed value where the retained checker provides it.
        path=re.search(r' at (\$[^ ]*)',str(e));parts=re.findall(r'[^.\[\]]+',path.group(1)[2:]) if path else []
        actual=value;allowed=schema(authority)
        try:
            for part in parts:
                if isinstance(actual,list):actual=actual[int(part)];allowed=allowed['items']
                else:actual=actual[part];allowed=allowed['properties'][part]
        except (KeyError,TypeError,ValueError,IndexError):actual=value;allowed={'contract':'closed prescription schema'}
        return {**result,'status':'prescription_rejected','diagnostics':[issue('wire_contract','/'+('/'.join(parts)),actual,allowed,'mandatory_data_integrity',str(e))]}
    result['wire']=wire
    if len(wire['assessment'].strip())<20:return {**result,'status':'prescription_rejected','diagnostics':[issue('assessment','/assessment',wire['assessment'],'At least twenty meaningful characters','data_contract','Explicit assessment required.') ]}
    if wire['decision']!='programme':
        if any(s['exercises'] for s in wire['sessions'].values()) or (wire['decision']=='needs_information' and not wire['questions']):
            return {**result,'status':'prescription_rejected','diagnostics':[issue('nonprogramme','/sessions',wire['sessions'],'No prescription; focused questions for clarification','data_contract','Conflicting nonprogramme outcome.')]}
        return {**result,'status':'clarification_required' if wire['decision']=='needs_information' else 'no_suitable_programme',
            'ai_assertion_not_proof_of_infeasibility':True,'provider_requests':0}
    if wire['questions']:return {**result,'status':'prescription_rejected','diagnostics':[issue('questions','/questions',wire['questions'],[],'data_contract','Clarification and prescription are distinct outcomes.')]}
    diagnostics=[];by_key={e['key']:e for e in d['matched_catalogue']}
    for day,s in wire['sessions'].items():
        if not s['exercises']:diagnostics.append(issue('committed_day','/sessions/'+day,0,'A nonempty committed session','mandatory_availability','Do not omit a committed day.'))
        seen=set()
        for i,e in enumerate(s['exercises']):
            loc='/sessions/'+day+'/exercises/'+str(i);meta=by_key[e['exercise_key']]
            if e['exercise_key'] in seen:diagnostics.append(issue('duplicate_exercise',loc,e['exercise_key'],'Unique identity within session','mandatory_accounting','Do not duplicate exercise accounting.'))
            seen.add(e['exercise_key'])
            if e['role'] not in meta['role_options']:diagnostics.append(issue('role',loc+'/role',e['role'],meta['role_options'],'mandatory_catalogue','Role conflicts with expected-version semantics.'))
            if len(e['reason'].strip())<20 or not e['working']:diagnostics.append(issue('working_contract',loc,e,'Explicit reason and nonempty working groups','data_contract','Provide an actual working prescription.'))
            for j,t in enumerate(e['working']):
                actual=(t['reps_min'],t['reps_max'],t['rest_seconds'],t['rir'])
                if actual not in [tuple(x) for x in d['options'][e['exercise_key']]]:diagnostics.append(issue('matched_option',loc+'/working/'+str(j),actual,d['options'][e['exercise_key']],'matched_domain','Use the same numerical option domain as Architecture A.'))
            n=sum(t['repeat'] for t in e['working']);upper=d['dose_envelopes'][e['exercise_key']]['routine_upper']
            if n>upper:diagnostics.append(issue('matched_dose',loc+'/working',n,{'maximum':upper},'matched_domain_contextual_policy','Same retained dose envelope as A; not a biological maximum.'))
    if diagnostics:return {**result,'status':'prescription_rejected','diagnostics':diagnostics}
    raw,prep,calibration=raw_from_wire(authority,wire)
    result.update(raw=raw,preparation=prep,calibration=calibration,prescription_fingerprint=fingerprint(wire),raw_fingerprint=fingerprint(raw))
    original=interpreter(ctx,d['catalogue_version'],d['catalogue_contract']);request=base.Request('hypertrophy',ctx)
    try:
        module=base.default_registry().resolve('hypertrophy')
        module.validate_roadmap(request,{'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}},ctx,d['roadmap'])
        block=original.materialise(raw,request,d['roadmap'],ctx)
        result['block']=block
        for session in block['weeks'][0]['workouts']:
            day=session['day_name'];seconds=base.session_seconds(session)
            if day in d['hard_time'] and seconds>d['hard_time'][day]['hard_seconds']:
                diagnostics.append(issue('hard_duration','/sessions/'+day,seconds,{'hard_seconds':d['hard_time'][day]['hard_seconds']},'mandatory_availability','Actual order, preparation, working sets, rest and transitions exceed hard availability.'))
        groups=base.count_groups(block['weeks'][0]['workouts']);result['workload']=groups
        for group,spec in ctx['workload_budget']['groups'].items():
            actual=groups[group]['equivalent_sets']
            if actual+.5<spec['target_sets'] or actual>spec['max_sets']:
                diagnostics.append(issue('workload:'+group,'/workload/'+group,actual,{'target':spec['target_sets'],'minimum_with_existing_half_set_tolerance':spec['target_sets']-.5,'maximum':spec['max_sets']},'mandatory_workload','Preserve the existing independent target/ceiling contract.'))
        count=sum(t['repeat'] for s in raw['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working')
        if d['reference']['cap'] is not None and count>d['reference']['cap']:diagnostics.append(issue('reference_cap','/working_sets',count,{'maximum':d['reference']['cap']},'comparative_reference','Existing v2 minimum valid before cap; not an athlete physiological requirement.'))
        result.update(working_sets=count,actual_minutes={s['day_name']:base.session_seconds(s)/60 for s in block['weeks'][0]['workouts']})
        # Strongest shared checks still execute unchanged; retain their exact outcome.
        try:original.validate(request,d['roadmap'],ctx,block);result['shared_strict_pass']=True
        except original.validate.__globals__['PrescriptionIssues'] as e:
            result['shared_strict_pass']=False;result['shared_strict_rejection']=str(e)
            for x in e.issues:
                contextual=x['id'].startswith(('fatigue:','adjacent:'))
                diagnostics.append(issue(x['id'],'/quality/'+x['id'],x.get('proposed_sets'),x.get('reference_sets'),
                    'contextual_material_concern' if contextual else 'mandatory_workload_priority',x['message']))
        audit,quality=original.quality_issues(block,ctx);result['audit']=audit
        strategy={k:deepcopy(v) for k,v in authority.p['domain'].base.items() if k not in ('focus','authority')}
        strategy['session_purposes']={day:[s['purpose']] for day,s in wire['sessions'].items()}
        strategy=strategy_validate(strategy,ctx,catalogue.candidates(ctx,d['catalogue_version']))
        findings=policy.findings(raw,block,ctx,strategy,d['matched_catalogue'],{day:s['purpose'] for day,s in wire['sessions'].items()},d['hard_time'])
        result['contextual_findings']=findings
        for x in findings['issues']:diagnostics.append(issue(x['id'],'/quality/'+x['id'],x.get('actual',x.get('working_sets')),x.get('routine_upper',x.get('review_limit')),'contextual_material_concern',x['reason']))
        result.update(block_fingerprint=fingerprint(block),roadmap=deepcopy(d['roadmap']),diagnostics=diagnostics)
    except ValueError as e:
        diagnostics.append(issue('shared_validation','/programme',None,None,'mandatory_shared_validation',str(e)))
        return {**result,'status':'prescription_rejected','diagnostics':diagnostics}
    mandatory=[x for x in diagnostics if x['category']!='contextual_material_concern']
    return {**result,'status':'prescription_rejected' if mandatory else 'valid_unresolved_qualitative_concerns' if diagnostics else 'valid_pending_qualitative_review',
        'mandatory_pass':not mandatory,'professional_validation':'pending','diagnostics':diagnostics}

def verify_artifact(authority,response,artifact):
    checked=assess(authority,response)
    for key in ('raw','block','preparation','prescription_fingerprint','block_fingerprint'):
        if artifact.get(key)!=checked.get(key):raise ValueError('Materialised programme/order/preparation identity changed: '+key)
    return checked
