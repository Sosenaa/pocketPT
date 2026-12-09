"""Adversarial Stage 4 checks: software policy evidence, never physiology.

Expected decisions are asserted independently of the fixture generator. All input
records are synthetic; no provider SDK, network or athlete database is used.
"""
from copy import deepcopy
from datetime import date,timedelta
import unittest
from coaching.adapters.bootstrap import default_registry
from coaching.adapters.provider import MockProvider
from coaching.contracts import Owner,Request,CoachingError
from coaching.planning import PlanningService
from coaching.disciplines.hypertrophy_programming import materialise,quality_issues,validate_exceptions
from scripts.audit_coaching_baseline import context
import test_hypertrophy_specialist as fixtures

GOAL={'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}}


class QualityReviewTests(unittest.TestCase):
    def test_uninterpreted_limitations_cannot_be_treated_as_ready(self):
        module=default_registry().resolve('hypertrophy')
        for report in ('My knee hurts under load.','Recovering from surgery; current restrictions are unclear.',
                       'Physio advised avoiding overhead pressing.','I injured my shoulder yesterday.'):
            with self.subTest(report=report):
                raw=context(limitations=report)
                self.assertEqual(module.assess(Request('hypertrophy',raw),GOAL)['status'],'needs_information')

    def test_new_symptom_review_cannot_return_a_provider_hold(self):
        module=default_registry().resolve('hypertrophy')
        current={'roadmap':{'phases':[{'id':'establish'},{'id':'develop'}]}}
        for feedback in ('My knee hurts under load.','I have chest pain.', 'I injured my shoulder yesterday.'):
            with self.subTest(feedback=feedback):
                provider=MockProvider(lambda _: {'decision':'hold','assessment':'A deliberately wrong fixture says continue despite the reported symptom.',
                    'questions':[],'changes':[]})
                raw=context();raw['feedback']=feedback
                result=module.review_performance(Request('hypertrophy',raw),current,feedback,provider)
                self.assertEqual(result['status'],'needs_information')
                self.assertEqual(provider.tasks,[])

    def test_sparse_results_do_not_resolve_unknown_starting_tolerance(self):
        module=default_registry().resolve('hypertrophy');raw=context(baseline='')
        raw['recent_results']=[{'date':'2026-12-07','name':'Barbell Bench Press','is_complete':True,
            'prescription':{'exercise_key':'barbell_bench','kind':'resistance'},
            'sets':[{'completed':True,'weight':20,'reps':10}]}]
        self.assertEqual(module.constraints(Request('hypertrophy',raw))['workload_budget']['phase'],'calibration')

    def demanding_case(self,baseline,checkins=None):
        _,request,roadmap,constraints,raw,_=fixtures.SpecialistTests().fixture(baseline=baseline)
        if checkins:constraints['checkins']=checkins
        lower=next(s for s in raw['workouts'].values() if any(e['exercise_key']=='hack_squat' for e in s['exercises']))
        for e in lower['exercises']:
            if e['exercise_key']=='hack_squat':e['exercise_key']='back_squat'
            if e['exercise_key']=='barbell_rdl':e['exercise_key']='deadlift'
        block=materialise(raw,request,roadmap,constraints)
        _,issues=quality_issues(block,constraints)
        selected=[i for i in issues if i['id'].startswith(('fatigue:','adjacent:'))]
        self.assertTrue(selected)
        block['strategy']['quality_exceptions']=[{'issue_id':i['id'],'limitation':'established_tolerance',
            'proposed_sets':None,'reference_sets':None,'evidence_refs':['profile.baseline'],
            'reason':i['scope']+': the proposal claims the familiar weekly squat and deadlift dose is tolerated; inspect the supplied baseline evidence.',
            'alternatives_considered':['barbell_rdl'],'review_trigger':'Review actual recovery and comparable lift results before continuing this combination.'} for i in selected]
        return block,constraints,selected

    def test_negative_tolerance_words_are_not_positive_recovery_evidence(self):
        for text in ('Back squat and Deadlift, 3 and 4 sets per week. Poor recovery; cannot tolerate the combination.',
                     'Back squat and Deadlift, 3 and 4 sets per week. Not recovering well and not tolerating these sessions.'):
            with self.subTest(baseline=text):
                block,constraints,issues=self.demanding_case(text)
                with self.assertRaises(CoachingError):validate_exceptions(block,constraints,issues)

    def test_recent_poor_recovery_overrides_historical_tolerance_claim(self):
        block,constraints,issues=self.demanding_case('Back squat and Deadlift, 3 and 4 sets per week, good recovery and tolerance.',
            [{'week_end':'2026-12-07','recovery':'poor','energy':'low'}])
        with self.assertRaises(CoachingError):validate_exceptions(block,constraints,issues)

    def test_clear_no_limitations_remains_eligible(self):
        module=default_registry().resolve('hypertrophy')
        for report in ('','None','No pain or limitations','No injuries'):
            raw=context(limitations=report)
            self.assertEqual(module.assess(Request('hypertrophy',raw),GOAL)['status'],'ready')

    def test_twenty_six_missing_log_reviews_hold_with_zero_provider_calls(self):
        _,request,roadmap,constraints,raw,block=fixtures.SpecialistTests().fixture()
        before=deepcopy(block)
        previous=deepcopy(block); previous['coaching_metadata']={'engine_version':4,'profile':request.context['profile'],
            'training_environment':request.context['body_details']['trainingEnvironment']}
        current={'discipline_id':'hypertrophy','id':1,'revision':1,'roadmap':roadmap}
        class ReadOnlyRepository:
            def current(self,owner):return deepcopy(current)
            def record_review(self,*args):raise AssertionError('No evidence must not write a decision or call AI.')
        service=PlanningService(default_registry(),ReadOnlyRepository())
        provider=MockProvider(lambda _: (_ for _ in ()).throw(AssertionError('No AI for missing logs')))
        for week in range(1,27):
            ctx=deepcopy(dict(request.context));ctx.update(previous_programme=previous,
                effective_from=(date(2026,12,8)+timedelta(weeks=week)).isoformat())
            self.assertEqual(service.review(Owner(1),ctx,'no logs',provider)['status'],'hold')
        self.assertEqual(provider.tasks,[]);self.assertEqual(block,before)

    def test_known_unresolved_limitation_is_checked_before_the_no_log_shortcut(self):
        _,request,roadmap,_,_,block=fixtures.SpecialistTests().fixture()
        ctx=deepcopy(dict(request.context));ctx['profile']['limitations']='My knee hurts under load.'
        previous=deepcopy(block);previous['coaching_metadata']={'engine_version':4,
            'profile':deepcopy(ctx['profile']),'training_environment':ctx['body_details']['trainingEnvironment']}
        ctx['previous_programme']=previous
        class Repository:
            def current(self,owner):return {'discipline_id':'hypertrophy','id':1,'revision':1,'roadmap':roadmap}
            def record_review(self,owner,roadmap_id,decision,context,expected_revision):return decision
        provider=MockProvider(lambda _: (_ for _ in ()).throw(AssertionError('No provider for unresolved restriction')))
        result=PlanningService(default_registry(),Repository()).review(Owner(1),ctx,'no logs',provider)
        self.assertEqual(result['status'],'needs_information');self.assertEqual(provider.tasks,[])

    def test_complete_logs_do_not_earn_load_progression_with_unsure_technique(self):
        from training_review_policy import sufficient_results
        for concern in ({'technique':'unsure'},{'difficulty':'hard'}):
            with self.subTest(concern=concern):
                module,request,roadmap,_,raw,original=fixtures.SpecialistTests().fixture()
                ctx=deepcopy(dict(request.context));ctx.update(recent_results=[],scheduled_history=[],checkins=[{
                    'week_end':'2026-12-07','energy':'good','recovery':'good','technique':'confident','difficulty':'manageable',**concern}])
                index=0;days=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')
                for session in original['weeks'][0]['workouts']:
                    if not session['exercises']:continue
                    day=(date(2026,12,1)+timedelta(days=(days.index(session['day_name'])-1)%7)).isoformat()
                    ids=[]
                    for e in session['exercises']:
                        index+=1;ids.append(index)
                        ctx['recent_results'].append({'name':e['name'],'date':day,'exercise_id':index,'is_complete':True,
                            'prescription':deepcopy(e),'sets':[{'completed':True,'weight':25,'reps':t['reps_max']}
                                for t in e['targets'] for _ in range(t['repeat'])]})
                    ctx['scheduled_history'].append({'date':day,'optional':False,'completed':True,'required_exercise_ids':ids})
                self.assertTrue(sufficient_results(ctx),'The test requires complete measurements, not a missing-log failure.')
                target=next(e for s in raw['workouts'].values() for e in s['exercises'] if e['role']=='primary_compound')
                from exercise_catalogue import BY_KEY
                target['load_reference']=BY_KEY[target['exercise_key']]['name'];target['sets'][0]['load_kg']=27
                updated=Request('hypertrophy',ctx);constraints=module.constraints(updated)
                block=materialise(raw,updated,roadmap,constraints)
                with self.assertRaisesRegex(CoachingError,'technique|progression|load increase'):
                    module.validate_block(updated,roadmap,constraints,block)


if __name__=='__main__':unittest.main()
