"""Synthetic review probes derived from a retained GENERATED block, never outcomes.

Reuses real PlanningService/specialist validation; no client or real database.
The initial block may be a live output or an explicit offline fixture. Observed
weights/reps/recovery below are labelled test inputs, not predicted responses.
"""
from copy import deepcopy
from datetime import date,timedelta
import json
from pathlib import Path
from coaching.adapters.bootstrap import default_registry
from coaching.adapters.provider import MockProvider
from coaching.contracts import Owner
from coaching.planning import PlanningService
from coaching.resistance.assessment import validate_report
from coaching.resistance.prescriptions import external_load_supported

DAYS=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')
SCENARIOS=('no_actuals','positive_results','poor_recovery','incomplete_results','plateau','equipment_change','preference_change')


def review_generated_programme(case,outcome,directory,repository_type):
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True);result=[]
    for scenario in SCENARIOS:
        folder=directory/scenario;folder.mkdir(exist_ok=True)
        ctx=deepcopy(case['input']);block=deepcopy(outcome['block']);roadmap=deepcopy(outcome['roadmap'])
        start=date.fromisoformat(ctx['effective_from']);end=start+timedelta(weeks=len(block['weeks']))
        block['coaching_metadata']={'engine_version':4,'profile':deepcopy(ctx['profile']),
            'training_environment':ctx['body_details']['trainingEnvironment'],'effective_from':start.isoformat(),
            'exercise_preferences':deepcopy(ctx.get('exercise_preferences',{}))}
        current={'id':1,'revision':1,'discipline_id':'hypertrophy','roadmap':roadmap,'plan_id':1}
        ctx.update(previous_programme=block,effective_from=end.isoformat(),recent_results=[],scheduled_history=[],
            review_report_history=[],_lifecycle_enabled=True)
        feedback={};identifier=0
        for wi,week in enumerate(block['weeks']):
            for session in week['workouts']:
                if not session['exercises'] or session.get('optional'):continue
                day=start+timedelta(weeks=wi,days=(DAYS.index(session['day_name'])-start.weekday())%7);ids=[]
                for exercise in session['exercises']:
                    identifier+=1;ids.append(identifier);key=exercise['exercise_key']
                    targets=[t for t in exercise['targets'] for _ in range(t['repeat'])]
                    actual=[{'completed':True,'weight':t['load_kg'] if t['load_kg'] is not None else 25 if external_load_supported(key) else 0,
                        'reps':t['reps_min'] if scenario=='plateau' else t['reps_max'],'rpe':8 if scenario=='plateau' else 7} for t in targets]
                    ctx['recent_results'].append({'exercise_id':identifier,'date':day.isoformat(),'name':exercise['name'],
                        'is_complete':True,'prescription':deepcopy(exercise),'sets':actual})
                    feedback[key]={'exercise_key':key,'effort':'appropriate','load_increment_kg':2.5,'plateau_reviewed':False}
                ctx['scheduled_history'].append({'date':day.isoformat(),'completed':True,'optional':False,'required_exercise_ids':ids})
        raw={'schema_version':1,'observed_on':(end-timedelta(days=1)).isoformat(),'recovery':'poor' if scenario=='poor_recovery' else 'good',
            'technique':'confident','energy':'good','difficulty':'manageable','sleep':'adequate',
            'limitations':{'status':'none','avoid_exercises':[]},'exercise_feedback':list(feedback.values())}
        ctx['review_report']=validate_report(raw,end);ctx['review_report_reference']='synthetic-generated-block-review'
        ctx['checkins']=[{**ctx['review_report'],'week_end':raw['observed_on']}]
        if scenario=='no_actuals':ctx['recent_results']=[]
        if scenario=='incomplete_results' and ctx['recent_results']:
            ctx['recent_results'][-1]['is_complete']=False;ctx['recent_results'][-1]['sets'][-1]['completed']=False
        if scenario=='equipment_change':ctx['profile']['equipment']+='; No barbell or rack'
        if scenario=='preference_change':
            chosen=next(iter(feedback))
            previous=ctx.get('exercise_preferences',{'avoid':[],'prefer':[]})
            ctx['exercise_preferences']={'avoid':sorted(set(previous['avoid'])|{chosen}),'prefer':[k for k in previous['prefer'] if k!=chosen]}
        folder.joinpath('input.json').write_text(json.dumps({'synthetic':True,'scenario':scenario,'context':ctx},indent=2),encoding='utf-8')
        provider=MockProvider(lambda task:(_ for _ in ()).throw(AssertionError('Adaptive probes must make zero model tasks.')))
        try:
            repo=repository_type(folder,current)
            decision=PlanningService(default_registry(),repo).review(Owner(1),ctx,'poor recovery' if scenario=='poor_recovery' else 'good recovery',provider)
            assert not provider.tasks
            if scenario in ('no_actuals','incomplete_results'):assert decision.get('action')=='maintain' and not decision['changes']
            if scenario=='poor_recovery':assert decision.get('action') not in ('progress','transition')
            result.append({'scenario':scenario,'status':decision['status'],'action':decision.get('action'),'provider_tasks':0})
        except Exception as error:
            folder.joinpath('failure.json').write_text(json.dumps({'type':type(error).__name__,'message':str(error),'synthetic':True},indent=2),encoding='utf-8')
            raise
    directory.joinpath('summary.json').write_text(json.dumps({'synthetic_observations':True,'physiological_outcomes':False,
        'initial_programme_source':outcome.get('provider_mode'),'scenarios':result},indent=2),encoding='utf-8')
    return result
