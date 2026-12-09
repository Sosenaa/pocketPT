"""Gated roadmap integration with isolated SQLite and deterministic AI fixtures."""
from contextlib import closing
from copy import deepcopy
from datetime import date
import json
import unittest
from unittest.mock import patch
import test_plan_workflows as storage
import training_coach as coach
from coaching.adapters.provider import MockProvider
from coaching.adapters.sqlite_store import migrate,SQLiteCoachingRepository
from coaching.contracts import Owner


def roadmap_fixture(horizon=2, feasibility='supported'):
    return {'feasibility':feasibility,'assessment':'Start from reported tolerance and review comparable performance before increasing work.',
        'questions':[] if feasibility=='supported' else ['Can you clarify the recent training baseline and the intended goal?'],
        'assumptions':['Working loads remain unknown until actual results are recorded.'],
        'phases':[{'id':'establish','purpose':'Establish manageable repeatable training and review measured performance.',
            'entry_criteria':['Confirm available days and suitable equipment.'],
            'exit_criteria':['Review recorded results, technique and recovery before any progression.'],
            'milestones':['Record comparable working sets and recovery across the review period.'],
            'horizon_weeks':horizon,'horizon_reason':'A short measurement period allows review of the uncertain baseline.'},
            {'id':'develop','purpose':'Continue development using actual response and stable useful exercises.',
             'entry_criteria':['Review baseline results before changing workload.'],
             'exit_criteria':['Reassess performance and recovery before another phase.'],
             'milestones':['Compare performance on unchanged exercise variants.'],
             'horizon_weeks':3,'horizon_reason':'This future phase remains provisional until the initial review.'}]}


