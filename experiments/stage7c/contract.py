"""Closed qualitative decisions, verified observations, bounded strategy recommendations."""
from copy import deepcopy
import json,re
from .adapter import rebuild,get,reference
from experiments.stage6d.contracts import obj,array,enum,text,canonical,fingerprint
from experiments.stage6e1.wire import parse
AREAS=('goal_alignment','regional_coverage','direct_indirect_workload','exercise_dosage','complementary_movements',
    'redundancy','sequencing','local_systemic_demand','recovery','reps_rest_effort','practical_execution','warmups',
    'calibration','progression_readiness','preferences_equipment_time')
DECISIONS=('suitable_pending_acceptance','prefer_candidate','no_clear_preference','revision_required','all_reconsider','needs_information')
KINDS=('prefer_exercise','prefer_family','reconsider_overlap','reconsider_purpose','review_regional_coverage',
    'ask_information','specialist_policy_review','explain_tradeoff')

def schema(b):
    ids=list(b['candidates']);allids=['ATHLETE']+ids
    ref=obj({'candidate':enum(allids),'pointer':text(500),'value_json':text(4000)})
    fields={'kind':enum(KINDS),'candidate':enum(ids),'concern_ids':array(text(40),8),'rationale':text(500),
        'option_id':text(100),'rank':{'type':'integer','minimum':-3,'maximum':3},'family':text(80),'day':text(12),'purpose':text(30),'information_key':text(40)}
    return obj({'version':{'type':'integer','enum':[1]},'bundle_fingerprint':enum([b['fingerprint']]),'decision':enum(DECISIONS),
        'selected_candidate':enum(['']+ids),'rationale':text(600),'uncertainty':text(500),
        'candidate_assessments':array(obj({'candidate':enum(ids),'programme_fingerprint':enum([c['programme_fingerprint'] for c in b['candidates'].values()]),
            'catalogue_version':enum(sorted({c['catalogue_version'] for c in b['candidates'].values()})),
            'disposition':enum(['suitable_pending','revision_required','information_required','independently_invalid']),
            'areas':array(obj({'area':enum(AREAS),'judgement':enum(['no_material_concern','material_concern','opportunity','uncertain']),
                'interpretation_type':enum(['contextual_hypothesis','uncertainty','legitimate_alternative']),
                'rationale':text(350),'evidence':array(ref,6)}),len(AREAS))}),len(ids)),
        'concerns':array(obj({'id':text(40),'candidate':enum(ids),'area':enum(AREAS),'classification':enum(['material_coaching_concern','context_dependent_opportunity','legitimate_alternative','insufficient_athlete_evidence']),
            'day':text(12),'exercise_key':text(80),'interpretation':text(600),'uncertainty':text(350),'alternative_interpretation':text(350),'evidence':array(ref,8)}),16),
        'recommendations':array(obj(fields),8),'physiological_outcomes':enum(['not_established'])})

def prose(value):
    if not isinstance(value,str) or len(value.strip())<10:raise ValueError('Explicit bounded interpretation/uncertainty required.')
    # Additional rejection guards, NOT a semantic truth or clinical classifier.
    if re.search(r'guarantee|measured fatigue|will (?:grow|gain muscle)|physiologically superior|proven (?:growth|superiority)|definitely recover|certified|\b\d|\bkg\b|increase (?:the )?(?:load|weight)|(?:athlete|client) (?:has|reports|reported|tolerates)',value,re.I):
        raise ValueError('Unsupported certainty, numerical prose or load prescription; cite typed facts and preserve uncertainty.')

def facts(b,refs,candidate):
    if not refs:raise ValueError('Actual evidence reference required.')
    for r in refs:
        if r['candidate'] not in (candidate,'ATHLETE'):raise ValueError('Reference belongs to another candidate.')
        root=b['athlete'] if r['candidate']=='ATHLETE' else b['candidates'][candidate]
        actual=get(root,r['pointer'])
        def fail(_):raise ValueError('Nonfinite fact value.')
        def pairs(rows):
            d={}
            for k,v in rows:
                if k in d:raise ValueError('Duplicate fact field.')
                d[k]=v
            return d
        claimed=json.loads(r['value_json'],parse_constant=fail,object_pairs_hook=pairs)
        if fingerprint(actual)!=fingerprint(claimed):raise ValueError('Invented or incorrect fact value.')

