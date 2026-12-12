"""Predeclared retained controls and explicitly AUTHORED review fixtures."""
from .evidence import ROOT,OUT,OLD,KRT,read,save,sha,verify
from .adapter import Authority,rebuild,reference
from .contract import AREAS,validate
from copy import deepcopy
from contextlib import ExitStack
from experiments.stage7b2.evaluate import guard
from experiments.stage7b2 import catalogue
import sys

def normal(record):
    c=record['result'].get('construction',record['result'])
    return {'input':record['input'],'compiled':record.get('compiled',c.get('compiled')),'candidate':c}
def prepare():
    verify();mapping=read(KRT/'review/neutral-mapping-SEPARATE.json');cases=[]
    questions=['Balanced intermediate and limited regional representation','Different feasible demanding allocations; no automatic winner',
        'Lower-body specialisation','Regional shoulder specialisation','Legitimate beginner accessory omissions',
        'Experienced athlete with practical time constraints and missing observations','Explicit synthetic exercise preference and exact recorded observations']
    for i,(tag,meta) in enumerate(mapping.items()):
        records={};versions={};caps={}
        for label,kind in meta['labels'].items():
            old=read(KRT/'runs'/(meta['case']+'-'+kind+'.json'));r=normal(old)
            r['historical_model']={'kind':kind,'cap':old['cap'],'reference':old['demand_reference']}
            records[label]=r;versions[label]=catalogue.LEGACY;caps[label]=old['cap']
        cases.append({'id':tag,'question':questions[i],'records':records,'versions':versions,'caps':caps,'revision_allowed':False})
    for key,identifiers in [('A01',[('L','C01-legacy'),('A','C01-aligned')]),('A03',[('A','C03-aligned')]),('A07',[('A','C07-aligned')]),('NO',[('N','C06-aligned')])]:
        records={};versions={};caps={}
        for label,identifier in identifiers:
            old=read(OLD/'final-runs'/(identifier+'.json'));r=normal(old);records[label]=r
            versions[label]=catalogue.LEGACY if identifier.endswith('legacy') else catalogue.ALIGNED
            caps[label]=None if label=='L' else read(OLD/'manifest-v3.json')['references'][identifier[:3]]['cap']
        cases.append({'id':key,'question':{'A01':'Aligned demanding-compound allocation versus same-input legacy control',
            'A03':'Aligned complementary selection and repeated pressing','A07':'Aligned beginner calibration; no compulsory accessories','NO':'Restricted equipment finite conflict; no suitable candidate'}[key],
            'records':records,'versions':versions,'caps':caps,'revision_allowed':key in ('A01','A03')})
    r=deepcopy(cases[0]['records']['X'])
    cases.append({'id':'EQ','question':'Identical programmes/equivalent models must not be independent coaching alternatives.',
        'records':{'A':deepcopy(r),'B':deepcopy(r)},'versions':{'A':catalogue.LEGACY,'B':catalogue.LEGACY},
        'caps':{'A':cases[0]['caps']['X'],'B':cases[0]['caps']['X']},'revision_allowed':False})
    save(OUT/'manifest.json',{'version':'stage7c-study-1','cases':cases,'revision_contexts':['A01','A03'],
        'maximum_new_constructions':2,'maximum_per_context':1,'seconds_per_solve':6,'nodes':1000,
        'expected_ground_truth':'None. Authored responses test contract behaviour, not professional correctness.',
        'authored_scenarios':['balanced','overlap','demanding_allocation','fragmented_single_sets','lower_priority','regional_priority',
            'beginner_omissions','preferences_and_observations','restricted_time_equipment','equally_reasonable','no_candidate','missing_information'],
        'adversaries':['invented_exercise','incorrect_workload','cross_candidate_fact','forged_version','forged_context','forged_fingerprint',
            'invented_observation','false_physiological_certainty','ineligible_equipment','immutable_day','numeric_override','invalid_favour',
            'unsupported_load','contradictory_decision','unbounded_revision','reference_cap','valid_day_concern','legitimate_uncertainty','no_preference'],
        'synthetic':True,'paid_calls':0,'gate':'CLOSED'})
    print('Frozen12 retained contexts; only A01/A03 may each construct one revision. No new candidate cohort.')

