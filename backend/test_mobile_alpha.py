"""Focused synthetic mobile -> three mocked Responses -> reviewed workout journey."""
from pathlib import Path
from copy import deepcopy
from contextlib import closing
from unittest.mock import patch
import json,time,uuid,unittest,io,sys
import test_private_alpha as base
from coaching.private_alpha.http import create_preview
from coaching.private_alpha.generation import upgrade,RESERVE,MODEL,OUTPUT
from coaching.private_alpha.wire import fingerprint

OPERATOR='synthetic-operator-secret-for-fixtures-only-'+'x'*32

class MockProvider:
    """Authored replay control, not live AI or a programme quality benchmark."""
    def __init__(self):self.requests=[];self.fail=None;self.reject=False;self.after_first=None;self.same_id=False
    def send(self,request):
        self.requests.append(deepcopy(request));phase=('roadmap','draft','final')[len(self.requests)-1]
        if phase==self.fail:raise RuntimeError('Synthetic transport failure')
        result={'id':'same-id' if self.same_id else 'mock-'+uuid.uuid4().hex,'status':'completed','model':MODEL,'reasoning':{'effort':'low'},'max_output_tokens':OUTPUT,'service_tier':'default',
            'usage':{'input_tokens':100,'output_tokens':50,'total_tokens':150,'input_tokens_details':{'cached_tokens':0,'cache_write_tokens':0},'output_tokens_details':{'reasoning_tokens':0}}}
        if phase=='roadmap':
            value=deepcopy(base.FIX[1]['base_data']['roadmap'])
            result['output']=[{'type':'message','role':'assistant','content':[{'type':'output_text','text':json.dumps(value)}]}]
            if self.after_first:self.after_first()
            return result
        contract=request['tools'][0]['parameters']['properties']['draft'] if phase=='draft' else request['text']['format']['schema']
        wire=deepcopy(base.FIX[1]['wire'])
        for k in ('authority_fingerprint','catalogue_fingerprint'):wire[k]=contract['properties'][k]['enum'][0]
        if self.reject and phase=='final':
            e=next(s['exercises'][0] for s in wire['sessions'].values() if s['exercises']);e['working'][0]['repeat']=30
        if phase=='draft':result['output']=[{'type':'function_call','name':'check_programme_draft','call_id':'synthetic-diagnostic-1','arguments':json.dumps({'draft':wire})}]
        else:result['output']=[{'type':'message','role':'assistant','content':[{'type':'output_text','text':json.dumps(wire)}]}]
        return result

