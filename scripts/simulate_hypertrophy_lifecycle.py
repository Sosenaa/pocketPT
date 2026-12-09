"""26-week closed-loop SOFTWARE simulation, never a physiological prediction.

Fresh disposable SQLite + actual Flask APIs + fixture initial proposals. Synthetic
observations are scripted challenges/controls, NOT evidence of physical efficacy.
No --db, model or live option exists; network and live SDK creation are denied.
"""
import argparse
from contextlib import closing
from copy import deepcopy
from datetime import date,timedelta,datetime,timezone
import json
import hashlib
from pathlib import Path
import sys
import sqlite3
import tempfile
import traceback
import platform
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))

CASES=[('successful_progression','intermediate',4,60),('performance_plateau','advanced',4,60),
    ('poor_recovery','intermediate',4,60),('insufficient_stimulus','intermediate',4,60),
    ('missed_sessions','beginner',3,45),('reduced_availability','intermediate',4,60),
    ('equipment_change','intermediate',4,60),('muscle_priority','advanced',4,60),
    ('extended_interruption','intermediate',4,60),('conflicting_evidence','intermediate',3,60),
    ('incomplete_logs','intermediate',4,60),('phase_transitions','beginner',3,45),
    ('declining_performance','intermediate',4,60),('exercise_preference','intermediate',4,60)]


