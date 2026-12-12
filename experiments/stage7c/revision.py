"""One offline strategic revision; no numerical edits, loop, acceptance or publish."""
from .evidence import OUT,save
from .adapter import Authority,rebuild,total
from .contract import validate
from copy import deepcopy
import re
from experiments.stage6d.contracts import fingerprint
from experiments.stage6e2.schedule import plan,compile_for_plan
from experiments.stage7b2.engine import contextual_build,construct,assess
from experiments.stage7b2 import catalogue
from experiments.stage7b.engine import named_model

def compile_recommendations(authority,validated,label):
    spec=authority.snapshot();source=spec['records'][label];p=plan(source['input'],source['compiled']['schedule'])
    from experiments.stage6e1.wire import parse,schema
    wire=parse(source['compiled']['compiled']['original_response'],schema(p['domain']))
    effects=[v for v in validated['recommendation_effects'] if v['recommendation']['candidate']==label]
    for v in effects:
        r=v['recommendation'];effect=v['effect']
        if effect=='strategy_ranking':
            row=next((x for x in wire['exercise_preferences'] if x['option_id']==r['option_id']),None)
            if row:row['rank']=r['rank']
            else:wire['exercise_preferences'].append({'option_id':r['option_id'],'rank':r['rank']})
        elif effect=='strategy_family':
            if r['family'] not in wire['preferred_families']:wire['preferred_families'].append(r['family'])
        elif effect=='strategy_purpose':wire['sessions'][r['day']]={'purpose':r['purpose'],'rationale':'Authored expert reconsideration within unchanged named day commitments.'}
        elif effect=='metadata':wire['weekly_rationale']='Authored explanatory clarification only. Athlete facts, commitments and prescription policy are unchanged.'
    compiled=compile_for_plan(p,wire)
    before=source['compiled']['compiled']['normalized_strategy_v2'];after=compiled['compiled']['normalized_strategy_v2']
    for field in ('priority_muscles','maintenance_muscles','objective','recovery','phase_objective','calibration_requirements'):
        if before[field]!=after[field]:raise ValueError('Reviewer crossed independent strategy authority.')
    return p,compiled,effects

def model(p,compiled,version,cap):
    ctx=p['domain'].context;strategy=compiled['compiled']['normalized_strategy_v2'];entries,_=catalogue.pool(ctx,strategy['focus'],version)
    m,choices,obj,_=contextual_build(ctx,entries,strategy,version)
    m.add({s:1 for s,z,o,w in choices.values()},hi=cap)
    return named_model(m,obj)

def revise(authority,raw_review,label,*,constructor=construct):
    reviewed=validate(authority,raw_review);bundle=reviewed['bundle'];spec=authority.snapshot()
    if label not in bundle['candidates'] or not bundle['candidates'][label]['eligible_for_favour']:raise ValueError('Revision requires an independently valid original candidate.')
    if reviewed['review']['decision'] not in ('revision_required','all_reconsider'):raise ValueError('No construction requested by this qualitative decision.')
    p,compiled,effects=compile_recommendations(authority,reviewed,label)
    original=spec['records'][label];before=bundle['candidates'][label]
    result={'version':'stage7c.revision.1','original_authority':authority.token,'original_candidate':label,'validated_review':deepcopy(raw_review),
        'recommendation_effects':effects,'compiled':compiled,'original_input_unchanged':p['original_input']==original['input'],
        'recorded_client_preferences_unchanged':True,'construction_attempts':0,'accepted':False,'publication':None,'paid_calls':0,
        'improvement_established':False,'active_prescription':before['programme_fingerprint'],'original_retained':True}
    if not effects:raise ValueError('No relevant recommendation for the selected candidate.')
    if any(x['representation'] in ('unrepresentable_specialist_review','information_requested') for x in effects):
        return {**result,'status':'unresolved_recommendation','reason':'Desired change needs athlete evidence or specialist policy authority; no hidden translation.'}
    references=[c['working_sets'] for c in bundle['candidates'].values() if c['eligible_for_favour']]
    references += [v['cap'] for v in spec['expected'].values() if v['cap'] is not None]
    cap=min(references);version=spec['expected'][label]['catalogue_version'];result['trusted_reference_cap']=cap
    a=model(p,original['compiled'],version,cap);b=model(p,compiled,version,cap)
    result.update(original_model=a['sha256'],revised_model=b['sha256'],model_changed=a['sha256']!=b['sha256'],
        strategic_choices_changed=original['compiled']['compiled']['raw_strategy_v2']!=compiled['compiled']['raw_strategy_v2'])
    if a['sha256']==b['sha256']:
        return {**result,'status':'no_mathematical_effect','reason':'Explanatory or equivalent choices only; no independent alternative or new solve.'}
    if not spec['construction_allowed']:raise ValueError('This caller-owned context has no experimental construction authority.')
    key=spec['case_id']
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,60}',key):raise ValueError('Invalid isolated revision scope.')
    marker=OUT/'revision-slots'/(key+'.json')
    # Exclusive durable consumption precedes invocation, and survives failures.
    save(marker,{'case_id':key,'authority':authority.token,'original_fingerprint':before['programme_fingerprint'],
        'compiled_sha256':fingerprint(compiled),'cap':cap,'maximum_constructions':1,'paid_calls':0,'status':'consumed_before_construction'})
    result['construction_attempts']=1
    try:
        produced=constructor(p,compiled,version,cap=cap)
        result['constructed_candidate']=deepcopy(produced)
        if not produced.get('raw'):return {**result,'status':'unresolved_construction','reason':produced.get('status','No prescription produced.')}
        checked=assess(produced['raw'],p['domain'].context,compiled['compiled']['normalized_strategy_v2'],produced['purposes'],version,
            catalogue.contract(p['domain'].context,version),produced['roadmap'],cap=cap)
        result['independent_revalidation']=checked
        if checked['status']!='awaiting_qualitative_review':return {**result,'status':'unresolved_validation','reason':checked.get('failure') or checked.get('quality')}
        if produced.get('catalogue_contract')!=catalogue.contract(p['domain'].context,version):raise ValueError('Constructor forged catalogue version.')
        if produced.get('block')!=checked['block'] or produced.get('strategy')!=compiled['compiled']['normalized_strategy_v2']:raise ValueError('Constructor changed programme fingerprint or compiled strategy.')
        if checked['roadmap']!=original['candidate']['roadmap']:raise ValueError('Strategic exercise recommendation cannot rewrite the roadmap.')
        after_record={'input':deepcopy(original['input']),'compiled':compiled,'candidate':{**produced,**checked}}
        pair=Authority(key+'-comparison',{'original':original,'revised':after_record},{'original':version,'revised':version},
            {'original':spec['expected'][label]['cap'],'revised':cap})
        comparison=rebuild(pair)
        result.update(status='revised_candidate_awaiting_review',comparison=comparison,
            prescription_changed=fingerprint(before['raw_prescription'])!=fingerprint(checked['raw']),
            remaining_tradeoffs='Different prescriptions and observed diagnostic changes are not demonstrated coaching improvement.')
    except Exception as e:
        result.update(status='unresolved_execution_failure',failure={'type':type(e).__name__,'message':str(e)})
    return result
