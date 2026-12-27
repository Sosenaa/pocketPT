"""Reviewable starting structures; code owns dose, reps, rest and time packing.

These are product templates informed by evidence, not coach-certified competition
programmes. Exercise selection is bounded; no fitness/load is inferred from age.
"""
from copy import deepcopy
from itertools import combinations
import math
import re
from exercise_catalogue import BY_KEY, MUSCLES, available, resolve, normalise
from resistance_policy import GROUPS, make_budget, credits, count_groups, validate_budget

WEEKDAYS = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
TEMPLATES = {
 'full_a': ('squat', 'horizontal_push', 'horizontal_pull', 'hinge', 'shoulder_abduction', 'calf_raise'),
 'full_b': ('hinge', 'vertical_pull', 'horizontal_push', 'squat', 'vertical_push', 'core_flexion'),
 'full_c': ('horizontal_push', 'horizontal_pull', 'squat', 'knee_flexion', 'elbow_flexion', 'elbow_extension'),
 'upper_a': ('horizontal_push', 'vertical_pull', 'vertical_push', 'horizontal_pull', 'shoulder_abduction', 'elbow_extension'),
 'upper_b': ('horizontal_push', 'horizontal_pull', 'chest_adduction', 'vertical_pull', 'elbow_flexion', 'shoulder_abduction'),
 'lower_a': ('squat', 'hinge', 'knee_extension', 'knee_flexion', 'calf_raise', 'core_flexion'),
 'lower_b': ('squat', 'hinge', 'knee_flexion', 'calf_raise', 'core_flexion'),
 'push': ('horizontal_push', 'chest_adduction', 'vertical_push', 'shoulder_abduction', 'elbow_extension'),
 'pull': ('vertical_pull', 'horizontal_pull', 'reverse_fly', 'elbow_flexion'),
 'legs': ('squat', 'hinge', 'knee_flexion', 'knee_extension', 'calf_raise'),
}
COMPOUNDS = {'squat', 'hinge', 'horizontal_push', 'horizontal_pull', 'vertical_push', 'vertical_pull', 'hip_extension'}
PREFERRED = {'horizontal_push': ['barbell_bench', 'dumbbell_bench', 'dumbbell_floor_press', 'machine_chest_press', 'push_up'],
 'horizontal_pull': ['cable_row', 'chest_supported_row', 'dumbbell_row', 'barbell_row', 'band_row'],
 'vertical_pull': ['lat_pulldown', 'assisted_pull_up', 'pull_up', 'band_pulldown'],
 'vertical_push': ['dumbbell_shoulder_press', 'barbell_overhead_press', 'pike_push_up'],
 'squat': ['back_squat', 'leg_press', 'goblet_squat', 'bodyweight_squat'],
 'hinge': ['barbell_rdl', 'dumbbell_rdl', 'deadlift'],
 'knee_flexion': ['seated_leg_curl', 'lying_leg_curl', 'sliding_leg_curl'],
 'knee_extension': ['leg_extension'], 'chest_adduction': ['cable_fly', 'pec_deck', 'dumbbell_fly'],
 'shoulder_abduction': ['lateral_raise', 'cable_lateral_raise', 'machine_lateral_raise'],
 'reverse_fly': ['rear_delt_fly', 'face_pull'], 'elbow_flexion': ['dumbbell_curl', 'ez_curl', 'hammer_curl'],
 'elbow_extension': ['triceps_pushdown', 'dumbbell_triceps_extension', 'close_grip_push_up'],
 'calf_raise': ['standing_calf_raise', 'seated_calf_raise'], 'core_flexion': ['reverse_crunch', 'cable_crunch', 'hanging_leg_raise']}


def spread_days(days, count):
    choices = combinations(days, count)
    def score(choice):
        indices = sorted(WEEKDAYS.index(day) for day in choice)
        gaps = [b-a for a,b in zip(indices, indices[1:]+[indices[0]+7])]
        return tuple(sorted(gaps))
    return list(max(choices, key=score))


