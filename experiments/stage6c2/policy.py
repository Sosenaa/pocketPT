"""Specialist-owned review envelopes, NOT scientific fatigue or safety scores.

Retained IUSCA/ACSM bibliography supports individualisation, not the exact integer
bands below. These operational revision triggers need qualified-coach review.
They are intentionally independent of the mathematical objective weights.
"""
from experiments.stage6c1.focus import regional_findings
from coaching.disciplines.hypertrophy_catalogue import COMPOUNDS
from .calibration import history
from .calibration import reuse
from copy import deepcopy

VERSION='hypertrophy-quality-experimental-6c2.1'
MAJOR_PUSH={'horizontal_push','vertical_push'}
MAJOR_PULL={'horizontal_pull','vertical_pull'}
KNEE={'squat','knee_extension'}
POSTERIOR={'hinge','knee_flexion','hip_extension'}
MAJOR_LOWER={'squat','hinge','hip_extension'}
PURPOSES=('full','upper','lower','push','pull','regional','restricted','calibration')


def dose_envelope(entry,context,option):
    p=context['profile'];phase=context['workload_budget']['phase'];lo,hi,rest,rir=option
    compound=entry['pattern'] in COMPOUNDS;exp=p['experience'];reasons=[]
    if phase in ('calibration','recovery'):
        limit=3 if compound else (3 if phase=='recovery' else 4);reasons.append('Assessed calibration/recovery requires a manageable initial review envelope.')
    else:
        limit=({'beginner':3,'intermediate':4,'advanced':5} if compound else {'beginner':4,'intermediate':6,'advanced':7})[exp]
        if compound and entry['stability']=='supported':limit+=1;reasons.append('Supported compound setup differs from self-stabilised work.')
    if entry['systemic_demand']=='higher':limit=min(limit,2 if exp=='beginner' else 3 if exp=='intermediate' else 4);reasons.append('Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.')
    elif entry['lumbar_demand']=='higher':limit=min(limit,3 if phase in ('calibration','recovery') or exp=='beginner' else 4);reasons.append('Self-stabilised lumbar-demand work has a separate review band.')
    if rir<=1:limit=max(2,limit-1);reasons.append('Closer effort target narrows the routine review envelope.')
    if hi>=15 and compound:limit=max(2,limit-1);reasons.append('Higher-repetition compound work is reviewed separately.')
    if compound and rest<120:limit=min(limit,2);reasons.append('Rest below the retained compound example requires a narrower review envelope, not a claim of a physiological cutoff.')
    if len(p['available_days'])>=4 and compound and phase=='build':limit=min(limit,4);reasons.append('More available exposures favour distributing unfamiliar compound work.')
    h=history(context,entry['key'])
    if h['status']=='recent_exact':
        observed=h['exposure']['working_sets']
        compatible=all((lo,hi)==b for b in zip(h['exposure']['planned_min'],h['exposure']['planned_max'])) and rir>=10-min(h['exposure']['rpe'])
        if phase=='build' and compatible and h.get('comparable_exposures',0)>=2 and entry['lumbar_demand']!='higher' and entry['systemic_demand']!='higher' and observed<=limit+2 and all(v<=8 for v in h['exposure']['rpe']):
            limit=max(limit,observed);reasons.append('Repeated comparable manageable actuals permit retaining the demonstrated dose, never a new increment.')
        limit=min(limit,observed)
        reasons.append('Recent exact-variant actual dose is an anchor, not permission to add sets.')
    return {'routine_upper':limit,'phase':phase,'experience':exp,'option':option,'evidence_status':h['status'],
        'reasons':reasons,'policy_version':VERSION,'status':'engineering revision boundary; NOT a safe/optimal biological maximum',
        'review_sources':['iusca-2021','acsm-2026'],'uncertainty':'Exact bands are not derived trial thresholds; qualified review required.'}


def change_limit(minutes):
    # Practical review bands, not mandated identical exercise counts or a minimum
    # duration. Count is an upper bound; no time is filled to meet it.
    return 4 if minutes<=30 else 6 if minutes<=50 else 8 if minutes<=70 else 10


def purpose_requirements(purpose,focus):
    if purpose=='full':return [MAJOR_LOWER,MAJOR_PUSH,MAJOR_PULL]
    if purpose=='upper':return [MAJOR_PUSH,MAJOR_PULL]
    if purpose=='lower':return [KNEE,POSTERIOR]
    if purpose=='push':return [MAJOR_PUSH]
    if purpose=='pull':return [MAJOR_PULL]
    if purpose=='restricted':return [MAJOR_LOWER,MAJOR_PUSH|MAJOR_PULL]
    return []


def weekly_requirements(context,strategy,entries):
    patterns={e['pattern'] for e in entries};result=[]
    if context['body_details'].get('trainingEnvironment')=='full_gym' and len(context['profile']['available_days'])>=3 and context['profile']['session_minutes']>=40:
        result=[{'horizontal_push'},{'horizontal_pull'}]
        if 'hamstrings' in strategy['focus']['groups'] or context['workload_budget']['phase']=='build':result += [{'hinge'},{'knee_flexion'}]
        if 'back' in strategy['focus']['groups'] or context['profile']['experience']!='beginner':result += [{'vertical_pull'}]
    return [sorted(f) for f in result if f&patterns]


