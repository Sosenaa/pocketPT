"""Loopback-only, disposable coaching preview. Every AI response is a fixture.

Uses a fresh ignored SQLite database, never users.db or production. No outbound
socket connections are permitted. Stop with Ctrl+C; demo data is disposable.
"""
import argparse
from contextlib import closing
from datetime import timedelta,date
from pathlib import Path
import sqlite3
import sys
import tempfile
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'))


def fixture_response(task):
    from test_coaching_roadmap import roadmap_fixture
    if task.name=='coaching_roadmap_v1': return roadmap_fixture(2)
    if task.name=='hypertrophy_prescription_v1':
        from coaching_fixture_data import prescription_fixture
        return prescription_fixture(task.payload)
    if task.name=='coaching_block_review_v1':
        return {'decision':'approve','assessment':'Deterministic fixture approval for previewing the lifecycle only.','issues':[]}
    if task.name=='test_rowing_roadmap_v1':
        from coaching.testing.rowing import rowing_roadmap_fixture
        return rowing_roadmap_fixture(1)
    if task.name=='test_rowing_block_v1':
        return {'seconds':600,'distance_m':None,'effort':'Comfortable offline fixture; record actual time and distance.'}
    raise AssertionError(f'No offline fixture for {task.name}')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port',type=int,default=5188)
    parser.add_argument('--discipline',choices=['hypertrophy','rowing'],default='hypertrophy')
    parser.add_argument('--lifecycle',action='store_true',help='Seed synthetic past actuals for adaptive review UI.')
    parser.add_argument('--sandbox',action='store_true',help='Start the owner onboarding/assessment journey with disposable accounts and an explicit test clock.')
    args=parser.parse_args()
    if not 1024<=args.port<=65535: parser.error('Choose a non-system local port.')
    if args.lifecycle and args.discipline!='hypertrophy':parser.error('Lifecycle preview is hypertrophy only.')
    if args.sandbox and (args.lifecycle or args.discipline!='hypertrophy'):parser.error('Sandbox is a separate hypertrophy journey.')
    preview_root=ROOT/'.training-evaluation'; preview_root.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='coaching-preview-',dir=preview_root) as directory:
        database_path=Path(directory)/'fixture.db'
        def connect():
            con=sqlite3.connect(database_path); con.row_factory=sqlite3.Row; return con
        import database
        with patch.object(database,'get_db_connection',side_effect=connect),patch('socket.socket.connect',side_effect=RuntimeError('Outbound network disabled in fixture preview')):
            import app as host
            from coaching.adapters.sqlite_store import migrate
            from coaching.adapters.lifecycle_store import migrate_lifecycle
            from coaching.adapters.provider import MockProvider
            from progress_storage import current_day
            from werkzeug.security import generate_password_hash
            import training_coach as coach
            from flask import send_from_directory
            database.create_tables()
            with closing(connect()) as con,con:
                migrate(con)
                if args.lifecycle or args.sandbox:migrate_lifecycle(con)
                con.execute('INSERT INTO users(id,username,name,lastname,email,password) VALUES (1,?,?,?, ?,?)',
                    ('coaching-demo','Demo','Fixture','fixture@example.invalid',generate_password_hash('demo-only-local')))
                con.execute('''INSERT INTO user_details(user_id,age,weight,height,gender,goal,trainingEnvironment,activity)
                    VALUES (1,32,90,174,'male','gain_muscle','full_gym','medium_activity')''')
            profile={**coach.default_profile({}),'primary_goal':'hypertrophy','sport':'resistance','experience':'intermediate',
                'available_days':['Monday','Tuesday','Thursday','Friday'],'session_minutes':60,
                'specific_focus':'Chest','baseline':'Synthetic demo: regular lifting on four days, good recovery, no measured loads.'}
            coach.save_profile(1,profile)
            from coaching.adapters.bootstrap import default_registry
            registry=default_registry()
            if args.discipline=='rowing':
                from coaching.testing.rowing import TestRowing
                registry.register(TestRowing())
                coach.save_profile(1,{**profile,'primary_goal':'endurance','sport':'other','specific_focus':'',
                    'baseline':'Self-reported comfortable ten-minute indoor rowing; no race pace.'})
            def preview_response(task):
                if (args.lifecycle or args.sandbox) and task.name=='coaching_roadmap_v1':
                    from test_coaching_roadmap import roadmap_fixture
                    return roadmap_fixture(3)
                return fixture_response(task)
            host.app.config.update(TESTING=False,SECRET_KEY='disposable-loopback-fixture-only',
                COACHING_V2_ENABLED=True,COACHING_V2_REGISTRY=registry,
                COACHING_LIFECYCLE_ENABLED=args.lifecycle or args.sandbox,
                COACHING_V2_PROVIDER_FACTORY=lambda:MockProvider(preview_response))
            # Both constructor guards and socket denial prevent accidental live use
            # through other existing routes in this isolated development process.
            host.OpenAI=lambda **kwargs: (_ for _ in ()).throw(RuntimeError('Live providers disabled in fixture preview'))
            @host.app.get('/assets/<path:name>')
            def assets(name): return send_from_directory(ROOT/'dist/assets',name)
            @host.app.get('/brand/<path:name>')
            def brand(name): return send_from_directory(ROOT/'dist/brand',name)
            @host.app.get('/CoachingPreview')
            @host.app.get('/Login')
            @host.app.get('/Dashboard')
            @host.app.get('/TrainingPlan')
            @host.app.get('/CoachingSandbox')
            def frontend(): return send_from_directory(ROOT/'dist','index.html')
            if args.sandbox:
                from coaching_sandbox_preview import install_sandbox
                from flask import session,jsonify
                real_today=date.today();clock=[real_today-timedelta(days=15)]
                install_sandbox(host.app,connect,clock,real_today)
                print(f'FIXTURE-ONLY OWNER JOURNEY: http://127.0.0.1:{args.port}/CoachingSandbox')
                print('Create a disposable account in that screen. No paid requests; do not use production credentials.')
                with patch('app.current_day',side_effect=lambda:clock[0]),patch('progress_storage.current_day',side_effect=lambda:clock[0]):
                    host.app.run(host='127.0.0.1',port=args.port,debug=False,use_reloader=False)
                return
            with host.app.test_client() as client:
                with client.session_transaction() as session: session['id']=1
                today=current_day();start=today+timedelta(days=1)
                if args.lifecycle:start=today-timedelta(days=14+today.weekday())
                seed_clock=start-timedelta(days=1) if args.lifecycle else today
                with patch('app.current_day',return_value=seed_clock),patch('progress_storage.current_day',return_value=seed_clock):
                    proposed=client.post('/api/coaching/v1/roadmap-proposals',json={
                    'discipline_id':'test-rowing' if args.discipline=='rowing' else 'hypertrophy',
                    'goal':{'objective':'comfortable_indoor_rowing' if args.discipline=='rowing' else 'build_muscle'},
                    'assessment':{'erg_available':True,'comfortable_seconds':600} if args.discipline=='rowing' else {},
                    'request_key':'disposable-preview-request',
                        'start_date':start.isoformat()})
                    if proposed.status_code!=201: raise RuntimeError(proposed.get_json())
                    accepted=client.post(f'/api/coaching/v1/proposals/{proposed.get_json()["roadmap_id"]}/accept',json={'expected_revision':0})
                    if accepted.status_code!=200: raise RuntimeError(accepted.get_json())
                if args.lifecycle:
                    from coaching.resistance.prescriptions import external_load_supported
                    for offset in range((today-start).days):
                        day=start+timedelta(days=offset)
                        with patch('app.current_day',return_value=day),patch('progress_storage.current_day',return_value=day):
                            plan=client.get('/api/getTrainingPlan?date='+day.isoformat()).get_json()
                            session=next((s for s in plan['workouts'] if s['day_name']==day.strftime('%A')),None)
                            for e in (session or {}).get('exercises',[]):
                                rows=[{'id':str(i),'weight':25 if external_load_supported(e['prescription']['exercise_key']) else 0,
                                    'reps':t['reps_max'],'rpe':7,'completed':True} for i,t in enumerate(e['prescription']['targets'])]
                                logged=client.put(f'/api/trainingDiary/exercises/{e["exercise_id"]}',json={'date':day.isoformat(),'expected_revision':0,'sets':rows})
                                if logged.status_code!=200:raise RuntimeError(logged.get_json())
            print(f'FIXTURE ONLY: http://127.0.0.1:{args.port}/Login')
            print('Disposable login: coaching-demo / demo-only-local')
            print('Then open /CoachingPreview. New engine is enabled ONLY in this isolated process.')
            host.app.run(host='127.0.0.1',port=args.port,debug=False,use_reloader=False)


if __name__=='__main__': main()