def blueprint(context):
    profile = context['profile']; budget = deepcopy(context.get('workload_budget') or make_budget(context))
    days = profile['available_days']; secondary = profile.get('secondary_goal', '').lower()
    run_count = 2 if 'run' in secondary and re.search(r'\b(two|2)\b', secondary) else 1 if 'run' in secondary else 0
    gym_count = min(len(days)-run_count, 3 if profile['experience'] == 'beginner' else 6)
    if gym_count < 1:
        return None, ['Can you choose another training day, or prioritise lifting versus the secondary runs?']
    gym_days = spread_days(days, gym_count)
    keys = (['full_a', 'full_b', 'full_c'][:gym_count] if gym_count <= 3 else
            ['upper_a', 'lower_a', 'upper_b', 'lower_b'] if gym_count == 4 else
            ['push', 'pull', 'legs', 'upper_b', 'lower_b'] if gym_count == 5 else ['push', 'pull', 'legs']*2)
    allowed = available(context)
    slots = []
    focus = profile.get('specific_focus', '').lower()
    for day, template in zip(gym_days, keys):
        used_patterns = set()
        patterns = list(TEMPLATES[template])
        if template == 'upper_b' and re.search(r'\b(shoulders?|delts?)\b', focus):
            patterns = ['reverse_fly' if p == 'elbow_flexion' else p for p in patterns]
        for index, pattern in enumerate(patterns):
            matching = [e for e in allowed if e['pattern'] == pattern]
            if not matching:
                substitute = {'vertical_pull': 'horizontal_pull', 'knee_flexion': 'hinge',
                              'knee_extension': 'squat', 'chest_adduction': 'horizontal_push'}.get(pattern)
                if not substitute or substitute in TEMPLATES[template] or substitute in used_patterns: continue
                matching = [e for e in allowed if e['pattern'] == substitute]
                pattern = substitute
            if not matching: continue
            preference = PREFERRED.get(pattern, [])
            matching.sort(key=lambda e: preference.index(e['key']) if e['key'] in preference else len(preference))
            # A specific barbell-lift goal needs that lift, not an invented equivalent.
            exact = {'horizontal_push': 'barbell_bench', 'squat': 'back_squat', 'hinge': 'deadlift'}.get(pattern)
            specific = ('bench' in focus if pattern == 'horizontal_push' else 'squat' in focus if pattern == 'squat' else 'deadlift' in focus if pattern == 'hinge' else False)
            if profile['primary_goal'] == 'strength' and specific and exact:
                if exact not in {e['key'] for e in matching}:
                    return None, ['Your specific barbell-lift goal needs suitable equipment. Would you like to change the equipment or the lift goal?']
                # Retain one deadlift-specific session; the other hinge uses RDLs.
                if pattern != 'hinge' or not any(s['candidates'] == [exact] for s in slots): matching = [BY_KEY[exact]]
            used_patterns.add(pattern)
            slots.append({'id':f'{day}_{index}', 'day':day, 'template':template, 'pattern':pattern,
                          'candidates':[e['key'] for e in matching[:4]]})
    if not any(s['pattern'] in ('horizontal_pull', 'vertical_pull') for s in slots):
        return None, ['Do you have access to a safe pulling option, such as dumbbells, a resistance band with a suitable anchor, or a pull-up bar?']
    run_days = [d for d in days if d not in gym_days][:run_count]
    return {'budget':budget, 'slots':slots, 'gym_days':gym_days, 'run_days':run_days}, []


def target_for(context, slot):
    stage = make_budget(context)['phase']; profile = context['profile']
    compound = slot['pattern'] in COMPOUNDS
    strength = profile['primary_goal'] == 'strength'
    if strength and compound:
        low, high = (5, 8) if profile['experience'] == 'beginner' else (3, 5)
        rest = 120 if profile['experience'] == 'beginner' else 180
    else:
        low, high = (6, 10) if compound else (10, 15)
        rest = 120 if compound else 75
    if slot['pattern'] == 'core_flexion': low, high, rest = 8, 12, 60
    return {'repeat':2, 'reps_min':low, 'reps_max':high, 'load_kg':None, 'seconds':None,
            'distance_m':None, 'rest_seconds':rest, 'effort':f'Leave {3 if stage != "build" else 2} reps in reserve', 'set_type':'working'}


