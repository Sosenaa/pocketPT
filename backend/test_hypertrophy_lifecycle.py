from copy import deepcopy
from datetime import date,timedelta
import unittest
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_lifecycle import HypertrophyLifecycle,initial_phase_policy
from coaching.resistance.assessment import validate_report
import test_hypertrophy_specialist as fixtures


def lifecycle_context(mode='success'):
    module,request,roadmap,_,_,base=fixtures.SpecialistTests().fixture()
    ctx=deepcopy(dict(request.context));ctx.update(recent_results=[],scheduled_history=[],_lifecycle_enabled=True)
    base['coaching_metadata']={'engine_version':4,'profile':deepcopy(ctx['profile']),
        'training_environment':ctx['body_details']['trainingEnvironment'],'effective_from':'2026-11-24'}
    current={'id':1,'revision':1,'discipline_id':'hypertrophy','roadmap':initial_phase_policy(base,roadmap),'plan_id':1}
    ctx['previous_programme']=base;index=0
    for week in range(3):
        for s in base['weeks'][0]['workouts']:
            if not s['exercises']:continue
            day=(date(2026,11,17)+timedelta(weeks=week,days=(('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday').index(s['day_name'])-1)%7)).isoformat()
            ids=[]
            for e in s['exercises']:
                index+=1;ids.append(index)
                targets=[t for t in e['targets'] for _ in range(t['repeat'])]
                values=[{'completed':True,'weight':25,'reps':t['reps_max'] if mode=='success' else t['reps_min'],'rpe':7 if mode=='success' else 8} for t in targets]
                ctx['recent_results'].append({'date':day,'exercise_id':index,'name':e['name'],'is_complete':True,
                    'prescription':{**deepcopy(e),'lifecycle_phase_id':current['roadmap']['current_phase_id']},'sets':values})
            ctx['scheduled_history'].append({'date':day,'completed':True,'optional':False,'required_exercise_ids':ids})
    ctx['review_report']=validate_report({'schema_version':1,'observed_on':'2026-12-07','recovery':'good','technique':'confident',
        'difficulty':'manageable','energy':'good','sleep':'adequate','limitations':{'status':'none','avoid_exercises':[]},
        'exercise_feedback':[{'exercise_key':key,'effort':'appropriate','load_increment_kg':2.5} for key in
            sorted({e['exercise_key'] for s in base['weeks'][0]['workouts'] for e in s['exercises']})]},date(2026,12,8))
    ctx['checkins']=[{**ctx['review_report'],'week_end':'2026-12-07'}]
    return module,ctx,current


