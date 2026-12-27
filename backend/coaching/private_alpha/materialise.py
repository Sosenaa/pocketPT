"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""
from copy import deepcopy
from types import SimpleNamespace
from .calibration import reuse
from .continuation import final_week_workouts, working
from . import catalogue
DAYS=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')

def warmup_reservation(entry,profile,known_load_keys=()):
    # Conservative model: reserve ramp-ups for every compound. Construction
    # reuses prior pattern preparation; it never needs more than this reservation.
    if entry['pattern'] in ('squat','hinge','horizontal_push','vertical_push','horizontal_pull','vertical_pull','hip_extension'):
        uncertain=entry['key'] not in known_load_keys
        return 2 if entry['skill']=='higher' or profile['experience']=='beginner' or uncertain else 1
    return 1 if entry['key'] not in known_load_keys or profile['experience']=='beginner' and entry['pattern']=='knee_flexion' else 0

base=SimpleNamespace(DAYS=DAYS,warmup_reservation=warmup_reservation)
def raw_from_wire(authority,wire,units=None,*,repeat_plan=None):
    """Only disclosed mechanical preparation/calibration is derived. No solve/sort."""
    from .authority import units_for

    authority.verify();ctx=authority.context;d=authority.data;by_key={e['key']:e for e in d['matched_catalogue']}
    raw={'assessment':wire['assessment'],'split_rationale':'AI-authored complete weekly prescription within independently established requirements. No optimiser rewrite or automatic progression.',
        'workouts':{},'exceptions':[]};preparation=[];calibration=[]
    units = units or {}
    accepted = {w['day_name']: w['exercises'] for w in final_week_workouts(repeat_plan)} if repeat_plan is not None else None
    for day in base.DAYS:
        session=wire['sessions'].get(day);exercises=[];patterns=set();muscles=set()
        items = session['exercises'] if session else []
        saved = accepted.get(day, []) if accepted is not None else None
        if saved is not None and len(saved) != len(items):
            raise ValueError('A repeat must retain the accepted exercises in each session.')
        for index,item in enumerate(items):
            key = item['exercise_key']
            e = by_key[key]
            if saved is not None:
                previous = saved[index]['prescription']
                sets = previous['typed_prescription']['sets']
                saved_work = [{field: target[field] for field in ('repeat', 'reps_min', 'reps_max', 'rest_seconds', 'rir')}
                              for target in working(sets)]
                if previous['exercise_key'] != key or saved_work != item['working']:
                    raise ValueError('A repeat must retain the accepted working prescription.')
                exercises.append({'exercise_key':key,'role':item['role'],'selection_reason':item['reason'],
                                  'sets':deepcopy(sets),'accepted_targets':deepcopy(previous['targets']),
                                  'load_reference':previous.get('load_reference'),'optional':previous.get('optional',False)})
                count = sum(t['repeat'] for t in sets if t['set_type'] == 'warmup')
                calibration.append({'day':day,'exercise_key':key,'status':'accepted_prescription_retained',
                                    'reference':None,'guidance':'Accepted load fields retained for the exact repeat.'})
                preparation.append({'day':day,'order':index,'exercise_key':key,'reserved':count,'actual_ramp_sets':count,
                                    'earlier_patterns':sorted(patterns),'earlier_prepared_muscles':sorted(muscles),'reused':False})
                patterns.add(e['pattern']);muscles.update(e['primary']);muscles.update(e['supporting'])
                continue
            work = [{**deepcopy(t), 'load_kg': None, 'effort': 'Record actual repetitions, effort, technique and recovery; no automatic progression.',
                     'set_type': 'working'} for t in item['working']]
            exercise = {'exercise_key': key, 'role': item['role'], 'selection_reason': item['reason'], 'sets': work}
            calibrated = reuse(exercise, ctx, units.get(key, units_for(key)[0]))
            calibration.append({'day': day, 'exercise_key': key, **calibrated})
            known = (key,) if calibrated['status'] == 'reused_exact' else ()
            reserved = base.warmup_reservation(e, ctx['profile'], known)
            compound=e['pattern'] in catalogue.COMPOUNDS
            reused=e['pattern'] in patterns or not compound and set(e['primary'])<=muscles
            count=0 if reused else reserved
            warm=([{'repeat':count,'reps_min':5,'reps_max':5,'rest_seconds':60,'rir':5,'load_kg':None,
                    'effort':'Unloaded or light graded rehearsal; load and technique need calibration.','set_type':'warmup'}] if count else [])
            exercise['sets'] = warm + work
            exercises.append(exercise)
            preparation.append({'day':day,'order':index,'exercise_key':e['key'],'reserved':reserved,'actual_ramp_sets':count,
                'earlier_patterns':sorted(patterns),'earlier_prepared_muscles':sorted(muscles),'reused':reused})
            patterns.add(e['pattern']);muscles.update(e['primary']);muscles.update(e['supporting'])
        raw['workouts'][day]={'focus':session['reason'] if session else 'Rest and recovery',
            'exercises':exercises}
    return raw,preparation,calibration
