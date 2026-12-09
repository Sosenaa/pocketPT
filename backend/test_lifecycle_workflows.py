from contextlib import closing
from copy import deepcopy
from datetime import date
import json
import unittest
from unittest.mock import patch
import test_coaching_roadmap as base
from coaching.adapters.lifecycle_store import migrate_lifecycle


class LifecycleWorkflowTests(unittest.TestCase):
    connection=base.RoadmapTests.connection
    client_for=base.RoadmapTests.client_for
    tearDown=base.RoadmapTests.tearDown
    respond=base.RoadmapTests.respond
    propose=base.RoadmapTests.propose
    accept=base.RoadmapTests.accept

    def setUp(self):
        base.RoadmapTests.setUp(self)
        self.patches.enter_context(patch.dict(self.app.config,{'COACHING_LIFECYCLE_ENABLED':True}))
        self.patches.enter_context(patch('app.OpenAI',side_effect=AssertionError('No paid AI')))
        with closing(self.connection()) as con:migrate_lifecycle(con)

    def report(self,key='structured-report-0001',**changes):
        raw={'schema_version':1,'observed_on':'2026-12-11','recovery':'good','technique':'confident',
            'difficulty':'manageable','energy':'good','sleep':'adequate','limitations':{'status':'none','avoid_exercises':[]},**changes}
        return self.client.post('/api/coaching/v1/review-reports',json={'request_key':key,'report':raw})

    def seed_actuals(self):
        initial=self.propose().get_json();self.assertEqual(self.accept(initial).status_code,200)
        for day in ('2026-12-04','2026-12-08','2026-12-11'):
            with patch('app.current_day',return_value=date.fromisoformat(day)),patch('progress_storage.current_day',return_value=date.fromisoformat(day)):
                plan=self.client.get('/api/getTrainingPlan?date='+day).get_json()
                weekday=date.fromisoformat(day).strftime('%A')
                session=next(s for s in plan['workouts'] if s['day_name']==weekday)
                for e in session['exercises']:
                    rows=[{'id':str(i),'weight':25,'reps':t['reps_max'],'seconds':None,'rpe':7,'completed':True} for i,t in enumerate(e['prescription']['targets'])]
                    response=self.client.put(f'/api/trainingDiary/exercises/{e["exercise_id"]}',json={'date':day,'expected_revision':0,'sets':rows})
                    self.assertEqual(response.status_code,200,response.get_json())
        return initial

    def test_reports_immutable_correctable_owned_and_idempotent(self):
        with patch('app.current_day',return_value=date(2026,12,11)),patch('progress_storage.current_day',return_value=date(2026,12,11)):
            first=self.report();self.assertEqual(first.status_code,201,first.get_json())
            self.assertEqual(self.report().get_json()['id'],first.get_json()['id'])
            self.assertEqual(self.report(recovery='poor').status_code,409)
            bad=self.client_for(2).post('/api/coaching/v1/review-reports',json={'request_key':'other-report-00001',
                'report':{'schema_version':1,'observed_on':'2026-12-11'},'supersedes_id':first.get_json()['id']})
            self.assertEqual(bad.status_code,404)
            fixed=self.client.post('/api/coaching/v1/review-reports',json={'request_key':'corrected-report-001',
                'report':{'schema_version':1,'observed_on':'2026-12-11'},'supersedes_id':first.get_json()['id']})
            self.assertEqual(fixed.status_code,201)
        with closing(self.connection()) as con:self.assertEqual(con.execute('SELECT COUNT(*) FROM coaching_review_reports').fetchone()[0],2)

    def test_review_acceptance_publishes_future_block_and_retains_actual_history(self):
        self.seed_actuals()
        with patch('app.current_day',return_value=date(2026,12,11)),patch('progress_storage.current_day',return_value=date(2026,12,11)):
            self.assertEqual(self.report().status_code,201)
            original=self.client.get('/api/getTrainingPlan?date=2026-12-04').get_json()
            history=self.client.get('/api/trainingDiary?date=2026-12-04').get_json()
            calls=len(self.tasks)
            first=self.client.post('/api/coaching/v1/reviews',json={'feedback':'good recovery'})
            self.assertEqual(first.status_code,200,first.get_json());decision=first.get_json()
            self.assertEqual(decision['status'],'adaptation_proposal');self.assertEqual(decision['action'],'progress')
            repeated=self.client.post('/api/coaching/v1/reviews',json={'feedback':'good recovery'}).get_json()
            self.assertEqual(repeated['decision_id'],decision['decision_id']);self.assertEqual(len(self.tasks),calls)
            path=f'/api/coaching/v1/reviews/{decision["decision_id"]}/accept'
            self.assertEqual(self.client_for(2).post(path,json={'expected_revision':1}).status_code,404)
            accepted=self.client.post(path,json={'expected_revision':1})
            self.assertEqual(accepted.status_code,200,accepted.get_json())
            self.assertEqual(self.client.post(path,json={'expected_revision':1}).get_json(),accepted.get_json())
            self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-04').get_json(),original)
            self.assertEqual(self.client.get('/api/trainingDiary?date=2026-12-04').get_json(),history)
            current=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
            self.assertEqual(current['revision'],2)
            records=self.client.get('/api/coaching/v1/decisions').get_json()['decisions']
            self.assertTrue(records[0]['applied']);self.assertNotIn('proposed_block',records[0])
            self.assertEqual(self.client_for(2).get('/api/coaching/v1/decisions').get_json()['decisions'],[])

    def test_new_report_stales_a_proposal_and_rollback_prevents_publication(self):
        self.seed_actuals()
        with patch('app.current_day',return_value=date(2026,12,11)),patch('progress_storage.current_day',return_value=date(2026,12,11)):
            self.report();decision=self.client.post('/api/coaching/v1/reviews',json={'feedback':'good recovery'}).get_json()
            self.assertEqual(decision['status'],'adaptation_proposal',decision)
            path=f'/api/coaching/v1/reviews/{decision["decision_id"]}/accept'
            with patch.dict(self.app.config,{'COACHING_LIFECYCLE_ENABLED':False}):
                self.assertEqual(self.client.post(path,json={'expected_revision':1}).status_code,503)
                self.assertEqual(self.report('disabled-report-0001').status_code,503)
                self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-04').status_code,200)
            self.report('newer-report-00001',recovery='mixed')
            self.assertEqual(self.client.post(path,json={'expected_revision':1}).status_code,409)
            self.assertEqual(self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']['revision'],1)

    def test_additive_migration_is_repeatable_and_retains_existing_rows(self):
        with closing(self.connection()) as con:
            before=[tuple(r) for r in con.execute('SELECT * FROM training_plans')]
            migrate_lifecycle(con);migrate_lifecycle(con)
            self.assertEqual([tuple(r) for r in con.execute('SELECT * FROM training_plans')],before)
            self.assertEqual(con.execute('SELECT COUNT(*) FROM coaching_schema_migrations').fetchone()[0],2)

    def test_hold_review_date_is_part_of_idempotency_without_new_actuals_or_provider_calls(self):
        initial=self.propose().get_json();self.assertEqual(self.accept(initial).status_code,200)
        calls=len(self.tasks);results=[]
        for day in (date(2026,12,10),date(2026,12,11)):
            with patch('app.current_day',return_value=day),patch('progress_storage.current_day',return_value=day):
                response=self.client.post('/api/coaching/v1/reviews',json={'feedback':''})
                self.assertEqual(response.status_code,200,response.get_json());results.append(response.get_json())
        self.assertNotEqual(results[0]['decision_id'],results[1]['decision_id'])
        self.assertNotEqual(results[0]['review_effective_from'],results[1]['review_effective_from'])
        self.assertTrue(all(r['action']=='maintain' and not r['changes'] for r in results))
        self.assertEqual(len(self.tasks),calls)

    def test_initial_acceptance_preserves_preferences_and_current_block_start(self):
        prefs={'avoid':['back_squat','deadlift'],'prefer':['hack_squat']}
        with patch('app.current_day',return_value=date(2026,12,1)),patch('progress_storage.current_day',return_value=date(2026,12,1)):
            saved=self.report('initial-preferences-0001',observed_on='2026-12-01',preferences=prefs)
            self.assertEqual(saved.status_code,201,saved.get_json())
            initial=self.propose().get_json();self.assertEqual(self.accept(initial).status_code,200)
            current=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
            self.assertEqual(current['block_effective_from'],'2026-12-02')
            with closing(self.connection()) as con:
                block=json.loads(con.execute('SELECT coaching_json FROM training_plans WHERE id=?',(current['plan_id'],)).fetchone()[0])
            self.assertEqual(block['coaching_metadata']['exercise_preferences'],prefs)

    def test_preferences_survive_beyond_the_performance_report_window(self):
        prefs={'avoid':['back_squat'],'prefer':['hack_squat']}
        with patch('app.current_day',return_value=date(2026,12,1)),patch('progress_storage.current_day',return_value=date(2026,12,1)):
            self.assertEqual(self.report('durable-preferences-001',observed_on='2026-12-01',preferences=prefs).status_code,201)
        with patch('app.current_day',return_value=date(2027,3,1)),patch('progress_storage.current_day',return_value=date(2027,3,1)):
            initial=self.propose(start_date='2027-03-02').get_json()
            response=self.accept(initial);self.assertEqual(response.status_code,200,response.get_json())
            current=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
            with closing(self.connection()) as con:
                block=json.loads(con.execute('SELECT coaching_json FROM training_plans WHERE id=?',(current['plan_id'],)).fetchone()[0])
            self.assertEqual(block['coaching_metadata']['exercise_preferences'],prefs)


if __name__=='__main__':unittest.main()
