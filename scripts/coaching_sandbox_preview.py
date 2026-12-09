"""Routes installed ONLY by the disposable loopback preview executable.

Never imported/installed by the production app. No arbitrary DB/path/provider
options, real athlete impersonation or paid generation. Clock/seed controls are
explicit test actions and use the authenticated disposable account only.
"""
from contextlib import closing
from datetime import date,timedelta
from flask import jsonify,request,session


def install_sandbox(app,connect,clock,real_today):
    @app.get('/api/coaching-sandbox/status')
    def sandbox_status():
        active=False
        if session.get('id'):
            with closing(connect()) as con:active=bool(con.execute('SELECT id FROM coaching_roadmaps WHERE user_id=? AND status="active"',(session['id'],)).fetchone())
        return jsonify({'fixture_only':True,'paid_calls_enabled':False,'date':clock[0].isoformat(),
            'real_today':real_today.isoformat(),'username':session.get('username'),'has_roadmap':active})

    @app.post('/api/coaching-sandbox/clock')
    def sandbox_clock():
        if not session.get('id'):return jsonify({'error':'Sign into a disposable test account.'}),401
        try:
            payload=request.get_json(silent=True)
            if not isinstance(payload,dict) or set(payload)!={'date'}:raise ValueError()
            chosen=date.fromisoformat(payload['date'])
            if not real_today-timedelta(days=60)<=chosen<=real_today:raise ValueError()
        except (ValueError,TypeError,KeyError):return jsonify({'error':'Choose an isolated test date within the last 60 days.'}),422
        clock[0]=chosen
        return jsonify({'fixture_only':True,'date':chosen.isoformat()})

    @app.post('/api/coaching-sandbox/seed-observations')
    def seed_observations():
        if not session.get('id'):return jsonify({'error':'Sign into a disposable test account.'}),401
        payload=request.get_json(silent=True)
        if payload!={'confirm_synthetic':True}:return jsonify({'error':'Explicitly confirm these are synthetic test observations.'}),422
        from coaching.resistance.prescriptions import external_load_supported
        with closing(connect()) as con:
            row=con.execute('SELECT effective_from FROM training_plans WHERE user_id=? ORDER BY id DESC LIMIT 1',(session['id'],)).fetchone()
        if not row or not row[0]:return jsonify({'error':'Accept an isolated coaching proposal first.'}),409
        start=date.fromisoformat(row[0]);end=clock[0]
        if not 0<=(end-start).days<=60:return jsonify({'error':'Test observation window is outside this sandbox.'}),422
        owner=session['id'];count=0
        with app.test_client() as client:
            with client.session_transaction() as owned:owned['id']=owner
            for offset in range((end-start).days+1):
                day=start+timedelta(days=offset);key=day.isoformat()
                plan=client.get('/api/getTrainingPlan?date='+key).get_json()
                diary=client.get('/api/trainingDiary?date='+key).get_json()
                done={str(e['exercise_id']) for e in diary.get('completions',[])}
                workout=next((s for s in plan.get('workouts',[]) if s['day_name']==day.strftime('%A')),None)
                for exercise in (workout or {}).get('exercises',[]):
                    if str(exercise['exercise_id']) in done:continue
                    p=exercise.get('prescription')
                    if not p or p['kind']!='resistance':continue
                    values=[{'id':str(i),'weight':t['load_kg'] if t['load_kg'] is not None else 25 if external_load_supported(p['exercise_key']) else 0,
                        'reps':t['reps_max'],'seconds':None,'rpe':7,'completed':True} for i,t in enumerate(p['targets'])]
                    response=client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}',json={'date':key,'expected_revision':0,'sets':values})
                    if response.status_code!=200:return jsonify({'error':'Synthetic logging stopped; existing actuals were not overwritten.'}),409
                    count+=1
        return jsonify({'synthetic':True,'exercises_added':count,'physiological_outcomes':False,
            'message':'Scripted test results only. No actual athlete performance is implied.'})
