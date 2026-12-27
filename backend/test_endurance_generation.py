"""Compact endurance semantics remain explicit after code expansion."""
from copy import deepcopy
import json
from types import SimpleNamespace
import unittest
from endurance_generation import generate_block
from evaluate_training_coach import scenario
from test_training_coach import programme
import training_coach as coach


class EnduranceWireTests(unittest.TestCase):
    def test_all_optional_activities_make_the_session_optional_not_a_missed_mandatory_workout(self):
        _,context=scenario('optional-run',primary_goal='endurance',sport='running',available_days=['Tuesday'],baseline='Comfortable20-minute runs.')
        base=programme('running'); wire={k:deepcopy(base[k]) for k in ('decision','assessment','questions','plan_name')}
        week=deepcopy(base['weeks'][0]); sessions={}
        for session in week['workouts']:
            items=[]
            for exercise in session['exercises']:
                intervals=[{k:v for k,v in t.items() if k not in ('reps_min','reps_max','load_kg')} for t in exercise['targets']]
                items.append({'name':exercise['name'],'kind':exercise['kind'],'instructions':exercise['instructions'],'optional':True,'intervals':intervals})
            sessions[session['day_name']]={**session,'session_type':'training' if items else 'rest','optional':False,'exercises':items}
            sessions[session['day_name']].pop('day_name')
            if items:
                sessions[session['day_name']].pop('duration_minutes')
        week['workouts']=sessions; wire['weeks']=[week]
        provider=SimpleNamespace(responses=SimpleNamespace(create=lambda **options:SimpleNamespace(output_text=json.dumps(wire))))
        parsed=generate_block(provider,context)
        self.assertEqual(len(parsed['weeks']),4)
        self.assertTrue(parsed['weeks'][0]['workouts'][1]['optional'])
        self.assertEqual(parsed['weeks'][0]['workouts'][1]['exercises'][0]['targets'][0]['seconds'],1200)
        coach.validate_programme(parsed,context)
        self.assertEqual(parsed['weeks'][0]['workouts'][1]['duration_minutes'],25)


if __name__=='__main__': unittest.main()