def anchor(b,c):
    candidate=c['candidate'];day=c['day'];key=c['exercise_key'];rows=b['candidates'][candidate]['day_exercises']
    if day and day not in rows:raise ValueError('No actual day at that candidate.')
    if key and key not in (rows.get(day,[]) if day else [k for row in rows.values() for k in row]):raise ValueError('No actual exercise at that day/candidate.')
    if not(day or key):return
    for ref in c['evidence']:
        if ref['candidate']!=candidate:continue
        path=ref['pointer'].split('/')[1:];located_day=None;located_key=None
        try:
            if path[:2]==['raw_prescription','workouts'] and len(path)>2:
                located_day=path[2]
                if len(path)>4 and path[3]=='exercises':located_key=get(b['candidates'][candidate],'/'+('/'.join(path[:5])))['exercise_key']
            elif path[:1]==['day_exercises'] and len(path)>1:
                located_day=path[1]
                if key in get(b['candidates'][candidate],'/day_exercises/'+path[1]):located_key=key
            elif path[:2]==['complete_programme','weeks'] and len(path)>4 and path[3]=='workouts':
                session=get(b['candidates'][candidate],'/'+('/'.join(path[:5])));located_day=session['day_name']
                if len(path)>6 and path[5]=='exercises':located_key=get(b['candidates'][candidate],'/'+('/'.join(path[:7])))['exercise_key']
        except (ValueError,KeyError,TypeError):continue
        if (not day or located_day==day) and (not key or located_key==key):return
    raise ValueError('Day/exercise concern lacks a fact anchored to that actual location.')

def recommendation(b,rec,concerns,domain):
    candidate=rec['candidate'];kind=rec['kind']
    prose(rec['rationale'])
    if not rec['concern_ids'] or len(set(rec['concern_ids']))!=len(rec['concern_ids']):raise ValueError('Recommendation needs unique relevant concern IDs.')
    if any(k not in concerns or concerns[k]['candidate']!=candidate for k in rec['concern_ids']):raise ValueError('Recommendation has another candidate or invented concern.')
    allowed={'option_id':'','rank':0,'family':'','day':'','purpose':'','information_key':''}
    used={'prefer_exercise':{'option_id','rank'},'reconsider_overlap':{'option_id','rank'},'prefer_family':{'family'},
        'reconsider_purpose':{'day','purpose'},'ask_information':{'information_key'}}.get(kind,set())
    if any(rec[k]!=v for k,v in allowed.items() if k not in used):raise ValueError('Recommendation contains irrelevant or overriding executable fields.')
    status='unrepresentable_specialist_review';effect='none'
    if kind in ('prefer_exercise','reconsider_overlap'):
        if rec['option_id'] not in domain.exercise_options:raise ValueError('Exercise not offered by the unchanged V3 domain; request specialist review explicitly.')
        key=domain.exercise_options[rec['option_id']]['exercise_key']
        if key not in {e['key'] for e in b['candidates'][candidate]['eligible_metadata']}:raise ValueError('Exercise fails expected-version eligibility.')
        if rec['rank']==0 or (kind=='reconsider_overlap' and rec['rank']>=0):raise ValueError('Explicit nonzero preference or negative overlap reconsideration rank required.')
        status='representable';effect='strategy_ranking'
    elif kind=='prefer_family':
        if rec['family'] not in domain.families:raise ValueError('Unsupported movement family.')
        status='representable';effect='strategy_family'
    elif kind=='reconsider_purpose':
        if rec['day'] not in domain.purposes or rec['purpose'] not in domain.purposes[rec['day']]:raise ValueError('Day commitment or purpose override.')
        status='representable';effect='strategy_purpose'
    elif kind=='ask_information':
        if rec['information_key'] not in b['athlete']['unknowns']:raise ValueError('Missing or uncertain evidence was not established independently.')
        status='information_requested'
    elif kind=='explain_tradeoff':status='explanatory_only';effect='metadata'
    return {'recommendation':deepcopy(rec),'representation':status,'effect':effect,'provenance':'automated_expert_recommendation; NOT recorded client preference'}