def session_seconds(session, *, breakdown=False):
    """Estimate session time, optionally retaining the components of the same calculation."""
    exercises = session['exercises']
    general_preparation = 300 if exercises else 0
    seconds = general_preparation
    details = []
    for index, exercise in enumerate(exercises):
        transition = 60 if index else 0
        flat = [t for t in exercise['targets'] for _ in range(t['repeat'])]
        preparation = warmup_sets = working = rest = 0
        for set_index, target in enumerate(flat):
            execution = (target['reps_max'] or 0)*3 + (target['seconds'] or 0)
            if target.get('set_type') == 'warmup':
                preparation += execution
                warmup_sets += 1
            else:
                working += execution
            if set_index < len(flat)-1:
                rest += target['rest_seconds']
        exercise_seconds = transition + preparation + working + rest
        seconds += exercise_seconds
        if breakdown:
            details.append({'exercise_key':exercise['exercise_key'],
                'preparation_sets':warmup_sets,'preparation_set_seconds':preparation,
                'working_sets':len(flat)-warmup_sets,'working_set_seconds':working,
                'rest_seconds':rest,'transition_before_seconds':transition,'total_seconds':exercise_seconds})
    if breakdown:
        return {'general_preparation_seconds':general_preparation,'exercises':details,'total_seconds':seconds}
    return seconds


def measured_load(context, key, target):
    for record in sorted(context.get('recent_results', []), key=lambda r:r.get('date', ''), reverse=True):
        entry = BY_KEY.get(record.get('prescription', {}).get('exercise_key')) or resolve(record.get('name', ''))
        rows = record.get('sets', [])
        if not entry or entry['key'] != key or not rows or not record.get('is_complete'): continue
        if all(r.get('completed') and r.get('weight') is not None and (r.get('reps') or 0) >= target['reps_max'] for r in rows):
            loads = {r['weight'] for r in rows}
            if len(loads) == 1 and len(rows) >= target['repeat']:
                return rows[0]['weight'], record['name']
    return None, None