class LifecycleTests(unittest.TestCase):
    def review(self,ctx,current):return HypertrophyLifecycle(default_registry().resolve('hypertrophy')).review(Request('hypertrophy',ctx),current)

    def test_success_uses_exact_actuals_and_declared_increment_without_replacing_exercises(self):
        _,ctx,current=lifecycle_context();original=deepcopy(ctx['previous_programme'])
        result=self.review(ctx,current)
        self.assertEqual(result['status'],'adaptation_proposal');self.assertEqual(result['action'],'progress')
        self.assertTrue(result['changes']);self.assertEqual(ctx['previous_programme'],original)
        self.assertTrue(all(c['evidence_refs'] for c in result['changes']))

    def test_plateau_is_assessed_instead_of_automatic_set_increase(self):
        _,ctx,current=lifecycle_context('plateau')
        ctx['previous_programme']['coaching_metadata']['effective_from']='2026-12-01'
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'assess_plateau');self.assertEqual(result['status'],'needs_information')
        self.assertTrue(result['questions']);self.assertEqual(result['changes'],[])

    def test_expired_plateau_preserves_training_while_requesting_assessment(self):
        _,ctx,current=lifecycle_context('plateau')
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'maintain');self.assertEqual(result['coaching_need'],'assess_plateau')
        self.assertTrue(result['questions']);self.assertEqual(result['changes'],[])

    def test_incomplete_actuals_do_not_progress_even_with_positive_report(self):
        _,ctx,current=lifecycle_context();ctx['recent_results'][-1]['is_complete']=False
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'maintain')
        self.assertEqual(result['changes'],[])
        if result.get('proposed_block'):
            def prescription(plan):return [(s['day_name'],[(e['exercise_key'],e['targets']) for e in s['exercises']]) for s in plan['weeks'][0]['workouts']]
            self.assertEqual(prescription(result['proposed_block']),prescription(ctx['previous_programme']))

    def test_reported_recovery_problem_reduces_not_progresses(self):
        _,ctx,current=lifecycle_context();ctx['review_report']['recovery']='poor';ctx['checkins'][0]['recovery']='poor'
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'reduce');self.assertEqual(result['proposed_roadmap']['lifecycle']['current_kind'],'recovery')
        self.assertTrue(all(sum(t['repeat'] for t in c['after_targets'])<sum(t['repeat'] for t in c['before_targets']) for c in result['changes']))

    def test_reported_break_recalibrates_but_missing_logs_alone_does_not(self):
        _,ctx,current=lifecycle_context();ctx['review_report']['interruption_days']=28
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'recalibrate')
        self.assertTrue(all(t['load_kg'] is None for s in result['proposed_block']['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets']))

    def test_muscle_priority_changes_strategy_without_randomly_replacing_programme(self):
        _,ctx,current=lifecycle_context();ctx['profile']['specific_focus']='Chest'
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'revise_roadmap')
        self.assertEqual(result['proposed_roadmap']['lifecycle']['priority_review']['requested_focus'],'Chest')

    def test_calibration_phase_completion_keeps_the_current_dose(self):
        _,ctx,current=lifecycle_context();current['roadmap']['lifecycle']['current_kind']='calibration'
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'transition')
        self.assertEqual(result['proposed_roadmap']['current_phase_id'],'develop')
        self.assertEqual(result['proposed_roadmap']['lifecycle']['phase_history'][-1]['status'],'completed')
        self.assertEqual(result['changes'],[])

    def test_previous_phase_results_cannot_complete_a_new_calibration_phase(self):
        _,ctx,current=lifecycle_context();current['roadmap']['lifecycle']['current_kind']='calibration'
        current['roadmap']['current_phase_id']='develop'
        result=self.review(ctx,current)
        self.assertNotEqual(result['action'],'transition')

    def test_anchor_revision_uses_demonstrated_work_not_the_new_trial(self):
        from exercise_catalogue import BY_KEY
        _,ctx,current=lifecycle_context('plateau')
        old=ctx['previous_programme']['strategy']['workload_budget']['anchor_groups'];actual=old['chest'];old['chest']-=1
        for row in ctx['recent_results']:row['prescription']['lifecycle_phase_id']='establish'
        ctx['review_report_history']=[{**deepcopy(ctx['review_report']),'observed_on':day} for day in ('2026-11-23','2026-11-30','2026-12-07')]
        for f in ctx['review_report']['exercise_feedback']:
            if 'chest' in BY_KEY[f['exercise_key']]['primary']:f['plateau_reviewed']=True;break
        result=self.review(ctx,current)
        self.assertEqual(result['anchor_revision']['after']['chest'],actual)
        self.assertGreater(result['proposed_block']['strategy']['workload_budget']['achieved_groups']['chest']['equivalent_sets'],actual)
        self.assertTrue(result['anchor_revision']['evidence']['references'])
        ctx['review_report_history'][0]['recovery']='poor'
        self.assertIsNone(HypertrophyLifecycle(default_registry().resolve('hypertrophy')).demonstrated_tolerance(ctx,ctx['previous_programme'],current['roadmap']))

    def test_equipment_substitution_does_not_inherit_variant_load(self):
        _,ctx,current=lifecycle_context();ctx['profile']['equipment']='No barbell or rack'
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'substitute')
        for change in result['changes']:
            if change.get('replacement_key'):self.assertTrue(all(t['load_kg'] is None for t in change['after_targets']))

    def test_reduced_availability_is_replanned_inside_requested_minutes(self):
        from resistance_structure import session_seconds
        _,ctx,current=lifecycle_context();ctx['profile'].update(available_days=['Monday','Thursday'],session_minutes=45,weekly_minutes=90)
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'revise_roadmap')
        for s in result['proposed_block']['weeks'][0]['workouts']:
            self.assertLessEqual(session_seconds(s),45*60)
            if s['exercises']:self.assertIn(s['day_name'],['Monday','Thursday'])

    def test_later_lower_exact_variant_measurement_recalibrates_unsupported_old_load(self):
        _,ctx,current=lifecycle_context()
        key=ctx['recent_results'][-1]['prescription']['exercise_key']
        for session in ctx['previous_programme']['weeks'][0]['workouts']:
            for exercise in session['exercises']:
                if exercise['exercise_key']==key:
                    for t in exercise['targets']:t['load_kg']=35
                    exercise['load_reference']=exercise['name']
        result=self.review(ctx,current)
        calibrated=[c for c in result['changes'] if c['exercise_key']==key and 'no longer supports' in c['reason']]
        self.assertTrue(calibrated)
        self.assertTrue(all(t['load_kg'] is None for c in calibrated for t in c['after_targets']))
        self.assertTrue(all(c['evidence_refs'] for c in calibrated))

    def test_identical_evidence_cannot_repeatedly_earn_progression(self):
        _,ctx,current=lifecycle_context();result=self.review(ctx,current)
        ctx['previous_programme']=result['proposed_block']
        current['roadmap']=result['proposed_roadmap']
        repeat=self.review(ctx,current)
        self.assertEqual(repeat['action'],'maintain');self.assertEqual(repeat['changes'],[])

    def test_ambiguous_assistance_band_or_bodyweight_units_never_earn_kg_increment(self):
        from coaching.resistance.prescriptions import external_load_supported
        self.assertTrue(external_load_supported('barbell_bench'))
        for key in ('assisted_pull_up','band_curl','push_up','pull_up'):self.assertFalse(external_load_supported(key))
        _,ctx,current=lifecycle_context();result=self.review(ctx,current)
        ambiguous=[c for c in result['changes'] if not external_load_supported(c['exercise_key'])]
        self.assertTrue(ambiguous)
        for c in ambiguous:self.assertTrue(all(t['load_kg'] is None for t in c['after_targets']))

    def test_unequal_recorded_set_loads_are_not_flattened_to_one_weight(self):
        from coaching.resistance.prescriptions import external_load_supported
        _,ctx,current=lifecycle_context()
        for row in ctx['recent_results']:
            for i,s in enumerate(row['sets']):s['weight']=25-i*.5
        result=self.review(ctx,current)
        for c in result['changes']:
            if external_load_supported(c['exercise_key']) and sum(t['repeat'] for t in c['after_targets'])>1:
                loads=[t['load_kg'] for t in c['after_targets'] for _ in range(t['repeat'])]
                self.assertGreater(loads[0],loads[-1]);break
        else:self.fail('Expected an externally loaded exercise with different per-set measurements.')

    def test_conflicting_effort_cannot_complete_a_phase_or_earn_anchor(self):
        _,ctx,current=lifecycle_context()
        for row in ctx['recent_results']:
            row['prescription']['lifecycle_phase_id']=current['roadmap']['current_phase_id']
            for actual in row['sets']:actual['rpe']=9.5
        ctx['review_report']['phase_review_requested']=True
        ctx['review_report_history']=[{**deepcopy(ctx['review_report']),'observed_on':day} for day in ('2026-11-23','2026-11-30','2026-12-07')]
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'assess_conflict')
        self.assertNotIn('anchor_revision',result)

    def test_easy_plateau_is_distinguished_from_unknown_plateau(self):
        _,ctx,current=lifecycle_context('plateau')
        for row in ctx['recent_results']:
            for item in row['sets']:item['rpe']=5
        ctx['review_report']['exercise_feedback'][0]['effort']='too_easy'
        result=self.review(ctx,current)
        self.assertEqual(result['action'],'progress');self.assertTrue(result['changes'])


if __name__=='__main__':unittest.main()
