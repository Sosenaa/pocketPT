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

    def test_interrupted_additive_migration_rolls_back_and_reopens_previous_data(self):
        with closing(self.connection()) as con,con:
            con.execute("INSERT INTO mobile_setup(user_id,status,needs_meals) VALUES(1,'pending',1)")
            con.execute('ALTER TABLE mobile_setup DROP COLUMN attempt')
            con.execute('DROP TABLE shopping_range_checks')
            con.execute('DROP TABLE issue_reports')
            con.execute('DELETE FROM pocketpt_schema_migrations WHERE version>=3')
        with patch('shopping_storage.migrate',side_effect=RuntimeError('fixture interruption')):
            with self.assertRaisesRegex(RuntimeError,'fixture interruption'):
                database.create_tables()
        with closing(self.connection()) as con:
            self.assertNotIn('attempt',{r['name'] for r in con.execute('PRAGMA table_info(mobile_setup)')})
            self.assertEqual([r[0] for r in con.execute('SELECT version FROM pocketpt_schema_migrations ORDER BY version')],[1,2])
        database.create_tables()
        database.create_tables()
        restored=self.path.with_name('restored.sqlite')
        with closing(self.connection()) as source,closing(sqlite3.connect(restored)) as target:
            source.backup(target)
            self.assertEqual(target.execute('PRAGMA quick_check').fetchone()[0],'ok')
            self.assertEqual(target.execute('PRAGMA foreign_key_check').fetchall(),[])
            self.assertEqual(target.execute('SELECT user_id,status,needs_meals,attempt FROM mobile_setup').fetchall(),[(1,'pending',1,0)])
            self.assertEqual(target.execute('SELECT version FROM pocketpt_schema_migrations ORDER BY version').fetchall(),[(1,),(2,),(3,),(4,),(5,)])
            self.assertEqual(target.execute('SELECT id,username FROM users ORDER BY id').fetchall(),[(1,'alice'),(2,'bob')])
            self.assertEqual(target.execute('SELECT COUNT(*) FROM mobile_sessions').fetchone()[0],2)

    def test_restored_snapshot_retains_deletion_and_unresolved_reservation(self):
        from coaching.private_alpha.shared_store import install_cohort_schema
        from hashlib import sha256
        install_cohort_schema()
        with closing(self.connection()) as con,con:
            con.execute("INSERT INTO alpha_generation_jobs(id,owner_id,request_key,input_digest,input_json,context_token,status,phase) VALUES('pending-bob',2,'pending-bob-key','synthetic','{}','synthetic','stopped','provider')")
            con.execute("INSERT INTO alpha_generation_approvals(id,owner_id,job_id,cap_nano,expires_at,status,source) VALUES('grant-bob',2,'pending-bob',100,9999999999,'consumed','synthetic fixture')")
            con.execute("INSERT INTO alpha_generation_requests(id,job_id,phase,request_hash,request_json,reservation_nano,status) VALUES('request-bob','pending-bob','draft','synthetic','{}',100,'dispatch_started')")
        with patch.dict(os.environ,{'POCKETPT_ACCOUNT_DELETION_ENABLED':'1'}):
            self.assertEqual(self.call('POST','/api/account/delete',{'current_password':'fixture-password','confirm':'DELETE'}).status_code,200)
        snapshot=self.path.with_name('recovery-snapshot.db')
        with closing(self.connection()) as source,closing(sqlite3.connect(snapshot)) as target:
            source.backup(target)
            self.assertEqual(target.execute('PRAGMA quick_check').fetchone()[0],'ok')
        checksum=sha256(snapshot.read_bytes()).hexdigest()
        restored=self.path.with_name('recovery-restored.db')
        with closing(sqlite3.connect(snapshot)) as source,closing(sqlite3.connect(restored)) as target:
            source.backup(target)
            self.assertEqual(target.execute('PRAGMA quick_check').fetchone()[0],'ok')
            self.assertEqual(target.execute('PRAGMA foreign_key_check').fetchall(),[])
            self.assertEqual(target.execute('SELECT COUNT(*) FROM users').fetchone()[0],1)
            self.assertEqual(target.execute('SELECT user_id FROM deleted_account_tombstones').fetchall(),[(1,)])
            self.assertEqual(target.execute("SELECT status FROM alpha_generation_requests WHERE id='request-bob'").fetchone()[0],'dispatch_started')
            self.assertEqual(target.execute("SELECT status FROM alpha_generation_approvals WHERE id='grant-bob'").fetchone()[0],'consumed')
        self.assertEqual(checksum,sha256(snapshot.read_bytes()).hexdigest())

    def test_shopping_uses_the_effective_plan_and_reconciles_portions(self):
        from diet_storage import save_weekly_plan
        from ingredient_diary import WEEKDAYS
        from test_daily_tracking import TARGETS
        def week(start,grams):
            totals={'energy_kcal':grams*1.2,'protein_g':grams*.1,'fat_g':0,'carbohydrates_g':0}
            ingredient={'food_key':'fixture-grain','name':'Grain','measurement_state':'dry',
                        'portion':{'portion_grams':grams,**totals}}
            meal={'catalogue_id':'fixture-menu','meal_type':'breakfast','totals':totals,'ingredients':[ingredient]}
            return {'effective_from':start,'plan_name':'Fixture','targets':TARGETS,'meals_per_day':3,
                    'days':[{'day_name':day,'meals':[meal]} for day in WEEKDAYS],
                    'shopping_list':[{'food_key':'fixture-grain','name':'Grain','measurement_state':'dry','grams':7*grams}]}
        with patch('progress_storage.current_day',return_value=date(2026,12,17)), \
             patch('app.current_day',return_value=date(2026,12,17)):
            active=save_weekly_plan(1,week('2026-12-14',100))
            save_weekly_plan(1,week('2026-12-21',200))
            self.assertEqual(self.call('GET','/api/shoppingList').json['plan_id'],active)
            query='?date=2026-12-20&through=2026-12-21'
            result=self.call('GET','/api/shoppingList'+query)
            self.assertEqual(result.status_code,200,result.json)
            item,=result.json['items']
            self.assertEqual(item['grams'],300)
            write={'in_basket':True,'revision':result.json['revision']}
            endpoint='/api/shoppingList/items/'+item['id']+query
            self.assertEqual(self.call('PATCH',endpoint,write).status_code,200)
            self.assertEqual(self.call('PATCH',endpoint,{**write,'in_basket':False}).status_code,409)
            self.assertEqual(self.call('PATCH',endpoint,write,owner='bob').status_code,409)
            self.assertTrue(self.call('GET','/api/shoppingList'+query).json['items'][0]['in_basket'])
            entries=self.call('GET','/api/foodDiary/ingredients?date=2026-12-20').json['rows']
            row,=entries
            update=self.call('PUT','/api/foodDiary/ingredients',{'date':'2026-12-20','reference':row['reference'],
                             'expected_revision':row['revision'],'amount':150,'unit':'g'})
            self.assertEqual(update.status_code,200,update.json)
            changed=self.call('GET','/api/shoppingList'+query).json['items'][0]
            self.assertEqual(changed['grams'],350)
            self.assertTrue(changed['needs_recheck'])
            self.assertFalse(changed['in_basket'])
            self.assertEqual(self.call('PATCH',endpoint,write).status_code,409)
            self.assertEqual(self.call('GET','/api/foodDiary?date=2026-12-20').json['totals']['energy_kcal'],0)
            self.assertEqual(self.call('GET','/api/shoppingList?date=2026-12-14&through=2026-12-14').json['items'][0]['grams'],100)

    def test_slow_request_diagnostics_exclude_query_and_authentication(self):
        with patch('app.perf_counter',side_effect=(100,102)), self.assertLogs(self.app.logger,level='INFO') as logs:
            response=self.call('GET','/api/health?synthetic_email=private@example.invalid')
        self.assertEqual(response.status_code,200)
        reference=response.headers['X-PocketPT-Request-ID']
        self.assertRegex(reference,r'^[a-f0-9]{16}$')
        event,=logs.output
        self.assertIn(f'route=/api/health method=GET status=200 elapsed_ms=2000 request_id={reference}',event)
        self.assertNotIn('private@example.invalid',event)
        self.assertNotIn(self.tokens['alice'],event)

    def test_recovery_backend_failure_does_not_acknowledge_reset(self):
        with patch('account_lifecycle.reset_password',side_effect=RuntimeError('fixture failure')):
            response=self.client.post('/api/account/recovery/complete',json={'code':'example','password':'fixture-password'})
        self.assertEqual(response.status_code,503)
        self.assertNotIn('fixture failure',response.get_data(as_text=True))
        self.assertEqual(self.call('GET','/api/account/options').status_code,200)

    def test_preview_cancel_foreign_commit_and_lost_response(self):
        from catalog_loader import load_catalogue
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
        template={meal['catalogue_id']:meal for meal in load_catalogue()[1]}
        first_day=result.json['dates'][0]
        meal=first_day['meals'][0]
        current={food['food_key']:food for food in meal['ingredients']}
        selection=next(item for item in template[meal['catalogue_id']]['ingredients']
                       if item['max_grams']>item['min_grams'] and item['min_grams']>0)
        key=selection['food_key']
        grams=selection['min_grams']
        if current[key]['portion']['portion_grams']==grams:
            grams+=selection['step_grams']
        edit={'operation':'portion','preview':result.json['preview'],'date':day,
              'slot_id':meal['slot_id'],'food_key':key,'grams':grams}
        self.assertEqual(self.call('POST','/api/weeklyDietPlan/preview',edit,owner='bob').status_code,404)
        self.assertEqual(self.call('POST','/api/weeklyDietPlan/preview',{**edit,'grams':-1}).status_code,422)
        revised=self.call('POST','/api/weeklyDietPlan/preview',edit)
        self.assertEqual(revised.status_code,201,revised.json)
        self.assertNotEqual(revised.json['preview'],result.json['preview'])
        revised_day=revised.json['dates'][0]
        self.assertEqual(revised.json['dates'][1:],result.json['dates'][1:])
        self.assertEqual(revised_day['meals'][1:],first_day['meals'][1:])
        changed={food['food_key']:food for food in revised_day['meals'][0]['ingredients']}
        self.assertEqual(changed[key]['portion']['portion_grams'],grams)
        delta=changed[key]['portion']['energy_kcal']-current[key]['portion']['energy_kcal']
        self.assertAlmostEqual(revised_day['totals']['energy_kcal'],first_day['totals']['energy_kcal']+delta)
        self.assertEqual(self.call('GET','/api/weeklyDietPlan').status_code,404)
        payload={'preview':revised.json['preview'],'expected_revision':None,'request_key':'synthetic-commit-request-one'}
        self.assertEqual(self.call('POST','/api/weeklyDietPlan/commit',{**payload,'preview':result.json['preview']}).status_code,404)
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

    def test_export_includes_owned_legacy_training_and_food_tree(self):
        with closing(self.connection()) as con,con:
            for owner in (1,2):
                con.execute('INSERT INTO training_plans(user_id,plan_name) VALUES(?,?)',(owner,f'Owner {owner} plan'))
                plan=con.execute('SELECT last_insert_rowid()').fetchone()[0]
                con.execute('INSERT INTO workouts(plan_id,day_name,focus,exercise_duration) VALUES(?,?,?,?)',(plan,'Monday','Training','60 min'))
                workout=con.execute('SELECT last_insert_rowid()').fetchone()[0]
                con.execute('INSERT INTO exercises(workout_id,exercise_name,sets,reps) VALUES(?,?,?,?)',(workout,f'Owner {owner} lift','2','8'))
                exercise=con.execute('SELECT last_insert_rowid()').fetchone()[0]
                con.execute('INSERT INTO exercise_logs(exercise_id,user_id,weight,reps) VALUES(?,?,?,?)',(exercise,owner,40+owner,8))
                con.execute('INSERT INTO diets(user_id,diet_name) VALUES(?,?)',(owner,f'Owner {owner} diet'))
                diet=con.execute('SELECT last_insert_rowid()').fetchone()[0]
                con.execute('INSERT INTO diet_days(diet_id,day_name,total_meals) VALUES(?,?,?)',(diet,'Monday','1'))
                day=con.execute('SELECT last_insert_rowid()').fetchone()[0]
                con.execute('INSERT INTO meal(diet_day_id,meal_name) VALUES(?,?)',(day,f'Owner {owner} meal'))
                meal=con.execute('SELECT last_insert_rowid()').fetchone()[0]
                con.execute('INSERT INTO ingredients(meal_id,name,amount) VALUES(?,?,?)',(meal,f'Owner {owner} food','100 g'))
        for owner,name in (('alice','Owner 1'),('bob','Owner 2')):
            response=self.call('POST','/api/account/export',{'current_password':'fixture-password'},owner=owner)
            self.assertEqual(response.status_code,200,response.json)
            self.assertEqual(response.headers['Cache-Control'],'no-store')
            self.assertEqual(response.json['schema_version'],2)
            for table,field in (('training_plans','plan_name'),('exercises','exercise_name'),('meal','meal_name'),('ingredients','name')):
                self.assertEqual(len(response.json[table]),1)
                self.assertIn(name,response.json[table][0][field])
            self.assertEqual(len(response.json['exercise_logs']),1)
            self.assertNotIn('password',str(response.json))
            self.assertNotIn('Owner 2' if owner=='alice' else 'Owner 1',str(response.json))
        self.assertEqual(self.call('POST','/api/account/export',{'current_password':'wrong'}).status_code,422)

    def test_deletion_reauthentication_and_other_owner(self):
        with patch.dict(os.environ,{'POCKETPT_ACCOUNT_DELETION_ENABLED':'1'}):
            self.assertEqual(self.call('POST','/api/account/delete',{'current_password':'incorrect','confirm':'DELETE'}).status_code,422)
            deleted=self.call('POST','/api/account/delete',{'current_password':'fixture-password','confirm':'DELETE'})
        self.assertEqual(deleted.status_code,200,deleted.json)
        self.assertEqual(self.call('GET','/api/mobile/me').status_code,401)
        self.assertEqual(self.call('GET','/api/mobile/me',owner='bob').status_code,200)
