"""Read-only comprehensive facts. Never designs replacements or invokes a solver."""
from copy import deepcopy
from .contracts import parse,schema,tool_schema
from experiments.stage7c1.independent import assess as original_assess
from experiments.stage6d.contracts import fingerprint,canonical
from scripts.stage7c3_review import calculate
import re

def argument_failure(a,arguments,error):
    """Locate the precise value/bound even when dispatch must terminate."""
    from experiments.stage7c1.independent import unpack
    try:v=unpack(arguments)
    except ValueError:return {'code':'invalid_json','location':'/','actual':str(error),'permitted':'Finite duplicate-free JSON object.'}
    message=str(error);path=message.rsplit(' at ',1)[-1] if ' at ' in message else '$'
    parts=path[2:].split('/') if path.startswith('$/') else re.findall(r'[^.\[\]]+',path[2:]) if path.startswith('$.') else []
    t=tool_schema(a)['parameters'];actual=v
    try:
        for p in parts:
            if isinstance(actual,list):actual=actual[int(p)];t=t['items']
            else:actual=actual[p];t=t['properties'][p]
        allowed={k:x for k,x in t.items() if k in ('type','enum','minLength','maxLength','minimum','maximum')}
        if isinstance(actual,(list,dict)):actual={'type':type(actual).__name__,'size':len(actual)};allowed.update(required=t.get('required'),additionalProperties=t.get('additionalProperties'))
        return {'code':'tool_arguments','location':'/'+('/'.join(parts)),'actual':actual,'permitted':allowed,'message':message}
    except (KeyError,IndexError,TypeError,ValueError):return {'code':'tool_arguments','location':'/draft','actual':message,'permitted':'Closed corrected prescription contract.'}

def check_programme_draft(a,arguments):
    a.verify()
    try:draft=parse(arguments,tool_schema(a)['parameters'])['draft']
    except (ValueError,KeyError,TypeError) as e:
        return {'status':'invalid_tool_arguments','authority':a.token,'accepted':False,'diagnostics':[argument_failure(a,arguments,e)]}
    if not a.screen['diagnostic_draft_permitted']:
        return {'status':'screening_review_required','authority':a.token,'accepted':False,'diagnostics':[{'code':'reported_restrictions','location':'/screening','actual':a.screen['status'],'permitted':'Caller review/clarification before proposing training.'}]}
    frozen=original_assess(a.base,draft)
    if frozen['status']=='scope_stopping_failure':raise ValueError('Authority integrity failure; no tool continuation.')
    measured=calculate(a.base,draft,frozen)
    facts=[]
    def add(code,loc,actual,permitted,kind='mandatory'):
        facts.append({'code':code,'location':loc,'actual':actual,'permitted':permitted,'kind':kind})
    for d in frozen['diagnostics']:
        add(d['code'],d['location'],__import__('json').loads(d['actual_json']),__import__('json').loads(d['permitted_json']),d['category'])
    summary={'nonprogramme':not measured['performed']}
    if measured['performed']:
        b=a.base;budget=b.context['workload_budget']['groups'];cap=b.data['reference']['cap'];n=measured['working_sets']
        summary={'weekly_working_sets':n,'reference_cap':cap,'remaining_reference_allowance':cap-n,
                 'groups':measured['groups'],'regions':measured['contextual_findings']['regional'],
                 'muscles':measured['regional_and_muscle_audit']['weeks'][0]['muscles'],
                 'sessions':measured['sessions'],'preparation':measured['preparation']}
        if n>cap:add('reference_cap','/weekly_working_sets',n,{'maximum':cap})
        for group,spec in budget.items():
            v=measured['groups'][group]
            if v['equivalent_sets']+.5<spec['target_sets'] or v['equivalent_sets']>spec['max_sets']:add('workload:'+group,'/groups/'+group,v['equivalent_sets'],{'minimum':spec['target_sets']-.5,'maximum':spec['max_sets']})
            if spec['priority'] and (v['direct_sets']==0 or v['frequency']<min(2,len(b.p['committed_days']))):add('priority:'+group,'/groups/'+group,{'direct_sets':v['direct_sets'],'direct_days':v['frequency']},{'direct_sets_minimum':1,'direct_days_minimum':min(2,len(b.p['committed_days']))})
        for day,r in measured['sessions'].items():
            if r['actual_minutes']>r['hard_minutes']:add('hard_duration','/sessions/'+day,r['actual_minutes']*60,{'hard_seconds':r['hard_minutes']*60})
        for q in measured['contextual_findings']['issues']:
            add(q['id'],'/quality/'+q['id'],{k:v for k,v in q.items() if k not in ('id','reason')},q['reason'],'contextual_material_concern')
    # Exact duplicate diagnostics are redundant, but distinct reached and
    # supplemental facts remain identifiable. No favourable summary waives them.
    unique={fingerprint(d):d for d in facts}
    result={'version':'stage7c4.diagnostic.1','status':'checked','authority':a.token,
            'draft_sha256':fingerprint(draft),'independent_status':frozen['status'],
            'screening':a.screen,'summary':summary,'diagnostics':list(unique.values()),
            'accepted':False,'publication':None,'tool_calls':1,
            'meaning':'Read-only current draft diagnostics. Correct your own prescription. No replacement programme, exception, activation or authoritative athlete update is supplied.'}
    if len(canonical(result).encode())>262144:raise ValueError('Tool result exceeds reviewed bound; no truncation or further request.')
    return result

def final_assessment(a,response):
    from experiments.stage7c1.independent import unpack
    a.verify();value=unpack(response)
    if isinstance(value,dict) and (value.get('authority_fingerprint')!=a.base.token or value.get('catalogue_fingerprint')!=fingerprint(a.base.data['catalogue_contract'])):raise ValueError('Final authority/catalogue identity mismatch.')
    try:wire=parse(value,schema(a))
    except ValueError as e:return {'status':'prescription_rejected','diagnostics':[{'code':'corrected_text_or_wire_contract','reason':str(e)}],
                                  'raw_response':deepcopy(value),'accepted':False,'publication':None,'individual_review':'pending','screening':a.screen}
    checked=original_assess(a.base,wire)
    # Fresh full independent validation always, even after a favourable check.
    return {'wire':wire,'frozen_independent':checked,'screening':deepcopy(a.screen),
            'status':checked['status'],'alpha_screening_passed':a.screen['private_alpha_screening_passed'],
            'individual_review':'pending','accepted':False,'publication':None,
            'diagnostic_draft_only':not a.screen['private_alpha_screening_passed']}
