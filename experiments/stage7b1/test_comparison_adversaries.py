"""Additional provenance/whole-programme comparison adversaries; no new solves."""
from copy import deepcopy
import unittest
from . import test_selection as selection
from .comparison import bundle,validate

class ComparisonAdversaries(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        selection.SelectionTests.setUpClass();cls.record=deepcopy(selection.SelectionTests.record)
    @classmethod
    def tearDownClass(cls):selection.SelectionTests.tearDownClass()
    def response(self,rs):return selection.SelectionTests.decision(self,rs)
    def test_unknown_exercise_without_day_is_still_rejected(self):
        rs=[self.record];d=self.response(rs);d['concerns']=[{'candidate':'R','class':'material_coaching_concern','day':'','exercise_key':'invented_exercise','fact_path':['demand','weekly','deadlift_sets'],'value':6}]
        with self.assertRaises(ValueError):validate(rs,d)
    def test_legitimate_day_only_concern_is_expressible(self):
        rs=[self.record];d=self.response(rs);d['concerns']=[{'candidate':'R','class':'context_dependent_opportunity','day':'Tuesday','exercise_key':'','fact_path':['demand','days','Tuesday','deadlift_sets'],'value':3}]
        self.assertFalse(validate(rs,d)['accepted'])
    def test_constructor_latency_is_not_an_independent_coaching_fact(self):
        rs=[self.record];b=bundle(rs)
        self.assertNotIn('constructor_seconds',b['facts']['R']['programme']['metrics'])
    def test_uncorroborated_calibration_flags_not_taken_as_observations(self):
        r=deepcopy(self.record);r['result']['construction']['calibration']=[{'status':'invented_actual_effect'}]
        b=bundle([r]);self.assertNotIn('calibration_statuses',b['facts']['R']['programme'])
    def test_all_reconsideration_must_cover_all_candidates(self):
        other=deepcopy(self.record);other['kind']='K';rs=[self.record,other];d=self.response(rs)
        d.update(decision='all_require_reconsideration',interpretation='all_need_reconsideration',concerns=[{'candidate':'R','class':'material_coaching_concern','day':'','exercise_key':'','fact_path':['demand','weekly','deadlift_sets'],'value':6}])
        with self.assertRaises(ValueError):validate(rs,d)
    def test_contradictory_interpretation_rejected(self):
        rs=[self.record];d=self.response(rs);d['interpretation']='all_need_reconsideration'
        with self.assertRaises(ValueError):validate(rs,d)

if __name__=='__main__':unittest.main(verbosity=2)
