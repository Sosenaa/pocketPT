"""New authored responses, never repaired or relabelled historical live output."""
from copy import deepcopy
from coaching.adapters.provider import MockProvider
from .domain import Domain
from experiments.stage6c2.cases import rows

def contexts():
    frozen={r['case']:r for r in rows('frozen')};hybrid={r['case']:r for r in rows('hybrid')};reg={r['case']:r for r in rows('regression')}
    return {**{name:deepcopy(frozen[key]['input']) for name,key in {'BALANCED':'H02','LOWER':'H06','REGIONAL':'REGIONAL_SIDE','BEGINNER':'H01','HARD_TIME':'H08'}.items()},'EXACT_SPECIAL':deepcopy(hybrid['EXACT_SINGLE_CALIBRATION']['input']),'LATS_CONFLICT':deepcopy(reg['HO_LATS_HOME']['input']),'RECOVERY':deepcopy(reg['HO_RECOVERY_3DAY']['input'])}

def authored(domain,variant='lower_first'):
    result={'version':3,'sessions':{},'exercise_preferences':[],'preferred_families':[],'preference_rationale':'No additional exercise preference is needed in this authored baseline fixture.','weekly_rationale':'Authored synthetic weekly organisation for interface testing; not live model or qualified coaching judgement.'}
    days=list(domain.purposes)
    for i,day in enumerate(days):
        desired=('upper','lower')[i%2] if variant=='upper_first' else ('lower','upper')[i%2]
        if len(days)<=3:desired='full'
        if variant=='regional' and domain.base['focus']['regions']:desired='regional' if i%2==0 else 'full'
        if desired not in domain.purposes[day]:desired=domain.purposes[day][0]
        result['sessions'][day]={'purpose':desired,'rationale':'Synthetic explicit purpose for the saved day, with unchanged time and workload constraints.'}
    if domain.review_categories:result['review_requests']=[]
    return result

def provider(record):return MockProvider(lambda task:deepcopy(record))