def construct(context, design, selections, assessment, conservative=False):
    budget = deepcopy(design['budget']); profile = context['profile']
    workouts = [{'day_name':day, 'focus':'Rest', 'optional':False, 'session_type':'rest',
                 'duration_minutes':0, 'exercises':[]} for day in WEEKDAYS]
    by_day = {s['day_name']:s for s in workouts}
    for slot in design['slots']:
        key = selections[slot['id']]
        if key not in slot['candidates']: raise ValueError('Choose an exercise from this slot’s allowed candidates.')
        session = by_day[slot['day']]
        if any(e.get('exercise_key') == key for e in session['exercises']):
            raise ValueError('A catalogue exercise cannot appear twice in a session.')
        target = target_for(context, slot)
        session['focus'] = slot['template'].replace('_', ' ').title(); session['session_type'] = 'training'
        session['exercises'].append({'name':BY_KEY[key]['name'], 'exercise_key':key, 'kind':'resistance',
            'optional':False, 'load_reference':None,
            'instructions':'Warm up and rehearse this movement. Choose a load leaving '+('3' if budget['phase'] != 'build' else '2')+' reps in reserve with controlled technique.',
            'targets':[target]})
    def importance(exercise):
        credit = credits(exercise['exercise_key'])
        return sum(v*(4 if budget['groups'][g]['priority'] else 1) for g,v in credit.items()) + (2 if BY_KEY[exercise['exercise_key']]['pattern'] in COMPOUNDS else 0)
    limits = context.get('session_time_limits', {})
    saved = profile.get('session_minutes')
    def limit_for(day):
        explicit = limits.get(day)
        return min(explicit, saved) if explicit is not None and saved is not None else explicit if explicit is not None else saved

    # Trim only for a saved restriction, before applying the workload budget.
    for session in workouts:
        limit = limit_for(session['day_name'])
        if limit is None:
            continue
        while session_seconds(session) > limit*60 and len(session['exercises']) > 2:
            session['exercises'].remove(min(session['exercises'], key=importance))
        while session_seconds(session) > limit*60:
            candidates = [e for e in session['exercises'] if e['targets'][0]['repeat'] > 1]
            if not candidates: break
            min(candidates, key=importance)['targets'][0]['repeat'] -= 1
    # Existing tolerance wins over generic targets, including compound overlap.
    for _ in range(200):
        errors, counts = validate_budget(workouts, budget)
        exceeded = {g for g,c in counts.items() if c['equivalent_sets'] > budget['groups'][g]['max_sets']}
        if not exceeded: break
        candidates = [(s,e) for s in workouts for e in s['exercises'] if any(credits(e['exercise_key'])[g] for g in exceeded)]
        if not candidates: break
        session, exercise = min(candidates, key=lambda pair: importance(pair[1]))
        if exercise['targets'][0]['repeat'] > 1: exercise['targets'][0]['repeat'] -= 1
        else: session['exercises'].remove(exercise)
    # Add useful working sets towards the independent budget while all guards fit.
    for _ in range(150):
        counts = count_groups(workouts); candidates = []
        for session in workouts:
            limit = limit_for(session['day_name'])
            for exercise in session['exercises']:
                target = exercise['targets'][0]
                max_sets = 2 if budget['phase'] != 'build' or conservative else 3 if profile['experience'] == 'beginner' else 5
                if target['repeat'] >= max_sets: continue
                credit = credits(exercise['exercise_key'])
                score = sum(v * (3 if spec['priority'] else 1) * max(0, spec['target_sets']-counts[g]['equivalent_sets']) / max(1,spec['target_sets']) for g,spec in budget['groups'].items() for v in [credit[g]])
                if score <= 0: continue
                target['repeat'] += 1
                permitted = (limit is None or session_seconds(session) <= limit*60) and not validate_budget(workouts, budget)[0]
                target['repeat'] -= 1
                # Prefer spreading comparable stimulus across the available sessions.
                if limit is not None:
                    score -= .12*session_seconds(session)/(limit*60)
                if 'upper back' in profile.get('specific_focus', '').lower() and 'upper_back' in BY_KEY[exercise['exercise_key']]['primary']:
                    score += .10
                if permitted and score > 0: candidates.append((score, session, exercise))
        if not candidates: break
        _, _, exercise = max(candidates, key=lambda row:row[0]); exercise['targets'][0]['repeat'] += 1
    # Non-lifting work remains explicit and sport-specific.
    for day in design['run_days']:
        session = by_day[day]
        limit = limit_for(day)
        minutes = min(30, limit) if limit is not None else 30
        session.update(focus='Easy run', session_type='training', duration_minutes=minutes,
            exercises=[{'name':'Easy conversational run', 'kind':'running', 'optional':False, 'load_reference':None,
                'instructions':'Use a comfortable conversational effort. Walk when needed; do not chase a pace.',
                'targets':[{'repeat':1,'reps_min':None,'reps_max':None,'load_kg':None,'seconds':minutes*60,
                    'distance_m':None,'rest_seconds':0,'effort':'Easy conversational effort','set_type':'working'}]}])
    if 'posing' in (profile.get('specific_focus', '')+' '+profile.get('event_type', '')).lower():
        for day in design['gym_days'][:2]:
            session=by_day[day]
            limit = limit_for(day)
            if limit is None or session_seconds(session)+660 <= limit*60:
                session['exercises'].append({'name':'Posing practice','kind':'timed','optional':False,'load_reference':None,
                    'instructions':'Practise familiar required poses with comfortable breathing; follow your competition coach’s feedback.',
                    'targets':[{'repeat':1,'reps_min':None,'reps_max':None,'load_kg':None,'seconds':600,'distance_m':None,
                        'rest_seconds':0,'effort':'Comfortable skill practice','set_type':'working'}]})
    for session in workouts:
        if not session['exercises']:
            session.update(focus='Rest', session_type='rest'); continue
        if session['exercises'][0]['kind'] == 'running': continue
        estimate = math.ceil(session_seconds(session)/60)
        limit = limit_for(session['day_name'])
        session['duration_minutes'] = min(limit, estimate) if limit is not None else estimate
        for exercise in session['exercises']:
            if exercise['kind'] != 'resistance': continue
            load, reference = measured_load(context, exercise['exercise_key'], exercise['targets'][0])
            exercise['targets'][0]['load_kg'] = load; exercise['load_reference'] = reference
    errors, ledger = validate_budget(workouts, budget)
    if errors: raise ValueError(' '.join(errors))
    budget['achieved_groups'] = ledger
    budget.setdefault('anchor_groups', {g:c['equivalent_sets'] for g,c in ledger.items()})
    budget['shortfalls'] = [g for g,c in ledger.items() if c['equivalent_sets']+.5 < budget['groups'][g]['target_sets']]
    rationale = ('Starting workload is based on the selected goal, experience and reported weekly tolerance. '
                 'Exercise overlap counts toward the group budget. Available time and equipment limit the starting dose; increases require logged results.')
    progression = {'increase':'After completed upper-rep targets, confident technique and good recovery, consider one small load or rep change. Never progress from missing logs.',
                   'hold':'Repeat the same routine and prescription when progress evidence is incomplete or technique/recovery is uncertain.',
                   'reduce':'Reduce manageable work when recovery or performance deteriorates; clarify new pain or illness before prescribing through it.'}
    intents = ['Establish this manageable starting prescription. '+progression['hold'],
               'Keep the same exercises and review actual results. '+progression['increase'],
               'Progress only when the actual results justify it. '+progression['hold'],
               'Review the block without automatically changing the routine. '+progression['reduce']]
    strategy = {'phase':budget['phase'], 'rationale':rationale, 'source_ids':budget['source_ids'],
        'workload_budget':budget, 'target_origin':'preselected_goal_specific_budget', 'progression':progression, 'week_intents':intents,
        'sessions':[{'day_name':s['day_name'],'focus':s['focus'],'exercise_keys':[e['exercise_key'] for e in s['exercises'] if e['kind']=='resistance']} for s in workouts],
        'muscle_targets':[{'muscle':m,'min_sets':0,'max_sets':math.ceil(budget['groups'][next(g for g,ms in GROUPS.items() if m in ms)]['max_sets']),
                          'rationale':'The independent group budget includes direct and supporting work; regional muscles are not separate full-dose requirements.'} for m in MUSCLES]}
    if budget['shortfalls']:
        assessment += ' Some starting doses are below the reference target to respect time, equipment or calibration; review your response before adding work.'
    return {'decision':'programme','plan_name':'Muscle-building foundation' if profile['primary_goal']=='hypertrophy' else 'Strength foundation',
            'assessment':assessment,'questions':[],'strategy':strategy,
            'weeks':[{'week':i+1,'intent':intent,'workouts':deepcopy(workouts)} for i,intent in enumerate(intents)]}


