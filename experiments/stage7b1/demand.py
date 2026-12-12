"""Multidimensional demand observations; no biological stimulus/fatigue ratio."""
from collections import Counter
from copy import deepcopy
from .evidence import ROOT
from exercise_catalogue import BY_KEY
from coaching.disciplines.hypertrophy_catalogue import enrich
from experiments.stage6c2.calibration import history
VERSION='stage7b1-demand-observations-1'
EXCESS_COST=600 # Predeclared parity with one missing-region cost, not physiology.

def higher(e):return e['lumbar_demand']=='higher' or e['systemic_demand']=='higher'
def observe(block,context):
    days={};weekly=Counter();providers=[]
    for s in block['weeks'][0]['workouts']:
        counts=Counter();keys=[]
        for exercise in s['exercises']:
            key=exercise['exercise_key'];e=enrich(BY_KEY[key]);n=sum(t['repeat'] for t in exercise['targets'] if t['set_type']=='working')
            fields={'working_sets':n,'deadlift_sets':n*(key=='deadlift'),'higher_lumbar_sets':n*(e['lumbar_demand']=='higher'),
                'higher_systemic_sets':n*(e['systemic_demand']=='higher'),'higher_union_sets':n*higher(e),
                'self_stabilised_sets':n*(e['stability']=='self_stabilised'),'higher_skill_sets':n*(e['skill']=='higher')}
            counts.update(fields);keys.append(key)
            providers.append({'day':s['day_name'],'key':key,'working_sets':n,'pattern':e['pattern'],'primary':e['primary'],'supporting':e['supporting'],
                'equipment':e['equipment'],'skill':e['skill'],'stability':e['stability'],'lumbar':e['lumbar_demand'],'systemic':e['systemic_demand'],
                'evidence':history(context,key),'local_demand':e['local_demand'],
                'interpretation':'Anatomical roles plus uncertain categorical engineering demands; not measured fatigue or a per-set biological stimulus.'})
        days[s['day_name']]={**dict(counts),'keys':keys};weekly.update(counts)
    week=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')
    adjacent=[{'days':[d,week[(i+1)%7]],'higher_union_sets':[days[d].get('higher_union_sets',0),days[week[(i+1)%7]].get('higher_union_sets',0)]}
        for i,d in enumerate(week) if days[d].get('higher_union_sets',0) and days[week[(i+1)%7]].get('higher_union_sets',0)]
    return {'version':VERSION,'weekly':dict(weekly),'days':days,'providers':providers,'adjacent_higher_exposures':adjacent,
        'higher_exposure_days':sum(bool(d.get('higher_union_sets')) for d in days.values()),
        'distinct_dimensions_not_a_sum_score':True,'physiological_fatigue_measured':False,'ratio':None}

def add_relative_preference(m,choices,obj,entries,reference):
    keys={e['key'] for e in entries if higher(e)}
    if not keys:return {'active':False,'reason':'No represented higher-union option; no cosmetic variable added.'}
    if reference is None:raise ValueError('Matched valid reference required; no arbitrary fatigue allowance.')
    limit=reference['weekly'].get('higher_union_sets',0)
    v=m.var(('stage7b1_reference_demand_excess',),hi=30*len(choices))
    m.add({**{s:1 for (d,k,n),(s,z,o,w) in choices.items() if k in keys},v:-1},hi=limit)
    obj.append(EXCESS_COST)
    return {'active':True,'reference_higher_union_sets':limit,'variable':v,'cost':EXCESS_COST,'higher_keys':sorted(keys),
        'hard_limit':False,'zero_is_not_a_deadlift_ban':True,
        'meaning':'Soft cost for additional represented higher-demand sets versus a matched prescription. Not observed tolerance, fatigue or biological safety.'}
