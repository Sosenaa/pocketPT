"""Focused multi-account integration checks. All provider responses are authored fixtures."""
from contextlib import closing, ExitStack
from copy import deepcopy
from pathlib import Path
import json
import os
import sqlite3
import tempfile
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
        self.stack.enter_context(patch.dict(os.environ, {'POCKETPT_HYPERTROPHY_TEST_COHORT':'0'}))
        database.create_tables()
        # Register the original endpoint without starting a second application or database.
        import app as main
        install_cohort_schema()
        self.stack.enter_context(patch.dict(os.environ, {
            'POCKETPT_HYPERTROPHY_TEST_COHORT':'1',
            'POCKETPT_HYPERTROPHY_TEST_CODE':'synthetic-code-01234567890123456789',
            'POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO':str(cohort.MAX_BUDGET_NANO),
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

    def join(self, n):
        r = self.call(n,'POST','join',{'code':'synthetic-code-01234567890123456789'})
        self.assertEqual(r.status_code,200,r.json)
        self.assertTrue(r.json['enabled'])

    def assess(self, n):
        raw = deepcopy(FIX[1]['state']['original']['input'])
        raw['body_details']['weight'] += n
        value = {'body_details':raw['body_details'],'profile':raw['profile'],
                 'allow_time_flexibility':True,'session_time_limits':{}}
        r = self.call(n,'PUT','assessment',{'assessment':value,'expected_revision':0})
        self.assertEqual(r.status_code,200,r.json)
        r = self.call(n,'PUT','screening',{'expected_revision':1,'screening':{'answers':{
            k:'no' for k in ('symptoms','clinician_limits','pain_injury_illness','other_uncertainty')},
            'restrictions':'','attested':True,'observed_on':TODAY.isoformat()}})
        self.assertEqual(r.status_code,200,r.json)

    def test_registration_join_isolation_and_legacy_block(self):
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM alpha_state').fetchone()[0],2)
        self.assertEqual(self.call(0,'GET','access').json['code'],'testing_code_required')
        self.assertEqual(self.call(0,'POST','join',{'code':'wrong'}).status_code,403)
        for n in range(2):
            self.join(n); self.assess(n)
        a,b=(self.call(n,'GET','status').json for n in range(2))
        self.assertNotEqual(a['assessment']['body_details']['weight'],b['assessment']['body_details']['weight'])
        self.assertNotEqual(a['state']['assessment_id'],b['state']['assessment_id'])
        self.assertEqual(self.call(1,'GET',f'candidates/999999').status_code,404)
        self.assertTrue(a['enabled'] and b['enabled'])

    def test_mock_generation_review_accept_and_display_for_two_accounts(self):
        for n in range(2):
            self.join(n); self.assess(n)
        original = Generation.__init__
        def synchronous(instance,*args,**kwargs):
            original(instance,*args,**kwargs); instance.background=False
        providers = [MockProvider(),MockProvider()]
        for n in range(2):
            with patch.object(Generation,'__init__',synchronous), patch(
                'coaching.private_alpha.generation.LiveProvider.send',side_effect=providers[n].send):
                r=self.call(n,'POST','generate',{'request_key':f'synthetic-cohort-job-{n:04}','start_date':'2026-12-14'})
                self.assertEqual(r.status_code,201,r.json); job=r.json['id']
                r=self.call(n,'POST',f'generations/{job}/authorize',{'confirm_spending_authorisation':True})
                self.assertEqual(r.status_code,201,r.json)
                r=self.call(n,'POST',f'generations/{job}/start',{'confirm_paid_generation':True})
                self.assertEqual(r.json['status'],'awaiting_review',r.json)
                cid=r.json['candidate_id']
                candidate=self.call(n,'GET',f'candidates/{cid}').json
                r=self.call(n,'POST',f'candidates/{cid}/review',{'candidate_digest':candidate['digest'],
                    'reviewer_name':'Fixture reviewer','reviewer_role':'Synthetic test',
                    'source_reference':'Synthetic fixture review','notes':'Synthetic integration verification only.',
                    'whole_programme_reviewed':True,'matches_current_athlete':True})
                self.assertEqual(r.status_code,200,r.json)
                r=self.call(n,'POST',f'candidates/{cid}/accept',{'expected_revision':2,'confirm_acceptance':True})
                self.assertEqual(r.status_code,200,r.json)
                plan=self.call(n,'GET','plan').json['plan']
                self.assertTrue(plan['workouts']); self.assertEqual(plan['provenance']['model_identifier'],'gpt-6-luna')
                self.assertEqual(len(providers[n].requests),3)
                if n==0:
                    self.assertEqual(self.call(1,'GET',f'candidates/{cid}').status_code,404)
        with closing(database.get_db_connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(DISTINCT user_id) FROM training_plans').fetchone()[0],2)

    def test_spending_ceiling_and_one_grant_per_member(self):
        for n in range(2): self.join(n); self.assess(n)
        with patch.dict(os.environ, {'POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO':str(3*cohort.RESERVE)}):
            jobs=[]
            for n in range(2):
                r=self.call(n,'POST','generate',{'request_key':f'synthetic-budget-job-{n:04}','start_date':'2026-12-14'})
                self.assertEqual(r.status_code,201,r.json); jobs.append(r.json['id'])
            self.assertEqual(self.call(0,'POST',f'generations/{jobs[0]}/authorize',{'confirm_spending_authorisation':True}).status_code,201)
            self.assertEqual(self.call(1,'POST',f'generations/{jobs[1]}/authorize',{'confirm_spending_authorisation':True}).status_code,422)
            self.assertEqual(self.call(1,'POST',f'generations/{jobs[0]}/start',{'confirm_paid_generation':True}).status_code,422)

    def test_normal_onboarding_then_join_projects_actual_profile(self):
        from test_daily_tracking import TARGETS
        raw=deepcopy(FIX[1]['state']['original']['input'])
        for n, environment in enumerate(('full_gym','home_gym')):
            body={**raw['body_details'],'trainingEnvironment':environment}
            for path,method,value in (
                ('/api/mobile/setup','POST',{'mode':'macros'}),
                ('/api/userDetails','POST',body),
                ('/api/trainingCoach/profile','PUT',raw['profile']),
                ('/api/nutritionPreferences','PUT',{'mode':'macros','target_mode':'manual','targets':TARGETS,'meals_per_day':3}),
                ('/api/mobile/setup/complete','POST',{}),
            ):
                r=self.client.open(path,method=method,json=value,headers=self.headers[n])
                self.assertEqual(r.status_code,200,(path,r.json))
            self.join(n)
            status=self.call(n,'GET','status').json
            self.assertEqual(status['assessment']['profile']['experience'],raw['profile']['experience'])
            self.assertEqual(status['assessment']['body_details']['trainingEnvironment'],'full_gym' if n==0 else 'home')
            self.assertIsNone(status['screening'])


if __name__ == '__main__':
    unittest.main()
