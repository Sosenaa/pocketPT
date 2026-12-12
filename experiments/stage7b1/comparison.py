"""Authored/mock-only evidence-bound comparison, never an acceptance adapter."""
from copy import deepcopy
import json
from .evidence import ROOT,sha
from .demand import observe
from experiments.stage6e2.schedule import plan,construct_for_plan
from experiments.stage7a.audit import observations
VERSION='stage7b1-comparison-2'
DECISIONS={'prefer','no_clear_preference','all_require_reconsideration','needs_information'}
CLASSES={'mandatory_constraint_violation','material_coaching_concern','context_dependent_opportunity','legitimate_alternative','insufficient_athlete_evidence','acceptable_characteristic'}

def token(value):return sha(json.dumps(value,sort_keys=True,separators=(',',':')).encode())
def get(value,path):
    for part in path:
        if isinstance(value,dict) and part in value:value=value[part]
        elif isinstance(value,list) and type(part) is int and 0<=part<len(value):value=value[part]
        else:raise ValueError('No actual fact at path.')
    return value

def bundle(records):
    if not records:raise ValueError('Actual candidates required.')
    inputs=[token(r['input']) for r in records]
    if len(set(inputs))!=1:raise ValueError('Candidate contexts differ; no same-athlete comparison.')
    facts={};valid={};identities={};statuses={};compiled_tokens=[]
    for r in records:
        kind=r['kind'];statuses[kind]=r['status']
        if kind in identities:raise ValueError('Duplicate candidate label.')
        c=r.get('result',{}).get('construction',{});identities[kind]=token(c.get('block') or {'outcome':r['status']})
        valid[kind]=False;facts[kind]={'independent_revalidation_status':'no_validated_prescription','day_exercises':{}}
        if c.get('raw') and r.get('compiled'):
            comp=r['compiled'];compiled_tokens.append(token(comp));independent={}
            p=plan(r['input'],comp['schedule'])
            try:
                judged=construct_for_plan(p,comp,constructor=lambda *a,**k:deepcopy(c))
                independent=judged.get('independent_revalidation',{})
                facts[kind]['independent_revalidation_status']=judged['status']
                valid[kind]=judged['status']=='awaiting_qualitative_review' and independent.get('independent_valid') is True and token(independent.get('block'))==token(c.get('block'))
            except (ValueError,KeyError,TypeError):valid[kind]=False
            checked=independent.get('block')
            if checked:
                programme=observations({**c,**independent})
                programme['metrics'].pop('constructor_seconds',None)
                programme.pop('calibration_statuses',None)
                facts[kind].update(demand=observe(checked,p['domain'].context),programme=programme,
                    day_exercises={s['day_name']:[e['exercise_key'] for e in s['exercises']] for s in checked['weeks'][0]['workouts']})
    if len(set(compiled_tokens))>1:raise ValueError('Strategies differ; comparison cannot invent a common authority.')
    data={'version':VERSION,'input':deepcopy(records[0]['input']),'candidate_fingerprints':identities,'valid':valid,'status':statuses,'facts':facts,
        'duplicates':{k:[q for q,h in identities.items() if q!=k and h==v] for k,v in identities.items()},
        'evidence_type':'Actual synthetic prescriptions, NOT observed physiological fatigue','professional_assessment':None}
    return {**data,'fingerprint':token(data)}

def validate(records,decision):
    # Rebuild independent facts, never trust a caller-supplied favourable bundle.
    b=bundle(records);fingerprint=b.pop('fingerprint')
    if token(b)!=fingerprint:raise ValueError('Comparison facts mutated.')
    required={'version','bundle_fingerprint','decision','preferred','evidence','concerns','questions','interpretation'}
    if not isinstance(decision,dict) or set(decision)!=required or decision['version']!=1 or decision['bundle_fingerprint']!=fingerprint:raise ValueError('Closed, bound comparison response required.')
    if decision['decision'] not in DECISIONS:raise ValueError('Unsupported comparison decision.')
    if decision['interpretation'] not in ('authored_tradeoff_for_review','no_clear_dominance','missing_information','all_need_reconsideration'):raise ValueError('No invented narrative facts permitted in this mock contract.')
    meaning={'prefer':'authored_tradeoff_for_review','no_clear_preference':'no_clear_dominance','all_require_reconsideration':'all_need_reconsideration','needs_information':'missing_information'}
    if decision['interpretation']!=meaning[decision['decision']]:raise ValueError('Interpretation contradicts the comparison decision.')
    preferred=decision['preferred']
    if decision['decision']=='prefer':
        if preferred not in b['valid'] or b['valid'][preferred] is not True:raise ValueError('Cannot prefer an independently invalid candidate.')
        if not decision['evidence']:raise ValueError('Preference must cite actual programme evidence.')
    elif preferred is not None:raise ValueError('No automatic preference for non-preference outcomes.')
    for e in decision['evidence']:
        if set(e)!={'candidate','path','value'} or e['candidate'] not in b['facts'] or not isinstance(e['path'],list):raise ValueError('Typed actual candidate evidence required.')
        if token(get(b['facts'][e['candidate']],e['path']))!=token(e['value']):raise ValueError('Invented or stale programme observation.')
    if preferred is not None and not any(e['candidate']==preferred for e in decision['evidence']):raise ValueError('Preferred candidate needs its own evidence.')
    for c in decision['concerns']:
        if set(c)!={'candidate','class','day','exercise_key','fact_path','value'} or c['class'] not in CLASSES or c['candidate'] not in b['facts']:raise ValueError('Bound classified concern required.')
        f=b['facts'][c['candidate']]
        if c['day'] and c['day'] not in f['day_exercises']:raise ValueError('No actual day at that identity.')
        if c['exercise_key']:
            actual=f['day_exercises'].get(c['day'],[]) if c['day'] else [k for keys in f['day_exercises'].values() for k in keys]
            if c['exercise_key'] not in actual:raise ValueError('Exercise must actually occur in the programme/day.')
        if token(get(f,c['fact_path']))!=token(c['value']):raise ValueError('Concern must reference actual prescription facts.')
    for q in decision['questions']:
        if set(q)!={'input_path','question'} or not isinstance(q['input_path'],list) or not q['input_path'] or not isinstance(q['question'],str) or not 10<=len(q['question'])<=250:raise ValueError('Bound missing-information question required.')
        try:value=get(b['input'],q['input_path'])
        except ValueError:value=None
        if value not in (None,[],{},''):raise ValueError('Cannot claim recorded athlete information is missing.')
    if decision['decision']=='needs_information' and not decision['questions']:raise ValueError('Information outcome needs actual unknowns.')
    if decision['decision']=='all_require_reconsideration' and not decision['concerns']:raise ValueError('Reconsideration requires actual classified concerns.')
    if decision['decision']=='all_require_reconsideration' and {c['candidate'] for c in decision['concerns']}!=set(b['candidate_fingerprints']):raise ValueError('All-candidate reconsideration needs grounds for each candidate.')
    return {'version':VERSION,'mock_or_authored':True,'decision':deepcopy(decision),'preferred_for_review':preferred,
        'accepted':False,'publication':None,'paid_calls':0,'qualified_approval':None,'independent_validation_overridden':False}
