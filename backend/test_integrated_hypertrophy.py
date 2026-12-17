import sqlite3
import tempfile
import unittest
import json
import os
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from flask import Flask,session

import database
from coaching.private_alpha.shared_store import SharedDatabaseStore, install_cohort_schema
from coaching.private_alpha.integrated import install, mount, PREFIX, active_plan_id
from test_private_alpha import FIX, TODAY


class IntegratedHypertrophyTests(unittest.TestCase):
    def setUp(self):
        self.envpatch = patch.dict(os.environ, {
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID': '1',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED': '1',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCEPTANCE_ENABLED': '0',
            'POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED': '0',
        })
        self.envpatch.start()
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "users.db"

        def connect():
            con = sqlite3.connect(self.path)
            con.row_factory = sqlite3.Row
            return con

        self.connect = connect
        self.scope = database.connection_scope(connect)
        self.scope.__enter__()
        database.create_tables()
        with closing(connect()) as con, con:
            con.execute("INSERT INTO users(id,username,name,lastname,email,password) VALUES(1,'owner','Owner','','','hash')")
            con.execute("INSERT INTO users(id,username,name,lastname,email,password) VALUES(2,'other','Other','','','hash')")
        install_cohort_schema()
        self.app = Flask(__name__)
        self.app.secret_key = "test-secret"
        self.app.add_url_rule('/api/register', 'register', lambda: {'ok': True})
        install(self.app)
        self.client = self.app.test_client()
        self.identity = patch('mobile_auth.mobile_identity', side_effect=self._identity)
        self.identity.start()
        self.client.get(PREFIX+'/access',headers={'Authorization':'Bearer owner-token'})

    @staticmethod
    def _identity(value):
        if value == 'Bearer owner-token':
            return {'id': 1, 'username': 'owner'}
        if value == 'Bearer other-token':
            return {'id': 2, 'username': 'other'}
        return None

    def tearDown(self):
        self.identity.stop()
        self.envpatch.stop()
        self.scope.__exit__(None, None, None)
        self.temp.cleanup()

    def test_coaching_routes_live_inside_main_api_and_share_account_session(self):
        paths = {rule.rule for rule in self.app.url_map.iter_rules()}
        self.assertIn('/api/register', paths)
        self.assertIn(PREFIX + '/status', paths)
        self.assertNotIn('/api/private-alpha/status', paths)
        owner = self.client.get(PREFIX + '/access', headers={'Authorization': 'Bearer owner-token'})
        self.assertEqual(owner.status_code, 200)
        self.assertTrue(owner.json['enabled'])
        status = self.client.get(PREFIX + '/status', headers={'Authorization': 'Bearer owner-token'})
        self.assertEqual(status.status_code, 200, status.json)
        self.assertEqual(status.json['state']['revision'], 0)

    def test_second_registered_user_has_an_independent_coaching_state(self):
        with closing(database.get_db_connection()) as con, con:
            con.execute("INSERT INTO user_details(age,weight,height,gender,goal,trainingEnvironment,activity,user_id) VALUES(32,80,180,'male','gain_muscle','full_gym','medium_activity',2)")
        response = self.client.get(PREFIX + '/access', headers={'Authorization': 'Bearer other-token'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json['enabled'])
        self.assertTrue(response.json['hypertrophy_required'])
        self.assertIsNone(response.json['code'])
        second = self.client.get(PREFIX + '/status', headers={'Authorization': 'Bearer other-token'})
        self.assertEqual(second.status_code,200)
        self.assertEqual(second.json['state']['owner_id'],2)
        self.assertIsNone(second.json['assessment'])

    def test_access_creates_missing_account_state_from_shared_schema(self):
        with patch.dict(os.environ, {'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID': '2'}):
            response = self.client.get(PREFIX + '/access', headers={'Authorization': 'Bearer other-token'})
        self.assertEqual(response.status_code, 200, response.json)
        self.assertTrue(response.json['allowed'])
        self.assertTrue(response.json['enabled'])
        self.assertIsNone(response.json['code'])

    def test_access_reports_disabled_feature_without_revoking_owner_access(self):
        with patch.dict(os.environ, {'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED': '0'}):
            response = self.client.get(PREFIX + '/access', headers={'Authorization': 'Bearer owner-token'})
        self.assertEqual(response.status_code, 200, response.json)
        self.assertTrue(response.json['allowed'])
        self.assertFalse(response.json['enabled'])
        self.assertEqual(response.json['code'], 'temporarily_disabled')

    def test_access_expired_session_is_an_auth_error_not_an_allowlist_denial(self):
        response = self.client.get(PREFIX + '/access', headers={'Authorization': 'Bearer expired-token'})
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json['code'], 'session_expired')

    def test_registered_account_access_requires_no_account_configuration(self):
        with closing(database.get_db_connection()) as con, con:
            con.execute("INSERT INTO user_details(age,weight,height,gender,goal,trainingEnvironment,activity,user_id) VALUES(32,80,180,'male','gain_muscle','full_gym','medium_activity',1)")
        with patch.dict(os.environ, {'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID': ''}):
            response = self.client.get(PREFIX + '/access', headers={'Authorization': 'Bearer owner-token'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json['allowed'])
        self.assertTrue(response.json['hypertrophy_required'])
        self.assertFalse(response.json['generation_enabled'])

    def test_access_database_error_is_reported_as_unavailable(self):
        with patch('coaching.private_alpha.integrated.SharedDatabaseStore.connect', side_effect=sqlite3.OperationalError('database unavailable')):
            response = self.client.get(PREFIX + '/access', headers={'Authorization': 'Bearer owner-token'})
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json['code'], 'backend_unavailable')

    def test_allowlisted_hypertrophy_account_cannot_fall_back_to_legacy_generation(self):
        with closing(database.get_db_connection()) as con, con:
            con.execute('INSERT INTO coaching_profiles(user_id,profile_json) VALUES(1,?)',
                        (json.dumps({'primary_goal':'hypertrophy','sport':'resistance'}),))
        with patch.dict('os.environ', {'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID':'1'}):
            from app import legacy_training_write_blocked
            with self.app.test_request_context('/api/generateTrainingPlan'):
                session['id']=1
                response=legacy_training_write_blocked()
        self.assertEqual(response[1],409)
        self.assertEqual(response[0].json['code'],'stage84_pathway_required')

    def test_unallowlisted_hypertrophy_account_cannot_fall_back_to_legacy_generation(self):
        with closing(database.get_db_connection()) as con, con:
            con.execute("INSERT INTO user_details(age,weight,height,gender,goal,trainingEnvironment,activity,user_id) VALUES(32,80,180,'male','gain_muscle','full_gym','medium_activity',2)")
        from app import legacy_training_write_blocked
        with self.app.test_request_context('/api/generateTrainingPlan'):
            session['id']=2
            response=legacy_training_write_blocked()
        self.assertEqual(response[1],409)
        self.assertEqual(response[0].json['code'],'stage84_pathway_required')

    def test_existing_registration_data_and_workout_tables_remain_in_same_database(self):
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM users').fetchone()[0], 2)
            self.assertTrue(con.execute("SELECT 1 FROM sqlite_master WHERE name='training_plans'").fetchone())
            self.assertTrue(con.execute("SELECT 1 FROM sqlite_master WHERE name='exercise_completions'").fetchone())
            self.assertTrue(con.execute("SELECT 1 FROM sqlite_master WHERE name='alpha_assessments'").fetchone())

    def test_assessment_and_readiness_persist_in_the_regular_pocketpt_database(self):
        raw = FIX[1]['state']['original']['input']
        assessment = {
            'body_details': raw['body_details'],
            'profile': {**raw['profile'],'primary_priority_kind':'exercise_performance','primary_priority':'Barbell bench press',
                        'secondary_priority_kind':'muscle_development','secondary_priority':'Shoulders'},
            'allow_time_flexibility': True,
            'session_time_limits': {},
        }
        with patch('coaching.private_alpha.service.current_day', return_value=TODAY):
            saved = self.client.put(PREFIX + '/assessment', headers={'Authorization': 'Bearer owner-token'},
                json={'assessment': assessment, 'expected_revision': 0})
            self.assertEqual(saved.status_code, 200, saved.json)
            screen = {'answers': {key: 'no' for key in ('symptoms','clinician_limits','pain_injury_illness','other_uncertainty')},
                      'restrictions': '', 'attested': True, 'observed_on': TODAY.isoformat()}
            screened = self.client.put(PREFIX + '/screening', headers={'Authorization': 'Bearer owner-token'},
                json={'screening': screen, 'expected_revision': 1})
            self.assertEqual(screened.status_code, 200, screened.json)
            status = self.client.get(PREFIX + '/status', headers={'Authorization': 'Bearer owner-token'})
            self.assertEqual(status.status_code, 200)
            self.assertEqual(status.json['assessment']['source'], 'owner_report')
            self.assertEqual(status.json['assessment']['profile']['primary_priority'], 'Barbell bench press')
            self.assertEqual(status.json['assessment']['profile']['secondary_priority'], 'Shoulders')
            self.assertEqual(status.json['screening']['status'], 'completed_no_reported_concerns')
            with closing(database.get_db_connection()) as con:
                self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_assessments WHERE owner_id=1').fetchone()[0], 1)
                self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_screens WHERE owner_id=1').fetchone()[0], 1)

    def test_application_plan_routing_tracks_acceptance_future_start_and_rollback(self):
        with closing(database.get_db_connection()) as con, con:
            legacy=con.execute("INSERT INTO training_plans(user_id,plan_name,effective_from) VALUES(1,'Legacy',?)",((TODAY.replace(day=TODAY.day-1)).isoformat(),)).lastrowid
            future=con.execute("INSERT INTO training_plans(user_id,plan_name,effective_from) VALUES(1,'Stage84',?)",((TODAY.replace(day=TODAY.day+1)).isoformat(),)).lastrowid
            con.execute("INSERT INTO alpha_candidates(id,owner_id,request_key,digest,assessment_id,screen_id,state_revision,plan_id,status,bundle_json,validation_json) VALUES(1,1,'route-fixture-00001','route-digest',1,1,0,?,'accepted','{}','{}')",(future,))
            con.execute('UPDATE alpha_state SET active_candidate=1,legacy_fallback_plan_id=? WHERE owner_id=1',(legacy,))
        with closing(database.get_db_connection()) as con, patch('coaching.private_alpha.integrated.allowlisted_account_id',return_value=1):
            self.assertIsNone(active_plan_id(1,TODAY.isoformat(),con))
            self.assertEqual(active_plan_id(1,(TODAY.replace(day=TODAY.day+1)).isoformat(),con),future)
            self.assertIsNone(active_plan_id(2,TODAY.isoformat(),con))
            con.execute('UPDATE alpha_state SET active_candidate=NULL WHERE owner_id=1')
            self.assertIsNone(active_plan_id(1,(TODAY.replace(day=TODAY.day+2)).isoformat(),con))

    def test_accepted_plan_returns_non_sensitive_generation_provenance(self):
        from coaching.private_alpha.service import Service
        provenance={'origin':'stage84_ai_generated','model_identifier':'gpt-6-luna','reasoning_effort':'low',
                    'provider_mode':'responses_api','generated_at':'2026-12-14T12:00:00+00:00',
                    'accepted_at':'2026-12-14','independent_validation':'valid_awaiting_qualitative_review',
                    'block_horizon_weeks':8}
        with closing(database.get_db_connection()) as con,con:
            assessment=con.execute("INSERT INTO alpha_assessments(owner_id,body_json,digest) VALUES(1,'{}','a')").lastrowid
            screen=con.execute("INSERT INTO alpha_screens(owner_id,assessment_id,body_json,digest) VALUES(1,?,'{}','s')",(assessment,)).lastrowid
            plan=con.execute('INSERT INTO training_plans(user_id,plan_name,effective_from,coaching_json) VALUES(1,?,?,?)',
                             ('Reviewable',TODAY.isoformat(),json.dumps({'coaching_metadata':provenance}))).lastrowid
            con.execute("INSERT INTO alpha_candidates(id,owner_id,request_key,digest,assessment_id,screen_id,state_revision,plan_id,status,bundle_json,validation_json) VALUES(1,1,'source-proof-000001','source-proof',?,?,0,?,'accepted',?,'{}')",
                        (assessment,screen,plan,json.dumps({'roadmap':{'assessment':'Reviewed','phases':[]}})))
            con.execute('UPDATE alpha_state SET active_candidate=1 WHERE owner_id=1')
        with patch('coaching.private_alpha.service.current_day',return_value=TODAY):
            result=Service(SharedDatabaseStore(1)).plan()
        self.assertEqual(result['provenance'],provenance)
        self.assertNotIn('profile',result['provenance'])

    def test_coached_set_logging_uses_the_regular_workout_history_tables(self):
        with closing(database.get_db_connection()) as con, con:
            plan_id = con.execute("INSERT INTO training_plans(user_id,plan_name,effective_from,coaching_json) VALUES(1,'Reviewed fixture',?,?)",
                                  (TODAY.isoformat(), '{}')).lastrowid
            workout_id = con.execute("INSERT INTO workouts(plan_id,day_name,focus,exercise_duration,week_index,optional,session_type) VALUES(?,?,?,?,1,0,'training')",
                                     (plan_id,'Saturday','Upper body','30 Min')).lastrowid
            prescription = {'kind':'resistance','alpha_policy':'pocketpt.private-alpha.stage84.v1','exercise_key':'barbell_bench',
                            'measurement_unit':'kg_total','targets':[{'set_type':'working','repeat':1,'reps_min':8,'reps_max':10,
                            'rir':2,'rest_seconds':90,'load_kg':None,'seconds':None,'distance_m':None,'effort':''}]}
            exercise_id = con.execute("INSERT INTO exercises(workout_id,exercise_name,sets,reps,prescription_json) VALUES(?,?,?,?,?)",
                                      (workout_id,'Synthetic bench','1','8-10',json.dumps(prescription))).lastrowid
            bundle = {'roadmap':{'assessment':'Synthetic persistence fixture','phases':[]}}
            con.execute("INSERT INTO alpha_candidates(id,owner_id,request_key,digest,assessment_id,screen_id,state_revision,roadmap_id,plan_id,status,bundle_json,validation_json) VALUES(1,1,'synthetic-key-000001','synthetic-digest',1,1,0,1,?,'accepted',?, '{}')",
                        (plan_id,json.dumps(bundle)))
            con.execute('UPDATE alpha_state SET active_candidate=1 WHERE owner_id=1')
        payload={'date':TODAY.isoformat(),'expected_revision':0,'sets':[{'id':'set-1','weight':40,'reps':8,'rir':2,'completed':True,'setup_note':''}]}
        with patch('progress_storage.current_day',return_value=TODAY):
            response=self.client.put(PREFIX+f'/exercises/{exercise_id}/sets',headers={'Authorization':'Bearer owner-token'},json=payload)
            self.assertEqual(response.status_code,200,response.json)
            diary=self.client.get(PREFIX+f'/diary?date={TODAY.isoformat()}&workout_id={workout_id}',headers={'Authorization':'Bearer owner-token'})
            self.assertEqual(diary.status_code,200,diary.json)
            self.assertEqual(diary.json['workout_totals']['completed_sets'],1)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_completions WHERE user_id=1').fetchone()[0],1)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM exercise_completions WHERE user_id=2').fetchone()[0],0)

    def test_in_app_generation_authorisation_requires_a_separate_owner_confirmation(self):
        self.client.get(PREFIX+'/access',headers={'Authorization':'Bearer owner-token'})
        app=Flask('generation-confirmation-test');app.secret_key='test-secret'
        mount(app,SharedDatabaseStore(1),1,enabled=True,acceptance=False,generation=True)
        client=app.test_client();headers={'Authorization':'Bearer owner-token'}
        engine=app.extensions['pocketpt_experimental_hypertrophy']['alpha_generation']
        with patch.object(engine,'owner_authorize',return_value={'approval':{'cap_nano':1794375000}}) as authorize:
            missing=client.post(PREFIX+'/generations/job-id/authorize',headers=headers,json={})
            self.assertEqual(missing.status_code,422)
            authorize.assert_not_called()
            confirmed=client.post(PREFIX+'/generations/job-id/authorize',headers=headers,json={'confirm_spending_authorisation':True})
            self.assertEqual(confirmed.status_code,201,confirmed.json)
            authorize.assert_called_once_with('job-id')


if __name__ == '__main__':
    unittest.main()