def validate(authority,raw,records=None):
    b=rebuild(authority,records);value=parse(raw,schema(b));prose(value['rationale']);prose(value['uncertainty'])
    ids=set(b['candidates']);seen={};material={};areas={}
    for a in value['candidate_assessments']:
        k=a['candidate'];f=b['candidates'][k]
        if k in seen or a['programme_fingerprint']!=f['programme_fingerprint'] or a['catalogue_version']!=f['catalogue_version']:raise ValueError('Duplicate or forged candidate/version binding.')
        if not f['eligible_for_favour'] and a['disposition']!='independently_invalid':raise ValueError('Invalid candidate cannot receive favourable qualitative disposition.')
        if f['eligible_for_favour'] and a['disposition']=='independently_invalid':raise ValueError('Qualitative interpretation cannot invent independent invalidity.')
        if len(a['areas'])!=len(AREAS) or {x['area'] for x in a['areas']}!=set(AREAS):raise ValueError('Every area needs exactly one assessment.')
        seen[k]=a;areas[k]={x['area']:x for x in a['areas']}
        for x in a['areas']:
            prose(x['rationale']);facts(b,x['evidence'],k)
            if x['judgement']=='uncertain' and x['interpretation_type']!='uncertainty':raise ValueError('Uncertain judgement needs an uncertainty interpretation.')
        material[k]={x['area'] for x in a['areas'] if x['judgement']=='material_concern'}
        if material[k] and a['disposition']=='suitable_pending':raise ValueError('Material concern contradicts suitable disposition.')
        if a['disposition']=='revision_required' and not material[k]:raise ValueError('Revision disposition needs actual material concerns.')
        if a['disposition']=='information_required' and not any(x['judgement']=='uncertain' for x in a['areas']):raise ValueError('Information disposition needs explicit uncertainty.')
    if set(seen)!=ids:raise ValueError('All actual candidates need assessment.')
    concerns={}
    for c in value['concerns']:
        k=c['candidate']
        if not c['id'].strip() or c['id'] in concerns:raise ValueError('Unique concern identity required.')
        for field in ('interpretation','uncertainty','alternative_interpretation'):prose(c[field])
        facts(b,c['evidence'],k);anchor(b,c)
        if c['classification']=='material_coaching_concern' and c['area'] not in material[k]:raise ValueError('Material issue conflicts with area assessment.')
        concerns[c['id']]=c
    for k,requested in material.items():
        supported={c['area'] for c in concerns.values() if c['candidate']==k and c['classification']=='material_coaching_concern'}
        if not requested<=supported:raise ValueError('Material area lacks a bound explicit concern.')
    decision=value['decision'];selected=value['selected_candidate']
    if decision in ('suitable_pending_acceptance','prefer_candidate'):
        if not selected or not b['candidates'][selected]['eligible_for_favour'] or seen[selected]['disposition']!='suitable_pending':raise ValueError('No valid suitable selected candidate.')
        if decision=='prefer_candidate' and len(ids)<2:raise ValueError('Comparative preference requires alternatives.')
        if decision=='prefer_candidate' and (b['duplicate_programmes'][selected] or b['equivalent_models'][selected]):raise ValueError('Duplicate or equivalent models cannot be claimed as independent alternatives.')
        if any(r['candidate']==selected for r in value['recommendations']):raise ValueError('Suitable preference conflicts with requested changes.')
    elif selected:raise ValueError('No automatic selection for this decision.')
    if decision=='no_clear_preference' and (any(material.values()) or any(a['disposition']!='suitable_pending' for a in seen.values()) or len(ids)<2):raise ValueError('No-preference outcome cannot conceal material issues or invalidity.')
    if decision=='all_reconsider' and any(a['disposition']=='suitable_pending' for a in seen.values()):raise ValueError('All-reconsider decision contradicts suitable assessments.')
    if decision=='revision_required' and not any(material.values()):raise ValueError('Revision decision needs a material bound concern.')
    if decision=='needs_information' and not any(r['kind']=='ask_information' for r in value['recommendations']):raise ValueError('Information decision needs a specific actual unknown.')
    if decision=='all_reconsider' and set(c['candidate'] for c in concerns.values())!=ids:raise ValueError('Reconsidering all needs evidence for each candidate.')
    from experiments.stage6e2.schedule import plan
    spec=authority.snapshot();mapped=[]
    recommendation_keys=set()
    for rec in value['recommendations']:
        logical=(rec['candidate'],'ranking',rec['option_id']) if rec['kind'] in ('prefer_exercise','reconsider_overlap') else (rec['candidate'],rec['kind'],rec['day'] or rec['family'] or rec['information_key'])
        if logical in recommendation_keys:raise ValueError('Duplicate or contradictory recommendation; no last-write repair.')
        recommendation_keys.add(logical)
        source=spec['records'][rec['candidate']];domain=plan(source['input'],source['compiled']['schedule'])['domain']
        mapped.append(recommendation(b,rec,concerns,domain))
    return {'version':'stage7c.qualitative.1','review':value,'bundle':b,'recommendation_effects':mapped,'authored_or_mock':True,
        'accepted':False,'publication':None,'qualified_review':None,'paid_calls':0,'semantic_coaching_correctness':'not established by factual validation'}
