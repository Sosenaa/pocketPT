"""Catalogue-only replacements for an unlogged shared training slot."""
from contextlib import closing
import json
import re

from exercise_catalogue import BY_KEY
from coaching.capabilities import eligible as capability_eligible
from progress_storage import current_day
from tracking_dates import positive_id, validate_date, TrackingNotFound
from training_diary import SetConflict
from training_adjustments import effective_exercise
from .service import Service
from .shared_store import SharedDatabaseStore


def _slot(con, owner, exercise_id, day):
    from .cohort import training_enabled
    if not training_enabled():
        raise SetConflict('Training changes are temporarily disabled.')
    service=Service(SharedDatabaseStore(owner))
    state=service.state(con)
    if state['paused']:
        raise SetConflict('Training changes are paused for this account.')
    screen=con.execute('SELECT assessment_id,body_json FROM alpha_screens WHERE id=? AND owner_id=?',
                       (state['screen_id'],owner)).fetchone()
    if (not screen or screen['assessment_id']!=state['assessment_id']
            or json.loads(screen['body_json']).get('status')!='completed_no_reported_concerns'):
        raise SetConflict('Review your current readiness before changing an exercise.')
    from . import concerns
    if concerns.unresolved(con,owner,current_day()):
        raise SetConflict('Review reported training concerns before changing an exercise.')
    plan=service._plan(con)
    if not plan or not plan['active']:
        raise SetConflict('Open your active reviewed programme.')
    workout=next((w for w in plan['workouts'] if w['date']==day and any(e['exercise_id']==exercise_id for e in w['exercises'])),None)
    if not workout:
        raise TrackingNotFound('This exercise is not in the selected active workout.')
    row=con.execute('SELECT * FROM exercises WHERE id=? AND workout_id=?',(exercise_id,workout['id'])).fetchone()
    if not row:
        raise TrackingNotFound('Exercise not found.')
    if con.execute('SELECT 1 FROM exercise_completions WHERE user_id=? AND entry_date=? AND exercise_id=?',(owner,day,exercise_id)).fetchone() or con.execute('SELECT 1 FROM exercise_logs WHERE user_id=? AND exercise_id=? AND COALESCE(logged_on,date(created_at))=?',(owner,exercise_id,day)).fetchone() or con.execute('SELECT 1 FROM completed_workouts WHERE user_id=? AND workout_id=? AND COALESCE(completed_on,date(create_at))=?',(owner,workout['id'],day)).fetchone():
        raise SetConflict('This exercise already has saved results. Choose an unlogged exercise.')
    current=effective_exercise(con,owner,day,row)
    prescription=json.loads(current['prescription_json'])
    original=BY_KEY.get(prescription.get('exercise_key'))
    if not original or prescription.get('kind')!='resistance':
        raise ValueError('Catalogue replacement is unavailable for this exercise.')
    assessment=con.execute('SELECT body_json FROM alpha_assessments WHERE id=(SELECT assessment_id FROM alpha_state WHERE owner_id=?) AND owner_id=?',(owner,owner)).fetchone()
    if not assessment:
        raise SetConflict('Review your current training assessment first.')
    context=json.loads(assessment['body_json'])
    screening=json.loads(screen['body_json'])
    context['capabilities']=screening.get('capabilities')
    context['readiness_answers']=screening['answers']
    from coaching.disciplines.hypertrophy_readiness import readiness_concern
    if readiness_concern(context):
        raise SetConflict('Review your current capabilities and restrictions before changing this exercise.')
    used={e['prescription']['exercise_key'] for e in workout['exercises']}
    past=con.execute('SELECT history_json FROM exercise_replacements WHERE user_id=? AND entry_date=? AND exercise_id=?',(owner,day,exercise_id)).fetchone()
    history=json.loads(past['history_json']) if past else [row['exercise_name']]
    from exercise_catalogue import resolve
    used.update(e['key'] for name in history if (e:=resolve(name)))
    options=[e for e in capability_eligible(context) if e['key'] not in used and e['pattern']==original['pattern']
             and e['primary']==original['primary']]
    from .catalogue import enrich, ALIGNED
    def variant(entry):
        detail=enrich(entry,ALIGNED)
        return tuple(detail[field] for field in ('angle','execution_position','unilateral','grip'))
    original_variant=variant(original)
    options=[e for e in options if variant(e)==original_variant]
    return current,options,history


def alternatives(owner,exercise_id,day):
    positive_id(exercise_id)
    day=validate_date(day).isoformat()
    if day<current_day().isoformat():
        raise ValueError('Choose today or a later session.')
    with closing(SharedDatabaseStore(owner).connect()) as con:
        current,options,_=_slot(con,owner,exercise_id,day)
        return {'replacement_revision':current['replacement_revision'],
                'alternatives':[{'key':e['key'],'name':e['name']} for e in options],
                'message':None if options else 'No compatible catalogue alternative fits this workout, equipment and movement. Keep the original exercise.'}


def replace(owner,exercise_id,body):
    if not isinstance(body,dict):
        raise ValueError('Choose a catalogue alternative.')
    positive_id(exercise_id)
    day=validate_date(body.get('date')).isoformat()
    if day<current_day().isoformat():
        raise ValueError('Choose today or a later session.')
    key=body.get('exercise_key')
    request_id=body.get('request_id')
    revision=body.get('replacement_revision')
    if not isinstance(key,str) or not isinstance(request_id,str) or not re.fullmatch(r'[A-Za-z0-9_-]{16,100}',request_id) or type(revision) is not int:
        raise ValueError('Choose an alternative with a fresh request key and revision.')
    with closing(SharedDatabaseStore(owner).connect()) as con,con:
        con.execute('BEGIN IMMEDIATE')
        prior=con.execute('SELECT request_id,revision,replacement_json FROM exercise_replacements WHERE user_id=? AND entry_date=? AND exercise_id=?',(owner,day,exercise_id)).fetchone()
        if prior and prior['request_id']==request_id:
            previous=json.loads(prior['replacement_json'])
            if (prior['revision']!=revision+1 or
                    json.loads(previous['prescription_json']).get('exercise_key')!=key):
                raise SetConflict('Request key belongs to a different replacement.')
            return {'replaced':True,'idempotent':True}
        current,options,history=_slot(con,owner,exercise_id,day)
        if current['replacement_revision']!=revision:
            raise SetConflict('Exercise changed. Reload alternatives before replacing it.')
        chosen=next((e for e in options if e['key']==key),None)
        if not chosen:
            raise SetConflict('That alternative is no longer eligible. Your exercise is unchanged.')
        prescription=json.loads(current['prescription_json'])
        prescription.update(exercise_key=key,name=chosen['name'],replaces_exercise_key=prescription['exercise_key'],
                            load_reference=None)
        for target in prescription['targets']:
            target['load_kg']=None
        replacement={'exercise_name':chosen['name'],'sets':current['sets'],'reps':current['reps'],
                     'target_weight_kg':None,'prescription_json':json.dumps(prescription)}
        con.execute('''INSERT INTO exercise_replacements VALUES(?,?,?,?,?,?,?)
            ON CONFLICT(user_id,entry_date,exercise_id) DO UPDATE SET replacement_json=excluded.replacement_json,
            revision=excluded.revision,request_id=excluded.request_id,history_json=excluded.history_json''',
            (owner,day,exercise_id,json.dumps(replacement),revision+1,request_id,json.dumps(history+[chosen['name']])))
        return {'replaced':True,'replacement_revision':revision+1}