class MobileTests(unittest.TestCase):
    def setUp(self):
        base.AlphaTests.setUp(self)
        self.stack.enter_context(patch('progress_storage.current_day',return_value=base.TODAY))
    assessment=base.AlphaTests.assessment
    prepare=base.AlphaTests.prepare
    request=base.AlphaTests.request
    actuals=base.AlphaTests.actuals
    def mobile(self,enabled=True,https=False):
        upgrade(self.store);self.provider=MockProvider()
        self.native_app=create_preview(self.store.path,root=self.root,secret='native-synthetic-session-secret-of-sufficient-length',enabled=True,acceptance_allowed=True,native=True,
            require_https=https,generation_options={'enabled':enabled,'provider':self.provider,'background':False},operator_secret=OPERATOR)
        self.native=self.native_app.test_client();self.engine=self.native_app.extensions['alpha_generation']
        response=self.native.post('/api/private-alpha/mobile/login',json={'username':'test-owner','password':base.PASSWORD},base_url='https://alpha.example.invalid' if https else 'http://localhost')
        self.assertEqual(response.status_code,200,response.json);self.headers={'Authorization':'Bearer '+response.json['token']}
    def native_request(self,method,path,body=None,**kw):return self.native.open('/api/private-alpha/'+path,method=method,json=body,headers=self.headers,**kw)
    def prepared(self):
        r=self.native_request('POST','generate',{'request_key':'synthetic-mobile-generate-0001','start_date':'2026-12-14'})
        self.assertEqual(r.status_code,201,r.json);return r.json
    def approved(self,j,**changes):
        return self.engine.approve(j['id'],'synthetic-approval-'+uuid.uuid4().hex,changes.get('cap',3*RESERVE),int(time.time())+3600,'Explicit synthetic fixture approval, not owner spending authority')
    def generated(self):
        j=self.prepared();self.approved(j);r=self.native_request('POST',f'generations/{j["id"]}/start',{'confirm_paid_generation':True});self.assertEqual(r.status_code,202,r.json);return r.json
    def test_existing_job_with_unresolved_concern_cannot_queue_or_dispatch(self):
        self.prepare();self.mobile()
        self.service.save_observation({'schema_version':1,'observed_on':base.TODAY.isoformat(),
                                       'recovery':'poor'},'synthetic-pf02-old-job-concern')
        # Reproduce a job prepared before the explicit concern gate was added.
        with patch('coaching.private_alpha.concerns.unresolved',return_value=[]):
            job=self.prepared()
        with self.assertRaisesRegex(ValueError,'continuation_unresolved_concern'):
            self.approved(job)
        self.assertIsNone(self.engine.job(job['id'])['approval'])
        with patch('coaching.private_alpha.concerns.unresolved',return_value=[]):
            grant=self.approved(job)
        with patch.object(self.engine,'_launch',side_effect=AssertionError('Unresolved concern queued')):
            with self.assertRaisesRegex(ValueError,'continuation_unresolved_concern'):
                self.engine.start(job['id'])
        self.assertEqual(self.engine.job(job['id'])['status'],'awaiting_authorisation')

        # Apply the old queue transition locally to exercise the dispatch guard.
        with closing(self.store.connect()) as con,con:
            self.engine._queue(con,job['id'],grant['approval']['id'])
        self.engine.run(job['id'])
        stopped=self.engine.job(job['id'])
        self.assertEqual(stopped['status'],'stopped')
        self.assertEqual(self.provider.requests,[])
        self.assertEqual(stopped['provider_requests'],[])

    def test_complete_mobile_generation_review_accept_log_history(self):
        self.prepare();self.mobile();job=self.generated()
        self.assertEqual(job['status'],'awaiting_review',job);self.assertEqual(len(self.provider.requests),3)
        self.assertIsNone(self.service.plan());c=self.native_request('GET',f'candidates/{job["candidate_id"]}').json
        result=self.native_request('POST',f'candidates/{c["id"]}/review',{'candidate_digest':c['digest'],'reviewer_name':'Synthetic reviewer','reviewer_role':'Authored fixture only',
            'source_reference':'Synthetic programme suitability check for application verification','notes':'No qualified or real-world coaching evidence claimed.','whole_programme_reviewed':True,'matches_current_athlete':True})
        self.assertEqual(result.status_code,200,result.json)
        r=self.native_request('POST',f'candidates/{c["id"]}/accept',{'expected_revision':self.service.status()['state']['revision'],'confirm_acceptance':True});self.assertEqual(r.status_code,200,r.json)
        plan=self.native_request('GET','plan').json['plan'];w=next(w for w in plan['workouts'] if w['exercises']);e=w['exercises'][0]
        with patch('progress_storage.current_day',return_value=base.date.fromisoformat(w['date'])):
            saved=self.native_request('PUT',f'exercises/{e["exercise_id"]}/sets',{'date':w['date'],'sets':self.actuals(e),'expected_revision':0})
        self.assertEqual(saved.status_code,200,saved.json);self.assertTrue(saved.json['completions'][0]['is_complete'])
        before=self.service.plan()
        proposal={'kind':'progress','reason':'Authored synthetic request to increase load','proposed_change':'Authored synthetic proposed load increase, not actual coaching advice'}
        with patch('coaching.private_alpha.service.current_day',return_value=base.date.fromisoformat(w['date'])):
            self.assertEqual(self.native_request('POST','manual-proposals',proposal).status_code,409)
        proposal['kind']='substitute'
        proposed=self.native_request('POST','manual-proposals',proposal)
        self.assertEqual(proposed.status_code,201,proposed.json);self.assertFalse(proposed.json['applied'])
        self.assertEqual(self.service.plan(),before)
        events=self.native_request('GET','manual-review').json['decision_history']
        note=json.loads(next(e['body_json'] for e in events if e['kind']=='manual_adjustment_proposed'))
        self.assertTrue(note['evidence']['logs']);self.assertEqual(note['candidate_id'],c['id'])
        with patch('coaching.private_alpha.service.current_day',return_value=base.date.fromisoformat(w['date'])):
            self.assertTrue(self.native_request('GET','manual-review').json['incomplete_performance_evidence'])
        raw=self.native_request('GET',f'diary?date={w["date"]}&workout_id={w["id"]}').json
        self.assertEqual(self.native_request('POST','pause',{}).status_code,200)
        self.assertEqual(self.native_request('GET',f'diary?date={w["date"]}&workout_id={w["id"]}').json,raw)
        self.assertEqual(self.native_request('PUT',f'exercises/{e["exercise_id"]}/sets',{}).status_code,503)
    def test_saved_actual_assessment_is_the_only_generation_context(self):
        self.prepare();self.mobile();self.generated()
        payload=json.loads(self.provider.requests[0]['input'])
        self.assertEqual(payload['context']['profile']['available_days'],self.assessment()['profile']['available_days'])
        self.assertEqual(payload['context']['profile']['experience'],'intermediate')
        draft=json.loads(self.provider.requests[1]['input'][0]['content'])
        self.assertEqual(draft['assessment']['body_details'],self.assessment()['body_details'])
        self.assertIn('three–four',self.provider.requests[1]['instructions'].lower())
        self.assertEqual(self.provider.requests[2]['input'][-1]['type'],'function_call_output')
        self.assertIn('measurements',json.loads(self.provider.requests[2]['input'][-1]['output']))
    def test_no_grant_no_paid_dispatch_and_stable_duplicate(self):
        self.prepare();self.mobile();j=self.prepared();self.assertEqual(self.prepared()['id'],j['id'])
        self.assertEqual(self.native_request('POST',f'generations/{j["id"]}/start',{'confirm_paid_generation':True}).status_code,422)
        self.assertEqual(len(self.provider.requests),0)
        self.approved(j);r=self.native_request('POST',f'generations/{j["id"]}/start',{'confirm_paid_generation':True})
        self.assertEqual(r.json['status'],'awaiting_review',r.json)
        self.native_request('POST',f'generations/{j["id"]}/start',{'confirm_paid_generation':True})
        self.assertEqual(len(self.provider.requests),3)
    def test_unit_selection_revalidates_new_proposal_and_cannot_rewrite_history(self):
        self.prepare();self.mobile();j=self.generated();c=self.service.candidate(j['candidate_id'])
        key=next(k for k,opts in c['unit_options'].items() if len(opts)>1)
        units={**c['bundle']['units'],key:c['unit_options'][key][1]}
        r=self.native_request('POST',f'candidates/{c["id"]}/units',{'candidate_digest':c['digest'],'request_key':'synthetic-unit-selection-0001','units':units})
        self.assertEqual(r.status_code,201,r.json);self.assertNotEqual(r.json['id'],c['id']);self.assertNotEqual(r.json['digest'],c['digest'])
        self.assertEqual(r.json['status'],'validated_pending_human_review');self.assertFalse(r.json['human_reviews'])
        self.assertEqual(self.service.candidate(c['id'])['bundle']['units'],c['bundle']['units']);self.assertIsNone(self.service.plan())
        units[key]='invented_scale'
        self.assertEqual(self.native_request('POST',f'candidates/{c["id"]}/units',{'candidate_digest':c['digest'],'request_key':'synthetic-unit-selection-0002','units':units}).status_code,422)
    def test_server_disabled_and_explicit_confirmation(self):
        self.prepare();self.mobile(False);j=self.prepared();self.approved(j)
        self.assertEqual(self.native_request('POST',f'generations/{j["id"]}/start',{'confirm_paid_generation':True}).status_code,422)
        self.engine.enabled=True
        self.assertEqual(self.native_request('POST',f'generations/{j["id"]}/start',{}).status_code,422)
        self.assertFalse(self.provider.requests)
    def test_insufficient_cap_or_changed_inputs_no_dispatch(self):
        self.prepare();self.mobile();j=self.prepared()
        with self.assertRaises(ValueError):self.approved(j,cap=3*RESERVE-1)
        self.approved(j)
        self.request('PUT','assessment',{'assessment':self.assessment(),'expected_revision':self.service.status()['state']['revision']})
        self.assertEqual(self.native_request('POST',f'generations/{j["id"]}/start',{'confirm_paid_generation':True}).status_code,422)
        self.assertFalse(self.provider.requests)
    def test_failure_retains_reservation_and_no_automatic_retry(self):
        self.prepare();self.mobile();self.provider.fail='draft';job=self.generated()
        self.assertEqual(job['status'],'stopped',job);self.assertEqual(len(self.provider.requests),2)
        self.assertEqual(job['provider_requests'][-1]['status'],'dispatch_started');self.assertIsNone(job['provider_requests'][-1]['cost_nano'])
        self.native_request('POST',f'generations/{job["id"]}/start',{'confirm_paid_generation':True})
        self.assertEqual(len(self.provider.requests),2);self.assertIsNone(self.service.plan())
    def test_final_rejection_never_publishes_and_retains_evidence(self):
        self.prepare();self.mobile();self.provider.reject=True;job=self.generated()
        self.assertEqual(job['status'],'rejected',job);self.assertIsNone(job['candidate_id']);self.assertIsNone(self.service.plan())
        with closing(self.store.connect()) as con:
            self.assertEqual(con.execute('SELECT count(*) FROM alpha_generation_requests WHERE response_json IS NOT NULL').fetchone()[0],3)
    def test_kill_or_new_observations_stop_before_next_provider_call(self):
        self.prepare();self.mobile();self.provider.after_first=self.service.pause;job=self.generated()
        self.assertEqual(job['status'],'stopped');self.assertEqual(len(self.provider.requests),1)
    def test_duplicate_response_identity_stops_accounting(self):
        self.prepare();self.mobile();self.provider.same_id=True;job=self.generated()
        self.assertEqual(job['status'],'stopped');self.assertEqual(len(self.provider.requests),2)
    def test_native_token_revocation_ownership_csrf_and_operator_boundaries(self):
        self.prepare();self.mobile()
        self.assertEqual(self.native.get('/api/private-alpha/status').status_code,401)
        self.assertEqual(self.native_request('GET','status').status_code,200)
        self.assertEqual(self.native_request('POST','operator/approve',{}).status_code,401)
        self.assertEqual(self.native.put('/api/private-alpha/assessment',json={}).status_code,401)
        self.assertEqual(self.native_request('POST','mobile/logout',{}).status_code,200)
        self.assertEqual(self.native_request('GET','status').status_code,401)
    def test_https_enforcement_and_public_internal_health(self):
        self.prepare();self.mobile(https=True)
        self.assertEqual(self.native_request('GET','status').status_code,403)
        self.assertEqual(self.native_request('GET','status',base_url='https://alpha.example.invalid').status_code,200)
        self.assertEqual(self.native.get('/api/private-alpha/health').status_code,200)
    def test_reported_screening_concern_prevents_even_roadmap_request(self):
        self.prepare();self.mobile();self.request('PUT','screening',{'expected_revision':2,'screening':{'answers':{k:'unknown' for k in ('symptoms','clinician_limits','pain_injury_illness','other_uncertainty')},'restrictions':'','attested':True,'observed_on':'2026-12-12'}})
        self.assertEqual(self.native_request('POST','generate',{'request_key':'synthetic-mobile-generate-0001','start_date':'2026-12-14'}).status_code,422)
        self.assertFalse(self.provider.requests)
    def test_login_throttle_expires_without_touching_credentials(self):
        self.prepare();self.mobile()
        for _ in range(10):self.assertEqual(self.native.post('/api/private-alpha/mobile/login',json={'username':'unknown-fixture','password':'incorrect-fixture'}).status_code,401)
        self.assertEqual(self.native.post('/api/private-alpha/mobile/login',json={'username':'unknown-fixture','password':'incorrect-fixture'}).status_code,429)
        with patch('coaching.private_alpha.http.time.monotonic',return_value=time.monotonic()+301):
            self.assertEqual(self.native.post('/api/private-alpha/mobile/login',json={'username':'unknown-fixture','password':'incorrect-fixture'}).status_code,401)
    def test_distinct_client_keys_cannot_duplicate_the_same_pending_generation(self):
        self.prepare();self.mobile();j=self.prepared()
        r=self.native_request('POST','generate',{'request_key':'different-client-request-0002','start_date':'2026-12-14'})
        self.assertEqual(r.json['id'],j['id'])
        with closing(self.store.connect()) as con:self.assertEqual(con.execute('SELECT count(*) FROM alpha_generation_jobs').fetchone()[0],1)
    def test_expired_grant_never_dispatches(self):
        self.prepare();self.mobile();j=self.prepared();self.approved(j)
        with patch('coaching.private_alpha.generation.time.time',return_value=time.time()+7200):
            self.assertEqual(self.native_request('POST',f'generations/{j["id"]}/start',{'confirm_paid_generation':True}).status_code,422)
        self.assertFalse(self.provider.requests)
    def test_restart_retains_unknown_reservations_and_never_resumes(self):
        from coaching.private_alpha.generation import recover_interrupted
        self.prepare();self.mobile();j=self.prepared();self.approved(j)
        with closing(self.store.connect()) as con,con:
            con.execute("UPDATE alpha_generation_jobs SET status='running' WHERE id=?",(j['id'],))
            con.execute("UPDATE alpha_generation_approvals SET status='consumed' WHERE job_id=?",(j['id'],))
            con.execute('INSERT INTO alpha_generation_requests(id,job_id,phase,request_hash,request_json,reservation_nano,status) VALUES(?,?,?,?,?,?,?)',('synthetic-interrupted-request',j['id'],'roadmap','synthetic','{}',RESERVE,'dispatch_started'))
        self.assertEqual(recover_interrupted(self.store),1)
        self.assertEqual(self.engine.job(j['id'])['status'],'stopped');self.assertEqual(self.engine.job(j['id'])['provider_requests'][0]['reservation_nano'],RESERVE)
        self.engine.start(j['id']);self.assertFalse(self.provider.requests)
    def test_provider_cannot_be_mocked_for_a_real_mode_store(self):
        from coaching.private_alpha.store import initialise
        from coaching.private_alpha.service import Service
        from coaching.private_alpha.generation import Generation
        store=initialise(self.root/'non-synthetic-mode-fixture'/'alpha.sqlite3','fixture-only',base.PASSWORD,root=self.root,synthetic=False)
        upgrade(store)
        with self.assertRaises(ValueError):Generation(Service(store),enabled=True,provider=MockProvider())
    def test_roadmap_request_states_feasibility_question_contract(self):
        self.prepare();self.mobile();job=self.generated()
        self.assertEqual(job['status'],'awaiting_review',job)
        first=self.provider.requests[0]
        self.assertIn('feasibility "supported" requires questions=[] (empty)',first['instructions'])
        self.assertIn('feasibility "uncertain" or "infeasible" requires 1-3 essential questions (never [])',first['instructions'])
        schema=first['text']['format']['schema']
        self.assertIn('questions=[]',schema['properties']['feasibility']['description'])
        self.assertIn('Must be [] when feasibility is "supported"',schema['properties']['questions']['description'])
        self.assertIn('must contain 1-3 essential questions when feasibility is "uncertain" or "infeasible"',schema['properties']['questions']['description'])
        from coaching.roadmaps import ROADMAP
        self.assertNotIn('description',ROADMAP['properties']['questions'])
        self.assertIsNot(ROADMAP,schema)
    def test_actual_assessment_bootstrap_preserves_password_hash_and_never_overwrites(self):
        from coaching.private_alpha.bootstrap import export_environment,install
        from coaching.private_alpha.store import initialise
        from coaching.private_alpha.service import Service
        from werkzeug.security import check_password_hash
        import os
        # Explicit fake observations exercising non-synthetic storage mode only.
        source=initialise(self.root/'bootstrap-source-fixture'/'alpha.sqlite3','fixture-only',base.PASSWORD,root=self.root,synthetic=False)
        svc=Service(source);svc.save_assessment(self.assessment(),0)
        svc.save_screen({'answers':{k:'no' for k in ('symptoms','clinician_limits','pain_injury_illness','other_uncertainty')},'restrictions':'','attested':True,'observed_on':'2026-12-12'},1)
        path=source.path.parent/'fixture-export.env';export_environment(source,path)
        values={line.split('=',1)[0]:json.loads(line.split('=',1)[1]) for line in path.read_text(encoding='utf-8').splitlines()}
        values.update(POCKETPT_ALPHA_ROOT=str(self.root),POCKETPT_ALPHA_STORE=str(self.root/'bootstrap-target-fixture'/'alpha.sqlite3'))
        with patch.dict(os.environ,values):
            target=install();again=install()
        self.assertEqual(Service(target).status()['assessment']['body_details'],svc.status()['assessment']['body_details'])
        self.assertEqual(Service(again).status()['state']['revision'],2)
        with closing(target.connect()) as con:self.assertTrue(check_password_hash(con.execute('SELECT password FROM users').fetchone()[0],base.PASSWORD))
        self.assertIsNone(Service(target).plan())

if __name__=='__main__':
    stream=io.StringIO();started=time.perf_counter();r=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(MobileTests))
    out=base.ROOT/'.training-evaluation/stage10';out.mkdir(exist_ok=True)
    with (out/(sys.argv[1]+'.json')).open('x',encoding='utf-8') as f:json.dump({'tests':r.testsRun,'failures':len(r.failures),'errors':len(r.errors),'seconds':time.perf_counter()-started,'output':stream.getvalue(),'paid_calls':0},f,indent=2)
    print(stream.getvalue());raise SystemExit(0 if r.wasSuccessful() else 1)
