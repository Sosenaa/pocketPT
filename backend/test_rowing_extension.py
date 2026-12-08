"""Slice D end-to-end, disposable data and explicit test-only registration."""
from contextlib import closing
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import unittest
from unittest.mock import patch
import test_plan_workflows as storage
import training_coach as coach
from coaching.adapters.bootstrap import default_registry
from coaching.adapters.provider import MockProvider
from coaching.adapters.sqlite_store import migrate
from coaching.contracts import Owner,Request,CoachingError
from coaching.testing.rowing import TestRowing,rowing_roadmap_fixture


class RowingExtensionTests(unittest.TestCase):
    connection=storage.PlanWorkflowTests.connection
    tearDown=storage.PlanWorkflowTests.tearDown
    client_for=storage.PlanWorkflowTests.client_for

    def setUp(self):
        storage.PlanWorkflowTests.setUp(self)
        self.patches.enter_context(patch('app.OpenAI',side_effect=AssertionError('No paid AI')))
        self.patches.enter_context(patch('socket.socket.connect',side_effect=AssertionError('No outbound network')))
        with closing(self.connection()) as con:migrate(con)
        self.registry=default_registry(); self.registry.register(TestRowing())
        self.tasks=[]; self.horizon=3; self.invalid_distance=False
        self.provider=MockProvider(self.respond)
        self.patches.enter_context(patch.dict(self.app.config,{'COACHING_V2_ENABLED':True,
            'COACHING_V2_REGISTRY':self.registry,'COACHING_V2_PROVIDER_FACTORY':lambda:self.provider}))
        self.profile={**coach.default_profile(storage.PROFILE),'primary_goal':'endurance','sport':'other',
            'experience':'beginner','available_days':['Tuesday','Friday'],'session_minutes':30,
            'baseline':'Self-reported comfortable indoor rowing; no measured race pace.'}
        coach.save_profile(1,self.profile)

    def respond(self,task):
        self.tasks.append(task.name)
        if task.name=='test_rowing_roadmap_v1':
            return rowing_roadmap_fixture(self.horizon)
        if task.name=='test_rowing_block_v1':
            with closing(self.connection()) as con:
                row=con.execute('SELECT state FROM coaching_requests ORDER BY id DESC LIMIT 1').fetchone()
                self.assertEqual(row['state'],'roadmap_validated')
            return {'seconds':600,'distance_m':2000 if self.invalid_distance else None,
                'effort':'Comfortable test practice; record actual effort and stop for a concerning symptom.'}
        raise AssertionError(task.name)

    def propose(self,key='rowing-fixture-request-001',**changes):
        data={'discipline_id':'test-rowing','goal':{'objective':'comfortable_indoor_rowing'},
            'assessment':{'erg_available':True,'comfortable_seconds':600},'assessment_version':1,
            'request_key':key,'start_date':'2026-12-02'}
        return self.client.post('/api/coaching/v1/roadmap-proposals',json={**data,**changes})

    def accept(self,result,client=None):
        return (client or self.client).post(f'/api/coaching/v1/proposals/{result["roadmap_id"]}/accept',json={'expected_revision':0})

    def active(self):
        proposed=self.propose(); self.assertEqual(proposed.status_code,201,proposed.get_json())
        result=proposed.get_json(); accepted=self.accept(result)
        self.assertEqual(accepted.status_code,200,accepted.get_json())
        return result,accepted.get_json()

    def log(self,exercise,seconds=590,distance=1800,revision=0,client=None):
        return (client or self.client).put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}',json={
            'date':'2026-12-04','expected_revision':revision,'sets':[{'id':'row-1','weight':None,'reps':None,
                'seconds':seconds,'distance_m':distance,'rpe':4,'completed':True}]})

    def exercise(self):
        response=self.client.get('/api/getTrainingPlan?date=2026-12-04')
        self.assertEqual(response.status_code,200,response.get_json())
        return next(s for s in response.get_json()['workouts'] if s['day_name']=='Friday')['exercises'][0]

    def test_complete_extension_discovery_roadmap_schedule_api_actual_metrics_and_review(self):
        discovered=self.client.get('/api/coaching/v1/disciplines').get_json()
        manifest=next(m for m in discovered['disciplines'] if m['id']=='test-rowing')
        self.assertEqual(manifest['objectives'],['comfortable_indoor_rowing'])
        self.assertEqual(manifest['assessment_schema']['properties']['comfortable_seconds']['unit'],'s')
        self.assertIn('timed.distance.v1',manifest['prescription_schemas'])
        before=self.client.get('/api/getTrainingPlan?date=2026-12-01').get_json()
        proposal,accepted=self.active()
        self.assertEqual(self.tasks,['test_rowing_roadmap_v1','test_rowing_block_v1'])
        self.assertEqual(len(proposal['block']['weeks']),3)
        self.assertEqual(self.accept(proposal).get_json(),accepted)
        self.assertIsNone(proposal['roadmap'].get('completion_date'))
        exercise=self.exercise(); prescription=exercise['prescription']
        # This exact pre-existing kind drives Seconds/Metres inputs on both clients.
        self.assertEqual(prescription['kind'],'other')
        self.assertEqual(prescription['typed_prescription']['schema'],'timed.distance')
        self.assertEqual(prescription['targets'][0]['seconds'],600)
        self.assertIsNone(prescription['targets'][0]['distance_m'])
        self.assertIsNone(prescription['targets'][0]['load_kg'])
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-23').get_json()['workouts'],[])
        with patch('progress_storage.current_day',return_value=date(2026,12,4)),patch('app.current_day',return_value=date(2026,12,4)):
            logged=self.log(exercise); self.assertEqual(logged.status_code,200,logged.get_json())
            self.assertEqual(logged.get_json()['day_totals']['logged_seconds'],590)
            self.assertEqual(logged.get_json()['day_totals']['logged_distance_m'],1800)
            self.assertEqual(logged.get_json()['day_totals']['logged_volume_kg'],0)
            self.assertEqual(self.log(exercise,client=self.client_for(2)).status_code,404)
            actual=coach.build_context(1,storage.PROFILE,date(2026,12,5))
            metrics=self.registry.resolve('test-rowing').calculate_metrics(Request('test-rowing',actual,Owner(1)))
            self.assertEqual((metrics['duration_s'],metrics['distance_m'],metrics['completed_bouts']),(590,1800,1))
            calls=len(self.tasks)
            held=self.client.post('/api/coaching/v1/reviews',json={'feedback':'no logs'})
            self.assertEqual(held.get_json()['status'],'hold'); self.assertEqual(len(self.tasks),calls)
            reviewed=self.client.post('/api/coaching/v1/reviews',json={'feedback':'The recorded session felt harder than expected.'})
            self.assertEqual(reviewed.status_code,200,reviewed.get_json()); decision=reviewed.get_json()
            self.assertEqual(decision['status'],'revision_proposal')
            self.assertEqual(decision['observations']['duration_s'],590)
            path=f'/api/coaching/v1/reviews/{decision["decision_id"]}/accept'
            self.assertEqual(self.client_for(2).post(path,json={'expected_revision':1}).status_code,404)
            applied=self.client.post(path,json={'expected_revision':1}); self.assertEqual(applied.status_code,200,applied.get_json())
            current=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
            self.assertEqual(current['roadmap']['phases'][1]['horizon_weeks'],1)
            self.assertEqual(current['revision'],2)
            self.assertEqual(self.exercise(),exercise) # no unsupported current dose change
            progress=self.client.get('/api/progress?days=7&end=2026-12-04').get_json()['training']
            self.assertEqual((progress['logged_seconds'],progress['logged_distance_m']),(590,1800))
            self.evidence={'discovered':manifest['id'],'assessment_duration_unit':'s',
                'provider_tasks':list(self.tasks),'current_horizon_weeks':len(proposal['block']['weeks']),
                'presentation_kind':prescription['kind'],'prescription_seconds':prescription['targets'][0]['seconds'],
                'actual_metrics':metrics,'actual_day_totals':logged.get_json()['day_totals'],
                'review_status':decision['status'],'accepted_roadmap_revision':current['revision'],
                'provisional_future_horizon':current['roadmap']['phases'][1]['horizon_weeks'],
                'current_workout_preserved':self.exercise()==exercise,'original_dated_plan_preserved':True}
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-01').get_json(),before)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM coaching_roadmap_revisions').fetchone()[0],2)
            snapshot=json.loads(con.execute('SELECT assessment_json FROM coaching_requests').fetchone()[0])
            self.assertEqual(snapshot['discipline_assessment']['comfortable_seconds'],600)

    def test_disable_generation_retains_readers_logging_and_current_history(self):
        self.active(); exercise=self.exercise(); calls=len(self.tasks)
        self.registry.disable('test-rowing')
        failed=self.propose('rowing-disabled-new-key')
        self.assertEqual(failed.status_code,422); self.assertEqual(failed.get_json()['code'],'disabled_discipline')
        self.assertEqual(len(self.tasks),calls)
        self.assertFalse(next(m for m in self.client.get('/api/coaching/v1/disciplines').get_json()['disciplines'] if m['id']=='test-rowing')['generation_enabled'])
        current=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
        self.assertEqual(self.registry.resolve('test-rowing',generation=False).read_history(current),current)
        with patch('progress_storage.current_day',return_value=date(2026,12,4)),patch('app.current_day',return_value=date(2026,12,4)):
            self.assertEqual(self.log(exercise).status_code,200)
            self.assertEqual(self.log(exercise,seconds=580,revision=1).status_code,200)
        self.assertEqual(self.exercise(),exercise)
        self.assertEqual(self.client_for(2).get('/api/coaching/v1/roadmaps/current').get_json()['current'],None)

    def test_invalid_assessment_objective_access_or_unknown_distance_never_activates(self):
        for assessment in ({'erg_available':True}, {'erg_available':True,'comfortable_seconds':float('nan')},
                           {'erg_available':True,'comfortable_seconds':600,'pace':120}):
            self.assertEqual(self.propose(assessment=assessment).status_code,422)
        self.assertEqual(self.tasks,[])
        response=self.propose(assessment={'erg_available':False,'comfortable_seconds':600})
        self.assertEqual(response.get_json()['status'],'needs_information'); self.assertEqual(self.tasks,[])
        self.assertEqual(self.propose('wrong-goal-key',goal={'objective':'build_muscle'}).status_code,422)
        self.invalid_distance=True
        failed=self.propose('invented-distance-key')
        self.assertEqual(failed.status_code,422,failed.get_json())
        self.assertEqual(self.tasks.count('test_rowing_block_v1'),3)
        self.assertIsNone(self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current'])

    def test_stale_and_cross_owner_publication_leave_original_history_unchanged(self):
        proposal=self.propose().get_json()
        self.assertEqual(self.accept(proposal,self.client_for(2)).status_code,404)
        with closing(self.connection()) as con,con:
            con.execute('UPDATE user_details SET weight=weight+1 WHERE user_id=1')
        self.assertEqual(self.accept(proposal).status_code,409)
        self.assertIsNone(self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current'])

    def test_rowing_not_registered_by_default_and_existing_render_contract_already_handles_it(self):
        with self.assertRaises(CoachingError):default_registry().resolve('test-rowing')
        root=Path(__file__).resolve().parents[1]
        web=(root/'src/components/CoachedExerciseRow.tsx').read_text(encoding='utf-8')
        mobile=(root/'pocketpt-mobile/src/ExerciseSets.tsx').read_text(encoding='utf-8')
        self.assertIn("p.kind !== 'resistance'",web)
        self.assertIn("['seconds', 'distance_m', 'rpe']",web)
        self.assertIn("exercise.prescription.kind !== 'resistance' && exercise.prescription.kind !== 'timed'",mobile)
        self.assertIn('endurance ? ["seconds", "distance_m"]',mobile)
        # A source contract guard supplements, not replaces, the executed API/log test.


if __name__=='__main__':unittest.main()
