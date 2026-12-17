"""Synthetic regression probes for hosted storage and training comparisons."""
from contextlib import closing
from datetime import date
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from datetime import timedelta

import database
from progress_insights import get_insights


class WeekendRegressions(unittest.TestCase):
    def test_required_database_is_never_created(self):
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / 'missing.sqlite'
            with patch.dict(os.environ, {'POCKETPT_DB_PATH': str(missing)}):
                with self.assertRaises((RuntimeError, sqlite3.Error)):
                    with closing(database.get_db_connection()):
                        pass
            self.assertFalse(missing.exists())

    def test_sqlite_backup_restores_committed_wal_and_pending_writes_are_absent(self):
        with tempfile.TemporaryDirectory() as directory:
            start=Path(directory)/'primary.db'
            snapshot=Path(directory)/'backup.db'
            restored=Path(directory)/'restored.db'
            with closing(sqlite3.connect(start)) as source,closing(sqlite3.connect(snapshot)) as backup:
                source.execute('PRAGMA journal_mode=WAL')
                source.execute('CREATE TABLE observed(user_id INTEGER,id INTEGER PRIMARY KEY,revision INTEGER)')
                source.execute('INSERT INTO observed VALUES(1,11,2),(2,21,4)')
                source.commit()
                with closing(sqlite3.connect(start)) as other:
                    other.execute('INSERT INTO observed VALUES(1,12,9)')
                    source.backup(backup)
                    other.rollback()
                self.assertEqual(backup.execute('PRAGMA quick_check').fetchone()[0],'ok')
                with closing(sqlite3.connect(restored)) as target:
                    backup.backup(target)
                    self.assertEqual(target.execute('PRAGMA foreign_key_check').fetchall(),[])
                    self.assertEqual(target.execute('SELECT * FROM observed ORDER BY id').fetchall(),[(1,11,2),(2,21,4)])

    def test_assistance_and_per_hand_never_become_legacy_strength_gains(self):
        with closing(sqlite3.connect(':memory:')) as con:
            con.row_factory = sqlite3.Row
            with database.connection_scope(lambda: sqlite3.connect(':memory:')):
                # This probe needs only the tables read by the summary.
                con.executescript('''
                    CREATE TABLE training_plans(user_id INTEGER,id INTEGER);
                    CREATE TABLE food_diary_entries(user_id INTEGER,entry_date TEXT,snapshot_json TEXT);
                    CREATE TABLE food_day_status(user_id INTEGER,entry_date TEXT,completed INTEGER);
                    CREATE TABLE exercise_completions(user_id INTEGER,entry_date TEXT,exercise_id INTEGER,workout_id INTEGER,snapshot_json TEXT);
                ''')
            for owner, day, key, unit, load in (
                (1,'2026-12-10','pullup','kg_assistance',30),
                (1,'2026-12-11','pullup','kg_assistance',40),
                (1,'2026-12-10','curl','kg_per_hand',20),
                (1,'2026-12-11','curl','kg_total',40),
                (2,'2026-12-11','pullup','kg_assistance',15),
            ):
                entry = {'alpha_policy':'test','name':key,'exercise_key':key,'measurement_unit':unit,
                         'sets':[{'completed':True,'set_type':'working','reps':8,'weight':load,'setup_note':'Machine A'}]}
                con.execute('INSERT INTO exercise_completions VALUES (?,?,?,?,?)', (owner,day,1,1,json.dumps(entry)))
            result = get_insights(con, 1, date(2026,12,11), 7, date(2026,12,11))
            self.assertEqual(result['strength'], [])
            comparison, = result['exercise_comparisons']
            self.assertEqual((comparison['delta'],comparison['direction'],comparison['record']), (10,'more_assistance',False))