def findings(raw,block,context,strategy,entries,purposes,time_contract):
    by_key={e['key']:e for e in entries};issues=[];doses=[]
    expected=deepcopy(raw);reuse(expected,context)
    from resistance_structure import session_seconds
    from experiments.stage6c.optimizer import BY_KEY
    for day,s in raw['workouts'].items():
        if not s['exercises']:continue
        patterns={by_key[e['exercise_key']]['pattern'] for e in s['exercises']};purpose=purposes.get(day)
        practical_minutes=min(time_contract[day]['target_minutes'],time_contract[day]['hard_minutes'])
        if len(s['exercises'])>change_limit(practical_minutes):issues.append({'id':'practical_changes:'+day,'reason':'Exercise changes exceed the practical review band for this appointment.','actual':len(s['exercises']),'review_limit':change_limit(practical_minutes)})
        for p in patterns:
            if (p.startswith('core') or p=='calf_raise') and sum(by_key[e['exercise_key']]['pattern']==p for e in s['exercises'])>1:issues.append({'id':'redundant_setup:'+day+':'+p,'reason':'Repeated same core/calf pattern needs contextual support; consolidate the working prescription.'})
        if purpose not in PURPOSES:issues.append({'id':'missing_purpose:'+day,'reason':'Actual session needs a supported structured purpose.'});continue
        for required in purpose_requirements(purpose,strategy['focus']):
            if not required&patterns:issues.append({'id':'purpose:'+day+':'+','.join(sorted(required)),'reason':'The actual activities do not fulfil this purpose.'})
        if len(s['exercises'])==1 and not strategy['single_sessions'].get(day):issues.append({'id':'single:'+day,'reason':'No supported structured single-exercise context.'})
        if purpose=='regional':
            if not any(set(by_key[e['exercise_key']]['primary'])&set(strategy['focus']['regions']) for e in s['exercises']) or not patterns&(MAJOR_PUSH|MAJOR_PULL|MAJOR_LOWER):issues.append({'id':'regional_purpose:'+day,'reason':'Regional purpose requires requested primary coverage and a complementary major activity.'})
        if purpose=='calibration' and (len(s['exercises'])!=1 or s['exercises'][0]['exercise_key']!=strategy['single_sessions'].get(day,{}).get('exercise_key')):issues.append({'id':'calibration_purpose:'+day,'reason':'Calibration must match the supported exact-variant context.'})
        for index,e in enumerate(s['exercises']):
            predicted=expected['workouts'][day]['exercises'][index]
            if any(t['load_kg'] is not None and t['load_kg']!=p['load_kg'] for t,p in zip(e['sets'],predicted['sets']) if t['set_type']=='working'):
                issues.append({'id':'unsupported_numeric_load:'+day+':'+e['exercise_key'],'reason':'Current exact-variant units, evidence, rep bracket or effort do not support this numeric suggestion.'})
            n=sum(t['repeat'] for t in e['sets'] if t['set_type']=='working')
            for t in (t for t in e['sets'] if t['set_type']=='working'):
                envelope=dose_envelope(by_key[e['exercise_key']],context,(t['reps_min'],t['reps_max'],t['rest_seconds'],t['rir']))
                doses.append({'day':day,'key':e['exercise_key'],'working_sets':n,'envelope':envelope})
                if n>envelope['routine_upper']:issues.append({'id':'dose:'+day+':'+e['exercise_key'],'reason':'Exercise dose exceeds the context-dependent review envelope.','actual':n,'routine_upper':envelope['routine_upper']})
        session=next(w for w in block['weeks'][0]['workouts'] if w['day_name']==day)
        if session_seconds(session)>time_contract[day]['hard_seconds']:issues.append({'id':'hard_time:'+day,'reason':'Hard availability cannot be waived through timing tolerance.'})
        lumbar=sum(sum(t['repeat'] for t in e['sets'] if t['set_type']=='working') for e in s['exercises'] if by_key[e['exercise_key']]['lumbar_demand']=='higher')
        if lumbar>(4 if context['workload_budget']['phase'] in ('calibration','recovery') else 6):issues.append({'id':'shared_lumbar:'+day,'reason':'Concentrated shared lumbar work requires revision; no physiological score inferred.'})
    patterns={BY_KEY[e['exercise_key']]['pattern'] for s in raw['workouts'].values() for e in s['exercises']}
    for required in weekly_requirements(context,strategy,entries):
        if not set(required)&patterns:issues.append({'id':'weekly_complement:'+','.join(required),'reason':'Missing applicable specialist complementary movement requirement.'})
    regional=regional_findings(block,strategy['focus'])
    if regional['missing_requested_direct_exposure'] or regional['regional_emphasis_conflicts']:issues.append({'id':'regional_emphasis','reason':'Requested supported regional emphasis is not fulfilled.'})
    if raw.get('exceptions'):issues.append({'id':'workload_compromise_review','reason':'Explicit workload exceptions need whole-programme review of practical stimulus and alternatives.','exceptions':raw['exceptions']})
    return {'version':VERSION,'issues':issues,'dose_findings':doses,'regional':regional,'qualified_review':'pending','physiological_validation':False}
