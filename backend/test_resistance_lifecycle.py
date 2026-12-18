"""Twenty isolated stored clients with production logging and mocked review decisions.

This verifies contracts, history and adaptation guards, not real model quality or
physical training outcomes. Live evaluation is separate and spending-capped.
"""
from contextlib import closing
from copy import deepcopy
from datetime import date, timedelta
import json
from types import SimpleNamespace
from unittest.mock import patch
import unittest
import test_plan_workflows as storage
import training_coach as coach
import training_audit as audit
from evaluate_training_coach import upgrade_scenarios, BODY, scenario
from resistance_structure import blueprint, construct
from simulate_training_users import seed_actuals, FEEDBACK
from weekly_review import save_weekly_checkin
from resistance_equipment import adapt_equipment


def programme_for(context):
    design, questions = blueprint(context)
    if questions: raise AssertionError(questions)
    return construct(context,design,{s['id']:s['candidates'][0] for s in design['slots']},
                     'Start from a manageable routine matched to your experience and current tolerance.')


class StoredClientTests(unittest.TestCase):
    setUp = storage.PlanWorkflowTests.setUp
    tearDown = storage.PlanWorkflowTests.tearDown
    connection = storage.PlanWorkflowTests.connection
    client_for = storage.PlanWorkflowTests.client_for

    def seed_client(self, user_id, context):
        with closing(self.connection()) as con,con:
            con.execute('INSERT INTO users(id,username,name,lastname,email,password) VALUES (?,?,\'Synthetic\',\'Contract\',?,\'disabled\')',
                        (user_id,f'contract-{user_id}',f'contract-{user_id}@example.invalid'))
            b=context['body_details']
            con.execute('INSERT INTO user_details(user_id,age,weight,height,gender,goal,trainingEnvironment,activity) VALUES (?,?,?,?,?,?,?,?)',
                        (user_id,*(b[k] for k in ('age','weight','height','gender','goal','trainingEnvironment','activity'))))
        coach.save_profile(user_id,context['profile'])
        programme = programme_for(context)
        programme = audit.attach_metadata(programme,context,audit.audit_programme(programme,context))
        with closing(self.connection()) as con,con: coach.save_programme(con,user_id,programme,context['effective_from'])
        return programme

    def client_provider(self, behaviour, calls):
        def create(**options):
            stage=options['text']['format']['name']; calls.append(stage)
            if stage=='training_readiness':
                result={'decision':'needs_information','assessment':'Clarify this new unassessed pain before preparing further training.',
                        'questions':['Which movement caused the new pain, and has it been assessed?']} if behaviour=='new_pain' else {
                        'decision':'ready','assessment':'Enough information for this contract review.','questions':[]}
            elif stage=='training_recovery_review':
                result={'result':{'decision':'reduce','assessment':'Reduce working volume temporarily after the reported poor recovery; review response after one week.'}}
            elif stage=='training_target_review':
                wire=json.loads(options['input']); base=wire['existing_week']
                changes=[]
                if behaviour=='poor_recovery':
                    session=next(s for s in base['workouts'] if s['exercises'])
                    index=next(i for i,e in enumerate(session['exercises']) if e['kind']=='resistance' and e['targets'][0]['repeat']>1)
                    targets=deepcopy(session['exercises'][index]['targets']); targets[0]['repeat']-=1
                    changes=[{'slot':f"{session['day_name']}:{index}",'targets':targets,'reason':'Reduce one working set following the reported poor recovery.'}]
                result={'decision':'adjust' if changes else 'keep','assessment':'Retain the established routine and change only what the recorded evidence justifies.',
                    'questions':[],'phase':'recovery' if changes else 'build','intent':'Repeat this manageable routine; progress only when completed targets and recovery justify it.',
                    'progression':{'increase':'Progress only after completed targets, confident technique and good recovery.',
                        'hold':'Repeat the prescription when evidence or recovery is uncertain.', 'reduce':'Reduce manageable work when recovery deteriorates; clarify new pain.'},'changes':changes}
                if behaviour=='new_pain': result.update(decision='needs_information',questions=['Which movement caused the new pain, and has it been assessed?'],changes=[])
            elif stage=='training_quality_review':
                result={'result':{'decision':'approve','assessment':'The small target change preserves this client’s routine.','issues':[],'questions':[]}}
            else: raise AssertionError('Routine reviews must not generate a new structure: '+stage)
            return SimpleNamespace(output_text=json.dumps(result))
        return SimpleNamespace(responses=SimpleNamespace(create=create))

    def test_twenty_stored_clients_keep_history_through_success_and_struggling_checkins(self):
        cases=[(n,c) for n,c in upgrade_scenarios() if audit.enabled(c) and n!='pain_reported']
        for level in ('beginner','intermediate','advanced'):
            for goal in ('strength','hypertrophy'):
                cases.append(scenario(f'{level}-{goal}',primary_goal=goal,experience=level,available_days=['Monday','Thursday'],session_minutes=45,
                                      baseline='Regular comfortable training twice weekly.' if level!='advanced' else 'Several years of regular training, 8 chest working sets per week.'))
        cases=cases[:20]
        self.assertEqual(len(cases),20)
        with patch('progress_storage.current_day',return_value=date(2026,12,31)):
            for index,(name,original) in enumerate(cases):
                with self.subTest(client=name):
                    user_id=100+index; context=deepcopy(original)
                    programme=self.seed_client(user_id,context)
                    seed_actuals(user_id,programme,date(2026,12,7),'good_progress')
                    save_weekly_checkin(user_id,{**FEEDBACK,'week_end':'2026-12-13','notes':''})
                    before=coach.build_context(user_id,BODY,date(2026,12,14))
                    self.assertTrue(__import__('training_review_policy').sufficient_results(before))
                    calls=[]; kept=coach.generate_validated(self.client_provider('good_progress',calls),before)
                    self.assertEqual(kept['decision'],'keep'); self.assertEqual(calls,['training_target_review'])
                    with closing(self.connection()) as con:
                        actuals_before=[dict(r) for r in con.execute('SELECT * FROM exercise_completions WHERE user_id=? ORDER BY entry_date,exercise_id',(user_id,))]
                    behaviour=('no_logs','missed_sessions','poor_recovery','technique_uncertain','new_pain')[index%5]
                    seed_actuals(user_id,programme,date(2026,12,14),behaviour)
                    feedback={**FEEDBACK,'notes':''}
                    if behaviour=='poor_recovery': feedback.update(energy='low',recovery='poor',difficulty='hard')
                    if behaviour=='technique_uncertain': feedback['technique']='unsure'
                    save_weekly_checkin(user_id,{**feedback,'week_end':'2026-12-20'})
                    note='New sharp pain during training, not assessed.' if behaviour=='new_pain' else ''
                    context=coach.build_context(user_id,BODY,date(2026,12,21),note)
                    calls=[]; reviewed=coach.generate_validated(self.client_provider(behaviour,calls),context)
                    if behaviour in ('no_logs','missed_sessions'):
                        self.assertEqual(reviewed['decision'],'keep'); self.assertEqual(calls,[])
                    elif behaviour=='new_pain':
                        self.assertEqual(reviewed['decision'],'needs_information'); self.assertEqual(calls,['training_target_review'])
                    elif behaviour=='poor_recovery':
                        self.assertEqual(reviewed['decision'],'programme')
                        for a,b in zip(programme['weeks'][0]['workouts'],reviewed['weeks'][0]['workouts']):
                            self.assertEqual([e['name'] for e in a['exercises']],[e['name'] for e in b['exercises']])
                        self.assertEqual(audit.audit_programme(reviewed,audit.planning_context(context))['issues'],[])
                    else: self.assertEqual(reviewed['decision'],'keep')
                    with closing(self.connection()) as con:
                        preserved=[dict(r) for r in con.execute('SELECT * FROM exercise_completions WHERE user_id=? AND entry_date<\'2026-12-14\' ORDER BY entry_date,exercise_id',(user_id,))]
                        self.assertEqual(preserved,actuals_before)
                        self.assertEqual(con.execute('SELECT COUNT(*) FROM training_plans WHERE user_id=?',(user_id,)).fetchone()[0],1)

    def test_equipment_changes_replace_affected_exercises_only_and_clear_variant_loads(self):
        context=deepcopy(dict(upgrade_scenarios())['advanced_chest_4x60'])
        programme=self.seed_client(100,context)
        review_context=coach.build_context(100,BODY,date(2026,12,14),'Cable machine no longer available; dumbbells and other gym equipment are available.')
        base=coach.existing_review_base(review_context,equipment_only=True)
        adapted,effective=adapt_equipment(base,audit.planning_context(review_context))
        self.assertEqual(adapted['decision'],'programme')
        for a,b in zip(base['weeks'][0]['workouts'],adapted['weeks'][0]['workouts']):
            for before,after in zip(a['exercises'],b['exercises']):
                from exercise_catalogue import BY_KEY
                if before['kind']!='resistance': continue
                if 'cable' not in BY_KEY[before['exercise_key']]['equipment']:
                    self.assertEqual(before,after)
                else:
                    self.assertNotIn('cable',BY_KEY[after['exercise_key']]['equipment'])
                    self.assertTrue(all(t['load_kg'] is None for t in after['targets']))
                    self.assertEqual(sum(t['repeat'] for t in before['targets']),sum(t['repeat'] for t in after['targets']))
        coach.validate_programme(adapted,effective); audit.audit_programme(adapted,effective)

    def test_saved_routine_history_remains_readable_but_current_training_stops_after_four_weeks(self):
        context=deepcopy(dict(upgrade_scenarios())['beginner_hypertrophy'])
        programme=self.seed_client(100,context)
        with patch('progress_storage.current_day',return_value=date(2027,1,11)), patch('app.current_day',return_value=date(2027,1,11)):
            client=self.client_for(100)
            current=client.get('/api/getTrainingPlan?date=2027-01-11')
            self.assertEqual(current.status_code,409,current.get_json())
            self.assertEqual(current.get_json()['code'],'hypertrophy_programme_unavailable')
            response=client.get('/api/getTrainingPlan?date=2027-01-04')
            self.assertEqual(response.status_code,200,response.get_json())
            data=response.get_json(); self.assertTrue(data['coaching']['review_due']); self.assertTrue(data['coaching']['repeating'])
            monday=next(w for w in data['workouts'] if w['day_name']=='Monday')
            exercise=monday['exercises'][0]
            targets=exercise['prescription']['targets']
            rows=[{'id':str(i),'completed':True,'weight':20,'reps':t['reps_max'],'seconds':None}
                  for i,t in enumerate(targets)]
            logged=client.put(f'/api/trainingDiary/exercises/{exercise["exercise_id"]}',json={'date':'2027-01-04','sets':rows,'expected_revision':0})
            self.assertEqual(logged.status_code,200,logged.get_json())
            self.assertEqual(exercise['prescription']['targets'],monday['exercises'][0]['prescription']['targets'])


if __name__=='__main__': unittest.main()