class IntegratedUpdateJourney(unittest.TestCase):
    def setUp(self):
        self.directory=self.enterContext(tempfile.TemporaryDirectory())
        self.path=Path(self.directory)/'fixture.db'
        self.enterContext(database.connection_scope(self.connection))
        database.create_tables()
        from app import app
        self.app=app
        self.app.config.update(TESTING=True,SECRET_KEY='weekend-isolated-fixture')
        self.client=app.test_client()
        self.tokens={}
        for username in ('alice','bob'):
            result=self.client.post('/api/register',json={'username':username,'name':'Fixture','lastName':'Member',
                'email':'shared@example.invalid','password':'fixture-password','confirmPassword':'fixture-password'})
            self.assertEqual(result.status_code,201,result.json)
            self.tokens[username]=self.login(username)

    def connection(self):
        con=sqlite3.connect(self.path)
        con.row_factory=sqlite3.Row
        return con

    def login(self,name,password='fixture-password'):
        result=self.client.post('/api/mobile/login',json={'username':name,'password':password})
        self.assertEqual(result.status_code,200,result.json)
        return result.json['token']

    def call(self,method,path,body=None,*,owner='alice',token=None):
        return self.client.open(path,method=method,json=body,headers={'Authorization':'Bearer '+(token or self.tokens[owner])})

    def test_preview_cancel_foreign_commit_and_lost_response(self):
        from test_daily_tracking import TARGETS
        from progress_storage import current_day
        settings=self.call('PUT','/api/nutritionPreferences',{'mode':'meal_plan','target_mode':'manual',
                           'targets':TARGETS,'meals_per_day':2})
        self.assertEqual(settings.status_code,200,settings.json)
        day=current_day().isoformat()
        result=self.call('POST','/api/weeklyDietPlan/preview',{'start_date':day,'preference_id':settings.json['id']})
        self.assertEqual(result.status_code,201,result.json)
        self.assertEqual(len(result.json['dates']),7)
        self.assertEqual(self.call('GET','/api/weeklyDietPlan').status_code,404)
        payload={'preview':result.json['preview'],'expected_revision':None,'request_key':'synthetic-commit-request-one'}
        self.assertEqual(self.call('POST','/api/weeklyDietPlan/commit',payload,owner='bob').status_code,404)
        first=self.call('POST','/api/weeklyDietPlan/commit',payload)
        second=self.call('POST','/api/weeklyDietPlan/commit',payload)
        self.assertEqual(first.status_code,201,first.json)
        self.assertEqual(first.json,second.json)
        item=self.call('GET','/api/shoppingList').json['items'][0]
        tick=self.call('PATCH','/api/shoppingList/items/'+item['id'],{'plan_id':first.json['id'],'in_basket':True})
        self.assertEqual(tick.status_code,200,tick.json)
        self.assertTrue(self.call('GET','/api/shoppingList').json['items'][0]['in_basket'])
        self.assertEqual(self.call('GET','/api/foodDiary?date='+day).json['totals']['energy_kcal'],0)

    def test_recovery_revokes_both_sessions_and_export_is_owner_only(self):
        second=self.login('alice')
        browser=self.app.test_client()
        self.assertEqual(browser.post('/api/login',json={'username':'alice','password':'fixture-password'}).status_code,200)
        with patch('account_lifecycle.mail_ready',return_value=True),patch('account_lifecycle.send_code') as mail:
            sent=self.call('POST','/api/account/verify-email',{'current_password':'fixture-password','email':'shared@example.invalid'})
            self.assertEqual(sent.status_code,200,sent.json)
            code=mail.call_args.args[1]
            self.assertEqual(self.call('POST','/api/account/confirm-email',{'current_password':'fixture-password','code':code}).status_code,200)
            self.assertEqual(browser.get('/api/checkAuth').status_code,401)
            self.assertEqual(self.call('GET','/api/mobile/me',token=second).status_code,401)
            self.tokens['alice']=self.login('alice')
            self.client.post('/api/account/recovery',json={'username':'bob'})
            self.assertEqual(mail.call_count,1)
            self.client.post('/api/account/recovery',json={'username':'alice'})
            code=mail.call_args.args[1]
            payload={'code':code,'password':'replacement-fixture'}
            self.assertEqual(self.client.post('/api/account/recovery/complete',json=payload).status_code,200)
            self.assertEqual(self.client.post('/api/account/recovery/complete',json=payload).status_code,422)
        self.assertEqual(self.call('GET','/api/mobile/me').status_code,401)
        self.tokens['alice']=self.login('alice','replacement-fixture')
        response=self.call('POST','/api/account/export',{'current_password':'replacement-fixture'})
        self.assertEqual(response.status_code,200,response.json)
        self.assertEqual(response.headers['Cache-Control'],'no-store')
        self.assertEqual(response.json['account']['username'],'alice')
        self.assertNotIn('password',response.json['account'])
        self.assertEqual(self.call('GET','/api/mobile/me',owner='bob').status_code,200)

    def test_deletion_reauthentication_and_other_owner(self):
        with patch.dict(os.environ,{'POCKETPT_ACCOUNT_DELETION_ENABLED':'1'}):
            self.assertEqual(self.call('POST','/api/account/delete',{'current_password':'incorrect','confirm':'DELETE'}).status_code,422)
            deleted=self.call('POST','/api/account/delete',{'current_password':'fixture-password','confirm':'DELETE'})
        self.assertEqual(deleted.status_code,200,deleted.json)
        self.assertEqual(self.call('GET','/api/mobile/me').status_code,401)
        self.assertEqual(self.call('GET','/api/mobile/me',owner='bob').status_code,200)

