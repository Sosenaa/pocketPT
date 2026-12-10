"""Deterministic OFFLINE proposals, not model/coaching quality evidence.

Development preview/evaluation helpers only; never registered as a real provider.
"""
from copy import deepcopy
import math
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates,enrich,COMPOUNDS
from coaching.disciplines.hypertrophy_programming import materialise,quality_issues,useful_set_fits
from exercise_catalogue import BY_KEY
from resistance_structure import blueprint,construct,session_seconds
from resistance_policy import validate_budget,credits


def prescription_fixture(payload):
    profile=deepcopy(payload['profile']); budget=deepcopy(payload['budget'])
    context={'profile':profile,'body_details':{'trainingEnvironment':'full_gym'},'effective_from':'2026-12-08',
             'workload_budget':budget,'checkins':[], 'recent_results':[], 'feedback':''}
    if budget['phase']=='recovery': context['checkins']=[{'energy':'low','recovery':'poor'}]
    if budget['phase']=='calibration' and profile['experience']!='beginner': context['profile']['baseline']='not sure'
    design,questions=blueprint(context)
    if questions: raise AssertionError(questions)
    supplied_candidates=payload['candidates']
    if isinstance(supplied_candidates,dict):
        supplied_candidates=[dict(zip(supplied_candidates['columns'],row)) for row in supplied_candidates['rows']]
    allowed={e['key'] for e in supplied_candidates}
    preferred={'horizontal_push':['incline_dumbbell_press','barbell_bench','machine_chest_press','dumbbell_floor_press'],
        'horizontal_pull':['chest_supported_row','machine_row','cable_row','dumbbell_row','band_row'],
        'squat':['hack_squat','dumbbell_split_squat','leg_press','goblet_squat','bodyweight_squat'],
        'hinge':['barbell_rdl','dumbbell_rdl'], 'knee_flexion':['seated_leg_curl','lying_leg_curl','sliding_leg_curl']}
    picks={}
    # The fixture deliberately chooses suitable previously omitted variants. This
    # is controlled test input; it does not pretend a model made these choices.
    for slot in design['slots']:
        options=[e['key'] for e in candidates(context) if e['pattern']==slot['pattern'] and e['key'] in allowed]
        if not options: continue
        requested=preferred.get(slot['pattern'],[])
        key=next((k for k in requested if k in options),options[0])
        slot['candidates']=options; picks[slot['id']]=key
    design['slots']=[s for s in design['slots'] if s['id'] in picks]
    old=construct(context,design,picks,'Controlled offline proposal for exercising independent prescription validation.')
    workouts=old['weeks'][0]['workouts']
    if budget['phase']=='build':
        for session in workouts:
            for e in session['exercises']:
                if e['kind']!='resistance': continue
                target=e['targets'][0]
                if BY_KEY[e['exercise_key']]['pattern'] in COMPOUNDS and target['repeat']==2:
                    target['repeat']=3
                    if session_seconds(session)>profile['session_minutes']*60 or validate_budget(workouts,budget)[0]:
                        target['repeat']=2
    # Fill genuinely addressable deficits in this fixture, not in the production
    # engine. The production proposal's dose always comes from its provider.
    for _ in range(100):
        _,counts=validate_budget(workouts,budget)
        short={g for g,c in counts.items() if c['equivalent_sets']+.5<budget['groups'][g]['target_sets']}
        changed=False
        for session in workouts:
            for e in session['exercises']:
                if e['kind']!='resistance' or not any(credits(e['exercise_key'])[g] for g in short): continue
                t=e['targets'][0]
                if t['repeat']>=5: continue
                t['repeat']+=1
                if session_seconds(session)<=profile['session_minutes']*60 and not validate_budget(workouts,budget)[0]:
                    changed=True; break
                t['repeat']-=1
            if changed: break
        if not changed: break
    # Wider Stage 3 profiles expose deficits not represented by the original
    # fixture slots. Add an available direct option when it truly fits, rather
    # than manufacturing a time exception. This remains OFFLINE fixture code.
    for _ in range(100):
        _,counts=validate_budget(workouts,budget)
        short=[g for g,c in counts.items() if c['equivalent_sets']+.5<budget['groups'][g]['target_sets']]
        if not short:break
        added=False
        for group in short:
            for session in workouts:
                if session['day_name'] not in profile['available_days']:continue
                present={e['exercise_key'] for e in session['exercises']}
                for key in sorted(allowed):
                    if key in present or credits(key)[group]!=1 or len(session['exercises'])>=10:continue
                    meta=enrich(BY_KEY[key]);prefs=meta['prescription_preferences']
                    e={'exercise_key':key,'name':meta['name'],'kind':'resistance','optional':False,
                        'instructions':'Controlled offline coverage option; no live coaching judgement.',
                        'targets':[{'repeat':1,'reps_min':prefs['rep_examples'][0],'reps_max':prefs['rep_examples'][1],
                            'load_kg':None,'seconds':None,'distance_m':None,'rest_seconds':prefs['rest_example_seconds'],
                            'effort':'Use manageable controlled technique.','set_type':'working'}]}
                    session['exercises'].append(e)
                    if session_seconds(session)<=profile['session_minutes']*60 and not validate_budget(workouts,budget)[0]:
                        added=True
                        if session['focus']=='Rest':session['focus']='Manageable available-day coverage'
                        break
                    session['exercises'].pop()
                if added:break
            if added:break
        if not added:break
    raw={'assessment':'Deterministic offline prescription fixture; no live AI judgement or measured adaptation is claimed.',
         'split_rationale':'Use complementary supported and free-weight options with a manageable recoverable dose for this synthetic context.',
         'workouts':{},'exceptions':[]}
    for session in workouts:
        rows=[]
        for e in session['exercises']:
            if e['kind']!='resistance': continue
            metadata=enrich(BY_KEY[e['exercise_key']])
            role=metadata['role_options'][0]
            rows.append({'exercise_key':e['exercise_key'],'role':role,
                'selection_reason':f'{metadata["pattern"]} option selected to complement the goal and available facilities in this offline fixture.',
                'load_reference':None,'sets':[{k:v for k,v in t.items() if k not in ('seconds','distance_m') }|{
                    'rir':3 if budget['phase']!='build' else 2,'effort':'Use controlled technique and a manageable effort.'} for t in e['targets']]})
        raw['workouts'][session['day_name']]={'focus':session['focus'],
            'duration_minutes':math.ceil(session_seconds(session)/60) if rows else 0,'exercises':rows}
    block=materialise(raw,Request('hypertrophy',context),payload['roadmap'],context)
    _,issues=quality_issues(block,context)
    for issue in issues:
        if budget['phase'] in ('calibration','recovery'):
            kind=budget['phase']; refs=['policy.phase']
        elif issue['scope'] in budget['groups'] and not any(credits(k)[issue['scope']]==1 for k in allowed):
            kind='equipment'; refs=['profile.equipment']
        else:
            kind='time'; refs=['profile.session_minutes']
        raw['exceptions'].append({'issue_id':issue['id'],'limitation':kind,
            'proposed_sets':issue['proposed_sets'],'reference_sets':issue['reference_sets'],'evidence_refs':refs,
            'reason':f'{issue["scope"]}: the {profile["session_minutes"]}-minute available sessions and {budget["phase"]} context limit this initial fixture; retain the independent ceiling and review actual response.',
            'alternatives_considered':['reallocate_sets'],'review_trigger':'Review measured results, technique and recovery before changing the dose.'})
    from coaching.disciplines.hypertrophy_allocation import from_raw
    raw['allocation']=from_raw(raw['workouts'])
    return raw
