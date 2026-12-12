"""Caller-owned version authority and independently reconstructed complete facts."""
from copy import deepcopy
from .evidence import ROOT
from experiments.stage6d.contracts import fingerprint,canonical,SandboxError
from experiments.stage6e2.schedule import plan,compile_for_plan
from experiments.stage7b2 import catalogue
from experiments.stage7b2.engine import assess,contextual_build
from experiments.stage7b.engine import named_model
from experiments.stage6c2.calibration import reuse,history
from experiments.stage6c2.strategy import availability
from experiments.stage6c import optimizer as base

def total(raw):return sum(t['repeat'] for s in raw['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working')

class Authority:
    """Trusted offline caller object, never constructed from reviewer output.

    Records are pinned at evaluation preparation. This is not an authentication
    API: a caller who can replace the authority has operator privileges.
    """
    def __init__(self,case_id,records,versions,caps,*,construction_allowed=False):
        if not records or set(records)!=set(versions) or set(records)!=set(caps):raise ValueError('Explicit candidate/version/cap authority required.')
        inputs=[fingerprint(r['input']) for r in records.values()]
        if len(set(inputs))!=1:raise ValueError('Same-athlete review requires identical inputs.')
        expected={}
        for label,r in records.items():
            c=r['candidate'];v=versions[label]
            if v not in catalogue.VERSIONS:raise ValueError('Unsupported trusted catalogue version.')
            p=plan(r['input'],r['compiled']['schedule']);ctx=p['domain'].context
            expected[label]={'catalogue_version':v,'context_sha256':fingerprint(ctx),'catalogue':catalogue.contract(ctx,v),
                'raw_sha256':fingerprint(c.get('raw')),'programme_sha256':fingerprint(c.get('block')),
                'roadmap_sha256':fingerprint(c.get('roadmap')),'compiled_sha256':fingerprint(r['compiled']),'cap':caps[label]}
        if type(construction_allowed) is not bool:raise ValueError('Explicit caller-owned construction authority required.')
        self.data={'case_id':case_id,'records':deepcopy(records),'expected':expected,'construction_allowed':construction_allowed};self.token=fingerprint(self.data)
    def verify(self):
        if fingerprint(self.data)!=self.token:raise ValueError('Trusted evaluation authority mutated.')
    def snapshot(self):self.verify();return deepcopy(self.data)

def unknowns(ctx):
    result={}
    for key,path in [('actuals',['recent_results']),('recovery',['checkins']),('limitations',['profile','limitations'])]:
        value=ctx
        for part in path:value=value.get(part) if isinstance(value,dict) else None
        if value in (None,[],{},''):result[key]={'status':'missing','context_path':path,'reason':'No relevant saved observation supplied.'}
    if ctx.get('recent_results') and not any(history(ctx,e['key'])['status']=='recent_exact' for e in catalogue.candidates(ctx,catalogue.LEGACY)):
        result['actuals']={'status':'incomplete_or_uncertain','context_path':['recent_results'],'reason':'Recorded rows do not provide a recent complete exact-variant baseline under the retained observation policy.'}
    return result

def rebuild(authority,records=None):
    authority.verify();s=authority.snapshot();records=deepcopy(s['records'] if records is None else records)
    if set(records)!=set(s['records']):raise ValueError('Candidate identity substitution.')
    facts={};models={};plans={};compilations={}
    for label,r in records.items():
        expected=s['expected'][label];c=r['candidate']
        if fingerprint(r['input'])!=fingerprint(s['records'][label]['input']):raise ValueError('Athlete context substitution.')
        for field,hashkey in [('raw','raw_sha256'),('block','programme_sha256'),('roadmap','roadmap_sha256')]:
            if fingerprint(c.get(field))!=expected[hashkey]:raise ValueError('Candidate '+field+' identity changed.')
        if fingerprint(r['compiled'])!=expected['compiled_sha256']:raise ValueError('Candidate compilation changed.')
        p=plan(r['input'],r['compiled']['schedule']);compiled=compile_for_plan(p,r['compiled']['compiled']['original_response']);ctx=p['domain'].context
        if fingerprint(compiled)!=expected['compiled_sha256'] or fingerprint(ctx)!=expected['context_sha256']:raise ValueError('Independent context/compilation mismatch.')
        version=expected['catalogue_version'];envelope=expected['catalogue']
        # A supplied contract must also be truthful; omitted historical contracts
        # receive the explicit caller-owned legacy interpretation, never inference.
        if c.get('catalogue_contract') is not None and c['catalogue_contract']!=envelope:raise ValueError('Forged or cross-version catalogue claim.')
        entries=catalogue.verify(ctx,version,envelope)
        strategy=compiled['compiled']['normalized_strategy_v2']
        if c.get('strategy')!=strategy:raise ValueError('Constructor strategy differs from independent V3 compilation.')
        judged=assess(c['raw'],ctx,strategy,c['purposes'],version,envelope,c['roadmap'],cap=expected['cap']) if c.get('raw') else {'status':'no_programme','independent_valid':False}
        if judged.get('block') and fingerprint(judged['block'])!=expected['programme_sha256']:raise ValueError('Materialised programme fingerprint mismatch.')
        block=judged.get('block');valid=judged.get('independent_valid') is True and judged['status']=='awaiting_qualitative_review'
        calibration=reuse(deepcopy(c['raw']),ctx) if c.get('raw') else []
        days={session['day_name']:[e['exercise_key'] for e in session['exercises']] for session in block['weeks'][0]['workouts']} if block else {}
        facts[label]={'catalogue_version':version,'context_sha256':fingerprint(ctx),'programme_fingerprint':expected['programme_sha256'],
            'eligible_for_favour':valid,'independent_status':judged['status'],'validation_failure':judged.get('failure'),
            'complete_programme':block,'raw_prescription':deepcopy(c.get('raw')),'roadmap':deepcopy(c.get('roadmap')),
            'eligible_metadata':entries,'workload':base.count_groups(block['weeks'][0]['workouts']) if block else {},
            'regional_ledger':judged.get('audit',{}).get('weeks',[]),'preparation':judged.get('preparation_verification',[]),
            'durations':judged.get('actual_minutes',{}),'quality_findings':judged.get('quality'),
            'calibration':calibration,'progression':block['strategy']['progression'] if block else {},'day_exercises':days,
            'volume_reference_cap':expected['cap'],'working_sets':total(c['raw']) if c.get('raw') else None,
            'physiological_outcomes':'not_established'}
        plans[label]=p;compilations[label]=compiled
        # Reconstruct mathematical identity, rather than trusting supplied flags.
        if r.get('historical_model'):
            from experiments.stage7b1.engine import build
            details=r['historical_model']
            m,choices,obj,*_=build(r['input'],compiled['compiled']['raw_strategy_v2'],details['kind'],details['cap'],details['reference'])
        else:
            search,_=catalogue.pool(ctx,strategy['focus'],version)
            m,choices,obj,_=contextual_build(ctx,search,strategy,version)
            if expected['cap'] is not None:m.add({v:1 for v,z,o,w in choices.values()},hi=expected['cap'])
        models[label]=named_model(m,obj)['sha256']
    first=next(iter(plans.values()));ctx=first['domain'].context
    athlete={'input':deepcopy(first['original_input']),'assessed_context':deepcopy(ctx),'constraints':{'budget':ctx['workload_budget'],
        'availability':availability(ctx),'committed_days':first['committed_days'],'schedule':first['contract']},'unknowns':unknowns(ctx),
        'history':{e['key']:history(ctx,e['key']) for e in catalogue.candidates(ctx,catalogue.LEGACY)}}
    payload={'version':'stage7c.review-facts.1','authority_fingerprint':authority.token,'case_id':s['case_id'],'athlete':athlete,'candidates':facts,
        'duplicate_programmes':{k:[q for q in facts if q!=k and fingerprint(facts[q]['raw_prescription'])==fingerprint(v['raw_prescription'])] for k,v in facts.items()},
        'equivalent_models':{k:[q for q in models if q!=k and models[q]==v] for k,v in models.items()},'mathematical_model_fingerprints':models,
        'professional_assessment':None,'accepted':False,'publication':None,'paid_calls':0}
    return {**payload,'fingerprint':fingerprint(payload)}

def reference(bundle,candidate,pointer):
    root=bundle['athlete'] if candidate=='ATHLETE' else bundle['candidates'][candidate]
    value=get(root,pointer)
    return {'candidate':candidate,'pointer':pointer,'value_json':canonical(value)}
def get(value,pointer):
    if not isinstance(pointer,str) or not pointer.startswith('/'):raise ValueError('Absolute JSON pointer required.')
    import re
    for part in pointer[1:].split('/'):
        if re.search(r'~(?![01])',part):raise ValueError('Malformed pointer escape.')
        part=part.replace('~1','/').replace('~0','~')
        if isinstance(value,dict) and part in value:value=value[part]
        elif isinstance(value,list) and re.fullmatch('0|[1-9][0-9]*',part) and int(part)<len(value):value=value[int(part)]
        else:raise ValueError('No actual fact at pointer.')
    return value
