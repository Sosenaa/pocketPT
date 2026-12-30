"""Provider-free normal-entry regressions against copies of the sealed P01 fixtures."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing, contextmanager
from contextvars import copy_context
from copy import deepcopy
from datetime import date
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from coaching.contracts import CoachingError
from coaching.private_alpha import cohort, normal
from coaching.private_alpha.generation import Generation, compact_continuation
from coaching.private_alpha.service import Service
from coaching.private_alpha.shared_store import SharedDatabaseStore
from training_diary import set_exercise_sets


STAGE = Path(__file__).resolve().parents[1] / '.training-evaluation/stage12_30athlete_20261219'
REVIEW = STAGE / 'pilot/independent_review'
CORRECTION = STAGE / 'corrections/p01_incomplete_continuation'
SETTINGS = {
    'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED': '1',
    'POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED': '1',
    'POCKETPT_HYPERTROPHY_SHARED_APPROVAL': '1',
    'POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO),
}


class ContinuationProjectionTest(unittest.TestCase):
    def test_continuation_brief_keeps_materialised_loads_authoritative(self):
        from coaching.private_alpha.generation import CONTINUATION_INSTRUCTIONS
        self.assertIn(
            'Working loads are materialised deterministically from recorded evidence after your response. '
            'Do not imply that the current starting load has changed. Discuss future progression conditionally, '
            'leaving exercise-specific load recommendations to weekly progression guidance.',
            CONTINUATION_INSTRUCTIONS)

    def test_historical_set_count_preserved_only_when_unrecoverable(self):
        history={'date':'2027-01-03','workout_id':1,'exercise_id':2,'planned_sets':'3'}
        typed={'typed_prescription':{'schema':'resistance.sets','sets':[
            {'repeat':1,'set_type':'warmup'},{'repeat':2,'set_type':'working'}]}}
        athlete={'profile':{},'previous_programme':{
            'coaching_metadata':{'effective_from':'2027-01-04'},'weeks':[]},
            'recent_results':[history.copy(),{**history,'planned_sets':'4'},
                              {**history,'prescription':typed},
                              {**history,'prescription':typed,'planned_sets':'4'}]}

        compact_continuation(athlete, ())

        first,second,recoverable,mismatch=athlete['recent_results']
        field='unclassified_historical_set_count'
        self.assertEqual(first,{**second,field:'3'})
        self.assertEqual(second[field],'4')
        self.assertNotIn(field,recoverable)
        self.assertEqual(mismatch[field],'4')
        for result in athlete['recent_results']:
            self.assertNotIn('planned_sets',result)
            self.assertNotIn('planned_working_sets',result)

    def prescription(self,key,rir=3):
        return {'kind':'resistance','exercise_key':key,'name':key.replace('_',' ').title(),
            'measurement_unit':'kg_per_hand','targets':[
                {'set_type':'warmup','repeat':1,'reps_min':5,'reps_max':5,'rest_seconds':60,'rir':5},
                {'set_type':'working','repeat':3,'reps_min':8,'reps_max':12,'rest_seconds':120,'rir':rir}]}

    def test_verified_results_expose_accepted_prescription_ref(self):
        squat=self.prescription('goblet_squat')
        row=self.prescription('dumbbell_row')
        split=self.prescription('split_squat')
        first={'date':'2027-01-04','workout_id':10,'exercise_id':101,'is_complete':True,
               'sets':[{'completed':True,'set_type':'working','reps':8,'weight':20.0,'rir':3.0}]}
        second={**deepcopy(first),'exercise_id':102,'prescription':deepcopy(row)}
        original=deepcopy((first,second))
        athlete={'profile':{},'previous_programme':{
            'coaching_metadata':{'effective_from':'2027-01-04'},
            'weeks':[{'week':1,'workouts':[
                {'day_name':'Monday','exercises':[squat,row]},
                {'day_name':'Wednesday','exercises':[split]}]}]},
            'recent_results':[first,second]}
        dated=[{'id':10,'date':'2027-01-04','exercise_ids':[101,102]},
               {'id':11,'date':'2027-01-06','exercise_ids':[201]}]

        compact_continuation(athlete,dated)

        results=athlete['recent_results']
        self.assertEqual([(r['slot'],r['prescription_ref']) for r in results],[(1,'p1'),(2,'p2')])
        self.assertEqual(set(athlete['exercise_prescriptions']),{'p1','p2','p3'})
        for result,observation in zip(results,original):
            for field in ('date','workout_id','exercise_id','is_complete','sets'):
                self.assertEqual(result[field],observation[field])

    def test_historical_override_is_preserved_and_unverified_result_stays_unlinked(self):
        accepted=self.prescription('split_squat')
        override=self.prescription('split_squat',rir=2)
        recorded={'date':'2027-01-06','workout_id':11,'exercise_id':201,'is_complete':True,
                  'sets':[{'completed':True,'set_type':'working','reps':10,'weight':20.0,'rir':2.0}],
                  'prescription':deepcopy(override)}
        unverified={'date':'2026-12-30','workout_id':99,'exercise_id':999,'is_complete':True,
                    'sets':[{'completed':True,'set_type':'working','reps':5,'weight':20.0}]}
        original=deepcopy((recorded,unverified))
        athlete={'profile':{},'previous_programme':{
            'coaching_metadata':{'effective_from':'2027-01-04'},
            'weeks':[{'week':1,'workouts':[{'day_name':'Wednesday','exercises':[accepted]}]}]},
            'recent_results':[recorded,unverified]}

        compact_continuation(athlete,[{'id':11,'date':'2027-01-06','exercise_ids':[201]}])

        linked,unmatched=athlete['recent_results']
        self.assertEqual((linked['slot'],linked['prescription_ref']),(1,'p2'))
        self.assertEqual(set(athlete['exercise_prescriptions']),{'p1','p2'})
        self.assertEqual(athlete['exercise_prescriptions']['p1']['targets'][1]['rir'],3)
        self.assertEqual(athlete['exercise_prescriptions']['p2']['targets'][1]['rir'],2)
        self.assertNotIn('slot',unmatched)
        self.assertNotIn('prescription_ref',unmatched)
        for result,observation in zip((linked,unmatched),original):
            for field in ('date','workout_id','exercise_id','is_complete','sets'):
                self.assertEqual(result[field],observation[field])


@unittest.skipUnless((REVIEW / 'probe_lifecycle.py').is_file(), 'Local sealed P01 fixtures are required')
class P01ContinuationTest(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        with patch.object(sys, 'path', [str(REVIEW), *sys.path]):
            import probe_lifecycle
        self.probe = probe_lifecycle
        CORRECTION.mkdir(parents=True, exist_ok=True)
        scratch = self.stack.enter_context(TemporaryDirectory(prefix='p01-regression-', dir=CORRECTION))
        self.stack.enter_context(patch.object(self.probe, 'TemporaryDirectory',
            side_effect=lambda **kw: TemporaryDirectory(prefix=kw['prefix'], dir=scratch)))
        self.stack.enter_context(patch.dict(os.environ, SETTINGS))
        for target in ('coaching.private_alpha.generation.LiveProvider.send',
                       'openai.resources.responses.Responses.create'):
            guard = self.stack.enter_context(patch(target, side_effect=AssertionError('Forbidden provider call')))
            self.addCleanup(lambda guard=guard: self.assertEqual(guard.call_count, 0))

    @contextmanager
    def fixture(self, aid='A01', end='2027-03-28', block=3, today='2027-03-29'):
        with self.probe.fixture(aid, end, block) as service, self.probe.clock(today):
            yield service

    def never_grant(self):
        guard = self.stack.enter_context(patch.object(Generation, '_grant',
            side_effect=AssertionError('Forbidden spending grant')))
        self.addCleanup(lambda: self.assertEqual(guard.call_count, 0))

    def defer_worker(self):
        return self.stack.enter_context(patch.object(Generation, '_launch', autospec=True,
            side_effect=lambda engine, identity: engine.job(identity)))

    def assert_unused_budget(self, service, jobs=0):
        counts = self.probe.evidence_counts(service)
        self.assertEqual([counts[k] for k in ('alpha_generation_jobs','alpha_generation_approvals',
                         'alpha_generation_requests')], [jobs, 0, 0])

    def snapshot(self, service):
        with closing(service.store.connect()) as con:
            return {table: [tuple(r) for r in con.execute(f'SELECT * FROM {table} ORDER BY rowid')]
                    for table in ('training_plans','workouts','exercises','exercise_completions',
                                  'exercise_logs','completed_workouts','coaching_review_reports')}

    def run_worker(self, service, job):
        engine = Generation(service, enabled=True, cohort_budget=True)
        engine.run(job['id'])
        return engine.job(job['id'])

    def test_a01_pre_dispatch_and_concurrent_duplicate_keep_gap_visible(self):
        self.never_grant()
        launch = self.defer_worker()
        with self.fixture() as service:
            before = self.snapshot(service)
            with ThreadPoolExecutor(max_workers=2) as pool:
                calls = [pool.submit(copy_context().run,normal.begin_training,1) for _ in range(2)]
                first, duplicate = [call.result(timeout=10) for call in calls]
            self.assertEqual(first['status'], 'queued')
            self.assertEqual((first['max_requests'], first['max_total_nano'], first['model'], first['reasoning']),
                             (0, 0, None, None))
            self.assertEqual(first['id'], duplicate['id'])
            self.assertEqual(launch.call_count, 1)
            self.assert_unused_budget(service, jobs=1)
            with closing(service.store.connect()) as con:
                data = json.loads(con.execute('SELECT input_json FROM alpha_generation_jobs').fetchone()[0])
            self.assertEqual(data['continuation']['reason_code'], 'later_comparable_evidence')
            self.assertFalse(data['continuation']['history_complete'])
            self.assertFalse(data['continuation']['progression_allowed'])
            self.assertEqual(data['continuation']['last_gap']['date'], '2027-03-08')
            self.assertEqual(len(data['continuation']['sessions']), 6)
            review = service.manual_review()
            self.assertTrue(review['incomplete_performance_evidence'])
            self.assertFalse(review['automatic_progression'])
            self.assertEqual(sum(w['status']=='recorded_partial' for w in review['workout_evidence']), 1)
            self.assertEqual(before, self.snapshot(service))
            with self.assertRaisesRegex(CoachingError, 'Incomplete performance'):
                service.propose_adjustment({'kind':'progress','reason':'More recent exercise rows are complete.',
                                            'proposed_change':'Increase the training demand.'})

    def test_a02_repeated_gaps_hold_and_explicit_skips_differ_from_unlogged_work(self):
        self.never_grant()
        with self.fixture('A02','2027-01-31',1,'2027-02-01') as service:
            before = self.snapshot(service)
            history = service.manual_review()['workout_evidence']
            unknowns = [r for r in history if r['status']=='unknown']
            self.assertEqual(len(unknowns), 2)
            self.assertTrue(any(r['status']=='recorded_partial' for r in history))
            with self.assertRaisesRegex(ValueError, 'continuation_unknown'):
                normal.begin_training(1)
            self.assertEqual(before, self.snapshot(service))
            workout = next(w for w in service.plan()['workouts'] if w['id']==unknowns[-1]['workout_id'])
            for e in workout['exercises']:
                payload={'date':workout['date'],'expected_revision':0,'skipped':True,
                         'sets':[{'id':f'set-{i}','completed':False}
                                 for i in range(1,len(e['prescription']['targets'])+1)]}
                set_exercise_sets(1,e['exercise_id'],payload)
            review = service.manual_review()
            statuses = {w['workout_id']:w['status'] for w in review['workout_evidence']}
            self.assertEqual(statuses[workout['id']], 'confirmed_skipped')
            self.assertEqual(statuses[unknowns[0]['workout_id']], 'unknown')
            rows = [r for r in review['logs'] if r['workout_id']==workout['id']]
            self.assertTrue(all(r['skipped'] and not r['is_complete'] for r in rows))
            self.assertTrue(all(not s['completed'] and s['weight'] is s['reps'] is s['rir'] is None
                                for r in rows for s in r['sets']))
            self.assertEqual(before['completed_workouts'], self.snapshot(service)['completed_workouts'])
            with self.assertRaisesRegex(ValueError, 'continuation_confirmed_skipped'):
                normal.begin_training(1)
            self.assert_unused_budget(service)

    def test_a01_recovery_unknown_or_stale_holds(self):
        self.never_grant()
        with self.fixture() as service:
            service.save_observation({'schema_version':1,'observed_on':'2027-03-29'},'p01-current-unknown')
            with self.assertRaisesRegex(ValueError,'continuation_recovery_unconfirmed'):
                normal.begin_training(1)
            self.assert_unused_budget(service)
        with self.fixture(today='2027-04-08') as service:
            with self.assertRaisesRegex(ValueError,'continuation_recovery_unconfirmed'):
                normal.begin_training(1)
            self.assert_unused_budget(service)

    def test_recent_missing_work_holds(self):
        self.never_grant()
        with self.fixture() as service, closing(service.store.connect()) as con:
            with con:
                con.execute("DELETE FROM exercise_completions WHERE entry_date='2027-03-26'")
            with self.assertRaisesRegex(ValueError,'continuation_unknown'):
                normal.begin_training(1)
            self.assert_unused_budget(service)

    def test_changed_unit_and_declining_sets_hold_separately(self):
        self.never_grant()
        for edit, reason in [('unit','continuation_incomparable'),('reps','continuation_performance_declined')]:
            with self.subTest(edit=edit), self.fixture() as service, closing(service.store.connect()) as con:
                row=con.execute("SELECT rowid,snapshot_json FROM exercise_completions WHERE entry_date='2027-03-26' ORDER BY exercise_id LIMIT 1").fetchone()
                log=json.loads(row['snapshot_json'])
                if edit=='unit':
                    log['measurement_unit']='kg_total'
                else:
                    next(s for s in log['sets'] if s['set_type']=='working')['reps']=1
                with con:
                    con.execute('UPDATE exercise_completions SET snapshot_json=? WHERE rowid=?',
                                (json.dumps(log),row['rowid']))
                with self.assertRaisesRegex(ValueError,reason):
                    normal.begin_training(1)
                self.assert_unused_budget(service)

    def test_old_concern_survives_unknown_and_unrelated_benign_for_normal_route(self):
        self.never_grant()
        for concern in ({'limitations':{'status':'active','avoid_exercises':[]}},
                        {'recovery':'poor'}, {'technique':'unsure'}):
            with self.subTest(concern=concern), self.fixture() as service:
                base={'schema_version':1,'observed_on':'2027-03-28'}
                service.save_observation({**base,**concern},'p01-active-concern')
                service.save_observation(base,'p01-unknown-update')
                with self.assertRaisesRegex(ValueError,'continuation_unresolved_concern'):
                    normal.begin_training(1)
                service.save_observation({**base,'recovery':'good','technique':'confident','difficulty':'manageable',
                    'energy':'good','limitations':{'status':'none','avoid_exercises':[]}},'p01-benign-update')
                self.assertEqual(service.manual_review()['action'],'manual_review_required')
                with self.assertRaisesRegex(ValueError,'continuation_unresolved_concern'):
                    normal.begin_training(1)
                self.assert_unused_budget(service)

    def test_p_f02_complete_performance_does_not_clear_a_reported_concern(self):
        with self.fixture(end='2027-03-07',today='2027-03-07') as service:
            proposal={'kind':'progress','reason':'Synthetic complete performance control.',
                      'proposed_change':'Request a manual assessment with no applied change.'}
            service.save_observation({'schema_version':1,'observed_on':'2027-03-06','recovery':'poor',
                'limitations':{'status':'active','avoid_exercises':['bodyweight_squat']}},'pf02-original-report')
            for key, fields in [('pf02-unknown-report',{}),('pf02-unrelated-benign',{'recovery':'good',
                    'technique':'confident','limitations':{'status':'none','avoid_exercises':[]}})]:
                service.save_observation({'schema_version':1,'observed_on':'2027-03-07',**fields},key)
                review=service.manual_review()
                self.assertFalse(review['incomplete_performance_evidence'])
                self.assertEqual(review['action'],'manual_review_required')
                with self.assertRaisesRegex(CoachingError,'unresolved concerns'):
                    service.propose_adjustment(proposal)
            self.assert_unused_budget(service)

    def test_p_f02_only_explicit_covered_resolutions_restore_exact_repeat(self):
        self.never_grant()
        self.defer_worker()
        with self.fixture() as service:
            day={'schema_version':1,'observed_on':'2027-03-29'}
            concern=service.save_observation({**day,'recovery':'poor','limitations':{'status':'unknown',
                'avoid_exercises':['bodyweight_squat']}},'pf02-recovery-restriction')['id']
            other=service.save_observation({**day,'technique':'unsure'},'pf02-separate-technique')['id']
            partial=service.save_observation({**day,'recovery':'good'},'pf02-partial-evidence')['id']
            evidence=service.save_observation({**day,'recovery':'good','technique':'confident','energy':'good',
                'difficulty':'hard','limitations':{'status':'none','avoid_exercises':[]}},'pf02-complete-evidence')['id']
            before=self.snapshot(service)
            prior_revision=service.status()['state']['revision']
            resolution={'confirm_resolution':True,'evidence_report_id':evidence,
                        'review_reference':'Synthetic individual review of the named concern.'}
            for invalid in ({**resolution,'evidence_report_id':partial}, {**resolution,'confirm_resolution':False},
                            {**resolution,'evidence_report_id':concern}, {**resolution,'actor_user_id':2}):
                with self.assertRaises(CoachingError):
                    service.resolve_concern(concern,invalid)
            self.assertEqual(service.status()['state']['revision'],prior_revision)
            receipt=service.resolve_concern(concern,resolution)
            self.assertEqual(receipt,service.resolve_concern(concern,resolution))
            with self.assertRaisesRegex(CoachingError,'already has a recorded resolution'):
                service.resolve_concern(concern,{**resolution,'review_reference':'A different synthetic review reference.'})
            self.assertEqual(receipt['fields'],['recovery','limitations'])
            self.assertEqual((receipt['report_id'],receipt['evidence_report_id'],receipt['actor_user_id']),(concern,evidence,1))
            self.assertFalse(receipt['medical_certification'])
            review=service.manual_review()
            self.assertEqual([item['report_id'] for item in review['unresolved_concerns']],[other])
            events=[event for event in review['decision_history'] if event['kind']=='reported_concern_resolved']
            self.assertEqual([json.loads(event['body_json']) for event in events],[receipt])
            self.assertEqual(service.status()['state']['revision'],prior_revision+1)
            with self.assertRaisesRegex(ValueError,'continuation_unresolved_concern'):
                normal.begin_training(1)
            self.assert_unused_budget(service)
            service.resolve_concern(other,resolution)
            review=service.manual_review()
            self.assertEqual(review['action'],'hold')
            self.assertTrue(review['incomplete_performance_evidence'])
            self.assertFalse(review['automatic_progression'])
            job=self.run_worker(service,normal.begin_training(1))
            self.assertEqual(job['status'],'awaiting_review')
            self.assertFalse(job['result']['continuation']['progression_allowed'])
            self.assertEqual(before,self.snapshot(service))
            self.assert_unused_budget(service,jobs=1)

    def test_p_f02_superseded_evidence_reopens_concern_and_retains_receipts(self):
        from coaching.resistance.assessment import validate_report

        self.never_grant()
        with self.fixture() as service:
            day={'schema_version':1,'observed_on':'2027-03-29'}
            concern=service.save_observation({**day,'recovery':'poor'},'pf02-superseded-original')['id']
            stale=service.save_observation({**day,'observed_on':'2027-03-28','recovery':'good'},
                                           'pf02-backdated-evidence')['id']
            evidence=service.save_observation({**day,'recovery':'good'},'pf02-superseded-evidence')['id']
            body={'confirm_resolution':True,'evidence_report_id':evidence,
                  'review_reference':'Synthetic review of the original concern.'}
            revision=service.status()['state']['revision']
            with self.assertRaises(CoachingError):
                service.resolve_concern(concern,{**body,'evidence_report_id':stale})
            self.assertEqual(service.status()['state']['revision'],revision)
            with ThreadPoolExecutor(max_workers=2) as pool:
                calls=[pool.submit(copy_context().run,service.resolve_concern,concern,body) for _ in range(2)]
                first,duplicate=[call.result(timeout=10) for call in calls]
            self.assertEqual(first,duplicate)
            self.assertEqual(service.status()['state']['revision'],revision+1)

            corrected=validate_report({**day,'recovery':'unknown'},date.fromisoformat(day['observed_on']))
            service.repo.save_report(service.owner,'pf02-corrected-evidence',corrected,supersedes=evidence)
            self.assertEqual([r['report_id'] for r in service.manual_review()['unresolved_concerns']],[concern])
            with self.assertRaisesRegex(CoachingError,'superseded'):
                service.resolve_concern(concern,body)
            self.assertEqual(service.status()['state']['revision'],revision+1)
            with self.assertRaisesRegex(ValueError,'continuation_unresolved_concern'):
                normal.begin_training(1)

            later=service.save_observation({**day,'recovery':'good'},'pf02-new-reviewed-evidence')['id']
            self.assertEqual([r['report_id'] for r in service.manual_review()['unresolved_concerns']],[concern])
            second=service.resolve_concern(concern,{**body,'evidence_report_id':later})
            review=service.manual_review()
            self.assertEqual(review['unresolved_concerns'],[])
            receipts=[json.loads(row['body_json']) for row in review['decision_history']
                      if row['kind']=='reported_concern_resolved']
            self.assertEqual(receipts,[first,second])
            self.assertEqual(service.status()['state']['revision'],revision+2)
            self.assert_unused_budget(service)

    def test_complete_baseline_reaches_existing_pre_reservation_boundary(self):
        with self.fixture(end='2027-01-31',block=1,today='2027-02-01') as service, patch.object(
                Generation,'_grant',side_effect=ValueError('stop before reservation')) as grant:
            self.assertFalse(service.manual_review()['incomplete_performance_evidence'])
            with self.assertRaisesRegex(ValueError,'stop before reservation'):
                normal.begin_training(1)
            self.assertEqual(grant.call_count,1)
            self.assert_unused_budget(service)

    def test_setup_and_ownership_fail_closed(self):
        self.never_grant()
        with self.fixture() as service, closing(service.store.connect()) as con:
            with self.assertRaisesRegex(ValueError,'Account not found'):
                normal.begin_training(2)
            with con:
                con.execute("UPDATE alpha_candidates SET status='validated_pending_human_review' WHERE id=3")
            with self.assertRaisesRegex(ValueError,'Review the accepted programme before continuing'):
                normal.begin_training(1)
            self.assert_unused_budget(service)
            with con:
                con.execute("UPDATE alpha_candidates SET status='accepted' WHERE id=3")
                con.execute('UPDATE alpha_state SET assessment_id=NULL WHERE owner_id=1')
            with self.assertRaisesRegex(CoachingError,'Save your training preferences'):
                normal.begin_training(1)
            self.assert_unused_budget(service)

    def test_changed_evidence_stops_queued_repeat(self):
        self.never_grant()
        self.defer_worker()
        with self.fixture() as service:
            job=normal.begin_training(1)
            service.save_observation({'schema_version':1,'observed_on':'2027-03-29','recovery':'poor'},
                                     'p01-pending-concern')
            stopped=self.run_worker(service,job)
            self.assertEqual(stopped['status'],'stopped')
            self.assertIsNone(stopped['candidate_id'])
            self.assertEqual(service.plan()['plan_id'],3)
            self.assert_unused_budget(service,jobs=1)

    def test_foreign_or_duplicate_worker_cannot_stop_repeat(self):
        self.never_grant()
        self.defer_worker()
        with self.fixture() as service:
            job=normal.begin_training(1)
            foreign=Service(SharedDatabaseStore(2))
            Generation(foreign, enabled=True, cohort_budget=True).run(job['id'])
            self.assertEqual(Generation(service).job(job['id'])['status'],'queued')
            ready=self.run_worker(service,job)
            self.assertEqual(ready['status'],'awaiting_review')
            self.assertEqual(self.run_worker(service,job),ready)
            with self.assertRaisesRegex(CoachingError,'Owned alpha record not found'):
                foreign.candidate(ready['candidate_id'])
            self.assert_unused_budget(service,jobs=1)

    def test_explicit_repeat_acceptance_preserves_exact_historical_rows(self):
        self.never_grant()
        self.defer_worker()
        with self.fixture() as service:
            before=self.snapshot(service)
            job=self.run_worker(service,normal.begin_training(1))
            self.assertEqual(job['status'],'awaiting_review',job)
            candidate=service.candidate(job['candidate_id'])
            self.assertEqual(candidate['unit_options'],{key:[unit] for key,unit in candidate['bundle']['units'].items()})
            self.assertEqual(normal.begin_training(1)['id'],job['id'])
            self.assertEqual(before,self.snapshot(service))
            cid,digest,rev=candidate['id'],candidate['digest'],candidate['state_revision']
            with self.assertRaisesRegex(CoachingError,'individually reviewed'):
                service.accept(cid,rev,True)
            with self.assertRaisesRegex(ValueError,'Review the complete programme'):
                normal.accept_training(1,cid,digest,rev,False)
            with self.assertRaisesRegex(CoachingError,'changed'):
                normal.accept_training(1,cid,digest,rev-1,True)
            self.assertEqual(service.plan()['plan_id'],3)
            accepted=normal.accept_training(1,cid,digest,rev,True)
            self.assertEqual(accepted['state']['active_candidate'],cid)
            self.assertEqual(normal.accept_training(1,cid,digest,rev,True),accepted)
            self.assertEqual(service.plan()['provenance']['provider_mode'],'provider_free_repeat')
            self.assertEqual(service.plan()['roadmap'],service.plan(3)['roadmap'])
            def planned(workout):
                return [(e['prescription']['exercise_key'],e['prescription']['measurement_unit'],
                    [t for t in e['prescription']['targets'] if t['set_type']=='working']) for e in workout['exercises']]
            source=service.plan(3)
            final_week={w['day_name']:planned(w) for w in source['workouts']}
            for workout in service.plan()['workouts']:
                self.assertEqual(planned(workout),final_week[workout['day_name']])
            after=self.snapshot(service)
            for table,rows in before.items():
                if table in ('training_plans','workouts','exercises'):
                    self.assertEqual(rows,after[table][:len(rows)])
                else:
                    self.assertEqual(rows,after[table])
            self.assert_unused_budget(service,jobs=1)

    def test_new_benign_evidence_allows_new_repeat_after_refresh(self):
        self.never_grant()
        self.defer_worker()
        with self.fixture() as service:
            first=self.run_worker(service,normal.begin_training(1))
            service.save_observation({'schema_version':1,'observed_on':'2027-03-29','recovery':'good',
                'technique':'confident','difficulty':'hard','energy':'good','limitations':{'status':'none','avoid_exercises':[]}},
                'p01-new-repeat-checkin')
            candidates=service.status()['candidates']
            self.assertEqual(next(c['status'] for c in candidates if c['id']==first['candidate_id']),'stale')
            new=self.run_worker(service,normal.begin_training(1))
            self.assertNotEqual(first['id'],new['id'])
            self.assertEqual(new['status'],'awaiting_review')
            self.assert_unused_budget(service,jobs=2)

    def test_repeat_keeps_blank_load_and_preparation_with_reusable_exact_evidence(self):
        from coaching.private_alpha.continuation import final_week_workouts
        from coaching.private_alpha.frozen import project

        self.never_grant()
        self.defer_worker()
        with self.fixture() as service:
            source = service.plan()
            job = self.run_worker(service, normal.begin_training(1))
            self.assertEqual(job['status'], 'awaiting_review', job)
            candidate = service.candidate(job['candidate_id'])
            bundle = candidate['bundle']
            authority, _, _ = service.authority(bundle['roadmap'], bundle['start_date'])
            _, _, calibration = project(authority, bundle['prescription'], bundle['units'])
            reused = [entry for entry in calibration if entry['status'] == 'reused_exact']
            self.assertTrue(reused, 'An ordinary projection must reuse a load for this regression')
            accepted_slots = {
                (workout['day_name'], e['prescription']['exercise_key']): e['prescription']
                for workout in final_week_workouts(source) for e in workout['exercises']
            }
            with closing(service.store.connect()) as con:
                logs = service._logs(con)
            for entry in reused:
                key = entry['exercise_key']
                _, exercise_id, day, reference_key = entry['reference'].split(':')
                self.assertEqual(reference_key, key)
                matches = [row for row in logs if row['date'] == day and str(row['exercise_id']) == exercise_id
                           and row['prescription']['exercise_key'] == key]
                self.assertEqual(len(matches), 1)
                self.assertIsNotNone(matches[0]['workout_id'])
                self.assertEqual({s['weight'] for s in matches[0]['sets'] if s['set_type'] == 'working'},
                                 {entry['suggested_kg']})
                accepted = accepted_slots[(entry['day'], key)]
                self.assertTrue(all(t['load_kg'] is None for t in accepted['targets'] if t['set_type'] == 'working'))

            self.assertEqual(service.plan()['plan_id'], source['plan_id'])
            normal.accept_training(1, candidate['id'], candidate['digest'], candidate['state_revision'], True)
            for workout in service.plan()['workouts']:
                for exercise in workout['exercises']:
                    actual = exercise['prescription']
                    accepted = accepted_slots[(workout['day_name'], actual['exercise_key'])]
                    for field in ('measurement_unit', 'targets', 'typed_prescription', 'load_reference'):
                        self.assertEqual(actual[field], accepted[field], (workout['day_name'], actual['exercise_key'], field))
            self.assert_unused_budget(service, jobs=1)

    def test_new_concern_after_candidate_blocks_acceptance(self):
        self.never_grant()
        self.defer_worker()
        with self.fixture() as service:
            job=self.run_worker(service,normal.begin_training(1))
            candidate=service.candidate(job['candidate_id'])
            service.save_observation({'schema_version':1,'observed_on':'2027-03-29','technique':'unsure'},
                                     'p01-after-candidate')
            with self.assertRaisesRegex(CoachingError,'Actual results or recovery reports changed'):
                normal.accept_training(1,candidate['id'],candidate['digest'],candidate['state_revision'],True)
            displayed=next(c for c in service.status()['candidates'] if c['id']==candidate['id'])
            self.assertEqual(displayed['status'],'stale')
            self.assertEqual(service.plan()['plan_id'],3)
            self.assert_unused_budget(service,jobs=1)

    def test_revalidation_cannot_add_load_to_either_repeat_representation(self):
        from coaching.private_alpha.service import assess

        def validation_with_new_load(*args, **kwargs):
            result=assess(*args, **kwargs)
            self.assertEqual(result['status'],'valid_awaiting_qualitative_review')
            exercise=next(e for w in result['block']['weeks'][0]['workouts'] for e in w['exercises'])
            targets=exercise['typed_prescription']['sets'] if representation=='typed' else exercise['targets']
            next(t for t in targets if t['set_type']=='working')['load_kg']=10
            return result

        self.never_grant()
        self.defer_worker()
        for representation in ('typed','saved'):
            with self.subTest(representation=representation), self.fixture() as service, patch(
                    'coaching.private_alpha.service.assess',side_effect=validation_with_new_load):
                job=self.run_worker(service,normal.begin_training(1))
                self.assertEqual(job['status'],'stopped')
                self.assertIsNone(job['candidate_id'])
                self.assertEqual(service.plan()['plan_id'],3)
                self.assert_unused_budget(service,jobs=1)


if __name__ == '__main__':
    unittest.main()