def run(weeks,selected=None):
    import test_plan_workflows as fixture
    import training_coach as coach
    from coaching.adapters.lifecycle_store import migrate_lifecycle
    from coaching.adapters.provider import MockProvider
    from coaching.adapters.bootstrap import default_registry
    from coaching_fixture_data import prescription_fixture
    from coaching.resistance.prescriptions import external_load_supported
    from test_coaching_roadmap import roadmap_fixture
    harness=fixture.PlanWorkflowTests();harness.setUp()
    # The fixture bootstrap is copied immediately to a fresh OS temp database.
    # Avoid synchronising thousands of disposable transactions through OneDrive.
    original_directory=harness.directory
    isolated=tempfile.TemporaryDirectory(prefix='pocketpt-stage5-')
    with closing(harness.connection()) as source,closing(sqlite3.connect(Path(isolated.name)/'tracking.db')) as destination:
        source.backup(destination)
    harness.directory=isolated
    clock=[date(2027,1,3)];provider_tasks=[]
    def respond(task):
        provider_tasks.append(task.name)
        if task.name=='coaching_roadmap_v1':
            phase=task.payload['budget']['phase'];horizon=1 if phase=='calibration' else 6 if task.payload['profile']['experience']=='advanced' else 3
            result=roadmap_fixture(horizon)
            result['phases'][0]['horizon_reason']='Review the uncertain baseline early.' if horizon==1 else 'Use a stable repeated exposure window based on the reported established routine, with earlier concern review.'
            return result
        if task.name=='hypertrophy_prescription_v1':return prescription_fixture(task.payload)
        if task.name=='coaching_block_review_v1':return {'decision':'approve','assessment':'Deterministic simulation fixture review, not live AI or qualified coaching validation.','issues':[]}
        raise AssertionError('Adaptive review must not call a paid/model provider: '+task.name)
    patches=[patch('app.current_day',side_effect=lambda:clock[0]),patch('progress_storage.current_day',side_effect=lambda:clock[0]),
        patch('app.OpenAI',side_effect=AssertionError('No paid AI in simulation')),
        patch('socket.socket.connect',side_effect=AssertionError('No outbound network in simulation')),
        patch('socket.socket.connect_ex',side_effect=AssertionError('No outbound network in simulation'))]
    for p in patches:harness.patches.enter_context(p)
    registry=default_registry();module=registry.resolve('hypertrophy');original_review=module.review_lifecycle
    internal_errors=[];failed_validations=[]
    original_validation=module.validate_block
    def trace_validation(request,roadmap,constraints,block):
        try:return original_validation(request,roadmap,constraints,block)
        except Exception:
            failed_validations.append({'context':deepcopy(dict(request.context)),
                'roadmap':deepcopy(roadmap),'constraints':deepcopy(constraints),'block':deepcopy(block)})
            raise
    module.validate_block=trace_validation
    def trace_review(request,current):
        try:return original_review(request,current)
        except Exception:
            internal_errors.append(traceback.format_exc());raise
    module.review_lifecycle=trace_review
    harness.app.config.update(COACHING_V2_ENABLED=True,COACHING_LIFECYCLE_ENABLED=True,COACHING_V2_REGISTRY=registry,
        COACHING_V2_PROVIDER_FACTORY=lambda:MockProvider(respond))
    with closing(harness.connection()) as con:migrate_lifecycle(con)
    output={'method':'SYNTHETIC closed-loop API/persistence simulation; scripted measurements, not physiological forecasts or live AI evaluation.',
        'weeks_per_athlete':weeks,'athletes':[],'failures':[],'paid_calls':0,'qualified_coach_approval':False,
        'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'python':platform.python_version(),
        'source_sha256':{str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted([*ROOT.joinpath('backend/coaching').rglob('*.py'),
                ROOT/'backend/training_coach.py',ROOT/'backend/training_audit.py',
                ROOT/'backend/coaching_fixture_data.py',Path(__file__).resolve()])}}
    def require(response,codes=(200,201)):
        if response.status_code not in codes:raise AssertionError(f'{response.status_code}: {response.get_json()}')
        return response.get_json()
    try:
        chosen=[c for c in CASES if selected is None or c[0] in selected]
        for ordinal,(name,experience,days,minutes) in enumerate(chosen,3):
            clock[0]=date(2027,1,3);client=harness.client_for(ordinal)
            body={**fixture.PROFILE,'goal':'gain_muscle'}
            profile={**coach.default_profile(body),'primary_goal':'hypertrophy','sport':'resistance','experience':experience,
                'available_days':['Monday','Wednesday','Friday'] if days==3 else ['Monday','Tuesday','Thursday','Friday'],
                'session_minutes':minutes,'weekly_minutes':minutes*days,
                'baseline':'not sure' if experience=='beginner' else 'Synthetic reported regular resistance training with good recovery, no known limitations.'}
            if experience=='advanced':profile.update(specific_focus='Chest',baseline='Synthetic: 12 chest sets per week, regular lifting and good recovery.')
            athlete={'case':name,'synthetic':True,'initial_profile':deepcopy(profile),'reviews':[],'programme_examples':[]}
            output['athletes'].append(athlete)
            try:
                with closing(harness.connection()) as con,con:
                    con.execute('INSERT INTO users(id,username,name,lastname,email,password) VALUES (?,?,?,?,?,?)',
                        (ordinal,f'sim_{name}','Synthetic','Fixture',f'sim-{ordinal}@example.invalid','not-a-real-login'))
                    con.execute('INSERT INTO user_details(user_id,age,weight,height,gender,goal,trainingEnvironment,activity) VALUES (?,?,?,?,?,?,?,?)',
                        (ordinal,body['age'],body['weight'],body['height'],body['gender'],body['goal'],body['trainingEnvironment'],body['activity']))
                coach.save_profile(ordinal,profile)
                initial=require(client.post('/api/coaching/v1/roadmap-proposals',json={'discipline_id':'hypertrophy',
                    'goal':{'objective':'build_muscle'},'request_key':f'simulation-initial-{ordinal:04d}','start_date':'2027-01-04'}))
                require(client.post(f'/api/coaching/v1/proposals/{initial["roadmap_id"]}/accept',json={'expected_revision':0}))
                athlete['programme_examples'].append({'when':'initial','programme':initial['block'],'roadmap':initial['roadmap']})
                first_snapshot=None;example_actions=set();start_tasks=len(provider_tasks)
                for week in range(1,weeks+1):
                    print(f'SYNTHETIC {name}: week {week}/{weeks}',flush=True)
                    start=date(2027,1,4)+timedelta(weeks=week-1)
                    if name=='reduced_availability' and week==7:
                        profile.update(available_days=['Monday','Thursday'],session_minutes=45,weekly_minutes=90);coach.save_profile(ordinal,profile)
                    if name=='equipment_change' and week==8:
                        profile['equipment']='No barbell or rack';coach.save_profile(ordinal,profile)
                    if name=='muscle_priority' and week==7:
                        profile['specific_focus']='Balanced';coach.save_profile(ordinal,profile)
                    if name=='muscle_priority' and week==17:
                        profile['specific_focus']='Chest';coach.save_profile(ordinal,profile)
                    paused=name=='extended_interruption' and 8<=week<=11
                    for day_offset in range(7):
                        clock[0]=start+timedelta(days=day_offset);day=clock[0].isoformat()
                        plan=require(client.get('/api/getTrainingPlan?date='+day))
                        workout=next((s for s in plan.get('workouts',[]) if s['day_name']==clock[0].strftime('%A')),None)
                        if not workout or not workout['exercises'] or paused:continue
                        if name=='missed_sessions' and 4<=week<=6 and day_offset==4:continue
                        for e in workout['exercises']:
                            plateau=name in ('performance_plateau','insufficient_stimulus') and week>=4
                            conflict=name=='conflicting_evidence' and 9<=week<=12
                            poor=name=='poor_recovery' and 5<=week<=8
                            partial=name=='incomplete_logs' and 9<=week<=12
                            decline=name=='declining_performance' and 9<=week<=11
                            rows=[]
                            for index,t in enumerate(e['prescription']['targets']):
                                complete=not (partial and index==len(e['prescription']['targets'])-1)
                                rows.append({'id':str(index),'weight':(t['load_kg'] if t['load_kg'] is not None else 25 if external_load_supported(e['prescription']['exercise_key']) else 0) if complete else None,
                                    'reps':(max(1,t['reps_min']-1-(week-9)*2-day_offset//3) if decline else t['reps_min'] if plateau or poor else t['reps_max']) if complete else None,
                                    'seconds':None,'rpe':9.5 if conflict else 9 if poor else 5 if name=='insufficient_stimulus' and week>=4 else 8 if plateau else 7,
                                    'completed':complete})
                            require(client.put(f'/api/trainingDiary/exercises/{e["exercise_id"]}',json={'date':day,'expected_revision':0,'sets':rows}))
                        if first_snapshot is None:
                            first_snapshot={'date':day,'plan':require(client.get('/api/getTrainingPlan?date='+day)),
                                'actuals':require(client.get('/api/trainingDiary?date='+day))}
                    clock[0]=start+timedelta(days=6);end=clock[0].isoformat()
                    current=require(client.get('/api/coaching/v1/roadmaps/current'))['current']
                    plan=require(client.get('/api/getTrainingPlan?date='+end))
                    keys=sorted({e['prescription']['exercise_key'] for s in plan.get('workouts',[]) for e in s['exercises']})
                    report={'schema_version':1,'observed_on':end,'recovery':'poor' if name=='poor_recovery' and 5<=week<=8 else 'good',
                        'technique':'confident','difficulty':'manageable','energy':'good','sleep':'adequate',
                        'limitations':{'status':'none','avoid_exercises':[]},'interruption_days':(week-7)*7 if paused else 0,
                        'phase_review_requested':name=='phase_transitions' and week in (8,20),
                        'exercise_feedback':[{'exercise_key':k,'effort':'too_easy' if name=='insufficient_stimulus' and week>=4 else 'appropriate',
                            'load_increment_kg':2.5,'plateau_reviewed':name=='performance_plateau' and week==6} for k in keys]}
                    if name=='exercise_preference' and week==8:
                        report['preferences']={'avoid':['machine_lateral_raise'],'prefer':[]}
                    require(client.post('/api/coaching/v1/review-reports',json={'request_key':f'sim-report-{ordinal:04d}-{week:04d}','report':report}))
                    decision=require(client.post('/api/coaching/v1/reviews',json={'feedback':'good recovery' if report['recovery']=='good' else 'poor recovery'}))
                    if decision['status']=='adaptation_proposal':
                        require(client.post(f'/api/coaching/v1/reviews/{decision["decision_id"]}/accept',json={'expected_revision':current['revision']}))
                        if decision['action'] not in example_actions:
                            athlete['programme_examples'].append({'when':f'week-{week}','action':decision['action'],
                                'programme':decision['proposed_block'],'roadmap':decision['proposed_roadmap']});example_actions.add(decision['action'])
                    if name in ('incomplete_logs','missed_sessions') and ((name=='incomplete_logs' and 9<=week<=12) or (name=='missed_sessions' and 4<=week<=6)):
                        assert decision.get('action')=='maintain', 'Incomplete/missed measurements must not earn progression.'
                    if name=='conflicting_evidence' and 9<=week<=12:
                        assert decision.get('action') in ('assess_conflict','maintain'), 'Conflicting effort cannot earn progression.'
                    if name=='poor_recovery' and 5<=week<=8:
                        assert decision.get('action') in ('reduce','maintain'), 'Poor recovery must not increase demand.'
                    if name=='declining_performance' and 9<=week<=11:
                        assert decision.get('action') in ('assess_performance','maintain','assess_plateau'), 'Below-target decline must not earn progression.'
                    if name=='exercise_preference' and week>=9:
                        assert 'machine_lateral_raise' not in keys,'An explicitly avoided exercise reappeared.'
                    athlete['reviews'].append({k:deepcopy(v) for k,v in decision.items() if k not in
                        ('proposed_block','proposed_roadmap','before_roadmap','context_token','profile_snapshot')})
                    assert len(provider_tasks)==start_tasks,'Adaptive reviews must not call the initial/model provider.'
                assert first_snapshot
                dated=require(client.get('/api/getTrainingPlan?date='+first_snapshot['date']))
                # The compatibility API deliberately recalculates this one label
                # from current preferences; it is not a historical prescription.
                dated.get('coaching',{}).pop('profile_status',None)
                first_snapshot['plan'].get('coaching',{}).pop('profile_status',None)
                assert dated==first_snapshot['plan'],'Dated prescription changed.'
                assert require(client.get('/api/trainingDiary?date='+first_snapshot['date']))==first_snapshot['actuals'],'Recorded actual history changed.'
                athlete['history_preserved']=True;athlete['actions']=sorted({r.get('action','unknown') for r in athlete['reviews']})
                required={'successful_progression':'progress','performance_plateau':'assess_plateau','poor_recovery':'reduce',
                    'insufficient_stimulus':'progress','missed_sessions':'maintain','reduced_availability':'revise_roadmap',
                    'equipment_change':'substitute','muscle_priority':'revise_roadmap','extended_interruption':'recalibrate',
                    'conflicting_evidence':'assess_conflict','incomplete_logs':'maintain','phase_transitions':'transition',
                    'declining_performance':'assess_performance','exercise_preference':'substitute'}[name]
                assert required in athlete['actions'],f'The intended {required} behaviour was not demonstrated.'
                athlete['decision_count']=len(require(client.get('/api/coaching/v1/decisions'))['decisions'])
            except Exception as error:
                failure={'case':name,'week':len(athlete['reviews'])+1,'error':str(error),'traceback':traceback.format_exc()}
                if internal_errors:failure['internal_trace']=internal_errors[-1]
                if failed_validations:failure['failed_validation']=failed_validations[-1]
                output['failures'].append(failure);athlete['history_preserved']='not established after failure'
        output['fixture_initial_provider_tasks']=len(provider_tasks)
        output['review_points']=sum(len(a['reviews']) for a in output['athletes'])
        output['passed']=not output['failures'] and all(len(a['reviews'])==weeks for a in output['athletes'])
        return output
    finally:
        harness.tearDown();original_directory.cleanup()


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--weeks',type=int,default=26)
    parser.add_argument('--cases',nargs='+',choices=[c[0] for c in CASES],help='Replay selected synthetic cases; default runs the complete matrix.')
    parser.add_argument('--attempt-prefix',choices=['stage5','stage6'],default='stage5')
    parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    if not 24<=args.weeks<=52:parser.error('Use 24–52 synthetic weeks per athlete.')
    data=run(args.weeks,args.cases);args.output.parent.mkdir(parents=True,exist_ok=True)
    # Always retain an immutable attempt alongside the requested latest report.
    attempt=ROOT/'.training-evaluation'/(args.attempt_prefix+'-attempt-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')+'.json')
    attempt.parent.mkdir(exist_ok=True);body=json.dumps(data,indent=2)+'\n'
    attempt.write_text(body,encoding='utf-8');args.output.write_text(body,encoding='utf-8')
    print(json.dumps({'passed':data['passed'],'athletes':len(data['athletes']),'review_points':data['review_points'],
        'failures':data['failures'],'retained_attempt':str(attempt),'paid_calls':0}))
    raise SystemExit(0 if data['passed'] else 1)


if __name__=='__main__':main()
