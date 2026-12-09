"""Pure bounded edits preserving canonical identity, effort and target provenance."""
from copy import deepcopy


def sync_typed(exercise):
    old=exercise.get('typed_prescription',{}).get('sets',[])
    rows=[]
    for index,t in enumerate(exercise['targets']):
        prior=old[min(index,len(old)-1)] if old else {}
        rows.append({k:t[k] for k in ('repeat','reps_min','reps_max','load_kg','rest_seconds','set_type')}|
            {'rir':prior.get('rir'),'effort':prior.get('effort',t.get('effort','Use manageable controlled technique.'))})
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