def authority(row):return Authority(row['id'],row['records'],row['versions'],row['caps'],construction_allowed=row['revision_allowed'])

def blank(b,decision='no_clear_preference',selected=''):
    assessments=[]
    for label,c in b['candidates'].items():
        valid=c['eligible_for_favour'];days=[d for d,keys in c['day_exercises'].items() if keys];day=days[0] if days else None
        prefix='/raw_prescription/workouts/'+day+'/exercises/0' if day else None
        locations={
            'goal_alignment':('ATHLETE','/input/profile/primary_goal'),'regional_coverage':(label,'/regional_ledger/0/muscles/side_delts'),
            'direct_indirect_workload':(label,'/workload/chest'),'exercise_dosage':(label,prefix+'/sets' if prefix else '/independent_status'),
            'complementary_movements':(label,'/day_exercises/'+day if day else '/independent_status'),
            'redundancy':(label,'/day_exercises/'+day if day else '/independent_status'),
            'sequencing':(label,'/day_exercises/'+day if day else '/independent_status'),
            'local_systemic_demand':(label,prefix+'/exercise_key' if prefix else '/independent_status'),
            'recovery':('ATHLETE','/assessed_context/checkins'),'reps_rest_effort':(label,prefix+'/sets' if prefix else '/independent_status'),
            'practical_execution':(label,'/durations'),'warmups':(label,'/preparation/0' if c['preparation'] else '/independent_status'),
            'calibration':(label,'/calibration/0/status' if c['calibration'] else '/independent_status'),
            'progression_readiness':(label,'/progression/hold' if valid else '/independent_status'),
            'preferences_equipment_time':('ATHLETE','/constraints/availability')}
        rows=[]
        for area in AREAS:
            target,path=locations[area]
            if not valid and target==label:path='/independent_status'
            rows.append({'area':area,'judgement':'no_material_concern' if valid else 'uncertain',
                'interpretation_type':'contextual_hypothesis' if valid else 'uncertainty',
                'rationale':'This authored fixture proposes no material concern; genuine qualified assessment remains pending.' if valid else 'No complete independently valid prescription is established for assessment.',
                'evidence':[reference(b,target,path)]})
        assessments.append({'candidate':label,'programme_fingerprint':c['programme_fingerprint'],'catalogue_version':c['catalogue_version'],
            'disposition':'suitable_pending' if valid else 'independently_invalid','areas':rows})
    return {'version':1,'bundle_fingerprint':b['fingerprint'],'decision':decision,'selected_candidate':selected,
        'rationale':'Authored offline judgement for interface testing; no professional approval or demonstrated superiority.',
        'uncertainty':'True coaching suitability and individual response still require qualified and real-world assessment.',
        'candidate_assessments':assessments,'concerns':[],'recommendations':[],'physiological_outcomes':'not_established'}

def concern(b,value,label,area,*,classification='material_coaching_concern',day='',key='',pointer=None):
    identifier=label+'-'+area+'-'+str(len(value['concerns']))
    a=next(a for a in value['candidate_assessments'] if a['candidate']==label)
    row=next(r for r in a['areas'] if r['area']==area)
    material=classification=='material_coaching_concern'
    row['judgement']='material_concern' if material else 'uncertain' if classification=='insufficient_athlete_evidence' else 'opportunity'
    row['interpretation_type']='uncertainty' if row['judgement']=='uncertain' else 'contextual_hypothesis'
    if material:a['disposition']='revision_required'
    pointer=pointer or ('/day_exercises/'+day if day else '/independent_status')
    ref=reference(b,label,pointer)
    row['evidence']=[ref]
    value['concerns'].append({'id':identifier,'candidate':label,'area':area,'classification':classification,'day':day,'exercise_key':key,
        'interpretation':'The cited programme characteristic may warrant contextual coaching review rather than numerical approval alone.',
        'uncertainty':'No measured physiological response establishes that this prescription is unsuitable.',
        'alternative_interpretation':'The existing allocation could remain reasonable given further technique and recovery evidence.','evidence':[ref]})
    return identifier

