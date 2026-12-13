import sqlite3
import tempfile
import unittest
import json
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from flask import Flask

import database
from coaching.private_alpha.shared_store import SharedDatabaseStore, install
from coaching.private_alpha.integrated import mount, PREFIX
from test_private_alpha import FIX, TODAY


class IntegratedHypertrophyTests(unittest.TestCase):
    def setUp(self):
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
        install(1)
        self.app = Flask(__name__)
        self.app.secret_key = "test-secret"
        self.app.add_url_rule('/api/register', 'register', lambda: {'ok': True})
        mount(self.app, SharedDatabaseStore(1), 1, enabled=True)
        self.client = self.app.test_client()
        self.identity = patch('mobile_auth.mobile_identity', side_effect=self._identity)
        self.identity.start()

    @staticmethod
    def _identity(value):
        if value == 'Bearer owner-token':
            return {'id': 1, 'username': 'owner'}
        if value == 'Bearer other-token':
            return {'id': 2, 'username': 'other'}
        return None

    def tearDown(self):
        self.identity.stop()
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

    def test_account_allowlist_blocks_other_production_users(self):
        response = self.client.get(PREFIX + '/access', headers={'Authorization': 'Bearer other-token'})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json['enabled'])
        denied = self.client.get(PREFIX + '/status', headers={'Authorization': 'Bearer other-token'})
        self.assertEqual(denied.status_code, 401)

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
            'profile': raw['profile'],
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
            self.assertEqual(status.json['screening']['status'], 'completed_no_reported_concerns')
            with closing(database.get_db_connection()) as con:
                self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_assessments WHERE owner_id=1').fetchone()[0], 1)
                self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_screens WHERE owner_id=1').fetchone()[0], 1)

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


if __name__ == '__main__':
    unittest.main()
