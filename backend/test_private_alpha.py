"""Isolated owner journey with synthetic data; no provider or real account activation."""
from pathlib import Path
import sys,tempfile,gzip,json,unittest,sqlite3,io,time
from copy import deepcopy
from contextlib import closing,ExitStack
from unittest.mock import patch
from datetime import date,timedelta
ROOT=Path(__file__).resolve().parents[1]
from coaching.private_alpha.store import initialise,Store,restore_snapshot
from coaching.private_alpha.http import create_preview
from coaching.private_alpha.authority import Authority,POLICY,units_for
from coaching.private_alpha.frozen import assess
from coaching.private_alpha.wire import fingerprint

FIX=json.loads(gzip.decompress((ROOT/'docs/fixtures/stage9/stage84-policy-parity.json.gz').read_bytes()))
PASSWORD='Synthetic-testing-only-123'
TODAY=date(2026,12,12)

class AlphaTests(unittest.TestCase):
    def setUp(self):
        self.stack=ExitStack();self.addCleanup(self.stack.close)
        for name in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo'):
            self.stack.enter_context(patch(name,side_effect=AssertionError('No provider/network permitted')))
        self.stack.enter_context(patch('coaching.private_alpha.service.current_day',return_value=TODAY))
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/'.private-alpha'
        self.store=initialise(self.root/'test'/'alpha.sqlite3','test-owner',PASSWORD,synthetic=True,root=self.root)
        self.app=create_preview(self.store.path,secret='synthetic-session-secret-is-not-a-real-secret',root=self.root,enabled=True,acceptance_allowed=True)
        self.app.testing=True;self.client=self.app.test_client()
        logged=self.client.post('/api/private-alpha/login',json={'username':'test-owner','password':PASSWORD})
        self.assertEqual(logged.status_code,200);self.csrf=logged.json['csrf']
        self.service=self.app.extensions['alpha_service']
    def request(self,method,path,body=None,**kwargs):
        return self.client.open('/api/private-alpha/'+path,method=method,json=body,headers={'X-Alpha-CSRF':self.csrf},**kwargs)
    def assessment(self,flex=True):
        raw=FIX[1]['state']['original']['input']
        return {'body_details':deepcopy(raw['body_details']),'profile':deepcopy(raw['profile']),'allow_time_flexibility':flex,'session_time_limits':{}}
    def prepare(self,flex=True):
        r=self.request('PUT','assessment',{'assessment':self.assessment(flex),'expected_revision':self.service.status()['state']['revision']});self.assertEqual(r.status_code,200,r.json)
        s=self.service.status();screen={'answers':{k:'no' for k in ('symptoms','clinician_limits','pain_injury_illness','other_uncertainty')},'restrictions':'','attested':True,'observed_on':TODAY.isoformat()}
        r=self.request('PUT','screening',{'screening':screen,'expected_revision':s['state']['revision']});self.assertEqual(r.status_code,200,r.json)
    def packet(self, *, horizon=None, start='2026-12-14'):
        roadmap=deepcopy(FIX[1]['base_data']['roadmap'])
        if horizon is not None:
            roadmap['phases'][0]['horizon_weeks'] = horizon
        a,token,_=self.service.authority(roadmap,start)
        wire=deepcopy(FIX[1]['wire']);wire.update(authority_fingerprint=a.token,catalogue_fingerprint=fingerprint(a.base.data['catalogue_contract']))
        keys={e['exercise_key'] for s in wire['sessions'].values() for e in s['exercises']}
        return {'version':'alpha.reviewed-import.v1','policy_version':POLICY,'assessment_token':token,'start_date':start,'roadmap':roadmap,
            'prescription':wire,'units':{k:units_for(k)[0] for k in keys},'provenance':{'kind':'synthetic_fixture','reference':'Authored test use of a retained synthetic prescription; no human suitability claim.'}}
    def imported(self,key='synthetic-import-key-0001', *, horizon=None):
        r=self.request('POST','import',{'request_key':key,'raw_bundle':json.dumps(self.packet(horizon=horizon))});self.assertEqual(r.status_code,201,r.json)
        self.assertEqual(r.json['status'],'validated_pending_human_review',r.json.get('validation'));return r.json
    def reviewed(self,c):
        r=self.request('POST',f'candidates/{c["id"]}/review',{'candidate_digest':c['digest'],'reviewer_name':'Synthetic reviewer',
            'reviewer_role':'Test fixture, not a qualified assessment','source_reference':'synthetic-test-review-0001','notes':'Authored fixture to test access and transactions only.',
            'whole_programme_reviewed':True,'matches_current_athlete':True});self.assertEqual(r.status_code,200,r.json);return r.json
    def accepted(self,c):
        self.reviewed(c);r=self.request('POST',f'candidates/{c["id"]}/accept',{'expected_revision':self.service.status()['state']['revision'],'confirm_acceptance':True})
        self.assertEqual(r.status_code,200,r.json);return self.service.plan()
    def actuals(self,exercise):
        p=exercise['prescription'];return [{'id':f'set-{i+1}','weight':20 if p['measurement_unit'] not in ('bodyweight','band_setup') else None,
            'reps':t['reps_min'],'seconds':None,'rir':0 if t['set_type']=='working' else None,'completed':t['set_type']=='working','setup_note':'blue band, same anchor'} for i,t in enumerate(p['targets'])]
    def log_first(self,plan):
        w=next(w for w in plan['workouts'] if w['exercises']);e=w['exercises'][0]
        with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
            r=self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':self.actuals(e),'expected_revision':0})
        self.assertEqual(r.status_code,200,r.json);return w,e,r.json
    def log_required(self,plan,skip=None,*,before=None):
        for w in plan['workouts']:
            if before is not None and w['date'] >= before:
                continue
            for e in w['exercises']:
                if e['prescription'].get('optional') or (w['date'],e['exercise_id'])==skip:continue
                with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
                    r=self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':self.actuals(e),'expected_revision':0})
                self.assertEqual(r.status_code,200,r.json)
    def test_train_diary_projects_weekly_progression_without_writing(self):
        from weekly_review import comparison_prescription

        self.prepare()
        plan = self.accepted(self.imported(horizon=4))
        first = next(w for w in plan['workouts'] if any(
            e['prescription']['measurement_unit'] in ('kg_per_hand', 'kg_total', 'kg_added')
            for e in w['exercises']))
        exercise = next(e for e in first['exercises'] if
                        e['prescription']['measurement_unit'] in ('kg_per_hand', 'kg_total', 'kg_added'))
        signature = comparison_prescription(exercise)
        occurrences = [(w, e) for w in sorted(plan['workouts'], key=lambda w: w['date'])
                       for e in w['exercises'] if comparison_prescription(e) == signature]
        (older, old_exercise), (latest, last_exercise), (upcoming, next_exercise), (later, later_exercise) = occurrences[:4]
        day = upcoming['date']
        self.log_required(plan, before=day)

        with closing(self.store.connect()) as con:
            def snapshot(w, e):
                return json.loads(con.execute("""SELECT snapshot_json FROM exercise_completions
                    WHERE entry_date=? AND exercise_id=?""", (w['date'], e['exercise_id'])).fetchone()[0])
            def save(w, e, record):
                with con:
                    con.execute("""UPDATE exercise_completions SET snapshot_json=?
                        WHERE entry_date=? AND exercise_id=?""",
                        (json.dumps(record), w['date'], e['exercise_id']))

            original_old = snapshot(older, old_exercise)
            original_latest = snapshot(latest, last_exercise)
            def measured(original, weight, *, top=False, harder=False):
                record = deepcopy(original)
                for row, target in zip(record['sets'], record['prescription']['targets']):
                    if row['set_type'] == 'working':
                        row.update(weight=weight, rir=max(0, target['rir'] - int(harder)), setup_note='')
                        if top:
                            row['reps'] = target['reps_max']
                return record

            save(older, old_exercise, measured(original_old, 20))
            today = date.fromisoformat(day)
            path = f'diary?date={day}&workout_id={upcoming["id"]}'
            eid = str(next_exercise['exercise_id'])
            def guidance():
                before = list(con.iterdump())
                response = self.request('GET', path)
                self.assertEqual(response.status_code, 200, response.json)
                self.assertEqual(response.json['completions'], [])
                self.assertEqual(list(con.iterdump()), before)
                return response.json['recommendations'][eid]

            with patch('progress_storage.current_day', return_value=today), patch(
                    'coaching.private_alpha.service.current_day', return_value=today):
                report = dict(schema_version=1, observed_on=day, recovery='good', energy='good',
                              technique='confident', difficulty='manageable',
                              limitations={'status': 'none', 'avoid_exercises': []})
                save(latest, last_exercise, measured(original_latest, 22.5))
                result = guidance()
                self.assertIsNone(result['suggested_load_kg'])
                self.assertNotIn('one more rep', result['message'])
                result = self.request('POST', 'observations', {'report': report, 'request_key': 'progression-feedback'})
                self.assertEqual(result.status_code, 200, result.json)
                for weight, status, load in ((22.5, 'improved', 22.5), (20, 'steady', 20), (17.5, 'declining', None)):
                    with self.subTest(status=status):
                        save(latest, last_exercise, measured(original_latest, weight))
                        result = guidance()
                        self.assertEqual((result['status'], result['suggested_load_kg']), (status, load))
                        self.assertEqual(result['previous']['date'], latest['date'])
                        if status in ('improved', 'steady'):
                            self.assertIn('one more rep', result['message'])
                            self.assertIn('keep the prescribed effort', result['message'])
                        else:
                            self.assertIn('Avoid an increase', result['message'])

                save(latest, last_exercise, measured(original_latest, 20, top=True))
                result = guidance()
                self.assertEqual(result['status'], 'improved')
                self.assertIn('match your last reps', result['message'])
                self.assertNotIn('load increase', result['message'])

                save(older, old_exercise, measured(original_old, 20, top=True))
                result = guidance()
                self.assertTrue(all(t['load_kg'] is None for t in next_exercise['prescription']['targets']
                                    if t['set_type'] == 'working'))
                self.assertEqual(result['status'], 'steady')
                self.assertIn('two comparable sessions', result['message'])
                self.assertIn('smallest practical load increase', result['message'])
                self.assertIsNone(result['suggested_load_kg'])

                easier = measured(original_latest, 20, top=True)
                for row in easier['sets']:
                    if row['set_type'] == 'working':
                        row['rir'] = min(10, row['rir'] + 1)
                save(latest, last_exercise, easier)
                self.assertIn('smallest practical load increase', guidance()['message'])

                save(latest, last_exercise, measured(original_latest, 22.5, top=True))
                result = guidance()
                self.assertIn('match your last reps', result['message'])
                self.assertNotIn('load increase', result['message'])

                save(latest, last_exercise, measured(original_latest, 20, top=True, harder=True))
                result = guidance()
                self.assertNotIn('load increase', result['message'])
                self.assertIsNone(result['suggested_load_kg'])

                save(older, old_exercise, measured(original_old, 20))
                for issue in ('incompatible unit', 'changed setup', 'missing RIR', 'partial exercise'):
                    with self.subTest(issue=issue):
                        record = measured(original_latest, 22.5)
                        if issue == 'incompatible unit':
                            record['measurement_unit'] = 'kg_assistance'
                        elif issue == 'changed setup':
                            for row in record['sets']:
                                row['setup_note'] = 'Different equipment setup'
                        elif issue == 'missing RIR':
                            next(s for s in record['sets'] if s['set_type'] == 'working')['rir'] = None
                        else:
                            record['is_complete'] = False
                        save(latest, last_exercise, record)
                        result = guidance()
                        self.assertEqual((result['status'], result['suggested_load_kg']), ('insufficient', None))
                        self.assertNotIn('load increase', result['message'])
                        self.assertNotIn('one more rep', result['message'])

                save(latest, last_exercise, measured(original_latest, 22.5))
                response = self.request('GET', f'diary?date={later["date"]}&workout_id={later["id"]}')
                self.assertEqual(response.status_code, 200, response.json)
                # A later preview can show confirmed exercise history even while
                # an earlier matching session is still unstarted.
                later_guidance = response.json['recommendations'][str(later_exercise['exercise_id'])]
                self.assertEqual(later_guidance['status'], 'insufficient')
                self.assertEqual(later_guidance['previous']['date'], latest['date'])
                save(older, old_exercise, measured(original_old, 20, top=True))
                save(latest, last_exercise, measured(original_latest, 20, top=True))
                poor = self.request('POST', 'observations', {'report': {**report, 'recovery': 'poor'},
                                                           'request_key': 'progression-recovery'})
                self.assertEqual(poor.status_code, 200, poor.json)
                result = guidance()
                self.assertEqual((result['status'], result['suggested_load_kg']), ('recovery_hold', None))
                self.assertNotIn('load increase', result['message'])
                self.assertNotIn('one more rep', result['message'])
                self.assertEqual(self.service.plan(), plan)
                logged = self.request('PUT', f'exercises/{eid}/sets', {
                    'date': day, 'sets': self.actuals(next_exercise), 'expected_revision': 0})
                self.assertEqual(logged.status_code, 200, logged.json)
                self.assertNotIn(eid, self.request('GET', path).json['recommendations'])

    def test_train_progresses_from_an_accepted_calibrated_load(self):
        self.prepare()
        plan = self.accepted(self.imported(horizon=4))
        key = next(e['prescription']['exercise_key'] for w in plan['workouts'] for e in w['exercises']
                   if e['prescription']['measurement_unit'] in ('kg_total', 'kg_per_hand', 'kg_added')
                   and all(t['reps_min'] < t['reps_max'] for t in e['prescription']['targets']
                           if t['set_type'] == 'working'))

        # Seed calibrated working targets in the isolated accepted-plan fixture.
        with closing(self.store.connect()) as con, con:
            for w in plan['workouts']:
                for exercise in w['exercises']:
                    p = exercise['prescription']
                    if p['exercise_key'] == key:
                        for target in p['targets']:
                            if target['set_type'] == 'working':
                                target['load_kg'] = 20
                        con.execute('UPDATE exercises SET prescription_json=? WHERE id=?',
                                    (json.dumps(p), exercise['exercise_id']))
        plan = self.service.plan()
        workouts = sorted((w for w in plan['workouts'] if w['exercises']), key=lambda w: w['date'])
        occurrences = [(w, e) for w in workouts for e in w['exercises'] if e['prescription']['exercise_key'] == key]
        (third, third_exercise), (fourth, fourth_exercise) = occurrences[2:4]

        def log_workout(workout, load, rep_target):
            day = workout['date']
            with patch('progress_storage.current_day', return_value=date.fromisoformat(day)):
                for exercise in workout['exercises']:
                    sets = self.actuals(exercise)
                    if exercise['prescription']['exercise_key'] == key:
                        for row, target in zip(sets, exercise['prescription']['targets']):
                            if row['completed']:
                                row.update(weight=load, reps=target[rep_target], rir=target['rir'], setup_note='')
                    response = self.request('PUT', f'exercises/{exercise["exercise_id"]}/sets',
                                            {'date': day, 'sets': sets, 'expected_revision': 0})
                    self.assertEqual(response.status_code, 200, response.json)

        def guidance(workout, exercise, **feedback):
            day = workout['date']
            report = dict(schema_version=1, observed_on=day, recovery='good', energy='good',
                          technique='confident', difficulty='manageable',
                          limitations={'status': 'none', 'avoid_exercises': []})
            with patch('progress_storage.current_day', return_value=date.fromisoformat(day)), patch(
                    'coaching.private_alpha.service.current_day', return_value=date.fromisoformat(day)):
                reply = self.request('POST', 'observations', {
                    'report': {**report, **feedback}, 'request_key': f'calibrated-advice-{day}-{len(feedback)}'})
                self.assertEqual(reply.status_code, 200, reply.json)
                with closing(self.store.connect()) as con:
                    before = list(con.iterdump())
                    response = self.request('GET', f'diary?date={day}&workout_id={workout["id"]}')
                    self.assertEqual(response.status_code, 200, response.json)
                    self.assertEqual(response.json['completions'], [])
                    self.assertEqual(list(con.iterdump()), before)
            return response.json['recommendations'][str(exercise['exercise_id'])]

        for workout in workouts:
            if workout['date'] < third['date']:
                log_workout(workout, 20, 'reps_max')
        result = guidance(third, third_exercise)
        with self.subTest('load readiness with calibrated targets'):
            self.assertIn('smallest practical load increase', result['message'])
            self.assertIsNone(result['suggested_load_kg'])

        for workout in workouts:
            if third['date'] <= workout['date'] < fourth['date']:
                log_workout(workout, 22.5, 'reps_min')
        result = guidance(fourth, fourth_exercise)
        with self.subTest('confirm a supported athlete-selected load'):
            self.assertEqual(result['status'], 'higher_load_in_range')
            self.assertIn('match your last reps', result['message'])
            self.assertEqual(result['suggested_load_kg'], 22.5)
            self.assertTrue(all(s['weight'] == 22.5 for s in result['previous']['sets']))
            self.assertNotIn('load increase', result['message'])

        restricted = guidance(fourth, fourth_exercise,
                              limitations={'status': 'active', 'avoid_exercises': [key]})
        self.assertEqual(restricted['status'], 'recovery_hold')
        self.assertIsNone(restricted['suggested_load_kg'])
        self.assertEqual(self.service.plan(), plan)

    def test_plan_exposes_assessment_start_and_distinct_weekly_volumes(self):
        self.prepare()
        candidate=self.imported(horizon=4)
        plan=self.accepted(candidate)
        self.assertEqual(plan['effective_from'],candidate['bundle']['start_date'])
        self.assertEqual(plan['assessment'],candidate['bundle']['prescription']['assessment'])
        self.assertEqual(plan['working_sets'],candidate['validation']['measurements']['weekly_working_sets'])
        self.assertEqual(plan['preparation_sets'],sum(row['actual_ramp_sets'] for row in candidate['validation']['preparation']))
        self.assertGreater(plan['working_sets'],0)
        self.assertGreater(plan['preparation_sets'],0)
        self.assertEqual(self.service.plan(),plan)

    def test_frozen_policy_exact_parity_for_four_retained_outputs(self):
        policy_root=ROOT/'backend/coaching/private_alpha'
        manifest=json.loads((policy_root/'frozen_provenance.json').read_text())
        for name in manifest['runtime_sha256']:
            self.assertNotIn(b'\r\n',(policy_root/name).read_bytes(),name)
        for row in FIX:
            a=Authority(row['state']['original']['input'],row['base_data']['roadmap'],row['state']['screening']['receipt'],flexibility=True)
            wire=deepcopy(row['wire']);wire.update(authority_fingerprint=a.token,catalogue_fingerprint=fingerprint(a.base.data['catalogue_contract']))
            result=assess(a,wire)
            self.assertEqual(fingerprint(a.base.context),fingerprint(row['base_context']))
            self.assertEqual(fingerprint(a.base.data['matched_catalogue']),fingerprint(row['base_data']['matched_catalogue']))
            for key in ('measurements','block','preparation','calibration','mandatory_failures'):
                self.assertEqual(fingerprint(result[key]),fingerprint(row['result'][key]),(row['id'],row['phase'],key))
    def test_default_off_and_separate_activation_gate(self):
        self.assertFalse(create_preview(self.store.path,secret='x'*40,root=self.root).config['ALPHA_ENABLED'])
        self.app.config['ALPHA_ENABLED']=False
        self.assertEqual(self.request('PUT','assessment',{'assessment':self.assessment(),'expected_revision':0}).status_code,503)
        self.assertEqual(self.request('GET','status').status_code,200)
        self.app.config['ALPHA_ENABLED']=True;self.prepare();c=self.imported();self.reviewed(c)
        self.app.config['ALPHA_ACCEPTANCE_ALLOWED']=False
        self.assertEqual(self.request('POST',f'candidates/{c["id"]}/accept',{'expected_revision':2,'confirm_acceptance':True,'override':True}).status_code,403)
        self.assertIsNone(self.service.plan())
    def test_owner_authentication_csrf_origin_and_client_flags(self):
        guest=self.app.test_client()
        for path in ('status','plan','candidates/1','manual-review','diary?date=2026-12-12'):
            self.assertEqual(guest.get('/api/private-alpha/'+path).status_code,401)
        with guest.session_transaction() as s:s['id']=2;s['alpha_csrf']='forged'
        self.assertEqual(guest.get('/api/private-alpha/status?owner_id=1').status_code,401)
        self.assertEqual(self.client.put('/api/private-alpha/assessment',json={}).status_code,403)
        self.assertEqual(self.client.post('/api/private-alpha/login',json={'username':'test-owner','password':PASSWORD},headers={'Origin':'https://other.example'}).status_code,403)
    def test_database_path_and_startup_migration_guards(self):
        with self.assertRaises(ValueError):Store(Path(self.tmp.name)/'users.db',root=self.root)
        with self.assertRaises(ValueError):initialise(self.store.path,'test-owner',PASSWORD,root=self.root)
        with patch('database.create_tables',side_effect=AssertionError('No startup migrations')):
            create_preview(self.store.path,secret='z'*40,root=self.root)
        import database
        before=database._connection_factory.get()
        with self.store.scope():self.assertIsNotNone(database._connection_factory.get())
        self.assertIs(database._connection_factory.get(),before)
    def test_import_independent_validation_idempotency_and_rejected_candidate(self):
        self.prepare();c=self.imported();again=self.imported();self.assertEqual(c['id'],again['id'])
        packet=self.packet();packet['prescription']['sessions']['Monday']['exercises'][0]['working'][0]['repeat']=30
        r=self.request('POST','import',{'request_key':'synthetic-import-key-0001','raw_bundle':json.dumps(packet)})
        self.assertEqual(r.status_code,409)
        r=self.request('POST','import',{'request_key':'synthetic-import-key-rejected','raw_bundle':json.dumps(packet)})
        self.assertEqual(r.status_code,201);self.assertEqual(r.json['status'],'validation_rejected');self.assertTrue(r.json['validation']['mandatory_failures'])
        self.assertIsNone(self.service.plan())
    def test_unknown_policy_identity_units_and_original_benchmark_rejected(self):
        self.prepare()
        for change in ('policy','authority','units','provenance'):
            packet=self.packet()
            if change=='policy':packet['policy_version']='legacy'
            elif change=='authority':packet['prescription']['authority_fingerprint']='old-benchmark-identity'
            elif change=='units':packet['units']['barbell_bench']='bodyweight'
            else:packet['provenance']['kind']='individual_programme'
            r=self.request('POST','import',{'request_key':'negative-import-key-'+change,'raw_bundle':json.dumps(packet)})
            self.assertIn(r.status_code,(201,422))
            if r.status_code==201:self.assertEqual(r.json['status'],'validation_rejected')
        self.assertIsNone(self.service.plan())
    def test_explicit_human_review_and_acceptance_then_duplicate_rejected(self):
        self.prepare();c=self.imported()
        self.assertEqual(self.request('POST',f'candidates/{c["id"]}/accept',{'expected_revision':2,'confirm_acceptance':True}).status_code,409)
        self.reviewed(c)
        self.assertEqual(self.request('POST',f'candidates/{c["id"]}/accept',{'expected_revision':2,'confirm_acceptance':False}).status_code,422)
        self.assertEqual(self.request('POST',f'candidates/{c["id"]}/accept',{'expected_revision':2,'confirm_acceptance':True}).status_code,200)
        self.assertEqual(self.request('POST',f'candidates/{c["id"]}/accept',{'expected_revision':2,'confirm_acceptance':True}).status_code,409)
    def test_changed_assessment_invalidates_screening_and_review(self):
        self.prepare();c=self.imported();self.reviewed(c)
        self.service.save_assessment(self.assessment(),2)
        self.assertIsNone(self.service.status()['screening'])
        self.assertEqual(self.request('POST',f'candidates/{c["id"]}/accept',{'expected_revision':3,'confirm_acceptance':True}).status_code,409)
    def test_readiness_concern_prevents_publication(self):
        self.prepare();s=self.service.status();screen=deepcopy(s['screening'])
        raw={k:screen[k] for k in ('answers','restrictions','attested','observed_on')};raw['answers']['symptoms']='yes'
        self.service.save_screen(raw,s['state']['revision']);self.assertEqual(self.service.status()['screening']['status'],'requires_review')
        r=self.request('POST','import',{'request_key':'screening-block-test-0001','raw_bundle':json.dumps(self.packet())})
        self.assertEqual(r.status_code,201);self.assertEqual(r.json['status'],'validation_rejected');self.assertIsNone(self.service.plan())
    def test_exact_workout_order_warmups_rir_unknown_loads_and_logging(self):
        self.prepare();p=self.accepted(self.imported());wire=FIX[1]['wire']
        for w in p['workouts']:
            if not w['exercises']:continue
            self.assertEqual([e['prescription']['exercise_key'] for e in w['exercises']],[e['exercise_key'] for e in wire['sessions'][w['day_name']]['exercises']])
            for e in w['exercises']:
                self.assertTrue(all(t['load_kg'] is None for t in e['prescription']['targets']))
                self.assertTrue(all('rir' in t for t in e['prescription']['targets']))
        w,e,saved=self.log_first(p);entry=saved['completions'][0]
        self.assertEqual(entry['measurement_unit'],'kg_total');self.assertEqual(entry['exercise_key'],'barbell_bench')
        self.assertTrue(entry['is_complete']);self.assertEqual(saved['day_totals']['completed_sets'],3)
        self.assertEqual([s['rir'] for s in entry['sets'] if s['set_type']=='working'],[0,0,0])
        self.assertTrue(all(not s['completed'] for s in entry['sets'] if s['set_type']=='warmup'))
    def test_tick_without_actuals_rejected_optional_effort_and_stale_edits(self):
        self.prepare();p=self.accepted(self.imported());w=next(w for w in p['workouts'] if w['exercises']);e=w['exercises'][0];sets=self.actuals(e)
        for s in sets:s['weight']=None;s['reps']=None
        with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
            self.assertEqual(self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':sets,'expected_revision':0}).status_code,422)
        _,_,saved=self.log_first(p);sets=self.actuals(e)
        for s in sets:s['rir']=None
        with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
            self.assertEqual(self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':sets,'expected_revision':0}).status_code,409)
            r=self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':sets,'expected_revision':1});self.assertEqual(r.status_code,200,r.json)
        self.assertTrue(self.service.manual_review()['incomplete_performance_evidence']);self.assertEqual(self.service.manual_review()['action'],'hold')
    def test_actual_corrections_keep_audit_and_incomplete_logs_never_progress(self):
        self.prepare();p=self.accepted(self.imported());w,e,saved=self.log_first(p);sets=self.actuals(e);sets[-1]['completed']=False
        with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
            r=self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':sets,'expected_revision':1});self.assertEqual(r.status_code,200,r.json)
        review=self.service.manual_review();self.assertTrue(review['incomplete_performance_evidence']);self.assertFalse(review['automatic_progression']);self.assertEqual(review['provider_calls'],0)
        events=[json.loads(e['body_json']) for e in review['decision_history'] if e['kind']=='actual_sets_saved']
        self.assertEqual(len(events),2);self.assertEqual(events[1]['before']['revision'],1)
    def test_legacy_history_is_recognised_but_unstated_set_completion_is_not(self):
        from coaching.private_alpha.service import completion_recorded
        self.prepare();p=self.accepted(self.imported())
        self.log_required(p)
        sample_workout,sample_exercise=next((w,e) for w in p['workouts'] for e in w['exercises'] if not e['prescription'].get('optional'))
        legacy={'name':'Legacy press','planned_sets':3,'planned_reps':'8-10','weight':20,'reps':10,'sets_completed':3}
        self.assertTrue(completion_recorded(legacy))
        with closing(self.store.connect()) as con,con:
            con.execute('INSERT INTO exercise_completions(user_id,entry_date,exercise_id,workout_id,snapshot_json) VALUES(?,?,?,?,?)',
                (1,'2026-01-05',sample_exercise['exercise_id'],sample_workout['id'],json.dumps(legacy)))
        next_day=date.fromisoformat(p['effective_until'])+timedelta(days=1)
        with patch('coaching.private_alpha.service.current_day',return_value=next_day):
            review=self.service.manual_review()
            self.assertFalse(review['incomplete_performance_evidence'],review)
            with closing(self.store.connect()) as con,con:
                row=con.execute('SELECT snapshot_json FROM exercise_completions WHERE user_id=1 AND entry_date=? AND exercise_id=?',
                    (sample_workout['date'],sample_exercise['exercise_id'])).fetchone()
                snapshot=json.loads(row['snapshot_json'])
                unstated={key:value for key,value in snapshot.items() if key!='is_complete'}
                self.assertFalse(completion_recorded(unstated))
                con.execute('UPDATE exercise_completions SET snapshot_json=? WHERE user_id=1 AND entry_date=? AND exercise_id=?',
                    (json.dumps(unstated),sample_workout['date'],sample_exercise['exercise_id']))
            self.assertTrue(self.service.manual_review()['incomplete_performance_evidence'])
            with closing(self.store.connect()) as con,con:
                con.execute('UPDATE exercise_completions SET snapshot_json=? WHERE user_id=1 AND entry_date=? AND exercise_id=?',
                    (json.dumps({**unstated,'is_complete':True}),sample_workout['date'],sample_exercise['exercise_id']))
            self.assertFalse(self.service.manual_review()['incomplete_performance_evidence'])
    def test_historical_partial_does_not_block_completed_required_evidence(self):
        self.prepare();p=self.accepted(self.imported())
        self.log_required(p)
        sample_workout,sample_exercise=next((w,e) for w in p['workouts'] for e in w['exercises'] if not e['prescription'].get('optional'))
        historical={'name':'Earlier programme partial','planned_sets':3,'planned_reps':'8-10','revision':1,'is_complete':False,
            'sets':[{'id':'set-1','weight':20,'reps':8,'seconds':None,'rir':0,'completed':True,'set_type':'working','setup_note':''},
                    {'id':'set-2','weight':20,'reps':8,'seconds':None,'rir':0,'completed':False,'set_type':'working','setup_note':''}]}
        with closing(self.store.connect()) as con,con:
            con.execute('INSERT INTO exercise_completions(user_id,entry_date,exercise_id,workout_id,snapshot_json) VALUES(?,?,?,?,?)',
                (1,'2026-11-01',sample_exercise['exercise_id'],sample_workout['id'],json.dumps(historical)))
        next_day=date.fromisoformat(p['effective_until'])+timedelta(days=1)
        with patch('coaching.private_alpha.service.current_day',return_value=next_day):
            review=self.service.manual_review()
            self.assertFalse(review['incomplete_performance_evidence'],review)
            historical=next(row for row in review['logs'] if row['date']=='2026-11-01')
            self.assertEqual(historical['name'],'Earlier programme partial')
            self.assertIs(historical['is_complete'],False)
            recovery={'schema_version':1,'observed_on':next_day.isoformat(),'recovery':'poor',
                'limitations':{'status':'none','avoid_exercises':[]},'notes':'Synthetic recovery report.'}
            saved=self.request('POST','observations',{'request_key':'synthetic-scope-recovery-0001','report':recovery})
            self.assertEqual(saved.status_code,200,saved.json)
            concern=self.service.manual_review()
            self.assertFalse(concern['incomplete_performance_evidence'],concern)
            self.assertEqual(concern['action'],'manual_review_required')
            limitation={'schema_version':1,'observed_on':next_day.isoformat(),'recovery':'good',
                'limitations':{'status':'active','avoid_exercises':[]},'notes':'Synthetic limitation report.'}
            saved=self.request('POST','observations',{'request_key':'synthetic-scope-limitation-0001','report':limitation})
            self.assertEqual(saved.status_code,200,saved.json)
            concern=self.service.manual_review()
            self.assertFalse(concern['incomplete_performance_evidence'],concern)
            self.assertEqual(concern['action'],'manual_review_required')
    def test_partial_optional_exercise_does_not_block_required_evidence(self):
        self.prepare();p=self.accepted(self.imported())
        optional_workout,optional_exercise=next((w,e) for w in p['workouts'] for e in w['exercises'] if not e['prescription'].get('optional'))
        with closing(self.store.connect()) as con,con:
            row=con.execute('SELECT prescription_json FROM exercises WHERE id=?',(optional_exercise['exercise_id'],)).fetchone()
            prescription=json.loads(row['prescription_json']);prescription['optional']=True
            con.execute('UPDATE exercises SET prescription_json=? WHERE id=?',(json.dumps(prescription),optional_exercise['exercise_id']))
        p=self.service.plan()
        optional_workout,optional_exercise=next((w,e) for w in p['workouts'] for e in w['exercises']
            if e['exercise_id']==optional_exercise['exercise_id'])
        self.log_required(p)
        optional_sets=self.actuals(optional_exercise)
        working=[row for row,prescribed in zip(optional_sets,optional_exercise['prescription']['targets']) if prescribed['set_type']=='working']
        working[-1]['completed']=False
        for row in optional_sets:row['rir']=None
        with patch('progress_storage.current_day',return_value=date.fromisoformat(optional_workout['date'])):
            saved=self.request('PUT',f'exercises/{optional_exercise["exercise_id"]}/sets',{'date':optional_workout['date'],'sets':optional_sets,'expected_revision':0})
        self.assertEqual(saved.status_code,200,saved.json)
        next_day=date.fromisoformat(p['effective_until'])+timedelta(days=1)
        with patch('coaching.private_alpha.service.current_day',return_value=next_day):
            review=self.service.manual_review()
            self.assertFalse(review['incomplete_performance_evidence'],review)
            optional_log=next(row for row in review['logs'] if row['date']==optional_workout['date'] and row['exercise_id']==optional_exercise['exercise_id'])
            self.assertIs(optional_log['is_complete'],False)
            required_workout,required_exercise=next((w,e) for w in p['workouts'] for e in w['exercises'] if not e['prescription'].get('optional'))
            sets=self.actuals(required_exercise)
            for row in sets:row['rir']=None
            with patch('progress_storage.current_day',return_value=date.fromisoformat(required_workout['date'])):
                changed=self.request('PUT',f'exercises/{required_exercise["exercise_id"]}/sets',{'date':required_workout['date'],'sets':sets,'expected_revision':1})
            self.assertEqual(changed.status_code,200,changed.json)
            self.assertTrue(self.service.manual_review()['incomplete_performance_evidence'])
    def test_bodyweight_band_and_assistance_units_are_not_total_kg(self):
        self.prepare();p=self.accepted(self.imported());w=next(w for w in p['workouts'] if w['exercises']);e=next(e for e in w['exercises'] if e['prescription']['exercise_key']=='assisted_pull_up')
        with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
            r=self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':self.actuals(e),'expected_revision':0})
        self.assertEqual(r.status_code,200,r.json);self.assertEqual(r.json['day_totals']['logged_volume_kg'],0)
        self.assertEqual(r.json['completions'][0]['measurement_unit'],'kg_assistance')
    def test_equipment_does_not_define_bodyweight_measurement(self):
        from exercise_catalogue import BY_KEY
        for key in ('pull_up','chin_up','inverted_row','hanging_leg_raise','incline_push_up','sliding_leg_curl'):
            self.assertTrue(BY_KEY[key]['equipment'])
            self.assertEqual(units_for(key),('bodyweight','kg_added'))
        self.assertEqual(units_for('assisted_pull_up'),('kg_assistance',))
        self.assertEqual(units_for('machine_row'),('kg_stack','kg_total'))
        self.assertEqual(units_for('dumbbell_bench'),('kg_per_hand','kg_total'))
        self.assertEqual(units_for('band_row'),('band_setup',))
        self.assertEqual(units_for('barbell_bench'),('kg_total',))
    def chin_packet(self,unit):
        packet=self.packet()
        for session in packet['prescription']['sessions'].values():
            for exercise in session['exercises']:
                if exercise['exercise_key']=='assisted_pull_up':exercise['exercise_key']='chin_up'
        del packet['units']['assisted_pull_up'];packet['units']['chin_up']=unit
        return packet
    def test_bodyweight_apparatus_and_added_kg_actual_logging(self):
        self.prepare()
        for i,unit in enumerate(('bodyweight','kg_added')):
            r=self.request('POST','import',{'request_key':f'synthetic-chin-unit-{i:04d}','raw_bundle':json.dumps(self.chin_packet(unit))})
            self.assertEqual(r.status_code,201,r.json);self.assertEqual(r.json['status'],'validated_pending_human_review',r.json.get('validation'))
            plan=self.accepted(r.json)
            w=next(w for w in plan['workouts'] if any(e['prescription']['exercise_key']=='chin_up' for e in w['exercises']))
            e=next(e for e in w['exercises'] if e['prescription']['exercise_key']=='chin_up');sets=self.actuals(e)
            with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
                saved=self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':sets,'expected_revision':0})
            self.assertEqual(saved.status_code,200,saved.json)
            actual=saved.json['completions'][0]
            self.assertEqual(actual['measurement_unit'],unit);self.assertEqual(actual['exercise_key'],'chin_up')
            expected=sum((s['weight'] or 0)*s['reps'] for s in sets if s['completed'])
            self.assertEqual(saved.json['day_totals']['logged_volume_kg'],expected)
            self.assertTrue(all(s['weight'] is None for s in actual['sets']) if unit=='bodyweight' else all(s['weight']==20 for s in actual['sets']))
    def test_legacy_pending_unit_mismatch_cannot_activate(self):
        self.prepare()
        old=lambda key:('kg_total',) if key=='chin_up' else units_for(key)
        with patch('coaching.private_alpha.service.units_for',side_effect=old):
            r=self.request('POST','import',{'request_key':'synthetic-old-unit-import-0001','raw_bundle':json.dumps(self.chin_packet('kg_total'))})
        self.assertEqual(r.status_code,201,r.json);self.reviewed(r.json)
        blocked=self.request('POST',f'candidates/{r.json["id"]}/accept',{'expected_revision':self.service.status()['state']['revision'],'confirm_acceptance':True})
        self.assertEqual(blocked.status_code,422,blocked.json);self.assertIsNone(self.service.plan())
    def test_pause_denies_writes_but_retains_plan_and_logs(self):
        self.prepare();p=self.accepted(self.imported());w,e,saved=self.log_first(p)
        self.assertEqual(self.request('POST','pause',{}).status_code,200)
        self.assertEqual(self.request('GET','plan').status_code,200)
        self.assertEqual(self.request('GET',f'diary?date={w["date"]}&workout_id={w["id"]}').json['completions'],saved['completions'])
        self.assertEqual(self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{}).status_code,503)
    def test_rollback_and_snapshot_restore_preserve_dated_history(self):
        self.prepare();a=self.imported();self.accepted(a);b=self.imported('synthetic-import-key-0002');p=self.accepted(b);w,e,saved=self.log_first(p)
        state=self.service.status()['state'];self.service.rollback(state['revision'],a['id'])
        self.assertEqual(self.service.plan()['candidate_id'],a['id'])
        with self.store.scope():
            from training_diary import get_training_diary
            self.assertEqual(get_training_diary(1,w['date'],w['id'])['completions'],saved['completions'])
        snapshot=self.store.backup(self.store.path.parent/'snapshot.sqlite3')
        restored=restore_snapshot(snapshot,self.root/'restored'/'alpha.sqlite3',root=self.root)
        with closing(restored.connect()) as con:self.assertEqual(con.execute('SELECT count(*) FROM exercise_completions').fetchone()[0],1)
    def test_generation_disabled_and_no_import_startup_activation(self):
        self.assertEqual(self.request('POST','generate',{}).status_code,403)
        self.assertIsNone(self.service.plan());self.assertFalse(self.service.status()['autonomous_generation'])
    def test_persisted_kill_switch_survives_server_restart(self):
        self.prepare();self.request('POST','pause',{})
        restarted=create_preview(self.store.path,secret='another-synthetic-session-secret-of-sufficient-length',root=self.root,enabled=True,acceptance_allowed=True)
        c=restarted.test_client();token=c.post('/api/private-alpha/login',json={'username':'test-owner','password':PASSWORD}).json['csrf']
        self.assertFalse(c.get('/api/private-alpha/status').json['enabled'])
        self.assertEqual(c.put('/api/private-alpha/assessment',json={},headers={'X-Alpha-CSRF':token}).status_code,503)
    def test_bodyweight_and_band_truthful_logs_no_fake_zero_kg(self):
        self.prepare();p=self.accepted(self.imported())
        for key in ('band_curl','dead_bug'):
            w=next(w for w in p['workouts'] if any(e['prescription']['exercise_key']==key for e in w['exercises']))
            e=next(e for e in w['exercises'] if e['prescription']['exercise_key']==key);sets=self.actuals(e)
            with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
                bad=deepcopy(sets);bad[0]['weight']=0
                self.assertEqual(self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':bad,'expected_revision':0}).status_code,422)
                if key=='band_curl':
                    bad=deepcopy(sets)
                    for row in bad:row['setup_note']=''
                    self.assertEqual(self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':bad,'expected_revision':0}).status_code,422)
                r=self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':sets,'expected_revision':0})
            self.assertEqual(r.status_code,200,r.json);self.assertEqual(r.json['day_totals']['logged_volume_kg'],0)
    def test_exact_set_identity_optional_rir_zero_and_wrong_scales(self):
        self.prepare();p=self.accepted(self.imported());w=next(w for w in p['workouts'] if w['exercises']);e=w['exercises'][0]
        for bad in ('id','rir','rpe','rows'):
            sets=self.actuals(e)
            if bad=='id':sets[0]['id']='a-different-target'
            elif bad=='rir':sets[0]['rir']=11
            elif bad=='rpe':sets[0]['rpe']=8
            else:sets=sets[:-1]
            with patch('progress_storage.current_day',return_value=date.fromisoformat(w['date'])):
                self.assertEqual(self.request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':sets,'expected_revision':0}).status_code,422)
    def test_partial_workout_remains_incomplete_even_one_exercise_fully_logged(self):
        self.prepare();p=self.accepted(self.imported());w,_,_=self.log_first(p)
        with patch('coaching.private_alpha.service.current_day',return_value=date.fromisoformat(w['date'])):
            self.assertTrue(self.service.manual_review()['incomplete_performance_evidence'])
    def test_actuals_make_pending_import_stale_without_changing_history(self):
        self.prepare();p=self.accepted(self.imported());pending=self.imported('synthetic-pending-key-0002');self.reviewed(pending)
        self.log_first(p)
        r=self.request('POST',f'candidates/{pending["id"]}/accept',{'expected_revision':self.service.status()['state']['revision'],'confirm_acceptance':True})
        self.assertEqual(r.status_code,409);self.assertEqual(self.service.plan()['candidate_id'],p['candidate_id'])
    def test_observations_report_concerns_without_paid_or_automatic_changes(self):
        self.prepare();p=self.accepted(self.imported());before=fingerprint(p)
        raw={'schema_version':1,'observed_on':TODAY.isoformat(),'recovery':'poor','technique':'unsure','energy':'low',
            'limitations':{'status':'active','avoid_exercises':[]},'notes':'Reported training limitation, not a clearance.'}
        r=self.request('POST','observations',{'request_key':'synthetic-review-report-0001','report':raw});self.assertEqual(r.status_code,200,r.json)
        self.assertEqual(self.service.manual_review()['action'],'manual_review_required');self.assertEqual(fingerprint(self.service.plan()),before)
        r=self.request('POST','rollback',{'expected_revision':self.service.status()['state']['revision'],'candidate_id':p['candidate_id']})
        self.assertEqual(r.status_code,422,r.json)
        r=self.request('POST','import',{'request_key':'synthetic-concern-import-0002','raw_bundle':json.dumps(self.packet())})
        self.assertEqual(r.status_code,201);self.assertEqual(r.json['status'],'validation_rejected')
    def test_explicit_time_limit_and_flexibility_are_not_inferred(self):
        self.prepare(False);packet=self.packet();a,_,_=self.service.authority(packet['roadmap'],packet['start_date'])
        self.assertTrue(all(float(v['maximum_seconds'])==3600 for v in a.times.values()))
        result=assess(a,packet['prescription']);self.assertEqual(result['status'],'mandatory_rejection')
        self.assertTrue(any(f['id']=='maximum_duration' for f in result['mandatory_failures']))
    def test_interrupted_import_never_publishes_or_overwrites_history(self):
        self.prepare()
        with patch.object(self.service.repo,'finish',side_effect=ValueError('Synthetic interrupted import')):
            r=self.request('POST','import',{'request_key':'synthetic-interrupted-key-001','raw_bundle':json.dumps(self.packet())})
        self.assertEqual(r.status_code,422);self.assertIsNone(self.service.plan())
        with closing(self.store.connect()) as con:
            self.assertEqual(con.execute('SELECT count(*) FROM training_plans').fetchone()[0],0)
            self.assertEqual(con.execute('SELECT state FROM coaching_requests').fetchone()[0],'failed')
    def test_connection_scope_does_not_leak_between_threads_or_production(self):
        from concurrent.futures import ThreadPoolExecutor
        from threading import Barrier
        import database
        second=initialise(self.root/'second'/'alpha.sqlite3','second-owner',PASSWORD,owner_id=2,synthetic=True,root=self.root)
        barrier=Barrier(2)
        def lookup(store):
            with store.scope():
                barrier.wait(timeout=10)
                with closing(database.get_db_connection()) as con:return con.execute('SELECT owner_id FROM alpha_meta').fetchone()[0]
        with ThreadPoolExecutor(2) as pool:self.assertEqual(list(pool.map(lookup,[self.store,second])),[1,2])
        self.assertIsNone(database._connection_factory.get())

def run(label):
    stream=io.StringIO();start=time.perf_counter();result=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(AlphaTests))
    out=ROOT/'.training-evaluation/stage9-private-alpha/tests';out.mkdir(parents=True,exist_ok=True)
    with (out/(label+'.json')).open('x',encoding='utf-8') as f:json.dump({'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),'seconds':time.perf_counter()-start,'output':stream.getvalue(),'paid_calls':0},f,indent=2)
    print(stream.getvalue());raise SystemExit(0 if result.wasSuccessful() else 1)

if __name__=='__main__':run(sys.argv[1])
