"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""
from copy import deepcopy
from types import SimpleNamespace
from .calibration import history,reuse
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
def raw_from_wire(authority,wire):
    """Only disclosed mechanical preparation/calibration is derived. No solve/sort."""
    authority.verify();ctx=authority.context;d=authority.data;by_key={e['key']:e for e in d['matched_catalogue']}
    raw={'assessment':wire['assessment'],'split_rationale':'AI-authored complete weekly prescription within independently established requirements. No optimiser rewrite or automatic progression.',
        'workouts':{},'exceptions':[]};preparation=[]
    known={r.get('prescription',{}).get('exercise_key') for r in ctx.get('recent_results',[]) if
        history(ctx,r.get('prescription',{}).get('exercise_key'))['status']=='recent_exact' and r.get('is_complete') and any(s.get('completed') and s.get('weight') is not None for s in r.get('sets',[]))}
    for day in base.DAYS:
        session=wire['sessions'].get(day);exercises=[];patterns=set();muscles=set()
        for index,item in enumerate(session['exercises'] if session else []):
            e=by_key[item['exercise_key']];reserved=base.warmup_reservation(e,ctx['profile'],known)
            compound=e['pattern'] in catalogue.COMPOUNDS
            reused=e['pattern'] in patterns or not compound and set(e['primary'])<=muscles
            count=0 if reused else reserved
            work=[{**deepcopy(t),'load_kg':None,'effort':'Record actual repetitions, effort, technique and recovery; no automatic progression.','set_type':'working'} for t in item['working']]
            warm=([{'repeat':count,'reps_min':5,'reps_max':5,'rest_seconds':60,'rir':5,'load_kg':None,
                    'effort':'Unloaded or light graded rehearsal; load and technique need calibration.','set_type':'warmup'}] if count else [])
            exercises.append({'exercise_key':item['exercise_key'],'role':item['role'],'selection_reason':item['reason'],'load_reference':None,'sets':warm+work})
            preparation.append({'day':day,'order':index,'exercise_key':e['key'],'reserved':reserved,'actual_ramp_sets':count,
                'earlier_patterns':sorted(patterns),'earlier_prepared_muscles':sorted(muscles),'reused':reused})
            patterns.add(e['pattern']);muscles.update(e['primary']);muscles.update(e['supporting'])
        raw['workouts'][day]={'focus':session['reason'] if session else 'Rest and recovery',
            'duration_minutes':min(ctx['profile']['session_minutes'],ctx.get('session_time_limits',{}).get(day,ctx['profile']['session_minutes'])) if exercises else 0,'exercises':exercises}
    calibration=reuse(raw,ctx)
    return raw,preparation,calibration
