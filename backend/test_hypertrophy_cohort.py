"""Focused multi-account integration checks. All provider responses are authored fixtures."""
from contextlib import closing, contextmanager, ExitStack
from copy import deepcopy
from pathlib import Path
import json
import os
import sqlite3
import tempfile
import time
import unittest
from unittest.mock import patch

from flask import Flask
import database
from coaching.private_alpha import cohort
from coaching.private_alpha.integrated import install, PREFIX
from coaching.private_alpha.shared_store import install_cohort_schema
from coaching.private_alpha.generation import Generation
from mobile_auth import login_mobile
from test_mobile_alpha import MockProvider
from test_private_alpha import FIX, TODAY, PASSWORD


@contextmanager
def dormant_generation():
    """Exercise dormant journeys with fixture responses and the normal budget controls."""
    generation_enabled=cohort.generation_enabled
    with patch.object(cohort,'generation_enabled',side_effect=lambda goal='hypertrophy': generation_enabled()), patch(
            'coaching.private_alpha.generation.require_generation_goal'):
        yield


class CohortTests(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        tmp = self.stack.enter_context(tempfile.TemporaryDirectory())
        db_path = Path(tmp) / 'users.db'
        def connect():
            con = sqlite3.connect(db_path, timeout=10)
            con.row_factory = sqlite3.Row
            return con
        self.stack.enter_context(database.connection_scope(connect))
        self.stack.enter_context(patch.dict(os.environ, {'POCKETPT_HYPERTROPHY_TEST_COHORT':'0',
                                                          'POCKETPT_REQUIRE_SCOPED_DB':'1'}))
        database.create_tables()
        # Register the original endpoint without starting a second application or database.
        import app as main
        install_cohort_schema()
        self.stack.enter_context(patch.dict(os.environ, {
            'POCKETPT_HYPERTROPHY_TEST_COHORT':'1',
            'POCKETPT_HYPERTROPHY_TEST_CODE':'synthetic-code-01234567890123456789',
            'POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO':str(cohort.MAX_BUDGET_NANO),
            'POCKETPT_HYPERTROPHY_SHARED_APPROVAL':'1',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED':'1',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED':'1',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCEPTANCE_ENABLED':'1',
        }))
        for target in ('openai.OpenAI.__init__', 'socket.socket.connect', 'socket.socket.connect_ex', 'socket.getaddrinfo'):
            self.stack.enter_context(patch(target, side_effect=AssertionError('Network forbidden')))
        self.stack.enter_context(patch('coaching.private_alpha.service.current_day', return_value=TODAY))
        self.stack.enter_context(patch('progress_storage.current_day', return_value=TODAY))
        self.stack.enter_context(patch('app.current_day', return_value=TODAY))
        app = Flask('cohort-test'); app.secret_key = 'test-only'; app.testing = True
        app.add_url_rule('/api/register', 'register', main.register, methods=['POST'])
        for path, name, methods in (
            ('/api/mobile/setup','mobile_setup_begin',['POST']),
            ('/api/mobile/setup/complete','mobile_setup_complete',['POST']),
            ('/api/userDetails','userDetails',['POST']),
            ('/api/trainingCoach/profile','coaching_profile',['PUT']),
            ('/api/nutritionPreferences','nutrition_preference_settings',['PUT']),
        ):
            app.add_url_rule(path,name,getattr(main,name),methods=methods)
        app.extensions['sync_stage84_assessment'] = main.sync_stage84_assessment
        app.add_url_rule(PREFIX+'/start-training','start_training',main.start_hypertrophy_training,methods=['POST'])
        app.add_url_rule(PREFIX+'/accept-programme','accept_programme',main.accept_hypertrophy_programme,methods=['POST'])
        app.add_url_rule('/api/home/training','home_training',main.home_training,methods=['GET'])
        install(app)
        self.client = app.test_client()
        self.headers = []
        for name in ('athleteone', 'athletetwo'):
            r = self.client.post('/api/register', json={'username':name,'name':name,'lastName':'Fixture',
                'email':name+'@example.invalid','password':PASSWORD,'confirmPassword':PASSWORD})
            self.assertEqual(r.status_code, 201, r.json)
            token = login_mobile({'username':name,'password':PASSWORD})['token']
            self.headers.append({'Authorization':'Bearer '+token})

    def call(self, n, method, path, body=None):
        return self.client.open(PREFIX+'/'+path, method=method, json=body, headers=self.headers[n])

    def test_concern_resolution_requires_owned_reports_and_authenticated_confirmation(self):
        def report(account,key,recovery):
            response=self.call(account,'POST','observations',{'request_key':key,'report':{
                'schema_version':1,'observed_on':TODAY.isoformat(),'recovery':recovery}})
            self.assertEqual(response.status_code,200,response.json)
            return response.json['id']

        concern=report(0,'pf02-http-concern','poor')
        evidence=report(0,'pf02-http-followup','good')
        foreign=report(1,'pf02-http-other-followup','good')
        path=f'concerns/{concern}/resolve'
        body={'evidence_report_id':evidence,'confirm_resolution':True,'review_reference':'Synthetic individual review.'}
        self.assertEqual(self.client.post(PREFIX+'/'+path,json=body).status_code,401)
        self.assertEqual(self.call(1,'POST',path,body).status_code,404)
        self.assertEqual(self.call(0,'POST',path,{**body,'evidence_report_id':foreign}).status_code,404)
        self.assertEqual(self.call(0,'POST',path,{**body,'confirm_resolution':False}).status_code,422)
        review=self.call(0,'GET','manual-review').json
        self.assertEqual([item['report_id'] for item in review['unresolved_concerns']],[concern])
        accepted=self.call(0,'POST',path,body)
        self.assertEqual(accepted.status_code,200,accepted.json)
        self.assertEqual(accepted.json['actor_user_id'],1)
        self.assertEqual(self.call(0,'GET','manual-review').json['unresolved_concerns'],[])

    def setup_details(self, mode='macros', account=0):
        from test_daily_tracking import TARGETS
        raw=deepcopy(FIX[1]['state']['original']['input'])
        profile={**raw['profile'],'session_minutes':75,'weekly_minutes':75*len(raw['profile']['available_days'])}
        for path,method,value in (
            ('/api/mobile/setup','POST',{'mode':mode}),
            ('/api/userDetails','POST',raw['body_details']),
            ('/api/trainingCoach/profile','PUT',profile),
            ('/api/nutritionPreferences','PUT',{'mode':mode,'target_mode':'manual','targets':TARGETS,'meals_per_day':3}),
        ):
            response=self.client.open(path,method=method,json=value,headers=self.headers[account])
            self.assertEqual(response.status_code,200,(path,response.json))
        return {'answers':dict.fromkeys(('symptoms','clinician_limits','pain_injury_illness','other_uncertainty'),'no'),
                'restrictions':'','attested':True}

    def finish_setup(self, readiness, account=0):
        return self.client.post('/api/mobile/setup/complete',json={'readiness':readiness},headers=self.headers[account])

    def test_new_registration_generates_in_global_testing_mode_without_account_configuration(self):
        name='newlyregistered'
        registered=self.client.post('/api/register',json={'username':name,'name':name,'lastName':'Fixture',
            'email':name+'@example.invalid','password':PASSWORD,'confirmPassword':PASSWORD})
        self.assertEqual(registered.status_code,201,registered.json)
        token=login_mobile({'username':name,'password':PASSWORD})['token']
        self.headers.append({'Authorization':'Bearer '+token})
        with closing(database.get_db_connection()) as con,con:
            new_id=con.execute('SELECT id FROM users WHERE username=?',(name,)).fetchone()[0]
            for n in range(cohort.MAX_MEMBERS):
                con.execute('''INSERT INTO alpha_generation_approvals
                    (id,owner_id,job_id,cap_nano,expires_at,status,source) VALUES(?,?,?,?,?,?,?)''',
                    (f'old-grant-{n}',1,f'old-job-{n}',2*cohort.RESERVE,
                     int(time.time()+3600),'consumed','synthetic historical grant'))
        clear=self.setup_details(account=2)
        provider=MockProvider()
        original=Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs)
            instance.background=False
        settings={'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE':'1',
                  'POCKETPT_TRAINING_PROGRAMMES_ENABLED':'1',
                  'POCKETPT_TRAINING_GENERATION_ENABLED':'1',
                  'POCKETPT_TRAINING_SHARED_APPROVAL':'1',
                  'POCKETPT_TRAINING_TEST_BUDGET_NANO':'0'}
        with patch.dict(os.environ,settings), patch.object(Generation,'__init__',synchronous), patch(
                'coaching.private_alpha.generation.LiveProvider.send',side_effect=provider.send):
            self.assertEqual(self.client.application.test_client().post(PREFIX+'/start-training',json={}).status_code,401)
            completed=self.finish_setup(clear,account=2)
            self.assertEqual(completed.status_code,200,completed.json)
        jobs=self.call(2,'GET','generations').json['jobs']
        self.assertEqual(len(jobs),1)
        self.assertEqual(jobs[0]['status'],'awaiting_review')
        self.assertEqual(len(provider.requests),1)
        with closing(database.get_db_connection()) as con:
            grants=con.execute('SELECT owner_id,cap_nano FROM alpha_generation_approvals').fetchall()
            self.assertEqual(len(grants),cohort.MAX_MEMBERS+1)
            self.assertIn((new_id,2*cohort.RESERVE),[(r['owner_id'],r['cap_nano']) for r in grants])
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_requests').fetchone()[0],1)
            with patch.dict(os.environ, {'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE':'0',
                                         'POCKETPT_TRAINING_TEST_BUDGET_NANO':str(cohort.MAX_BUDGET_NANO)}):
                with self.assertRaisesRegex(ValueError,'ceiling'):
                    cohort.reserve_approval(con,new_id,2*cohort.RESERVE)

    def test_dormant_strength_goal_switch_preserves_prescriptions_and_history(self):
        from app import app

        client = app.test_client()
        browser = app.test_client()
        with browser.session_transaction() as browser_session:
            browser_session['id'] = 1
        prefix = '/api/training/programmes/'
        raw = FIX[1]['state']['original']['input']
        profile = deepcopy(raw['profile'])
        readiness = {'answers': dict.fromkeys(('symptoms', 'clinician_limits', 'pain_injury_illness',
                     'other_uncertainty'), 'no'), 'restrictions': '', 'attested': True,
                     'observed_on': TODAY.isoformat()}

        def call(method, path, data=None, account=0, status=200, web=False):
            response = (browser if web else client).open(
                path, method=method, headers={} if web else self.headers[account], json=data)
            self.assertEqual(response.status_code, status, (path, response.json))
            return response.json

        def start(goal, instructions, old_goal=None):
            web = goal == 'strength'
            saved = {**profile, 'primary_goal': goal, 'session_minutes': 75}
            call('POST', '/api/userDetails', {**raw['body_details'], 'training_profile': saved})
            access = call('GET', prefix + 'access')
            self.assertTrue(access['programme_required'])
            self.assertEqual(access['hypertrophy_required'], goal == 'hypertrophy')
            status = call('GET', prefix + 'status')
            self.assertEqual(status['assessment']['profile']['primary_goal'], goal)
            self.assertIsNone(status['screening'])
            if old_goal:
                self.assertEqual(call('GET', prefix + 'plan')['plan']['training_goal'], old_goal)
            status = call('PUT', prefix + 'screening', {'screening': readiness,
                          'expected_revision': status['state']['revision']}, web=web)
            provider = MockProvider()
            original = Generation.__init__

            def synchronous(instance, *args, **kwargs):
                original(instance, *args, **kwargs)
                instance.background = False

            def fixture_response(options):
                response = provider.send(options)
                if goal == 'strength':
                    output = response['output'][0]['content'][0]
                    proposal = json.loads(output['text'])
                    proposal['assessment'] = 'Practise the target presses with repeatable effort and support them with pulling and lower-body work.'
                    proposal['sessions'] = {day: {'reason': '', 'exercises': []} for day in proposal['sessions']}
                    proposal['sessions']['Monday'] = {'reason': 'Bench practice and complementary work', 'exercises': [
                        {'exercise_key': key, 'reason': reason, 'working': [{'repeat': sets, 'reps_min': reps,
                         'reps_max': reps + 2, 'rest_seconds': rest, 'rir': 3}]}
                        for key, reason, sets, reps, rest in (
                            ('barbell_bench', 'Prioritise the bench press while fresh.', 4, 4, 180),
                            ('chest_supported_row', 'Train upper back with support.', 3, 6, 120),
                            ('hack_squat', 'Maintain lower-body strength within recovery.', 2, 6, 150),
                        )]}
                    output['text'] = json.dumps(proposal)
                return response

            with patch.object(Generation, '__init__', synchronous), \
                 patch('coaching.private_alpha.generation.LiveProvider.send', side_effect=fixture_response):
                request = {'request_key': f'controlled-goal-switch-{goal}-{status["state"]["revision"]}'}
                job = call('POST', prefix + 'start-training', request, status=202, web=web)
                duplicate = call('POST', prefix + 'start-training', request, status=202)
            self.assertEqual(job['status'], 'awaiting_review',
                             [item['message'] for item in (job.get('result') or {}).get('independent_validation', {}).get('mandatory_failures', [])])
            self.assertEqual(job['id'], duplicate['id'])
            self.assertEqual(len(provider.requests), 1)
            self.assertIn(instructions, provider.requests[0]['instructions'])
            sent=json.loads(provider.requests[0]['input'])
            self.assertEqual(sent['athlete']['profile']['primary_goal'], goal)
            self.assertIn(f'Develop {goal}',sent['roadmap']['assessment'])
            candidate = call('GET', prefix + f"candidates/{job['candidate_id']}")
            call('GET', prefix + f"candidates/{candidate['id']}", account=1, status=404)
            acceptance = {'candidate_id': candidate['id'], 'digest': candidate['digest'],
                          'expected_revision': status['state']['revision'], 'confirm_acceptance': True}
            with patch.dict(os.environ, {'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED':'0'}):
                call('POST', prefix + 'accept-programme', acceptance, status=503)
            call('POST', prefix + 'accept-programme', acceptance, web=web)
            accepted = call('GET', prefix + 'plan')['plan']
            self.assertEqual(accepted['training_goal'], goal)
            if goal == 'strength':
                session = next(workout for workout in accepted['workouts'] if workout['exercises'])
                prescriptions = [exercise['prescription'] for exercise in session['exercises']]
                self.assertEqual([row['exercise_key'] for row in prescriptions],
                                 ['barbell_bench', 'chest_supported_row', 'hack_squat'])
                sets = [[row for row in exercise['targets'] if row['set_type'] == 'working'] for exercise in prescriptions]
                self.assertEqual([len(targets) for targets in sets], [4, 3, 2])
                self.assertEqual([(row['reps_min'], row['reps_max'], row['rest_seconds'], row['rir']) for row in sets[0]],
                                 [(4, 6, 180, 3)] * 4)
            return accepted

        with dormant_generation(), patch.dict(os.environ, {
            'POCKETPT_TRAINING_GENERATION_ENABLED': '1',
            'POCKETPT_TRAINING_ACCEPTANCE_ENABLED': '1',
            'POCKETPT_TRAINING_SHARED_APPROVAL': '1',
            'POCKETPT_TRAINING_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO),
        }):
            strength = start('strength', 'Prioritise sustainable performance')
            hypertrophy = start('hypertrophy', 'Review the accepted training block', 'strength')
            next_strength = start('strength', 'Prioritise sustainable performance', 'hypertrophy')
        self.assertNotEqual(next_strength['plan_id'], strength['plan_id'])
        historic = call('GET', prefix + f"plan?candidate_id={strength['candidate_id']}")['plan']
        self.assertEqual(historic['workouts'], strength['workouts'])
        self.assertFalse(historic['active'])
        call('POST', '/api/generateTrainingPlan', {}, status=422)
        call('POST', prefix + 'generate', {}, status=404)
        workout, exercise = self.sample_exercise(next_strength)
        from datetime import date
        day = date.fromisoformat(workout['date'])
        with patch('progress_storage.current_day', return_value=day), patch('app.current_day', return_value=day):
            page = call('GET', f'/api/home/training?date={day.isoformat()}')
            self.assertEqual(page['plan_id'], next_strength['plan_id'])
            self.assertIn(workout['id'], [session['id'] for session in page['sessions']])
            call('POST', f"/api/trainingDiary/exercises/{exercise['exercise_id']}/replace",
                 {'date': day.isoformat(), 'request_id': 'reviewed-plan-swap-test'}, status=409)
            saved = call('PUT', prefix + f"exercises/{exercise['exercise_id']}/sets",
                         {'date': day.isoformat(), 'sets': self.actual_sets(exercise), 'expected_revision': 0})
            actual = next(row for row in saved['completions'] if row['exercise_id'] == exercise['exercise_id'])
            diary = call('GET', prefix + f"diary?date={day.isoformat()}&workout_id={workout['id']}")
            self.assertIn(actual, diary['completions'])

        self.assertFalse(call('GET', prefix + 'status')['replacement_needed'])
        call('PUT', '/api/trainingCoach/profile', {**profile, 'primary_goal': 'strength', 'session_minutes': 60})
        call('GET', prefix + 'access')
        updated = call('GET', prefix + 'status')
        self.assertTrue(updated['replacement_needed'])
        self.assertIsNone(updated['screening'])
        call('PUT', prefix + 'screening', {'screening': readiness,
             'expected_revision': updated['state']['revision']}, web=True)
        from coaching.private_alpha import continuation
        from coaching.private_alpha.normal import service_for
        service = service_for(1)
        with closing(service.store.connect()) as connection:
            self.assertIsNone(continuation.assess(service, connection, service.state(connection), TODAY))
        self.assertEqual(call('GET', prefix + 'plan')['plan']['plan_id'], next_strength['plan_id'])

    def test_dormant_running_goal_transition_preserves_workouts_and_logs(self):
        from app import app
        from test_training_coach import programme

        self.setup_details()
        client = app.test_client()
        headers = self.headers[0]
        prefix = '/api/training/programmes/'
        raw = FIX[1]['state']['original']['input']
        old_plan, _, _ = self.accept_generated_plan()
        initial = client.get(prefix + 'status', headers=headers).json
        self.assertIsNotNone(initial['screening'])
        endurance = {**raw['profile'], 'primary_goal': 'endurance', 'sport': 'running',
                     'available_days': ['Tuesday'], 'baseline': 'Comfortable twenty-minute runs.'}
        saved = client.post('/api/userDetails', headers=headers, json={
            **raw['body_details'], 'training_profile': endurance,
        })
        self.assertEqual(saved.status_code, 200, saved.json)
        access = client.get(prefix + 'access', headers=headers).json
        self.assertTrue(access['programme_required'])
        self.assertFalse(access['hypertrophy_required'])
        saved_profile = client.get('/api/trainingCoach/profile', headers=headers).json
        self.assertEqual((saved_profile['primary_goal'], saved_profile['sport']), ('endurance', 'running'))
        self.assertIsNone(client.get(prefix + 'status', headers=headers).json['screening'])
        self.assertEqual(client.post(prefix + 'start-training', headers=headers, json={}).status_code, 422)

        with patch('app.OpenAI') as legacy:
            review = client.post('/api/trainingCoach/review', headers=headers, json={'feedback': ''})
            self.assertEqual(review.status_code, 422, review.json)
            legacy.assert_not_called()
        status=client.get(prefix+'status',headers=headers).json
        ready={'answers':dict.fromkeys(('symptoms','clinician_limits','pain_injury_illness','other_uncertainty'),'no'),
               'restrictions':'','attested':True,'observed_on':TODAY.isoformat()}
        screen=client.put(prefix+'screening',headers=headers,json={'screening':ready,'expected_revision':status['state']['revision']})
        self.assertEqual(screen.status_code,200,screen.json)
        timed=programme('running')
        for week in timed['weeks']:
            week['workouts']={day.pop('day_name'):day for day in week['workouts']}
        provider=MockProvider()
        def send_activity(options):
            sent=json.loads(options['input'])
            self.assertEqual(sent['profile']['sport'],'running')
            self.assertIn('Develop endurance through running',sent['roadmap']['assessment'])
            reply=provider.send(options)
            reply['output'][0]['content'][0]['text']=json.dumps(timed)
            return reply
        original=Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs)
            instance.background=False
        with dormant_generation(), patch.dict(os.environ, {
                'POCKETPT_TRAINING_GENERATION_ENABLED':'1','POCKETPT_TRAINING_ACCEPTANCE_ENABLED':'1',
                'POCKETPT_TRAINING_SHARED_APPROVAL':'1','POCKETPT_TRAINING_TEST_BUDGET_NANO':str(cohort.MAX_BUDGET_NANO),
            }), patch.object(Generation,'__init__',synchronous), patch(
                'coaching.private_alpha.generation.LiveProvider.send',side_effect=send_activity):
            job=client.post(prefix+'start-training',headers=headers,json={'request_key':'running-transition-smoke'})
            self.assertEqual(job.status_code,202,job.json)
            self.assertEqual(job.json['status'],'awaiting_review',job.json)
            candidate=client.get(prefix+f"candidates/{job.json['candidate_id']}",headers=headers).json
            with closing(database.get_db_connection()) as connection:
                self.assertEqual(connection.execute('SELECT COUNT(*) FROM training_plans WHERE user_id=1').fetchone()[0],1)
            published=client.post(prefix+'accept-programme',headers=headers,json={
                'candidate_id':candidate['id'],'digest':candidate['digest'],'expected_revision':candidate['state_revision'],
                'confirm_acceptance':True})
            self.assertEqual(published.status_code,200,published.json)
        plan=client.get(prefix+'plan',headers=headers).json['plan']
        self.assertEqual(plan['training_goal'],'endurance')
        self.assertEqual(len(provider.requests),1)
        self.assertEqual(len(plan['workouts']),28)
        from datetime import date
        from coaching.private_alpha.continuation import workout_evidence
        workout,exercise=self.sample_exercise(plan)
        day=date.fromisoformat(workout['date'])
        with patch('app.OpenAI') as retired_replacement:
            rejected=client.post(f"/api/trainingDiary/exercises/{exercise['exercise_id']}/replace",
                                 headers=headers,json={'date':workout['date'],'reason':'Different route',
                                                       'request_id':'shared-activity-replacement'})
        self.assertEqual(rejected.status_code,409,rejected.json)
        retired_replacement.assert_not_called()
        with patch('progress_storage.current_day', return_value=day):
            logged=client.put(prefix+f"exercises/{exercise['exercise_id']}/sets",headers=headers,json={
                'date':workout['date'],'expected_revision':0,
                'sets':[{'id':'run','weight':None,'reps':None,'seconds':1230,'distance_m':3100,'rpe':4,'completed':True}]})
            self.assertEqual(logged.status_code,200,logged.json)
            self.assertEqual(logged.json['day_totals']['logged_seconds'],1230)
            self.assertEqual(logged.json['day_totals']['logged_distance_m'],3100)
            evidence=client.get(prefix+'manual-review',headers=headers).json
            self.assertEqual(workout_evidence(plan,evidence['logs'],day)[0]['status'],'recorded_complete')
            self.assertEqual(workout_evidence(plan,[],day)[0]['status'],'unknown')
        from datetime import timedelta
        review_day=date.fromisoformat(plan['effective_until'])+timedelta(days=1)
        with dormant_generation(), patch('progress_storage.current_day',return_value=review_day), \
             patch('coaching.private_alpha.service.current_day',return_value=review_day), \
             patch('coaching.private_alpha.generation.LiveProvider.send',
                   side_effect=AssertionError('Incomplete activity results must not call the provider')) as sender:
            continuation=client.post(prefix+'start-training',headers=headers,json={'request_key':'running-incomplete-hold'})
        self.assertEqual(continuation.status_code,422,continuation.json)
        self.assertIn('Record the missing intervals',continuation.json['error'])
        sender.assert_not_called()
        with closing(database.get_db_connection()) as connection:
            self.assertEqual(connection.execute('SELECT COUNT(*) FROM training_plans WHERE user_id=1').fetchone()[0], 2)
        scheduled = client.get('/api/getTrainingPlan', headers=headers, query_string={'date': plan['effective_from']})
        self.assertEqual(scheduled.status_code, 200, scheduled.json)
        self.assertEqual(scheduled.json['plan_id'], plan['plan_id'])
        incompatible = client.put('/api/trainingCoach/profile', headers=headers, json={
            **endurance, 'primary_goal': 'hypertrophy',
        })
        self.assertEqual(incompatible.status_code, 422, incompatible.json)
        self.assertEqual(client.get('/api/trainingCoach/profile', headers=headers).json['sport'], 'running')

        returned = client.put('/api/trainingCoach/profile', headers=headers, json={
            **raw['profile'], 'primary_goal': 'strength', 'sport': 'resistance',
        })
        self.assertEqual(returned.status_code, 200, returned.json)
        self.assertTrue(client.get(prefix + 'access', headers=headers).json['programme_required'])
        current = client.get(prefix + 'status', headers=headers).json
        self.assertIsNone(current['screening'])
        self.assertEqual(current['state']['active_candidate'],plan['candidate_id'])
        self.assertTrue(current['replacement_needed'])
        self.assertGreater(current['state']['revision'], initial['state']['revision'])
        self.assertEqual(current['assessment']['profile']['primary_goal'], 'strength')
        history = client.get(prefix + f"plan?candidate_id={old_plan['candidate_id']}", headers=headers).json['plan']
        self.assertEqual(history['workouts'], old_plan['workouts'])
        scheduled = client.get('/api/getTrainingPlan', headers=headers, query_string={'date': plan['effective_from']})
        self.assertEqual(scheduled.json['plan_id'], plan['plan_id'])
        blocked = client.post(prefix + 'start-training', headers=headers, json={})
        self.assertEqual(blocked.status_code, 422, blocked.json)

    def test_legacy_objectives_cannot_generate_or_replace_programmes(self):
        from datetime import timedelta
        from app import app
        from coaching.private_alpha.normal import service_for
        from test_training_coach import programme
        from training_coach import save_programme

        plan,_,_=self.accept_generated_plan()
        historical_date=(TODAY-timedelta(days=35)).isoformat()
        with closing(database.get_db_connection()) as con,con:
            historical_id=save_programme(con,1,programme('running'),historical_date)
        client=app.test_client()
        headers=self.headers[0]
        prefix='/api/training/programmes/'
        profile=deepcopy(FIX[1]['state']['original']['input']['profile'])
        settings={'POCKETPT_TRAINING_GENERATION_ENABLED':'1','POCKETPT_TRAINING_ACCEPTANCE_ENABLED':'1',
                  'POCKETPT_TRAINING_SHARED_APPROVAL':'1',
                  'POCKETPT_TRAINING_TEST_BUDGET_NANO':str(cohort.MAX_BUDGET_NANO)}
        with patch.dict(os.environ,settings), patch.object(Generation,'_grant') as grant, patch(
                'coaching.private_alpha.generation.LiveProvider.send') as send:
            for goal,sport in (('strength','resistance'),('endurance','running'),
                               ('mixed','resistance'),('maintenance','resistance')):
                with self.subTest(goal=goal):
                    saved=client.put('/api/trainingCoach/profile',headers=headers,
                                     json={**profile,'primary_goal':goal,'sport':sport})
                    self.assertEqual(saved.status_code,200,saved.json)
                    self.assertEqual(saved.json['primary_goal'],goal)
                    for path,body in (
                        (prefix+'start-training',{}),
                        (prefix+'start-training',{'replace_current':True}),
                        (PREFIX+'/start-training',{}),
                        ('/api/generateTrainingPlan',{}),
                        ('/api/generateFullPlan',{}),
                        ('/api/trainingCoach/review',{'feedback':''}),
                    ):
                        denied=client.post(path,headers=headers,json=body)
                        self.assertEqual(denied.status_code,422,(path,denied.json))
                        self.assertIn('Only Build muscle',denied.json['error'])
                    self.assertIsNone(service_for(1).status()['screening'])
                    self.assertEqual(service_for(1).plan(),plan)
            grant.assert_not_called()
            send.assert_not_called()
        history=client.get('/api/getTrainingPlan',headers=headers,query_string={'date':historical_date})
        self.assertEqual(history.status_code,200,history.json)
        self.assertEqual(history.json['plan_id'],historical_id)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_jobs').fetchone()[0],1)

    def test_saved_restriction_applies_before_any_access_refresh(self):
        from datetime import date
        from app import app
        from coaching.private_alpha.normal import begin_training, service_for
        from coaching.private_alpha.substitution import alternatives
        from weekly_review import hypertrophy_performance, workout_recommendations

        plan,_,_=self.accept_generated_plan(legacy_screen=False)
        workout,exercise,options=next(
            (w,e,options) for w in plan['workouts'] for e in w['exercises']
            if e['prescription']['kind']=='resistance'
            for options in [alternatives(1,e['exercise_id'],w['date'])] if options['alternatives'])
        profile=deepcopy(FIX[1]['state']['original']['input']['profile'])
        saved=self.client.put('/api/trainingCoach/profile',headers=self.headers[0],
                              json={**profile,'limitations':'Ongoing shoulder pain'})
        self.assertEqual(saved.status_code,200,saved.json)
        prefix=f"/api/training/programmes/exercises/{exercise['exercise_id']}"
        client=app.test_client()
        denied=client.post(prefix+'/replace',headers=self.headers[0],json={
            'date':workout['date'],'exercise_key':options['alternatives'][0]['key'],
            'replacement_revision':options['replacement_revision'],'request_id':'restricted-swap-regression'})
        self.assertEqual(denied.status_code,409,denied.json)
        self.assertIn('restrictions',denied.json['error'])
        denied=client.get(prefix+'/alternatives',headers=self.headers[0],query_string={'date':workout['date']})
        self.assertEqual(denied.status_code,409,denied.json)
        with patch.object(Generation,'_grant') as grant:
            for replace_current in (False,True):
                with self.assertRaisesRegex(ValueError,'Resolve reported symptoms'):
                    begin_training(1,replace_current=replace_current)
            grant.assert_not_called()
        service=service_for(1)
        day=date.fromisoformat(workout['date'])
        with closing(service.store.connect()) as con:
            self.assertTrue(service.has_training_restrictions(con,service.state(con)))
            self.assertEqual(hypertrophy_performance(con,1,day),('preferences_review',[]))
            guidance=workout_recommendations(con,service,day,workout['id'],TODAY)
            self.assertEqual(guidance[exercise['exercise_id']]['status'],'recovery_hold')
        self.assertIsNone(service.status()['screening'])
        self.assertEqual(service.plan(),plan)

    def test_generation_replay_is_bound_to_operation_digest_and_owner(self):
        from coaching.private_alpha.normal import service_for

        self.accept_generated_plan(legacy_screen=False,composition='maintain_weight')
        self.setup_details(account=1)
        key='review-operation-key-001'
        alias='review-operation-alias-1'
        engine=Generation(service_for(1),enabled=True,cohort_budget=True)
        def start(account,request_key,replace_current=False):
            return self.call(account,'POST','start-training',{'request_key':request_key,'replace_current':replace_current})

        with patch.object(Generation,'_launch',autospec=True,side_effect=lambda worker,identity:worker.job(identity)) as launch, patch(
                'coaching.private_alpha.generation.LiveProvider.send',side_effect=MockProvider().send):
            first=start(0,key,True)
            self.assertEqual(first.status_code,202,first.json)
            self.assertEqual(start(0,alias,True).json['id'],first.json['id'])
            self.assertEqual(start(0,alias).status_code,409)
            with patch('coaching.private_alpha.continuation.assess',return_value=None):
                self.assertEqual(start(0,'different-operation-001').status_code,409)
            other=start(1,key)
            self.assertEqual(other.status_code,202,other.json)
            self.assertNotEqual(other.json['id'],first.json['id'])
            self.assertEqual(launch.call_count,2)
            engine.run(first.json['id'])
            self.assertEqual(engine.job(first.json['id'])['status'],'awaiting_review')
            with patch('coaching.private_alpha.continuation.assess',return_value=None):
                self.assertEqual(start(0,'different-operation-002').status_code,409)
            prefs=self.client.put('/api/nutritionPreferences',headers=self.headers[0],json={
                'mode':'macros','target_mode':'automatic','meals_per_day':3})
            self.assertEqual(prefs.status_code,200,prefs.json)
            # Nutrition context changes the digest without changing the programme state token.
            self.assertEqual(start(0,alias,True).status_code,409)
            profile=deepcopy(FIX[1]['state']['original']['input']['profile'])
            saved=self.client.put('/api/trainingCoach/profile',headers=self.headers[0],
                                  json={**profile,'experience':'advanced'})
            self.assertEqual(saved.status_code,200,saved.json)
            self.assertEqual(start(0,key,True).status_code,409)
            self.assertEqual(launch.call_count,2)

    def test_new_deployment_settings_override_legacy_values(self):
        self.assertTrue(cohort.generation_enabled())
        self.assertTrue(cohort.acceptance_enabled())
        self.assertFalse(cohort.generation_enabled('strength'))
        self.assertFalse(cohort.acceptance_enabled('strength'))
        with patch.dict(os.environ, {
            'POCKETPT_TRAINING_GENERATION_ENABLED': '1',
            'POCKETPT_TRAINING_ACCEPTANCE_ENABLED': '1',
            'POCKETPT_TRAINING_SHARED_APPROVAL': '1',
            'POCKETPT_TRAINING_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO),
        }):
            self.assertFalse(cohort.generation_enabled('strength'))
            self.assertTrue(cohort.acceptance_enabled('strength'))
        with patch.dict(os.environ, {'POCKETPT_TRAINING_GENERATION_ENABLED': '0'}):
            self.assertFalse(cohort.generation_enabled())
            self.assertTrue(cohort.acceptance_enabled())
        with patch.dict(os.environ, {'POCKETPT_TRAINING_SHARED_APPROVAL': '0'}):
            self.assertFalse(cohort.generation_enabled())
        with patch.dict(os.environ, {'POCKETPT_TRAINING_TEST_BUDGET_NANO': 'invalid'}):
            self.assertFalse(cohort.generation_enabled())
        with patch.dict(os.environ, {'POCKETPT_TRAINING_PROGRAMMES_ENABLED': '0'}):
            self.assertFalse(cohort.generation_enabled())
            self.assertFalse(cohort.acceptance_enabled())

    @staticmethod
    def actual_sets(exercise):
        prescription=exercise['prescription'];unweighted=prescription['measurement_unit'] in ('bodyweight','band_setup')
        return [{'id':f'set-{i+1}','weight':None if unweighted else 20,'reps':row['reps_min'],
                 'seconds':None,'rir':0 if row['set_type']=='working' else None,
                 'completed':row['set_type']=='working','setup_note':'blue band, same anchor'}
                for i,row in enumerate(prescription['targets'])]

    def log_exercise(self,workout,exercise,incomplete=False,account=0):
        from datetime import date
        sets=self.actual_sets(exercise)
        if incomplete:
            working=[row for row,prescribed in zip(sets,exercise['prescription']['targets']) if prescribed['set_type']=='working']
            working[-1]['completed']=False
        with patch('progress_storage.current_day',return_value=date.fromisoformat(workout['date'])):
            response=self.call(account,'PUT',f"exercises/{exercise['exercise_id']}/sets",
                {'date':workout['date'],'sets':sets,'expected_revision':0})
        self.assertEqual(response.status_code,200,response.json)
        return response.json

    def log_plan_evidence(self,plan,skip=None,account=0):
        for workout in plan['workouts']:
            for exercise in workout['exercises']:
                if exercise['prescription'].get('optional') or (workout['date'],exercise['exercise_id'])==skip:
                    continue
                self.log_exercise(workout,exercise,account=account)

    def accept_generated_plan(self,provider=None,*,legacy_screen=True,composition=None):
        from coaching.private_alpha.normal import service_for
        clear=self.setup_details()
        if composition:
            profile=deepcopy(FIX[1]['state']['original']['input']['profile'])
            updated=self.client.put('/api/trainingCoach/profile',headers=self.headers[0],json={
                **profile,'session_minutes':75,'training_objective':'build_muscle','body_composition_goal':composition})
            self.assertEqual(updated.status_code,200,updated.json)
        original=Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs);instance.background=False
        provider=provider if provider is not None else MockProvider()
        with patch.object(Generation,'__init__',synchronous),patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=provider.send):
            setup=self.finish_setup(clear) if legacy_screen else self.client.post(
                '/api/mobile/setup/complete',headers=self.headers[0],json={})
            self.assertEqual(setup.status_code,200,setup.json)
        job=self.call(0,'GET','generations').json['jobs'][0]
        candidate=self.call(0,'GET',f"candidates/{job['candidate_id']}").json
        status=self.call(0,'GET','status').json
        accepted=self.call(0,'POST','accept-programme',{'candidate_id':candidate['id'],'digest':candidate['digest'],
            'expected_revision':status['state']['revision'],'confirm_acceptance':True})
        self.assertEqual(accepted.status_code,200,accepted.json)
        return service_for(1).plan(),provider,job

    def test_unified_accept_rolls_back_on_exercise_storage_failure(self):
        clear=self.setup_details()
        original=Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs);instance.background=False
        provider=MockProvider()
        with patch.object(Generation,'__init__',synchronous), patch(
                'coaching.private_alpha.generation.LiveProvider.send',side_effect=provider.send):
            self.assertEqual(self.finish_setup(clear).status_code,200)
        job=self.call(0,'GET','generations').json['jobs'][0]
        candidate=self.call(0,'GET',f"candidates/{job['candidate_id']}").json
        status=self.call(0,'GET','status').json
        body={'candidate_id':candidate['id'],'digest':candidate['digest'],
              'expected_revision':status['state']['revision'],'confirm_acceptance':True}
        with closing(database.get_db_connection()) as con,con:
            before=tuple(con.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
                         for table in ('training_plans','workouts','exercises','exercise_completions'))
            con.execute("CREATE TRIGGER fail_unified_exercise BEFORE INSERT ON exercises BEGIN SELECT RAISE(ABORT,'fixture failure'); END")
        from app import app
        with patch.dict(app.config,{'TESTING':False}):
            failed=app.test_client().post('/api/training/programmes/accept-programme',
                                          headers=self.headers[0],json=body)
        self.assertEqual(failed.status_code,500)
        with closing(database.get_db_connection()) as con,con:
            self.assertEqual(tuple(con.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]
                                   for table in ('training_plans','workouts','exercises','exercise_completions')),before)
            self.assertIsNone(con.execute('SELECT active_candidate FROM alpha_state WHERE owner_id=1').fetchone()[0])
            con.execute('DROP TRIGGER fail_unified_exercise')
        accepted=self.call(0,'POST','accept-programme',body)
        self.assertEqual(accepted.status_code,200,accepted.json)

    @staticmethod
    def insert_completion(user_id,day,exercise_id,workout_id,snapshot):
        with closing(database.get_db_connection()) as con, con:
            con.execute('INSERT INTO exercise_completions(user_id,entry_date,exercise_id,workout_id,snapshot_json) VALUES(?,?,?,?,?)',
                (user_id,day,exercise_id,workout_id,json.dumps(snapshot)))

    @staticmethod
    def sample_exercise(plan):
        return next((workout,exercise) for workout in plan['workouts']
            for exercise in workout['exercises'] if not exercise['prescription'].get('optional'))

    def test_confirmed_exercise_guides_later_preview_before_weekly_completion(self):
        plan,_,_=self.accept_generated_plan(legacy_screen=False)
        first,exercise=self.sample_exercise(plan)
        from datetime import date
        actual=self.actual_sets(exercise)
        if exercise['prescription']['measurement_unit']!='band_setup':
            for row in actual:row['setup_note']=''
        with patch('progress_storage.current_day',return_value=date.fromisoformat(first['date'])):
            logged=self.call(0,'PUT',f"exercises/{exercise['exercise_id']}/sets",
                {'date':first['date'],'sets':actual,'expected_revision':0})
        self.assertEqual(logged.status_code,200,logged.json)
        signature=(exercise['prescription']['exercise_key'],exercise['prescription']['measurement_unit'])
        later=next(((workout,item) for workout in plan['workouts'] for item in workout['exercises']
                    if workout['date']>first['date'] and
                    (item['prescription']['exercise_key'],item['prescription']['measurement_unit'])==signature),None)
        self.assertIsNotNone(later)
        workout,item=later
        diary=self.call(0,'GET',f"diary?date={workout['date']}&workout_id={workout['id']}")
        self.assertEqual(diary.status_code,200,diary.json)
        self.assertEqual(diary.json['recommendations'][str(item['exercise_id'])]['previous']['date'],first['date'])
        self.assertEqual(diary.json['recommendations'][str(item['exercise_id'])]['status'],'insufficient')

    def test_body_composition_goals_use_one_hypertrophy_generator_and_sync_nutrition(self):
        from app import app
        from coaching.private_alpha.normal import service_for
        from nutrition_preferences import get_preferences
        from training_goals import BUILD_MUSCLE, NUTRITION_GOALS

        self.setup_details()
        self.client.put('/api/nutritionPreferences',headers=self.headers[0],json={
            'mode':'macros','target_mode':'automatic','meals_per_day':3})
        raw=deepcopy(FIX[1]['state']['original']['input']['profile'])
        profile={**raw,'training_objective':BUILD_MUSCLE,'session_minutes':75}
        client=app.test_client()
        prefix='/api/training/programmes/'
        original=Generation.__init__

        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs)
            instance.background=False

        inputs=[]
        def send(options):
            context=json.loads(options['input'])
            inputs.append(context)
            athlete=context.get('original_context',context)['athlete']
            self.assertEqual(athlete['profile']['training_objective'],BUILD_MUSCLE)
            self.assertEqual(athlete['profile']['primary_goal'],'hypertrophy')
            self.assertEqual(athlete['profile']['body_composition_goal'],goal)
            self.assertEqual(athlete['nutrition_context']['goal'],NUTRITION_GOALS[goal])
            self.assertEqual(athlete['nutrition_context']['target_mode'],'automatic')
            return MockProvider().send(options)

        with patch.dict(os.environ,{'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE':'1'}), patch.object(Generation,'__init__',synchronous), patch(
                'coaching.private_alpha.generation.LiveProvider.send',side_effect=send) as provider:
            key=0
            for goal, nutrition_goal in NUTRITION_GOALS.items():
                key+=1
                result=self.client.put('/api/trainingCoach/profile',headers=self.headers[0],
                                       json={**profile,'body_composition_goal':goal})
                self.assertEqual(result.status_code,200,result.json)
                self.assertEqual(result.json['body_composition_goal'],goal)
                prefs=get_preferences(1)
                self.assertEqual(prefs['target_calculation']['profile']['goal'],nutrition_goal)
                if key==1:
                    setup=self.client.post('/api/mobile/setup/complete',headers=self.headers[0],json={})
                    self.assertEqual(setup.status_code,200,setup.json)
                    job=self.call(0,'GET','generations').json['jobs'][0]
                else:
                    response=self.call(0,'POST','start-training',{'request_key':f'new-composition-{key:04d}','replace_current':True})
                    self.assertEqual(response.status_code,202,response.json)
                    job=response.json
                self.assertEqual(job['status'],'awaiting_review',(goal,job['error'],[issue['id'] for issue in inputs[-1].get('validation_failures',[])]))
                service=service_for(1)
                candidate=service.candidate(job['candidate_id'])
                if key==1:
                    accepted=self.call(0,'POST','accept-programme',{'candidate_id':candidate['id'],
                        'digest':candidate['digest'],'expected_revision':service.status()['state']['revision'],
                        'confirm_acceptance':True})
                    self.assertEqual(accepted.status_code,200,accepted.json)
                    active=service.plan()
                    self.assertEqual(active['body_composition_goal'],goal)
                else:
                    discarded=client.post(prefix+f"candidates/{candidate['id']}/discard",headers=self.headers[0])
                    self.assertEqual(discarded.status_code,200,discarded.json)
                    self.assertEqual(service.plan(),active)
            for disabled in ('build_strength','improve_endurance','hybrid_training','general_fitness'):
                rejected=self.call(0,'POST','start-training',{'training_objective':disabled})
                self.assertEqual(rejected.status_code,422,rejected.json)
                rejected=self.client.put('/api/trainingCoach/profile',headers=self.headers[0],
                    json={**profile,'training_objective':disabled,'body_composition_goal':'body_recomposition'})
                self.assertEqual(rejected.status_code,422,rejected.json)
            self.assertEqual(provider.call_count,4)
        self.assertIsNone(service_for(1).status()['screening'])

    def test_mobile_replacement_routes_use_the_canonical_programme_prefix(self):
        from app import app
        rules = app.url_map.bind('localhost')
        for action, method in (('alternatives', 'GET'), ('replace', 'POST')):
            path = f'/exercises/1/{action}'
            self.assertEqual(rules.match('/api/training/programmes' + path, method),
                             rules.match(PREFIX + path, method))

    def test_replacement_programmes_preserve_actuals_through_cancel_discard_failure_and_acceptance(self):
        from app import app
        from coaching.private_alpha.normal import service_for
        prefix='/api/training/programmes/'
        plan,_,_=self.accept_generated_plan()
        workout=next(w for w in plan['workouts'] if w['exercises'])
        self.log_exercise(workout,workout['exercises'][0])
        service=service_for(1)
        original_logs=service.manual_review()['logs']
        provider=MockProvider()
        original=Generation.__init__

        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs)
            instance.background=False

        def start(key):
            result=self.call(0,'POST','start-training',{'replace_current':True,'request_key':key})
            self.assertEqual(result.status_code,202,result.json)
            self.assertEqual(service.plan()['plan_id'],plan['plan_id'])
            return result.json

        def cancel_after_dispatch(options):
            job=self.call(0,'GET','generations').json['jobs'][0]
            response=app.test_client().post(prefix+f"generations/{job['id']}/cancel",headers=self.headers[0])
            self.assertEqual(response.status_code,200,response.json)
            self.assertEqual(response.json['phase'],'cancel_requested')
            return provider.send(options)

        rejecting=MockProvider()
        rejecting.reject=True
        with patch.dict(os.environ,{'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE':'1'}), patch.object(Generation,'__init__',synchronous):
            with patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=cancel_after_dispatch):
                cancelled=start('replacement-cancel-001')
            self.assertEqual(cancelled['status'],'cancelled',cancelled)
            self.assertEqual(cancelled['provider_requests'][0]['status'],'accounted')
            with patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=rejecting.send):
                failed=start('replacement-failure-001')
            self.assertEqual(failed['status'],'rejected',failed)
            with patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=lambda options: MockProvider().send(options)):
                preview=start('replacement-preview-001')
                self.assertEqual(preview['status'],'awaiting_review',preview)
                self.assertEqual(start('replacement-preview-001')['id'],preview['id'])
                response=app.test_client().post(prefix+f"candidates/{preview['candidate_id']}/discard",headers=self.headers[0])
                self.assertEqual(response.status_code,200,response.json)
                next_preview=start('replacement-accept-001')
            candidate=service.candidate(next_preview['candidate_id'])
            accepted=self.call(0,'POST','accept-programme',{'candidate_id':candidate['id'],'digest':candidate['digest'],
                'expected_revision':service.status()['state']['revision'],'confirm_acceptance':True})
            self.assertEqual(accepted.status_code,200,accepted.json)
        self.assertNotEqual(service.plan()['plan_id'],plan['plan_id'])
        self.assertEqual(service.plan(plan['candidate_id'])['workouts'],plan['workouts'])
        self.assertEqual(service.manual_review()['logs'],original_logs)

    def test_shared_catalogue_replacement_preserves_slot_and_rejects_stale_choice(self):
        from app import app
        from coaching.private_alpha.substitution import alternatives, replace
        client=app.test_client()
        from coaching.private_alpha.normal import service_for
        from training_diary import SetConflict
        plan,_,_=self.accept_generated_plan()
        chosen=None
        for workout in plan['workouts']:
            for exercise in workout['exercises']:
                if exercise['prescription']['kind']!='resistance':continue
                response=client.get(f"/api/training/programmes/exercises/{exercise['exercise_id']}/alternatives",
                                    query_string={'date':workout['date']},headers=self.headers[0])
                self.assertEqual(response.status_code,200,response.json)
                options=response.json
                if options['alternatives']:
                    chosen=(workout,exercise,options);break
            if chosen:break
        self.assertIsNotNone(chosen)
        workout,exercise,options=chosen
        alternative=options['alternatives'][0]
        self.assertNotEqual(alternative['key'],exercise['prescription']['exercise_key'])
        self.assertNotIn(alternative['key'],{item['prescription']['exercise_key'] for item in workout['exercises']})
        request={'date':workout['date'],'exercise_key':alternative['key'],
                 'replacement_revision':options['replacement_revision'],'request_id':'synthetic-replace-request-001'}
        response=client.post(f"/api/training/programmes/exercises/{exercise['exercise_id']}/replace",
                             json=request,headers=self.headers[0])
        self.assertEqual(response.status_code,200,response.json)
        self.assertTrue(response.json['replaced'])
        self.assertTrue(replace(1,exercise['exercise_id'],request)['idempotent'])
        with self.assertRaisesRegex(SetConflict,'different replacement'):
            replace(1,exercise['exercise_id'],{**request,'exercise_key':'not-the-selected-exercise'})
        changed=next(item for session in service_for(1).plan()['workouts'] if session['id']==workout['id']
                     for item in session['exercises'] if item['exercise_id']==exercise['exercise_id'])
        self.assertEqual(changed['prescription']['exercise_key'],alternative['key'])
        self.assertTrue(all(target['load_kg'] is None for target in changed['prescription']['targets']))
        self.assertEqual(changed['replacement_revision'],1)
        with self.assertRaises(SetConflict):
            replace(1,exercise['exercise_id'],{**request,'request_id':'synthetic-replace-request-002'})
        later=alternatives(1,exercise['exercise_id'],workout['date'])
        self.assertNotIn(alternative['key'],{item['key'] for item in later['alternatives']})
        from datetime import date
        with patch('progress_storage.current_day',return_value=date.fromisoformat(workout['date'])):
            logged=self.call(0,'PUT',f"exercises/{exercise['exercise_id']}/sets",
                {'date':workout['date'],'sets':self.actual_sets(changed),
                 'expected_revision':0,'replacement_revision':1})
        self.assertEqual(logged.status_code,200,logged.json)
        with self.assertRaises(SetConflict):
            alternatives(1,exercise['exercise_id'],workout['date'])
        with closing(database.get_db_connection()) as con:
            saved=con.execute('SELECT snapshot_json FROM exercise_completions WHERE user_id=? AND exercise_id=? AND entry_date=?',
                              (1,exercise['exercise_id'],workout['date'])).fetchone()
            self.assertIsNotNone(saved)
            before=saved['snapshot_json']
        self.assertTrue(replace(1,exercise['exercise_id'],request)['idempotent'])
        with closing(database.get_db_connection()) as con:
            after=con.execute('SELECT snapshot_json FROM exercise_completions WHERE user_id=? AND exercise_id=? AND entry_date=?',
                              (1,exercise['exercise_id'],workout['date'])).fetchone()['snapshot_json']
        self.assertEqual(after,before)

    def test_concurrent_replacements_are_serial_and_owned(self):
        from concurrent.futures import ThreadPoolExecutor
        from contextvars import copy_context
        from coaching.private_alpha.substitution import alternatives, replace
        from training_diary import SetConflict
        plan,_,_=self.accept_generated_plan()
        chosen=next(((w,e,options) for w in plan['workouts'] for e in w['exercises']
                     if e['prescription']['kind']=='resistance'
                     for options in [alternatives(1,e['exercise_id'],w['date'])]
                     if options['alternatives']),None)
        self.assertIsNotNone(chosen)
        workout,exercise,options=chosen
        with self.assertRaises((SetConflict,ValueError)):
            alternatives(2,exercise['exercise_id'],workout['date'])
        base={'date':workout['date'],'exercise_key':options['alternatives'][0]['key'],
              'replacement_revision':options['replacement_revision']}
        def attempt(index):
            try:
                return replace(1,exercise['exercise_id'],{**base,'request_id':f'synthetic-concurrent-request-{index:03d}'})
            except SetConflict:
                return 'conflict'
        with ThreadPoolExecutor(max_workers=2) as pool:
            contexts=(copy_context(),copy_context())
            results=list(pool.map(lambda item:item[0].run(attempt,item[1]),zip(contexts,(1,2))))
        self.assertEqual(sum(isinstance(result,dict) and result.get('replaced') for result in results),1)
        self.assertEqual(results.count('conflict'),1)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_replacements WHERE user_id=? AND entry_date=? AND exercise_id=?',
                                         (1,workout['date'],exercise['exercise_id'])).fetchone()[0],1)

    def test_worker_without_explicit_temp_database_fails_closed(self):
        from concurrent.futures import ThreadPoolExecutor
        def unscoped():
            with self.assertRaisesRegex(RuntimeError,'scoped temporary test database'):
                database.get_db_connection()
        with ThreadPoolExecutor(max_workers=1) as pool:
            pool.submit(unscoped).result()

    def test_capability_limited_generation_uses_only_confirmed_adapted_exercises(self):
        from test_capabilities import capability
        from exercise_catalogue import BY_KEY
        from coaching.private_alpha.normal import service_for
        original=Generation.__init__
        class AdaptedProvider(MockProvider):
            def send(self,request):
                result=super().send(request)
                value=json.loads(result['output'][0]['content'][0]['text'])
                replacements={'barbell_rdl':'lying_leg_curl','standing_calf_raise':'seated_calf_raise',
                              'dumbbell_split_squat':'leg_press'}
                for session in value['sessions'].values():
                    for exercise in session['exercises']:
                        exercise['exercise_key']=replacements.get(exercise['exercise_key'],exercise['exercise_key'])
                result['output'][0]['content'][0]['text']=json.dumps(value)
                return result
        raw=deepcopy(FIX[1]['state']['original']['input'])
        keys={e['exercise_key'] for session in FIX[1]['wire']['sessions'].values() for e in session['exercises']}
        keys=(keys-{'barbell_rdl','standing_calf_raise','dumbbell_split_squat'})|{'lying_leg_curl','seated_calf_raise','leg_press','dumbbell_bench'}
        cap=capability(sorted(keys))
        cap['balance']='limited'
        cap['accessible_equipment']=sorted({gear for key in keys for gear in BY_KEY[key]['equipment']})
        clear=self.setup_details()
        profile={**raw['profile'],'session_minutes':75,'weekly_minutes':75*len(raw['profile']['available_days']),
                 'limitations':'wheelchair use'}
        updated=self.client.put('/api/trainingCoach/profile',json=profile,headers=self.headers[0])
        self.assertEqual(updated.status_code,200,updated.json)
        with patch.dict(os.environ,{'POCKETPT_HYPERTROPHY_SHARED_APPROVAL':'0'}):
            saved=self.finish_setup({**clear,'capabilities':cap})
        self.assertEqual(saved.status_code,200,saved.json)
        status=self.call(0,'GET','status').json
        self.assertEqual(status['screening']['status'],'completed_no_reported_concerns')
        self.assertTrue(status['capability_required'])
        provider=AdaptedProvider()
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs);instance.background=False
        with patch.object(Generation,'__init__',synchronous),patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=provider.send):
            started=self.call(0,'POST','start-training',{'request_key':'synthetic-capability-generation-001'})
        self.assertEqual(started.status_code,202,started.json)
        self.assertEqual(started.json['status'],'awaiting_review',started.json)
        self.assertEqual(len(provider.requests),1)
        proposed=self.call(0,'GET',f"candidates/{started.json['candidate_id']}").json
        self.assertEqual(proposed['validation']['status'],'valid_awaiting_qualitative_review')
        self.assertTrue(set(proposed['bundle']['units']) <= keys)
        self.assertFalse({'barbell_rdl','standing_calf_raise','dumbbell_split_squat'} & set(proposed['bundle']['units']))
        self.assertIsNone(service_for(1).plan())
        current=self.call(0,'GET','status').json
        accepted=self.call(0,'POST','accept-programme',{'candidate_id':proposed['id'],'digest':proposed['digest'],
            'expected_revision':current['state']['revision'],'confirm_acceptance':True})
        self.assertEqual(accepted.status_code,200,accepted.json)
        plan=service_for(1).plan()
        self.assertTrue({exercise['prescription']['exercise_key'] for workout in plan['workouts']
                         for exercise in workout['exercises']} <= keys)
        from coaching.private_alpha.substitution import alternatives, replace
        bench=next((workout,exercise) for workout in plan['workouts'] for exercise in workout['exercises']
                   if exercise['prescription']['exercise_key']=='barbell_bench')
        options=alternatives(1,bench[1]['exercise_id'],bench[0]['date'])
        self.assertIn('dumbbell_bench',{row['key'] for row in options['alternatives']})
        replaced=replace(1,bench[1]['exercise_id'],{'date':bench[0]['date'],'exercise_key':'dumbbell_bench',
            'replacement_revision':options['replacement_revision'],'request_id':'synthetic-adapted-replace-001'})
        self.assertTrue(replaced['replaced'])
        limited=deepcopy(cap)
        limited['confirmed_exercises']=[key for key in cap['confirmed_exercises'] if key!='machine_chest_press']
        status=self.call(0,'GET','status').json
        changed=self.call(0,'PUT','screening',{'screening':{**clear,'capabilities':limited,'observed_on':TODAY.isoformat()},
            'expected_revision':status['state']['revision']})
        self.assertEqual(changed.status_code,200,changed.json)
        self.assertTrue(self.call(0,'GET','status').json['replacement_needed'])
        unsafe=MockProvider()
        with patch.object(Generation,'__init__',synchronous),patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=unsafe.send):
            rejected=self.call(0,'POST','start-training',{'request_key':'synthetic-ineligible-generation-001'})
        self.assertEqual(rejected.status_code,202,rejected.json)
        self.assertNotEqual(rejected.json['status'],'awaiting_review')
        self.assertTrue(unsafe.requests)
        self.assertEqual(service_for(1).plan()['plan_id'],plan['plan_id'])

    def test_changed_readiness_after_interrupted_setup_blocks_generation(self):
        clear=self.setup_details('meal_plan')
        with patch('app.generate_catalogue_week',side_effect=RuntimeError('synthetic interruption')), \
             patch.dict(os.environ,{'POCKETPT_HYPERTROPHY_SHARED_APPROVAL':'0'}):
            self.assertEqual(self.finish_setup(clear).status_code,502)
        self.assertEqual(self.call(0,'GET','status').json['screening']['status'],'completed_no_reported_concerns')
        changed={**clear,'answers':{**clear['answers'],'pain_injury_illness':'yes'}}
        with patch('coaching.private_alpha.normal.begin_training',side_effect=AssertionError('stale screening used')) as start:
            self.assertEqual(self.finish_setup(changed).status_code,200)
        start.assert_not_called()
        self.assertEqual(self.call(0,'GET','status').json['screening']['status'],'requires_review')
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_screens WHERE owner_id=1').fetchone()[0],2)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0],0)

    def test_exhausted_budget_can_retry_exact_start_when_permitted(self):
        clear=self.setup_details()
        with patch.dict(os.environ,{'POCKETPT_HYPERTROPHY_SHARED_APPROVAL':'0'}):
            self.assertEqual(self.finish_setup(clear).status_code,200)
        with patch.dict(os.environ,{'POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO':'1'}):
            denied=self.call(0,'POST','start-training',{})
            self.assertEqual(denied.status_code,422,denied.json)
        self.assertEqual(self.call(0,'GET','generations').json['jobs'],[])
        original=Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs); instance.background=False
        provider=MockProvider()
        with patch.object(Generation,'__init__',synchronous), \
             patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=provider.send):
            one=self.call(0,'POST','start-training',{})
            two=self.call(0,'POST','start-training',{})
        self.assertEqual(one.status_code,202,one.json)
        self.assertEqual(two.status_code,202,two.json)
        self.assertEqual(one.json['id'],two.json['id'])
        self.assertEqual(len(provider.requests),1)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0],1)

    def test_readiness_replay_and_changed_answers_invalidate_pending_review(self):
        clear=self.setup_details('meal_plan')
        from coaching.private_alpha.normal import save_readiness
        original=Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs); instance.background=False
        provider=MockProvider()
        with patch.object(Generation,'__init__',synchronous), \
             patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=provider.send), \
             patch('app.generate_catalogue_week',side_effect=RuntimeError('synthetic interruption')):
            self.assertEqual(self.finish_setup(clear).status_code,502)
        before=self.call(0,'GET','status').json
        self.assertEqual(save_readiness(1,clear)['state'],before['state'])
        job,=self.call(0,'GET','generations').json['jobs']
        candidate=self.call(0,'GET',f"candidates/{job['candidate_id']}").json
        incomplete=dict(clear)
        del incomplete['attested']
        self.assertEqual(self.finish_setup(incomplete).status_code,422)
        self.assertEqual(self.call(0,'GET','status').json['state'],before['state'])
        changed={**clear,'answers':{**clear['answers'],'other_uncertainty':'unknown'},'restrictions':'New reported difficulty'}
        with patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=AssertionError('Unexpected provider request')):
            self.assertEqual(self.finish_setup(changed).status_code,200)
            latest=self.call(0,'GET','status').json
            self.assertEqual(latest['screening']['status'],'requires_review')
            self.assertEqual(latest['screening']['restrictions'],changed['restrictions'])
            self.assertEqual(self.finish_setup(changed).status_code,200)
            self.assertEqual(self.finish_setup(clear).status_code,409)
            self.assertEqual(self.call(0,'POST','start-training',{}).status_code,422)
            rejected=self.call(0,'POST','accept-programme',{'candidate_id':candidate['id'],'digest':candidate['digest'],
                'expected_revision':latest['state']['revision'],'confirm_acceptance':True})
            self.assertEqual(rejected.status_code,422)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_screens WHERE owner_id=1').fetchone()[0],2)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0],1)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM training_plans').fetchone()[0],0)

    def test_expired_unaccepted_candidate_requires_explicit_new_request(self):
        from datetime import timedelta
        from coaching.private_alpha.accounting import RESERVE
        clear=self.setup_details()
        with patch.dict(os.environ,{'POCKETPT_HYPERTROPHY_SHARED_APPROVAL':'0'}):
            self.assertEqual(self.finish_setup(clear).status_code,200)
        original=Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs);instance.background=False
        provider=MockProvider()
        with patch.object(Generation,'__init__',synchronous), patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=provider.send):
            first=self.call(0,'POST','start-training',{})
        self.assertEqual(first.status_code,202,first.json)
        self.assertEqual(first.json['status'],'awaiting_review')
        old_candidate=self.call(0,'GET',f"candidates/{first.json['candidate_id']}").json
        later=TODAY+timedelta(days=1)
        with patch('progress_storage.current_day',return_value=later),patch('coaching.private_alpha.service.current_day',return_value=later),patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=AssertionError('No automatic provider request')):
            self.assertEqual(self.call(0,'GET','status').status_code,200)
            self.assertEqual(self.call(0,'GET','generations').json['jobs'][0]['id'],first.json['id'])
            rejected=self.call(0,'POST','accept-programme',{'candidate_id':old_candidate['id'],'digest':old_candidate['digest'],'expected_revision':old_candidate['state_revision'],'confirm_acceptance':True})
            self.assertNotEqual(rejected.status_code,200)
            old_status=self.call(0,'GET',f"candidates/{old_candidate['id']}").json['status']
            with patch('progress_storage.current_day',return_value=TODAY+timedelta(days=3)):
                self.assertEqual(self.call(0,'GET','generations').json['jobs'][0]['id'],first.json['id'])
            with patch.dict(os.environ,{'POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO':str(3*RESERVE)}):
                denied=self.call(0,'POST','start-training',{})
                self.assertEqual(denied.status_code,422,denied.json)
                self.assertEqual(self.call(0,'GET',f"candidates/{old_candidate['id']}").json['status'],old_status)
            with patch.object(Generation,'_launch',autospec=True,side_effect=lambda engine,identity:engine.job(identity)) as launched:
                second=self.call(0,'POST','start-training',{})
                duplicate=self.call(0,'POST','start-training',{})
            self.assertEqual(second.status_code,202,second.json)
            launched.assert_called_once()
            self.assertEqual(second.json['id'],duplicate.json['id'])
            self.assertNotEqual(second.json['id'],first.json['id'])
            self.assertEqual(self.call(0,'GET',f"candidates/{old_candidate['id']}").json['status'],'superseded')
            self.assertNotEqual(self.call(0,'POST','accept-programme',{'candidate_id':old_candidate['id'],'digest':old_candidate['digest'],'expected_revision':old_candidate['state_revision'],'confirm_acceptance':True}).status_code,200)
        self.assertEqual(len(provider.requests),1)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0],2)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_candidates WHERE owner_id=1').fetchone()[0],1)

    def test_shared_start_recovers_undispatched_prepared_job_and_preserves_grant(self):
        from datetime import timedelta
        from coaching.private_alpha.normal import service_for
        from coaching.private_alpha.accounting import RESERVE
        import time
        clear=self.setup_details()
        with patch.dict(os.environ,{'POCKETPT_HYPERTROPHY_SHARED_APPROVAL':'0'}):
            self.assertEqual(self.finish_setup(clear).status_code,200)
        engine=Generation(service_for(1),enabled=True,cohort_budget=True)
        legacy=engine.prepare('fixture-interrupted-before-queue',(TODAY+timedelta(days=1)).isoformat())
        grant='shared-historical-fixture'
        engine.approve(legacy['id'],grant,2*RESERVE,int(time.time()+900),'Owner-approved application-wide testing budget')
        self.assertEqual(self.call(0,'GET','generations').json['jobs'][0]['status'],'awaiting_authorisation')
        def launch(_instance,identity):
            duplicate=self.call(0,'POST','start-training',{})
            self.assertEqual(duplicate.status_code,202,duplicate.json)
            self.assertEqual(duplicate.json['id'],identity)
            return engine.job(identity)
        with patch.object(Generation,'_launch',autospec=True,side_effect=launch) as launched:
            result=self.call(0,'POST','start-training',{})
        launched.assert_called_once()
        self.assertEqual(result.status_code,202,result.json)
        self.assertEqual(result.json['id'],legacy['id'])
        self.assertEqual(result.json['approval']['id'],grant)
        self.assertEqual(result.json['approval']['status'],'consumed')
        self.assertEqual(result.json['provider_requests'],[])

    def test_completed_block_requires_evidence_and_explicit_next_request(self):
        from datetime import date,timedelta
        from coaching.private_alpha.normal import service_for
        plan,provider,job=self.accept_generated_plan(legacy_screen=False,composition='lose_fat')
        end=date.fromisoformat(plan['effective_until']);next_day=end+timedelta(days=1)
        with patch('progress_storage.current_day',return_value=next_day),patch('coaching.private_alpha.service.current_day',return_value=next_day):
            held=self.call(0,'POST','start-training',{})
            self.assertEqual(held.status_code,422,held.json)
            self.log_plan_evidence(plan)
            sample_workout,sample_exercise=self.sample_exercise(plan)
            self.insert_completion(1,'2026-01-05',sample_exercise['exercise_id'],sample_workout['id'],
                {'name':'Legacy press','planned_sets':3,'planned_reps':'8-10','weight':20,'reps':10,'sets_completed':3})
            review=service_for(1).manual_review()
            self.assertFalse(review['incomplete_performance_evidence'],review)
            self.assertEqual(len(self.call(0,'GET','generations').json['jobs']),1)
            with patch.object(Generation,'_launch',autospec=True,side_effect=lambda engine,identity:engine.job(identity)):
                next_job=self.call(0,'POST','start-training',{})
            self.assertEqual(next_job.status_code,202,next_job.json)
            self.assertNotEqual(next_job.json['id'],job['id'])
            with closing(database.get_db_connection()) as con:
                prepared=json.loads(con.execute('SELECT input_json FROM alpha_generation_jobs WHERE id=?',
                    (next_job.json['id'],)).fetchone()['input_json'])
            self.assertEqual(prepared['context']['profile']['training_objective'],'build_muscle')
            self.assertEqual(prepared['context']['profile']['body_composition_goal'],'lose_fat')
            self.assertEqual(prepared['context']['nutrition_context']['goal'],'lose_weight')
        self.assertEqual(service_for(1).plan()['plan_id'],plan['plan_id'])
        self.assertEqual(len(provider.requests),1)

    def test_explicit_acceptance_of_eligible_current_contract_repeat(self):
        from datetime import date,timedelta
        from coaching.private_alpha.generation import CONTRACT
        from coaching.private_alpha.normal import service_for

        provider=MockProvider()
        send=provider.send
        def measurable_workout(request):
            response=send(request)
            part=response['output'][0]['content'][0]
            proposal=json.loads(part['text'])
            for session in proposal['sessions'].values():
                for exercise in session['exercises']:
                    if exercise['exercise_key']=='assisted_pull_up':
                        exercise.update(exercise_key='lat_pulldown',reason='Measurable pull for repeat evidence fixture.')
            part['text']=json.dumps(proposal)
            return response
        with patch.object(provider,'send',side_effect=measurable_workout):
            source,_,_=self.accept_generated_plan(provider)
        self.assertEqual(source['provenance']['generation_contract'],CONTRACT)
        end=date.fromisoformat(source['effective_until'])
        today=end+timedelta(days=1)
        for workout in source['workouts']:
            if date.fromisoformat(workout['date'])>end-timedelta(days=14):
                for exercise in workout['exercises']:
                    self.log_exercise(workout,exercise)

        def launch(engine,identity):
            engine.run(identity)
            return engine.job(identity)
        with patch('progress_storage.current_day',return_value=today),patch('coaching.private_alpha.service.current_day',return_value=today), \
                patch.object(Generation,'_launch',autospec=True,side_effect=launch), \
                patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=AssertionError('Repeat must be provider-free')) as dispatch:
            report=self.call(0,'POST','observations',{'request_key':'synthetic-current-repeat-checkin','report':{
                'schema_version':1,'observed_on':today.isoformat(),'recovery':'good','technique':'confident',
                'difficulty':'manageable','energy':'good','limitations':{'status':'none','avoid_exercises':[]}}})
            self.assertEqual(report.status_code,200,report.json)
            queued=self.call(0,'POST','start-training',{})
            self.assertEqual(queued.status_code,202,queued.json)
            job=queued.json
            self.assertEqual(job['status'],'awaiting_review',job)
            self.assertEqual(job['result']['continuation']['reason_code'],'later_comparable_evidence')
            self.assertFalse(job['result']['continuation']['progression_allowed'])
            self.assertEqual(job['provider_requests'],[])
            self.assertIsNone(job['approval'])
            candidate=self.call(0,'GET',f'candidates/{job["candidate_id"]}').json
            self.assertEqual(candidate['bundle']['provenance']['generation_contract'],CONTRACT)
            payload={'candidate_id':candidate['id'],'digest':candidate['digest'],
                'expected_revision':candidate['state_revision'],'confirm_acceptance':False}
            blocked=self.call(0,'POST','accept-programme',payload)
            self.assertEqual(blocked.status_code,422,blocked.json)
            self.assertEqual(service_for(1).plan()['plan_id'],source['plan_id'])
            accepted=self.call(0,'POST','accept-programme',{**payload,'confirm_acceptance':True})
            self.assertEqual(accepted.status_code,200,accepted.json)
            self.assertEqual(accepted.json['state']['active_candidate'],candidate['id'])
            dispatch.assert_not_called()
        repeated=service_for(1).plan()
        self.assertEqual(repeated['provenance']['generation_contract'],CONTRACT)
        self.assertEqual(repeated['provenance']['provider_mode'],'provider_free_repeat')
        self.assertEqual(repeated['provenance']['provider_request_count'],0)
        self.assertEqual(service_for(1).plan(source['candidate_id'])['workouts'],source['workouts'])

    def test_incomplete_active_evidence_blocks_continuation_despite_legacy_history(self):
        from datetime import date,timedelta
        from coaching.private_alpha.normal import service_for
        plan,provider,job=self.accept_generated_plan()
        end=date.fromisoformat(plan['effective_until']);next_day=end+timedelta(days=1)
        target=next((workout,exercise) for workout in reversed(plan['workouts'])
            for exercise in reversed(workout['exercises']) if not exercise['prescription'].get('optional'))
        self.insert_completion(1,'2026-01-05',target[1]['exercise_id'],target[0]['id'],
            {'name':'Legacy press','planned_sets':3,'planned_reps':'8-10','weight':20,'reps':10,'sets_completed':3})
        with patch('progress_storage.current_day',return_value=next_day),patch('coaching.private_alpha.service.current_day',return_value=next_day):
            self.log_plan_evidence(plan,skip=(target[0]['date'],target[1]['exercise_id']))
            review=service_for(1).manual_review()
            self.assertTrue(review['incomplete_performance_evidence'])
            self.assertIn('Legacy press',[row.get('name') for row in review['logs']])
            held_missing=self.call(0,'POST','start-training',{})
            self.assertEqual(held_missing.status_code,422,held_missing.json)
            self.log_exercise(target[0],target[1],incomplete=True)
            review=service_for(1).manual_review()
            self.assertTrue(review['incomplete_performance_evidence'])
            saved=next(row for row in review['logs'] if row['exercise_id']==target[1]['exercise_id'] and row['date']==target[0]['date'])
            self.assertIs(saved['is_complete'],False)
            held_incomplete=self.call(0,'POST','start-training',{})
            self.assertEqual(held_incomplete.status_code,422,held_incomplete.json)
            self.assertEqual(len(self.call(0,'GET','generations').json['jobs']),1)
        self.assertEqual(len(provider.requests),1)
        self.assertEqual(service_for(1).plan()['plan_id'],plan['plan_id'])

    def test_completion_evidence_is_scoped_to_each_account(self):
        from datetime import date,timedelta
        from coaching.private_alpha.normal import service_for
        plan,provider,job=self.accept_generated_plan()
        end=date.fromisoformat(plan['effective_until']);next_day=end+timedelta(days=1)
        self.log_plan_evidence(plan)
        sample_workout,sample_exercise=self.sample_exercise(plan)
        self.insert_completion(1,'2026-01-05',sample_exercise['exercise_id'],sample_workout['id'],
            {'name':'Legacy press','planned_sets':3,'planned_reps':'8-10','weight':20,'reps':10,'sets_completed':3})
        self.insert_completion(2,'2026-01-06',sample_exercise['exercise_id'],sample_workout['id'],
            {'name':'Other account unstated','planned_sets':3,'planned_reps':'8-10',
             'sets':[{'id':'set-1','weight':20,'reps':8,'seconds':None,'rir':0,'completed':True,'set_type':'working','setup_note':''}],
             'revision':1})
        with patch('coaching.private_alpha.service.current_day',return_value=next_day):
            mine=service_for(1).manual_review()
            other=service_for(2).manual_review()
        self.assertFalse(mine['incomplete_performance_evidence'],mine)
        self.assertIn('Legacy press',[row.get('name') for row in mine['logs']])
        self.assertNotIn('Other account unstated',[row.get('name') for row in mine['logs']])
        self.assertTrue(other['incomplete_performance_evidence'])
        self.assertEqual([row.get('name') for row in other['logs']],['Other account unstated'])
        self.assertNotIn('Legacy press',[row.get('name') for row in other['logs']])
        self.assertEqual(len(provider.requests),1)

    def test_partial_history_and_optional_work_do_not_block_required_continuation(self):
        from datetime import date,timedelta
        from coaching.private_alpha.normal import service_for
        plan,provider,job=self.accept_generated_plan()
        optional_workout,optional_exercise=self.sample_exercise(plan)
        with closing(database.get_db_connection()) as con, con:
            row=con.execute('SELECT prescription_json FROM exercises WHERE id=?',(optional_exercise['exercise_id'],)).fetchone()
            prescription=json.loads(row['prescription_json']);prescription['optional']=True
            con.execute('UPDATE exercises SET prescription_json=? WHERE id=?',(json.dumps(prescription),optional_exercise['exercise_id']))
        plan=service_for(1).plan()
        optional_workout,optional_exercise=next((w,e) for w in plan['workouts'] for e in w['exercises']
            if e['exercise_id']==optional_exercise['exercise_id'])
        self.log_plan_evidence(plan)
        self.log_exercise(optional_workout,optional_exercise,incomplete=True)
        self.insert_completion(1,'2026-11-01',optional_exercise['exercise_id'],optional_workout['id'],
            {'name':'Earlier programme partial','planned_sets':3,'planned_reps':'8-10','revision':1,'is_complete':False,
             'sets':[{'id':'set-1','weight':20,'reps':8,'seconds':None,'rir':0,'completed':True,'set_type':'working','setup_note':''},
                     {'id':'set-2','weight':20,'reps':8,'seconds':None,'rir':0,'completed':False,'set_type':'working','setup_note':''}]})
        end=date.fromisoformat(plan['effective_until']);next_day=end+timedelta(days=1)
        with patch('progress_storage.current_day',return_value=next_day),patch('coaching.private_alpha.service.current_day',return_value=next_day):
            review=service_for(1).manual_review()
            self.assertFalse(review['incomplete_performance_evidence'],review)
            names=[row.get('name') for row in review['logs']]
            self.assertIn('Earlier programme partial',names)
            optional_log=next(row for row in review['logs'] if row['exercise_id']==optional_exercise['exercise_id'] and row['date']==optional_workout['date'])
            self.assertIs(optional_log['is_complete'],False)
            self.assertEqual(len(self.call(0,'GET','generations').json['jobs']),1)
            with patch.object(Generation,'_launch',autospec=True,side_effect=lambda engine,identity:engine.job(identity)):
                next_job=self.call(0,'POST','start-training',{})
            self.assertEqual(next_job.status_code,202,next_job.json)
            self.assertNotEqual(next_job.json['id'],job['id'])
        self.assertEqual(service_for(1).plan()['plan_id'],plan['plan_id'])
        self.assertEqual(len(provider.requests),1)


    def test_normal_onboarding_generation_acceptance_and_isolation(self):
        from test_daily_tracking import TARGETS
        raw=deepcopy(FIX[1]['state']['original']['input'])
        original=Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs); instance.background=False
        providers=[MockProvider(),MockProvider()]
        for n, environment in enumerate(('full_gym','full_gym')):
            body={**raw['body_details'],'trainingEnvironment':environment,'weight':raw['body_details']['weight']+n}
            profile={**raw['profile'],'experience':'intermediate' if n==0 else 'advanced','session_minutes':75,'weekly_minutes':75*len(raw['profile']['available_days'])}
            with patch.object(Generation,'__init__',synchronous), patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=providers[n].send):
                for path,method,value in (
                    ('/api/mobile/setup','POST',{'mode':'macros'}),
                    ('/api/userDetails','POST',body),
                    ('/api/trainingCoach/profile','PUT',profile),
                    ('/api/nutritionPreferences','PUT',{'mode':'macros','target_mode':'manual','targets':TARGETS,'meals_per_day':3}),
                    ('/api/mobile/setup/complete','POST',{}),
                ):
                    r=self.client.open(path,method=method,json=value,headers=self.headers[n])
                    self.assertEqual(r.status_code,200,(path,r.json))
                status=self.call(n,'GET','status').json
                self.assertEqual(status['assessment']['profile']['experience'],profile['experience'])
                self.assertIsNone(status['screening'])
                jobs=self.call(n,'GET','generations').json['jobs']
                self.assertEqual(len(jobs),1)
                self.assertEqual(jobs[0]['status'],'awaiting_review', (n, (jobs[0].get('result') or {}).get('independent_validation',{}).get('mandatory_failures'), (jobs[0].get('result') or {}).get('independent_validation',{}).get('questions')))
                cid=jobs[0]['candidate_id']
                candidate=self.call(n,'GET',f'candidates/{cid}').json
                receipt={'candidate_id':cid,'digest':candidate['digest'],
                    'expected_revision':status['state']['revision'],'confirm_acceptance':True}
                r=self.call(n,'POST','accept-programme',receipt)
                self.assertEqual(r.status_code,200,r.json)
                replay=self.call(n,'POST','accept-programme',receipt)
                self.assertEqual(replay.status_code,200,replay.json)
                self.assertEqual(replay.json['state']['active_candidate'],cid)
                plan=self.call(n,'GET','plan').json['plan']
                self.assertTrue(plan['workouts'])
                self.assertEqual(plan['provenance']['model_identifier'],'gpt-6-luna')
                workout=next(w for w in plan['workouts'] if w['exercises'])
                before=self.client.get('/api/home/training?date='+TODAY.isoformat(),headers=self.headers[n])
                self.assertEqual(before.json['state'],'upcoming',before.json)
                self.assertEqual(before.json['start'],plan['effective_from'])
                scheduled=self.client.get('/api/home/training?date='+workout['date'],headers=self.headers[n])
                self.assertEqual(scheduled.json['sessions'][0]['id'],workout['id'],scheduled.json)
                invalid=self.call(n,'GET',f"diary?date={TODAY.isoformat()}&workout_id={workout['id']}")
                self.assertEqual(invalid.status_code,404)
                self.assertEqual(len(providers[n].requests),1)
                if n==0:
                    self.assertEqual(self.call(1,'GET',f'candidates/{cid}').status_code,404)
                r=self.call(n,'POST','start-training',{})
                self.assertEqual(r.status_code,422,r.json)
                self.assertEqual(len(providers[n].requests),1)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(DISTINCT user_id) FROM training_plans').fetchone()[0],2)

    def test_operator_reconciliation_releases_only_fully_accounted_stopped_grant(self):
        from coaching.private_alpha.accounting import RESERVE
        from coaching.private_alpha.generation import reconcile_stopped
        from coaching.private_alpha.shared_store import SharedDatabaseStore
        with closing(database.get_db_connection()) as con, con:
            con.execute("INSERT INTO alpha_generation_jobs(id,owner_id,request_key,input_digest,input_json,context_token,status,phase,error) VALUES(?,?,?,?,?,?,?,?,?)",
                ('fixture-stopped-reconcile',1,'fixture-reconcile-key','digest','{}','token','stopped','roadmap','CoachingError: Generation stopped.'))
            con.execute('INSERT INTO alpha_generation_approvals(id,owner_id,job_id,cap_nano,expires_at,status,source) VALUES(?,?,?,?,?,?,?)',
                ('fixture-reconcile-grant',1,'fixture-stopped-reconcile',3*RESERVE,9999999999,'stopped','Owner-approved application-wide testing budget'))
            con.execute('INSERT INTO alpha_generation_requests(id,job_id,phase,request_hash,request_json,reservation_nano,status,response_id,response_json,usage_json,cost_nano,latency) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
                ('fixture-reconcile-request','fixture-stopped-reconcile','roadmap','hash','{}',RESERVE,'accounted','fixture-response','{}','{}',703010,1.0))
        store=SharedDatabaseStore(1)
        result=reconcile_stopped(store,'fixture-stopped-reconcile',operator_reference='Owner-approved fixture reconciliation 2026-12-19')
        self.assertEqual(result['job_status'],'reconciled');self.assertEqual(result['approval_status'],'released');self.assertFalse(result['already_reconciled'])
        self.assertEqual(result['provider_requests'],1);self.assertEqual(result['accounted_cost_nano'],703010)
        again=reconcile_stopped(store,'fixture-stopped-reconcile',operator_reference='Owner-approved fixture reconciliation 2026-12-19')
        self.assertTrue(again['already_reconciled'])
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute("SELECT status FROM alpha_generation_jobs WHERE id='fixture-stopped-reconcile'").fetchone()[0],'reconciled')
            grant=con.execute("SELECT status,cap_nano FROM alpha_generation_approvals WHERE id='fixture-reconcile-grant'").fetchone()
            self.assertEqual(tuple(grant),('released',3*RESERVE))
            request=con.execute("SELECT status,cost_nano FROM alpha_generation_requests WHERE id='fixture-reconcile-request'").fetchone()
            self.assertEqual(tuple(request),('accounted',703010))
            events=con.execute("SELECT body_json FROM alpha_events WHERE owner_id=1 AND kind='operator_reconciliation'").fetchall()
            self.assertEqual(len(events),1)
            body=json.loads(events[0][0]);self.assertEqual(body['job_id'],'fixture-stopped-reconcile')
            self.assertFalse(body['automatic_retry']);self.assertEqual(body['operator_reference'],'Owner-approved fixture reconciliation 2026-12-19')

    def test_operator_reconciliation_refuses_unaccounted_dispatch(self):
        from coaching.private_alpha.accounting import RESERVE
        from coaching.private_alpha.generation import reconcile_stopped
        from coaching.private_alpha.shared_store import SharedDatabaseStore
        with closing(database.get_db_connection()) as con, con:
            con.execute("INSERT INTO alpha_generation_jobs(id,owner_id,request_key,input_digest,input_json,context_token,status,phase,error) VALUES(?,?,?,?,?,?,?,?,?)",
                ('fixture-stopped-unresolved',1,'fixture-unresolved-key','digest','{}','token','stopped','roadmap','CoachingError: Generation stopped.'))
            con.execute('INSERT INTO alpha_generation_approvals(id,owner_id,job_id,cap_nano,expires_at,status,source) VALUES(?,?,?,?,?,?,?)',
                ('fixture-unresolved-grant',1,'fixture-stopped-unresolved',3*RESERVE,9999999999,'stopped','Owner-approved application-wide testing budget'))
            con.execute('INSERT INTO alpha_generation_requests(id,job_id,phase,request_hash,request_json,reservation_nano,status) VALUES(?,?,?,?,?,?,?)',
                ('fixture-unresolved-request','fixture-stopped-unresolved','roadmap','hash','{}',RESERVE,'dispatch_started'))
        with self.assertRaisesRegex(ValueError,'unaccounted provider dispatch'):
            reconcile_stopped(SharedDatabaseStore(1),'fixture-stopped-unresolved',operator_reference='Owner-approved fixture reconciliation 2026-12-19')
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute("SELECT status FROM alpha_generation_jobs WHERE id='fixture-stopped-unresolved'").fetchone()[0],'stopped')
            self.assertEqual(con.execute("SELECT status FROM alpha_generation_approvals WHERE id='fixture-unresolved-grant'").fetchone()[0],'stopped')
            self.assertEqual(con.execute("SELECT COUNT(*) FROM alpha_events WHERE owner_id=1 AND kind='operator_reconciliation'").fetchone()[0],0)

    def test_released_grants_do_not_consume_shared_slots(self):
        from coaching.private_alpha import cohort
        from coaching.private_alpha.accounting import RESERVE
        with closing(database.get_db_connection()) as con, con:
            for n in range(3):
                con.execute('INSERT INTO alpha_generation_approvals(id,owner_id,job_id,cap_nano,expires_at,status,source) VALUES(?,?,?,?,?,?,?)',
                    (f'fixture-active-{n}',1,f'fixture-active-job-{n}',2*RESERVE,9999999999,'stopped','Owner-approved application-wide testing budget'))
            con.execute('INSERT INTO alpha_generation_approvals(id,owner_id,job_id,cap_nano,expires_at,status,source) VALUES(?,?,?,?,?,?,?)',
                ('fixture-released',1,'fixture-released-job',2*RESERVE,9999999999,'released','Owner-approved application-wide testing budget'))
        with closing(database.get_db_connection()) as con, con:
            cohort.reserve_approval(con,1,2*RESERVE)
            con.execute('INSERT INTO alpha_generation_approvals(id,owner_id,job_id,cap_nano,expires_at,status,source) VALUES(?,?,?,?,?,?,?)',
                ('fixture-active-3',1,'fixture-active-job-3',2*RESERVE,9999999999,'stopped','Owner-approved application-wide testing budget'))
            with self.assertRaisesRegex(ValueError,'shared testing spending ceiling'):
                cohort.reserve_approval(con,1,2*RESERVE)

    def test_repeated_failed_reconciliations_cannot_exceed_original_budget(self):
        from coaching.private_alpha import cohort
        from coaching.private_alpha.accounting import RESERVE
        from coaching.private_alpha.generation import reconcile_stopped
        from coaching.private_alpha.shared_store import SharedDatabaseStore
        store=SharedDatabaseStore(1)
        for n in range(4):
            job=f'fixture-repeated-job-{n}'
            grant=f'fixture-repeated-grant-{n}'
            with closing(database.get_db_connection()) as con, con:
                con.execute('BEGIN IMMEDIATE')
                cohort.reserve_approval(con,1,2*RESERVE)
                con.execute('INSERT INTO alpha_generation_jobs(id,owner_id,request_key,input_digest,input_json,context_token,status,phase,error) VALUES(?,?,?,?,?,?,?,?,?)',
                    (job,1,f'fixture-repeated-key-{n}','digest','{}','token','stopped','draft','CoachingError: Generation stopped.'))
                con.execute('INSERT INTO alpha_generation_approvals(id,owner_id,job_id,cap_nano,expires_at,status,source) VALUES(?,?,?,?,?,?,?)',
                    (grant,1,job,2*RESERVE,9999999999,'stopped','Owner-approved application-wide testing budget'))
                for phase in ('initial','correction'):
                    con.execute('INSERT INTO alpha_generation_requests(id,job_id,phase,request_hash,request_json,reservation_nano,status,response_id,response_json,usage_json,cost_nano,latency) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
                        (f'{grant}-{phase}',job,phase,'hash','{}',RESERVE,'accounted',f'resp-{n}-{phase}','{}','{}',RESERVE,1.0))
            result=reconcile_stopped(store,job,operator_reference=f'Owner-approved repeated fixture reconciliation {n}')
            self.assertEqual(result['job_status'],'reconciled')
            self.assertEqual(result['accounted_cost_nano'],2*RESERVE)
            self.assertFalse(result['already_reconciled'])
        with closing(database.get_db_connection()) as con, con:
            self.assertEqual(tuple(con.execute("SELECT COUNT(*),COALESCE(SUM(cost_nano),0) FROM alpha_generation_requests WHERE status='accounted'").fetchone()), (8,8*RESERVE))
            self.assertEqual(con.execute("SELECT COUNT(*) FROM alpha_generation_approvals WHERE status='released'").fetchone()[0],4)
            self.assertEqual(con.execute("SELECT COUNT(*) FROM alpha_events WHERE owner_id=1 AND kind='operator_reconciliation'").fetchone()[0],4)
            for n in range(4):
                self.assertEqual(con.execute('SELECT status FROM alpha_generation_jobs WHERE id=?',(f'fixture-repeated-job-{n}',)).fetchone()[0],'reconciled')
            with self.assertRaisesRegex(ValueError,'shared testing spending ceiling'):
                cohort.reserve_approval(con,1,2*RESERVE)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0],4)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_jobs').fetchone()[0],4)
        self.assertLessEqual(8*RESERVE,cohort.MAX_BUDGET_NANO)

    def test_shared_budget_and_readiness_block_paid_calls(self):
        from coaching.private_alpha.normal import begin_training
        with patch.dict(os.environ,{'POCKETPT_HYPERTROPHY_SHARED_APPROVAL':'0'}):
            with self.assertRaises(ValueError): begin_training(1)
        self.assertTrue(self.call(0,'GET','access').json['enabled'])
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_requests').fetchone()[0],0)

    def test_synthetic_wheelchair_capabilities_remain_on_generation_hold(self):
        from coaching.disciplines.hypertrophy_readiness import readiness_concern
        from coaching.private_alpha.normal import begin_training
        raw=deepcopy(FIX[1]['state']['original']['input'])
        for capability in (
            'Wheelchair user; seated upper-body movement comfortable; transfers require assistance',
            'Wheelchair user; upper-body movement comfortable; lower-body capacity unknown',
        ):
            with self.subTest(capability=capability):
                context={'profile':{**raw['profile'],'limitations':capability,'baseline':''},'checkins':[]}
                concern=readiness_concern(context)
                self.assertEqual(concern['status'],'needs_information')
                self.assertTrue(any('left and right limb' in q for q in concern['questions']))
        # An attested screen with no other reported symptoms cannot erase the
        # structured assessment limitation or dispatch a provider request.
        screen=self.setup_details()
        profile={**raw['profile'],'session_minutes':75,'weekly_minutes':75*len(raw['profile']['available_days']),
                 'limitations':'Wheelchair user; seated upper-body movement comfortable; transfers require assistance'}
        updated=self.client.put('/api/trainingCoach/profile',json=profile,headers=self.headers[0])
        self.assertEqual(updated.status_code,200,updated.json)
        self.assertEqual(self.finish_setup(screen).status_code,200)
        with patch('coaching.private_alpha.generation.LiveProvider.send',side_effect=AssertionError('provider dispatched')):
            with self.assertRaisesRegex(ValueError,'movement restrictions'):
                begin_training(1)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_generation_requests').fetchone()[0],0)

if __name__ == '__main__':
    unittest.main()
