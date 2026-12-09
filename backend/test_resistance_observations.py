from copy import deepcopy
from datetime import date
import unittest
from coaching.resistance.observations import exposures,comparable,trend
from coaching.resistance.assessment import validate_report
from coaching.contracts import CoachingError


def row(day='2026-12-07',key='barbell_bench',reps=10,weight=25):
    return {'exercise_id':1,'date':day,'is_complete':True,
        'prescription':{'exercise_key':key,'kind':'resistance','targets':[{'repeat':2,'reps_min':8,'reps_max':10,'set_type':'working'}]},
        'sets':[{'completed':True,'weight':weight,'reps':reps,'rpe':7} for _ in range(2)]}


class ObservationTests(unittest.TestCase):
    def test_measured_sets_variants_and_descriptive_trends(self):
        raw={'effective_from':'2026-12-08','recent_results':[row('2026-12-01',reps=8),row()]}
        rows=exposures(raw);self.assertEqual(len(rows),2)
        self.assertEqual(trend(rows)['status'],'improving')
        self.assertEqual(len(comparable(rows)),2)
        raw['recent_results'][0]['prescription']['exercise_key']='incline_barbell_press'
        self.assertEqual(len(comparable(exposures(raw))),1)

    def test_missing_partial_future_optional_and_warmup_do_not_earn_progress(self):
        raw={'effective_from':'2026-12-08','recent_results':[row()]}
        for value in (None,True,float('nan')):
            bad=deepcopy(raw);bad['recent_results'][0]['sets'][0]['weight']=value
            self.assertFalse(exposures(bad)[0].complete)
        future=deepcopy(raw);future['recent_results'][0]['date']='2026-12-09';self.assertEqual(exposures(future),[])
        warm=deepcopy(raw);warm['recent_results'][0]['prescription']['targets'][0]['set_type']='warmup'
        self.assertFalse(exposures(warm)[0].complete)
        optional=deepcopy(raw);optional['recent_results'][0]['prescription']['optional']=True
        self.assertEqual(exposures(optional),[])
        malformed=deepcopy(raw);malformed['recent_results'][0]['prescription']['targets'][0]['repeat']='two'
        self.assertFalse(exposures(malformed)[0].complete)

    def test_structured_reports_preserve_unknowns_units_and_provenance(self):
        report=validate_report({'schema_version':1,'observed_on':'2026-12-08'},date(2026,12,9))
        self.assertEqual(report['recovery'],'unknown');self.assertEqual(report['source'],'user_report')
        self.assertEqual(report['interruption_days'],0)
        for change in ({'schema_version':True},{'observed_on':'2026-12-10'},{'interruption_days':True},{'recovery':'cleared by AI'},
            {'exercise_feedback':[{'exercise_key':'barbell_bench','load_increment_kg':float('nan')}]}):
            with self.assertRaises(CoachingError):validate_report({'schema_version':1,'observed_on':'2026-12-08',**change},date(2026,12,9))


if __name__=='__main__':unittest.main()
