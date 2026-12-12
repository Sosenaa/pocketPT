"""Owner-directed experimental coverage intent and honest omission observations."""
from copy import deepcopy
from collections import defaultdict
from .evidence import ROOT
from resistance_policy import GROUPS,count_groups
from exercise_catalogue import BY_KEY
from experiments.stage6c1.focus import parse_focus
VERSION='stage7b-coverage-intent-1'
WEIGHTS={'coverage_missing':600,'extra_sets':0}
REGIONS=('front_delts','side_delts','rear_delts','biceps','triceps','lats','upper_back')

def intent(input_context,context):
    p=context['profile'];focus=parse_focus(p.get('specific_focus',''));phase=context['workload_budget']['phase']
    explicit=input_context.get('_stage7b_goal_context')
    if explicit not in (None,'general_muscle_development','balanced_physique'):raise ValueError('Closed owner-authored goal-context tag required.')
    mode='general_muscle_development' if explicit=='general_muscle_development' else 'beginner_calibration' if p['experience']=='beginner' or phase=='calibration' else 'regional_specialisation' if focus['regions'] else 'muscle_specialisation' if focus['groups'] else 'balanced_physique'
    constraints=[]
    if phase=='recovery':constraints.append('recovery')
    if p['session_minutes']<=35:constraints.append('limited_time')
    if context['body_details'].get('trainingEnvironment')!='full_gym':constraints.append('restricted_equipment')
    active=mode not in ('general_muscle_development','beginner_calibration') and not constraints
    return {'version':VERSION,'mode':mode,'experience':p['experience'],'phase':phase,'constraints':constraints,
        'source':'Explicit synthetic owner tag' if explicit else 'Owner Stage7B experimental product intent applied to saved hypertrophy context; not an invented client preference',
        'focus':deepcopy(focus),'preferences':deepcopy(context.get('exercise_preferences',{})),
        'coverage_preference_active':active,'unknowns':['Individual response/region adequacy is unestablished; credits are software accounting.','A detailed physique aim is not inferred as a measured client history.'],
        'qualified_review':None,'hard_regional_minimums':None}

def add_preferences(m,choices,obj,entries,contract,set_cap):
    if not contract['coverage_preference_active']:return {'active':False,'reason':'Context calls for observation/review-only coverage; no new regional objective.'}
    if type(set_cap) is not int or set_cap<=0:raise ValueError('A valid matched baseline set cap is required; no arbitrary volume expansion.')
    m.add({s:1 for s,z,o,w in choices.values()},hi=set_cap)
    # Binary presence is a soft engineering comparison objective, never a set minimum
    # or a biological adequacy claim. Front delts may be represented by support;
    # other regions prefer a distinct direct choice without changing credit weights.
    by={e['key']:e for e in entries};terms=[]
    for region in REGIONS:
        keys={k for k,e in by.items() if region in e['primary'] or region=='front_delts' and region in e['supporting']}
        if not keys:continue
        v=m.var(('stage7b_coverage_missing',region))
        m.add({**{z:1 for (d,k,n),(s,z,o,w) in choices.items() if k in keys},v:1},lo=1)
        obj.append(WEIGHTS['coverage_missing']);terms.append({'region':region,'variable':v,'keys':sorted(keys),'weight':WEIGHTS['coverage_missing']})
    return {'active':True,'version':VERSION,'working_set_cap':set_cap,'terms':terms,'hard_regional_constraints_added':False,
        'meaning':'Soft once-per-week representation preference only; not a useful-dose or physiological threshold.'}

def review(block,context,entries,contract):
    rows=block['weeks'][0]['workouts'];ledger={r:{'direct_sets':0,'supporting_sets':0,'equivalent_credits':0,'days':{},'providers':[]} for r in REGIONS}
    for s in rows:
        for e in s['exercises']:
            meta=BY_KEY[e['exercise_key']];n=sum(t['repeat'] for t in e['targets'] if t['set_type']=='working')
            for r,row in ledger.items():
                direct=r in meta['primary'];support=r in meta['supporting'] and not direct
                if direct or support:
                    row['direct_sets']+=n*direct;row['supporting_sets']+=n*support
                    row['equivalent_credits']+=n*(1 if direct else .5)
                    row['days'].setdefault(s['day_name'],[]).append(e['exercise_key'])
                    row['providers'].append({'day':s['day_name'],'exercise_key':e['exercise_key'],'working_sets':n,'credit_kind':'direct' if direct else 'supporting'})
    omissions=[]
    for r,row in ledger.items():
        if row['direct_sets']:continue
        alternatives=[e['key'] for e in entries if r in e['primary']]
        if contract['mode'] in ('beginner_calibration','general_muscle_development'):kind='context_not_prioritising_direct_accessories'
        elif contract['constraints']:kind='constraint_present_necessity_not_established'
        elif not alternatives:kind='candidate_or_metadata_limitation'
        else:kind='unresolved_coaching_concern'
        omissions.append({'region':r,'classification':kind,'supporting_sets':row['supporting_sets'],'available_direct_alternatives':alternatives,
            'explanation':'No represented direct sets. Context or alternatives shown are observations, not proof of adequacy or that omission was necessary.',
            'review_class':'insufficient_athlete_evidence' if kind!='unresolved_coaching_concern' else 'context_dependent_opportunity','qualified_review':None})
    return {'version':VERSION,'intent':contract,'broad_workload':count_groups(rows),'regions':ledger,'omissions':omissions,
        'parent_region_volumes_must_not_be_summed':True,'credits_are_biological_measurements':False,'professional_assessment':None}
