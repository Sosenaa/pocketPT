"""Synthetic individual-capability checks; no clinical suitability claims."""
from copy import deepcopy
import unittest

from coaching.capabilities import eligible, questions, validate
from coaching.disciplines.hypertrophy_readiness import readiness_concern


def capability(keys):
    return {'version':1,'duration':'permanent','mobility':'limited',
        'weight_bearing':{'left_leg':'yes','right_leg':'yes'},
        'range_of_motion':dict.fromkeys(('left_arm','right_arm','left_leg','right_leg'),'full'),
        'balance':'stable','grip':{'left':'yes','right':'yes'},'transfer':'independent',
        'accessible_equipment':['row_machine','chest_press_machine','leg_press_machine','dumbbells','bench','barbell','rack'],
        'confirmed_exercises':keys,'avoid_exercises':[],'setup_confirmed':True}


def context(description, cap):
    return {'profile':{'limitations':description,'baseline':''},
            'body_details':{'trainingEnvironment':'full_gym'},'capabilities':cap,'checkins':[]}


class CapabilityTests(unittest.TestCase):
    def test_independent_restrictions_and_confirmed_exact_movements(self):
        keys=['machine_row','machine_chest_press','leg_press','dumbbell_curl','back_squat']
        scenarios=(
            ('wheelchair use',{'weight_bearing':{'left_leg':'no','right_leg':'no'},'balance':'limited','transfer':'unavailable'},
             {'machine_row','machine_chest_press','dumbbell_curl'}),
            ('one functional leg',{'weight_bearing':{'left_leg':'no','right_leg':'yes'}},
             {'machine_row','machine_chest_press','dumbbell_curl'}),
            ('one functional arm',{'range_of_motion':{'left_arm':'none','right_arm':'full','left_leg':'full','right_leg':'full'}},
             {'leg_press'}),
            ('limited mobility',{'range_of_motion':{'left_arm':'full','right_arm':'full','left_leg':'limited','right_leg':'limited'}},
             {'machine_row','machine_chest_press','dumbbell_curl'}),
            ('balance limitation',{'balance':'limited'},
             {'machine_row','machine_chest_press','leg_press','dumbbell_curl'}),
            ('temporary knee restriction',{'duration':'temporary','range_of_motion':{'left_arm':'full','right_arm':'full','left_leg':'limited','right_leg':'full'}},
             {'machine_row','machine_chest_press','dumbbell_curl'}),
            ('combined arm and leg restrictions',{'range_of_motion':{'left_arm':'none','right_arm':'full','left_leg':'none','right_leg':'full'}},set()),
        )
        for label, changes, expected in scenarios:
            with self.subTest(label=label):
                cap=capability(keys)
                cap.update(changes)
                actual={entry['key'] for entry in eligible(context(label,cap))}
                self.assertEqual(actual,expected)
                self.assertEqual(readiness_concern(context(label,cap)) is None,bool(expected))

    def test_unknown_capability_and_current_symptom_hold(self):
        cap=capability(['machine_row'])
        cap['grip']['left']='unknown'
        self.assertTrue(any('grip' in item for item in questions(cap)))
        self.assertEqual(eligible(context('wheelchair use',cap)),[])
        self.assertIsNotNone(readiness_concern(context('wheelchair use',cap)))
        resolved=capability(['machine_row'])
        self.assertIsNotNone(readiness_concern(context('current shoulder pain',resolved)))
        past=context('prior knee injury; temporary restriction',resolved)
        past['readiness_answers']=dict.fromkeys(('symptoms','clinician_limits','pain_injury_illness','other_uncertainty'),'no')
        self.assertIsNone(readiness_concern(past))
        self.assertIsNotNone(readiness_concern(context('wheelchair use',resolved),feedback='new dizziness'))
        self.assertIsNotNone(readiness_concern(context('wheelchair use',None)))

    def test_rejects_forged_or_conflicting_capability_lists(self):
        cap=capability(['machine_row'])
        cap['avoid_exercises']=['machine_row']
        with self.assertRaises(ValueError):validate(cap)
        cap=capability(['invented_exercise'])
        with self.assertRaises(ValueError):validate(cap)
        cap=capability(['machine_row'])
        cap['version']=True
        with self.assertRaises(ValueError):validate(cap)

    def test_punctuated_absence_is_not_a_limitation(self):
        self.assertIsNone(readiness_concern(context('No pain or limitations.',None)))


if __name__=='__main__':unittest.main()
