"""Pure bounded edits preserving canonical identity, effort and target provenance."""
from copy import deepcopy
import re
from exercise_catalogue import BY_KEY


def external_load_supported(key):
    """Legacy kg cannot describe assistance, band tension or bodyweight setup.

    Until those units/directions have an explicit contract, no automated kg
    calibration or increment is inferred for those variants.
    """
    entry=BY_KEY.get(key,{})
    if key=='assisted_pull_up':return False
    gear=entry.get('equipment',[])
    return bool(set(gear)&{'barbell','dumbbells','ez_bar','cable'} or any(g.endswith('_machine') for g in gear))


def sync_typed(exercise):
    rows=[]
    for index,t in enumerate(exercise['targets']):
        cue=t.get('effort','Use manageable controlled technique.')
        matched=re.fullmatch(r'Leave (10|[0-9]) reps in reserve\. (.*)',cue,flags=re.DOTALL)
        rows.append({k:t[k] for k in ('repeat','reps_min','reps_max','load_kg','rest_seconds','set_type')}|
            {'rir':int(matched[1]) if matched else None,'effort':matched[2] if matched else cue})
    exercise['typed_prescription']={'schema':'resistance.sets','version':1,'sets':rows}


def working_sets(exercise):return sum(t['repeat'] for t in exercise['targets'] if t.get('set_type')=='working')


def change_working_set(exercise,delta):
    """Single scoped set edit. Never disguise working sets as warmups."""
    rows=[t for t in exercise['targets'] if t.get('set_type')=='working']
    if not rows or delta<0 and working_sets(exercise)<=1:return False
    target=rows[-1]
    if delta<0 and target['repeat']==1:exercise['targets'].remove(target)
    else:target['repeat']+=delta
    sync_typed(exercise);return True


def clone_block(programme,horizon):
    result=deepcopy(programme)
    template=deepcopy(result['weeks'][0]['workouts'])
    result['weeks']=[{'week':i+1,'intent':result['weeks'][0]['intent'],'workouts':deepcopy(template)} for i in range(horizon)]
    return result


def expand_template(block):
    for week in block['weeks'][1:]:week['workouts']=deepcopy(block['weeks'][0]['workouts'])