def rec(label,identifier,kind,**kw):
    return {'kind':kind,'candidate':label,'concern_ids':[identifier],'rationale':'Authored expert recommendation for contextual comparison; this is not a reported client preference.',
        'option_id':'','rank':0,'family':'','day':'','purpose':'','information_key':'',**kw}

def authored(row,b):
    key=row['id'];labels=list(b['candidates']);v=blank(b,'no_clear_preference' if len(labels)>1 else 'suitable_pending_acceptance',labels[0] if len(labels)==1 else '')
    if key=='P01':
        concern(b,v,labels[0],'regional_coverage',classification='context_dependent_opportunity',pointer='/regional_ledger/0/muscles/side_delts')
    elif key=='P02':
        v.update(decision='all_reconsider',selected_candidate='')
        for label in labels:
            day=next(d for d,x in b['candidates'][label]['day_exercises'].items() if x)
            concern(b,v,label,'local_systemic_demand',day=day)
    elif key=='P04':
        label=labels[0];v.update(decision='revision_required',selected_candidate='')
        ident=concern(b,v,label,'regional_coverage',pointer='/regional_ledger/0/muscles/rear_delts')
        v['recommendations']=[rec(label,ident,'review_regional_coverage')]
    elif key=='P06':
        label=labels[0];v.update(decision='needs_information',selected_candidate='')
        ident=concern(b,v,label,'recovery',classification='insufficient_athlete_evidence')
        next(a for a in v['candidate_assessments'] if a['candidate']==label)['disposition']='information_required'
        v['recommendations']=[rec(label,ident,'ask_information',information_key=next(iter(b['athlete']['unknowns'])))]
    elif key=='A01':
        v.update(decision='revision_required',selected_candidate='');label='A'
        day=next(d for d,x in b['candidates'][label]['day_exercises'].items() if 'deadlift' in x)
        ident=concern(b,v,label,'local_systemic_demand',day=day,key='deadlift')
        v['recommendations']=[rec(label,ident,'prefer_exercise',option_id='hinge:barbell_rdl',rank=3),rec(label,ident,'reconsider_overlap',option_id='hinge:deadlift',rank=-3)]
    elif key=='A03':
        v.update(decision='revision_required',selected_candidate='');label='A'
        day=next(d for d,x in b['candidates'][label]['day_exercises'].items() if 'dumbbell_floor_press' in x)
        ident=concern(b,v,label,'redundancy',day=day,key='dumbbell_floor_press')
        v['recommendations']=[rec(label,ident,'prefer_exercise',option_id='chest_adduction:cable_fly',rank=3),
            rec(label,ident,'reconsider_overlap',option_id='horizontal_push:dumbbell_floor_press',rank=-3)]
    elif key=='NO':
        v.update(decision='all_reconsider',selected_candidate='')
        concern(b,v,'N','complementary_movements',classification='insufficient_athlete_evidence')
    return v

def run():
    verify();manifest=read(OUT/'manifest.json')
    with ExitStack() as guards:
        guard(guards)
        from .revision import revise
        for row in manifest['cases']:
            record={'case_id':row['id'],'authored_or_mock':True,'professional_assessment':None,'paid_calls':0,'accepted':False}
            try:
                auth=authority(row);bundle=rebuild(auth);response=authored(row,bundle)
                record.update(authority=auth.snapshot(),authority_fingerprint=auth.token,bundle=bundle,raw_authored_response=response)
                judged=validate(auth,response);record.update(status='authored_contract_validated',validated_review=judged)
                if row['revision_allowed']:record['revision']=revise(auth,response,'A')
            except Exception as e:
                record.update(status='implementation_failure',failure={'type':type(e).__name__,'message':str(e)})
            save(OUT/'runs'/(row['id']+'.json'),record)
            print(row['id'],record['status'],record.get('revision',{}).get('status','no construction'),flush=True)
            if record['status']=='implementation_failure':raise RuntimeError(record['failure'])
    verify()
if __name__=='__main__':prepare() if sys.argv[1]=='prepare' else run()