class RoadmapTests(unittest.TestCase):
    connection=storage.PlanWorkflowTests.connection
    tearDown=storage.PlanWorkflowTests.tearDown
    client_for=storage.PlanWorkflowTests.client_for

    def setUp(self):
        storage.PlanWorkflowTests.setUp(self)
        self.patches.enter_context(patch.dict(self.app.config,{'COACHING_V2_ENABLED':True},clear=False))
        with closing(self.connection()) as con: migrate(con)
        self.profile={**coach.default_profile(storage.PROFILE),'primary_goal':'hypertrophy','experience':'intermediate',
            'available_days':['Tuesday','Friday'],'session_minutes':45,'baseline':'Regular lifting twice weekly, no known limitations.'}
        coach.save_profile(1,self.profile)
        self.tasks=[]; self.horizon=2; self.feasibility='supported'; self.invalid=False
        self.phase_update='develop'; self.reenter=False
        self.provider=MockProvider(self.respond)
        self.patches.enter_context(patch.dict(self.app.config,{'COACHING_V2_PROVIDER_FACTORY':lambda:self.provider},clear=False))

    def respond(self,task):
        self.tasks.append(task.name)
        if task.name=='coaching_roadmap_v1':
            if self.reenter:
                self.reenter=False
                duplicate=self.propose()
                self.assertEqual(duplicate.status_code,200)
                self.assertEqual(duplicate.get_json()['status'],'pending')
            result=roadmap_fixture(self.horizon,self.feasibility)
            if self.invalid: result['phases'][0]['horizon_weeks']=0
            return result
        if task.name=='hypertrophy_prescription_v1':
            with closing(self.connection()) as con:
                latest=con.execute('SELECT id,state FROM coaching_requests ORDER BY id DESC LIMIT 1').fetchone()
                self.assertEqual(latest['state'],'roadmap_validated')
                self.assertIsNotNone(con.execute('SELECT id FROM coaching_roadmaps WHERE request_id=? AND status="validated"',(latest['id'],)).fetchone())
            from coaching_fixture_data import prescription_fixture
            return prescription_fixture(task.payload)
        if task.name=='coaching_block_review_v1':
            self.assertEqual(len(task.payload['block']['weeks']),self.horizon)
            self.assertIn('phases',task.payload['roadmap'])
            return {'decision':'approve','assessment':'Offline fixture reviews the integration contract, not professional efficacy.','issues':[]}
        if task.name=='coaching_strategy_review_v1':
            return {'decision':'revise_future_phases','assessment':'Allow a further review of recovery before developing the provisional phase.',
                'questions':[],'changes':[{'phase_id':self.phase_update,'purpose':'Develop training after reviewing the reported recovery disruption.',
                    'horizon_weeks':2,'reason':'The reported recovery change warrants an earlier review, without changing current work.'}]}
        raise AssertionError(task.name)

    def propose(self,key='roadmap-request-0001',**changes):
        payload={'discipline_id':'hypertrophy','goal':{'objective':'build_muscle'},'request_key':key,'start_date':'2026-12-02'}
        return self.client.post('/api/coaching/v1/roadmap-proposals',json={**payload,**changes})

    def accept(self,result,revision=0,client=None):
        return (client or self.client).post(f'/api/coaching/v1/proposals/{result["roadmap_id"]}/accept',json={'expected_revision':revision})

    def test_roadmap_is_saved_before_block_then_accept_read_log_and_hold(self):
        before=self.client.get('/api/getTrainingPlan?date=2026-12-01').get_json()
        response=self.propose(); self.assertEqual(response.status_code,201,response.get_json()); result=response.get_json()
        self.assertEqual(self.tasks,['coaching_roadmap_v1','hypertrophy_prescription_v1','coaching_block_review_v1'])
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-01').get_json(),before)
        self.assertEqual(self.accept(result,client=self.client_for(2)).status_code,404)
        accepted=self.accept(result); self.assertEqual(accepted.status_code,200,accepted.get_json())
        self.assertEqual(self.accept(result).get_json(),accepted.get_json())
        current=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
        self.assertIsNone(current['goal']['target_date']); self.assertTrue(current['roadmap']['future_phases_provisional'])
        plan=self.client.get('/api/getTrainingPlan?date=2026-12-04').get_json()
        self.assertEqual(plan['coaching']['horizon_weeks'],2)
        self.assertFalse(plan['coaching']['review_due'])
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-16').get_json()['workouts'],[])
        # A later clock permits actual logging, never a future completion.
        workout=next(w for w in plan['workouts'] if w['day_name']=='Friday'); exercise=workout['exercises'][0]
        rows=[{'id':str(i),'weight':20,'reps':8,'seconds':None,'completed':True}
              for i in range(len(exercise['prescription']['targets']))]
        with patch('progress_storage.current_day',return_value=date(2026,12,4)),patch('app.current_day',return_value=date(2026,12,4)):
            logged=self.client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}',json={'date':'2026-12-04','expected_revision':0,'sets':rows})
            self.assertEqual(logged.status_code,200,logged.get_json())
            tasks=len(self.tasks)
            reviewed=self.client.post('/api/coaching/v1/reviews',json={'feedback':'no logs'})
            self.assertEqual(reviewed.status_code,200,reviewed.get_json())
            self.assertEqual(reviewed.get_json()['status'],'hold'); self.assertEqual(len(self.tasks),tasks)
        # Today's original plan and dated logging remain untouched by new activation.
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-01').get_json(),before)

    def test_distinct_horizons_and_uncertain_goal_do_not_invent_finish_date(self):
        for horizon in (1,3,6):
            with self.subTest(horizon=horizon):
                self.horizon=horizon
                result=self.propose(f'horizon-request-{horizon:04d}')
                self.assertEqual(result.status_code,201,result.get_json())
                self.assertEqual(len(result.get_json()['block']['weeks']),horizon)
                self.assertNotIn('completion_date',result.get_json()['roadmap'])
        self.feasibility='infeasible'; self.tasks.clear()
        response=self.propose('uncertain-request-0001')
        self.assertEqual(response.get_json()['status'],'needs_information')
        self.assertEqual(self.tasks,['coaching_roadmap_v1'])

    def test_invalid_roadmap_stops_before_prescription_and_failed_key_does_not_retry(self):
        self.invalid=True
        response=self.propose(); self.assertEqual(response.status_code,422,response.get_json())
        self.assertEqual(self.tasks,['coaching_roadmap_v1'])
        self.assertEqual(self.propose().get_json()['status'],'failed')
        self.assertEqual(self.tasks,['coaching_roadmap_v1'])
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM coaching_roadmaps').fetchone()[0],0)

    def test_duplicate_pending_completed_conflicting_and_stale_proposals(self):
        first=self.propose().get_json(); count=len(self.tasks)
        self.assertEqual(self.propose().get_json(),first); self.assertEqual(len(self.tasks),count)
        self.assertEqual(self.propose(goal={'objective':'build_muscle','parameters':{'focus':'Chest'}}).status_code,409)
        with closing(self.connection()) as con,con:
            con.execute("UPDATE user_details SET weight=weight+1 WHERE user_id=1")
        self.assertEqual(self.accept(first).status_code,409)
        self.assertIsNone(self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current'])

    def test_additive_migration_rollback_gate_and_owner_scoped_history(self):
        with closing(self.connection()) as con:
            old=[tuple(r) for r in con.execute('SELECT * FROM training_plans')]
            migrate(con); migrate(con)
            self.assertEqual([tuple(r) for r in con.execute('SELECT * FROM training_plans')],old)
        result=self.propose().get_json(); self.accept(result)
        repo=SQLiteCoachingRepository(self.connection)
        self.assertIsNone(repo.current(Owner(2)))
        with closing(self.connection()) as con:
            before=[tuple(r) for r in con.execute('SELECT * FROM training_plans')]
        with patch.dict(self.app.config,{'COACHING_V2_ENABLED':False}):
            self.assertEqual(self.propose().status_code,503)
            # Compatibility reader remains available when new creation is rolled back.
            response=self.client.get('/api/getTrainingPlan?date=2026-12-04')
            self.assertEqual(response.status_code,200)
            self.assertIsNotNone(self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current'])
        with closing(self.connection()) as con:
            self.assertEqual([tuple(r) for r in con.execute('SELECT * FROM training_plans')],before)

    def test_default_gate_prevents_provider_and_schema_access(self):
        with patch.dict(self.app.config,{'COACHING_V2_ENABLED':False}),patch('database.get_db_connection',side_effect=AssertionError('Must not open DB')):
            self.assertEqual(self.propose().status_code,503)
        self.assertEqual(self.tasks,[])
        self.assertEqual(self.app.test_client().get('/api/coaching/v1/roadmaps/current').status_code,401)

    def test_uninterpreted_restriction_stops_before_roadmap_without_ai(self):
        coach.save_profile(1,{**self.profile,'limitations':'Physio advised avoiding overhead pressing.'})
        response=self.propose()
        self.assertEqual(response.status_code,200,response.get_json())
        self.assertEqual(response.get_json()['status'],'needs_information')
        self.assertEqual(self.tasks,[])
        self.assertIsNone(self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current'])

    def test_reported_symptom_review_preserves_active_plan_without_provider(self):
        result=self.propose().get_json();self.accept(result)
        original=self.client.get('/api/getTrainingPlan?date=2026-12-04').get_json()
        current=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
        calls=len(self.tasks)
        response=self.client.post('/api/coaching/v1/reviews',json={'feedback':'My knee hurts under load.'})
        self.assertEqual(response.status_code,200,response.get_json())
        self.assertEqual(response.get_json()['status'],'needs_information')
        self.assertTrue(response.get_json()['questions'])
        self.assertEqual(len(self.tasks),calls)
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-04').get_json(),original)
        self.assertEqual(self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current'],current)

    def test_legacy_review_of_new_plan_holds_or_redirects_without_unscoped_generation(self):
        result=self.propose().get_json(); self.accept(result); calls=len(self.tasks)
        with patch('app.OpenAI',side_effect=AssertionError('No old-engine call')):
            held=self.client.post('/api/trainingCoach/review',json={'feedback':'no logs'})
            self.assertEqual(held.status_code,200,held.get_json())
            self.assertEqual(held.get_json()['programme']['decision'],'keep')
            concern=self.client.post('/api/trainingCoach/review',json={'feedback':'Poor recovery; please reconsider the strategy.'})
            self.assertEqual(concern.status_code,409)
            self.assertEqual(concern.get_json()['code'],'roadmap_review_required')
        self.assertEqual(len(self.tasks),calls)

    def test_inflight_duplicate_has_no_second_provider_request(self):
        self.reenter=True
        result=self.propose()
        self.assertEqual(result.status_code,201,result.get_json())
        self.assertEqual(self.tasks.count('coaching_roadmap_v1'),1)

    def test_future_phase_revision_is_reviewed_accepted_and_history_preserved(self):
        result=self.propose().get_json(); self.accept(result)
        before=self.client.get('/api/getTrainingPlan?date=2026-12-04').get_json()
        response=self.client.post('/api/coaching/v1/reviews',json={'feedback':'Poor recovery from a temporary work disruption; no pain or illness.'})
        self.assertEqual(response.status_code,200,response.get_json()); decision=response.get_json()
        self.assertEqual(decision['status'],'revision_proposal')
        current=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
        self.assertEqual(current['roadmap']['phases'][1]['horizon_weeks'],3)
        path=f'/api/coaching/v1/reviews/{decision["decision_id"]}/accept'
        self.assertEqual(self.client_for(2).post(path,json={'expected_revision':1}).status_code,404)
        applied=self.client.post(path,json={'expected_revision':1}); self.assertEqual(applied.status_code,200,applied.get_json())
        self.assertEqual(self.client.post(path,json={'expected_revision':1}).get_json(),applied.get_json())
        after=self.client.get('/api/coaching/v1/roadmaps/current').get_json()['current']
        self.assertEqual(after['revision'],2); self.assertEqual(after['roadmap']['phases'][1]['horizon_weeks'],2)
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-04').get_json(),before)
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM coaching_roadmap_revisions').fetchone()[0],2)
        self.phase_update='establish'
        rejected=self.client.post('/api/coaching/v1/reviews',json={'feedback':'Poor recovery; reconsider my current phase.'})
        self.assertEqual(rejected.status_code,422,rejected.get_json())

    def test_failed_provider_retains_old_plan_and_requires_explicit_new_key(self):
        before=self.client.get('/api/getTrainingPlan?date=2026-12-01').get_json()
        def fail(task): raise RuntimeError('simulated provider outage')
        with patch.dict(self.app.config,{'COACHING_V2_PROVIDER_FACTORY':lambda:MockProvider(fail)}):
            self.assertEqual(self.propose().status_code,502)
        self.assertEqual(self.propose().get_json()['status'],'failed')
        self.assertEqual(self.tasks,[])
        self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-01').get_json(),before)

    def test_review_cannot_overwrite_a_concurrent_strategy_revision(self):
        result=self.propose().get_json(); self.accept(result)
        def respond(task):
            answer=self.respond(task)
            if task.name=='coaching_strategy_review_v1':
                with closing(self.connection()) as con,con:
                    con.execute('UPDATE coaching_roadmaps SET revision=revision+1 WHERE status="active"')
            return answer
        with patch.dict(self.app.config,{'COACHING_V2_PROVIDER_FACTORY':lambda:MockProvider(respond)}):
            reviewed=self.client.post('/api/coaching/v1/reviews',json={'feedback':'Poor recovery; reconsider future training.'})
        self.assertEqual(reviewed.status_code,409,reviewed.get_json())
        with closing(self.connection()) as con:
            self.assertEqual(con.execute('SELECT COUNT(*) FROM coaching_decisions').fetchone()[0],0)

    def test_rollback_with_new_actuals_preserves_snapshot_and_row_identity(self):
        result=self.propose().get_json(); self.accept(result)
        plan=self.client.get('/api/getTrainingPlan?date=2026-12-04').get_json()
        exercise=next(w for w in plan['workouts'] if w['day_name']=='Friday')['exercises'][0]
        rows=[{'id':str(i),'weight':15,'reps':8,'seconds':None,'completed':True} for i in range(len(exercise['prescription']['targets']))]
        with patch('progress_storage.current_day',return_value=date(2026,12,4)):
            logged=self.client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}',json={'date':'2026-12-04','expected_revision':0,'sets':rows})
            self.assertEqual(logged.status_code,200,logged.get_json())
        with closing(self.connection()) as con:
            snapshots=[tuple(r) for r in con.execute('SELECT * FROM exercise_completions')]
            exercise_rows=[tuple(r) for r in con.execute('SELECT * FROM exercises')]
            migrate(con)
        with patch.dict(self.app.config,{'COACHING_V2_ENABLED':False}):
            self.assertEqual(self.propose().status_code,503)
            self.assertEqual(self.client.get('/api/getTrainingPlan?date=2026-12-04').status_code,200)
        with closing(self.connection()) as con:
            self.assertEqual([tuple(r) for r in con.execute('SELECT * FROM exercise_completions')],snapshots)
            self.assertEqual([tuple(r) for r in con.execute('SELECT * FROM exercises')],exercise_rows)

    def test_invalid_prescription_is_repaired_within_unchanged_caps_and_bounded_calls(self):
        attempts=[]
        def respond(task):
            result=self.respond(task)
            if task.name=='hypertrophy_prescription_v1':
                attempts.append(deepcopy(task.payload['budget']))
                if len(attempts)==1:
                    exercise=next(e for s in result['workouts'].values() for e in s['exercises'])
                    exercise['sets'][0]['repeat']=30
                else:
                    self.assertTrue(task.payload['corrections_required'])
            return result
        with patch.dict(self.app.config,{'COACHING_V2_PROVIDER_FACTORY':lambda:MockProvider(respond)}):
            response=self.propose()
        self.assertEqual(response.status_code,201,response.get_json())
        self.assertEqual(len(attempts),2); self.assertEqual(attempts[0],attempts[1])
        self.assertEqual(self.tasks.count('coaching_block_review_v1'),1)

    def test_repeated_invalid_prescription_never_reaches_approval_or_activation(self):
        def respond(task):
            result=self.respond(task)
            if task.name=='hypertrophy_prescription_v1':
                exercise=next(e for s in result['workouts'].values() for e in s['exercises'])
                exercise['sets'][0]['load_kg']=999
            return result
        with patch.dict(self.app.config,{'COACHING_V2_PROVIDER_FACTORY':lambda:MockProvider(respond)}):
            response=self.propose()
        self.assertEqual(response.status_code,422,response.get_json())
        self.assertEqual(self.tasks.count('hypertrophy_prescription_v1'),3)
        self.assertNotIn('coaching_block_review_v1',self.tasks)
        with closing(self.connection()) as con:
            self.assertIsNone(con.execute('SELECT id FROM coaching_roadmaps WHERE status="active"').fetchone())


if __name__=='__main__': unittest.main()
