"""Specialist mechanics and representative fixtures; not professional validation."""
from copy import deepcopy
from datetime import timedelta,date
import json
from pathlib import Path
import unittest
from coaching.adapters.bootstrap import default_registry
from coaching.adapters.provider import MockProvider
from coaching.contracts import Request,CoachingError
from coaching.disciplines.hypertrophy_catalogue import candidates,enrich
from coaching.disciplines.hypertrophy_programming import materialise,validate,quality_issues,validate_exceptions,PrescriptionIssues,proposal_schema
from coaching_fixture_data import prescription_fixture
from test_coaching_roadmap import roadmap_fixture
from scripts.audit_coaching_baseline import context
from resistance_structure import session_seconds
from exercise_catalogue import BY_KEY


class SpecialistTests(unittest.TestCase):
    def fixture(self,**settings):
        raw=context(**settings); module=default_registry().resolve('hypertrophy')
        request=Request('hypertrophy',raw); constraints=module.constraints(request); roadmap=roadmap_fixture(2)
        payload={'profile':raw['profile'],'budget':constraints['workload_budget'],
                 'roadmap':roadmap,'candidates':candidates(constraints)}
        supplied=prescription_fixture(payload)
        # Legacy materialisation/validator mutation tests retain their original
        # contract. New allocation generation is exercised by Stage 6A tests.
        supplied.pop('allocation',None)
        block=materialise(supplied,request,roadmap,constraints)
        return module,request,roadmap,constraints,supplied,block

    def test_goal_aware_candidates_retain_omitted_options_and_original_ids(self):
        ctx=context(); keys={e['key'] for e in candidates(ctx)}
        self.assertTrue({'incline_dumbbell_press','incline_barbell_press','hack_squat','dumbbell_split_squat','machine_row','chest_supported_row','deadlift'}<=keys)
        limited={e['key'] for e in candidates(context(environment='home_gym',equipment='Dumbbells only; no bench or rack.'))}
        self.assertNotIn('hack_squat',limited); self.assertNotIn('dumbbell_bench',limited)
        self.assertIn('dumbbell_floor_press',limited)
        for e in candidates(ctx):
            self.assertEqual(e['name'],BY_KEY[e['key']]['name'])
            self.assertIn('heuristic',e['metadata_status'])

    def test_proposal_owns_roles_and_dose_not_fixed_slots_or_set_initialisation(self):
        module,request,roadmap,constraints,supplied,block=self.fixture()
        exercises=[e for w in block['weeks'][0]['workouts'] for e in w['exercises']]
        self.assertIn(2,{t['repeat'] for e in exercises for t in e['targets']})
        self.assertTrue(any(t['repeat']>=3 for e in exercises if e['role']=='primary_compound' for t in e['targets']))
        chosen=next(e for s in supplied['workouts'].values() for e in s['exercises'] if e['role']=='primary_compound')
        chosen['sets'][0]['repeat']=4
        projected=materialise(supplied,request,roadmap,constraints)
        got=next(e for s in projected['weeks'][0]['workouts'] for e in s['exercises'] if e['exercise_key']==chosen['exercise_key'])
        self.assertEqual(got['targets'][0]['repeat'],4)
        self.assertEqual(got['typed_prescription']['sets'][0]['rir'],chosen['sets'][0]['rir'])
        schema=proposal_schema(constraints)
        self.assertIn('$defs',schema)
        self.assertNotIn('slots',schema['properties'])

    def test_varied_clients_fit_independent_constraints_with_specific_exceptions(self):
        profiles=[{}, {'experience':'beginner','available_days':['Monday','Wednesday','Friday'],'session_minutes':45,'baseline':''},
            {'experience':'advanced','specific_focus':'Chest','baseline':'12 chest sets per week, regular training and good recovery.'},
            {'experience':'advanced','baseline':'not sure'},
            {'available_days':['Monday','Thursday'],'session_minutes':25},
            {'environment':'home_gym','equipment':'Dumbbells only; no bench, rack or machines.'},
            {'specific_focus':'Shoulders','baseline':'Regular muscle-building training with good recovery.'}]
        totals=[]
        for settings in profiles:
            with self.subTest(settings=settings):
                module,request,roadmap,constraints,raw,block=self.fixture(**settings)
                module.validate_block(request,roadmap,constraints,block)
                for session in block['weeks'][0]['workouts']:
                    self.assertLessEqual(session_seconds(session),request.context['profile']['session_minutes']*60)
                totals.append(sum(t['repeat'] for s in block['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets']))
        self.assertGreater(len(set(totals)),3)

    def test_recovery_dose_and_reported_safety_or_multi_goal_unknowns(self):
        module,request,roadmap,_,_,_=self.fixture()
        p=deepcopy(dict(request.context)); p['checkins']=[{'energy':'low','recovery':'poor'}]
        r=Request('hypertrophy',p); constraints=module.constraints(r)
        supplied=prescription_fixture({'profile':p['profile'],'budget':constraints['workload_budget'],
                                      'roadmap':roadmap,'candidates':candidates(constraints)})
        block=materialise(supplied,r,roadmap,constraints); module.validate_block(r,roadmap,constraints,block)
        self.assertEqual(constraints['workload_budget']['phase'],'recovery')
        goal={'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}}
        for change in ({'limitations':'new sharp pain during squats'},{'secondary_goal':'Two easy runs'}):
            altered=deepcopy(p); altered['profile'].update(change)
            self.assertEqual(module.assess(Request('hypertrophy',altered),goal)['status'],'needs_information')

    def test_overlap_cannot_alone_justify_reported_deadlift_dominance(self):
        module,request,roadmap,constraints,supplied,_=self.fixture()
        lower=next(s for s in supplied['workouts'].values() if any(e['exercise_key']=='hack_squat' for e in s['exercises']))
        for e in lower['exercises']:
            if e['exercise_key']=='hack_squat': e['exercise_key']='back_squat'; e['sets'][0]['repeat']=3
            if e['exercise_key']=='barbell_rdl': e['exercise_key']='deadlift'; e['sets'][0]['repeat']=4
        lower['duration_minutes']=60
        # Remove obsolete explanations before recalculating this deliberately bad draft.
        supplied['exceptions']=[]
        block=materialise(supplied,request,roadmap,constraints)
        _,issues=quality_issues(block,constraints)
        fatigue=next(i for i in issues if i['id'].startswith('fatigue:'))
        with self.assertRaises(PrescriptionIssues): validate_exceptions(block,constraints,issues)
        item={'issue_id':fatigue['id'],'limitation':'time','proposed_sets':None,'reference_sets':None,
            'evidence_refs':['profile.session_minutes'],'reason':fatigue['scope']+': 60 minutes and overlapping muscle credits make this a useful selection.',
            'alternatives_considered':['barbell_rdl'],'review_trigger':'Review recorded performance and recovery before more work.'}
        block['strategy']['quality_exceptions']=[item]
        with self.assertRaises(PrescriptionIssues): validate_exceptions(block,constraints,issues)
        # Deadlift remains in the available pool; a contextual issue is not a ban.
        self.assertIn('deadlift',{e['key'] for e in candidates(constraints)})

    def test_material_shortfall_cannot_use_generic_time_or_fabricated_evidence(self):
        module,request,roadmap,constraints,raw,_=self.fixture()
        for session in raw['workouts'].values():
            session['exercises']=[e for e in session['exercises'] if e['exercise_key'] not in ('incline_dumbbell_press','barbell_bench','cable_fly','pec_deck')]
            if not session['exercises']: session['duration_minutes']=0
        raw['exceptions']=[]; block=materialise(raw,request,roadmap,constraints)
        _,issues=quality_issues(block,constraints); chest=next(i for i in issues if i['id']=='coverage:chest')
        item={'issue_id':chest['id'],'limitation':'time','proposed_sets':chest['proposed_sets'],'reference_sets':chest['reference_sets'],
            'evidence_refs':['profile.session_minutes'],'reason':'chest: the 60-minute available training sessions allegedly limit this workload.',
            'alternatives_considered':['reallocate_sets'],'review_trigger':'Review measured performance and recovery at the next check-in.'}
        block['strategy']['quality_exceptions']=[item]
        with self.assertRaises(PrescriptionIssues): validate_exceptions(block,constraints,issues)
        item['evidence_refs']=['invented_trial_result']
        with self.assertRaisesRegex(CoachingError,'invent evidence'): validate_exceptions(block,constraints,issues)

    def test_reported_tolerance_can_justify_retaining_deadlift_without_a_blanket_ban(self):
        _,request,roadmap,constraints,raw,_=self.fixture(baseline='Back squat and Deadlift, 3 and 4 sets per week respectively, with good recovery and tolerance.')
        lower=next(s for s in raw['workouts'].values() if any(e['exercise_key']=='hack_squat' for e in s['exercises']))
        for e in lower['exercises']:
            if e['exercise_key']=='hack_squat': e['exercise_key']='back_squat'
            if e['exercise_key']=='barbell_rdl': e['exercise_key']='deadlift'
        block=materialise(raw,request,roadmap,constraints)
        _,issues=quality_issues(block,constraints)
        fatigue=[i for i in issues if i['id'].startswith(('fatigue:','adjacent:'))]
        self.assertTrue(fatigue)
        block['strategy']['quality_exceptions']=[{'issue_id':i['id'],'limitation':'established_tolerance',
            'proposed_sets':None,'reference_sets':None,'evidence_refs':['profile.baseline'],
            'reason':i['scope']+': retain these familiar variants based on the explicitly reported weekly sets and recovery, pending measured confirmation.',
            'alternatives_considered':['barbell_rdl'],'review_trigger':'Review actual technique, recovery and matched-variant results before any increase.'} for i in fatigue]
        self.assertEqual(len(validate_exceptions(block,constraints,fatigue)),len(fatigue))

    def test_scoped_fatigue_repair_preserves_unaffected_sessions(self):
        module,request,roadmap,constraints,raw,block=self.fixture()
        day=next(s['day_name'] for s in block['weeks'][0]['workouts'] if s['exercises'])
        # A provider attempts unrelated changes while fixing one named day.
        changed=deepcopy(raw)
        for session in changed['workouts'].values(): session['focus']='Unrelated rewritten focus'
        from coaching.disciplines.hypertrophy_allocation import from_raw
        changed['allocation']=from_raw(changed['workouts'])
        repaired=module.propose_block(request,roadmap,constraints,MockProvider(lambda _:changed),
            draft=block,issues=[{'id':'fatigue:'+day,'scope':day,'message':'Review the lumbar combination.'}])
        for old,new in zip(block['weeks'][0]['workouts'],repaired['weeks'][0]['workouts']):
            if old['day_name']!=day:self.assertEqual(new,old)

    def test_ceiling_and_unsupported_load_fail_before_any_qualitative_approval(self):
        module,request,roadmap,constraints,raw,_=self.fixture()
        exercise=next(e for s in raw['workouts'].values() for e in s['exercises'] if e['role']=='primary_compound')
        exercise['sets'][0]['load_kg']=100
        block=materialise(raw,request,roadmap,constraints)
        with self.assertRaisesRegex(ValueError,'evidence|reference'): module.validate_block(request,roadmap,constraints,block)
        exercise['sets'][0]['load_kg']=None; exercise['sets'][0]['repeat']=30
        block=materialise(raw,request,roadmap,constraints)
        with self.assertRaises(ValueError): module.validate_block(request,roadmap,constraints,block)

    def test_persistent_workload_envelope_does_not_reset_after_block_or_calendar(self):
        module,request,roadmap,constraints,raw,block=self.fixture()
        previous=deepcopy(block)
        previous['coaching_metadata']={'engine_version':4,'profile':request.context['profile']}
        original=previous['strategy']['workload_budget']['anchor_groups']
        for offset in (14,35,70):
            ctx=deepcopy(dict(request.context)); ctx.update(previous_programme=previous,
                effective_from=(date.fromisoformat(ctx['effective_from'])+timedelta(days=offset)).isoformat())
            budget=module.constraints(Request('hypertrophy',ctx))['workload_budget']
            self.assertEqual(budget['anchor_groups'],original)
            for group,anchor in original.items():
                if anchor:self.assertLessEqual(budget['groups'][group]['max_sets'],anchor)

    def test_independent_review_receives_regions_groups_roles_and_rubric_once(self):
        module,request,roadmap,constraints,raw,block=self.fixture()
        module.validate_block(request,roadmap,constraints,block)
        def respond(task):
            self.assertIn('muscles',task.payload['ledger']['weeks'][0]); self.assertIn('groups',task.payload['ledger']['weeks'][0])
            self.assertIn('review_categories',task.payload['rubric'])
            self.assertEqual(len(task.payload['ledger']['weeks']),1)
            self.assertIn('typed_prescription',task.payload['block']['weekly_template'][0]['exercises'][0])
            return {'decision':'approve','assessment':'Fixture checks review evidence transport, not coaching efficacy.','issues':[]}
        module.review_block(request,roadmap,constraints,block,MockProvider(respond))

    def test_incomplete_results_cannot_authorise_a_known_load_increase(self):
        module,request,roadmap,constraints,raw,_=self.fixture()
        exercise=next(e for s in raw['workouts'].values() for e in s['exercises'] if e['role']=='primary_compound')
        key=exercise['exercise_key']; exercise['sets'][0].update(load_kg=27)
        exercise['load_reference']=BY_KEY[key]['name']
        ctx=deepcopy(dict(request.context)); ctx['recent_results']=[{'name':BY_KEY[key]['name'],'date':'2026-12-07',
            'is_complete':True,'prescription':{'exercise_key':key,'kind':'resistance'},
            'sets':[{'completed':True,'weight':25,'reps':10} for _ in range(4)]}]
        updated=Request('hypertrophy',ctx); constraints=module.constraints(updated)
        block=materialise(raw,updated,roadmap,constraints)
        with self.assertRaisesRegex(ValueError,'cannot justify a load increase'):
            module.validate_block(updated,roadmap,constraints,block)

    def test_unknown_intermediate_baseline_uses_labelled_calibration(self):
        module,request,roadmap,constraints,raw,block=self.fixture(baseline='')
        self.assertEqual(constraints['workload_budget']['phase'],'calibration')
        module.validate_block(request,roadmap,constraints,block)

    def test_assessment_schema_and_version_are_validated_before_generation(self):
        from coaching.planning import validate_assessment
        schema={'type':'object','required':['duration_s'],'properties':{'duration_s':{'type':'integer','minimum':60,'maximum':3600}}}
        self.assertEqual(validate_assessment({'duration_s':600},schema),{'duration_s':600})
        for invalid in ({},{'duration_s':True},{'duration_s':float('nan')},{'duration_s':60,'unknown':1}):
            with self.assertRaises(CoachingError): validate_assessment(invalid,schema)
        with self.assertRaisesRegex(CoachingError,'version'): validate_assessment({'duration_s':600},schema,2)


if __name__=='__main__': unittest.main()