def prepare_existing_strategy(base, context):
    """Add transparent accounting to an older routine without choosing new exercises."""
    if base.get('strategy'): return base, []
    result=deepcopy(base); budget=deepcopy(context.get('workload_budget') or make_budget(context))
    for week in result['weeks']:
        for session in week['workouts']:
            for exercise in session['exercises']:
                if exercise['kind']=='resistance':
                    entry=BY_KEY.get(exercise.get('exercise_key')) or resolve(exercise['name'])
                    if not entry:
                        # Accept an explicit named answer to the previous identity
                        # question; never guess a variant from demographic data.
                        reply=' '+normalise(context.get('feedback',''))+' '
                        original=' '+normalise(exercise['name'])+' '
                        matches=[]
                        for candidate in available(context):
                            terms=[normalise(n) for n in (candidate['name'],*candidate['aliases'])]
                            named=[term for term in terms if ' '+term+' ' in reply]
                            compatible=len(set(normalise(candidate['name']).split()) & set(original.split()))>=2 or any(' '+normalise(alias)+' ' in original for alias in candidate['aliases'])
                            if named and compatible: matches.append((max(map(len,named)),candidate))
                        if matches:
                            best=max(score for score,_ in matches)
                            chosen=[candidate for score,candidate in matches if score==best]
                            if len(chosen)==1: entry=chosen[0]
                    if not entry: return None,[f'Which exact exercise do you use for {exercise["name"]}?']
                    exercise.update(exercise_key=entry['key'],name=entry['name'])
                for target in exercise['targets']:
                    target.setdefault('set_type','warmup' if exercise['kind']=='timed' and re.search(r'warm.?up|preparation',exercise['name'],re.I) else 'working')
    progression={'increase':'Progress only after completed targets with confident technique and good recovery.',
                 'hold':'Retain the current prescription when results or recovery are uncertain.',
                 'reduce':'Reduce manageable work after poor recovery, and clarify any new pain before proceeding.'}
    result['strategy']={'phase':budget['phase'],'rationale':'Retain the established exercise identities while adding the current independent workload and recovery checks.',
        'source_ids':budget['source_ids'],'workload_budget':budget,'progression':progression,
        'week_intents':[w['intent'] for w in result['weeks']],
        'sessions':[{'day_name':s['day_name'],'focus':s['focus'],'exercise_keys':[e['exercise_key'] for e in s['exercises'] if e['kind']=='resistance']} for s in result['weeks'][0]['workouts']],
        'muscle_targets':[{'muscle':m,'min_sets':0,'max_sets':math.ceil(budget['groups'][next(g for g,ms in GROUPS.items() if m in ms)]['max_sets']),
            'rationale':'Preserve the established routine within the independently chosen group workload guard.'} for m in MUSCLES]}
    return result,[]
