"""Non-sensitive mobility descriptor and concern-question fixtures."""
import unittest

from coaching.disciplines.hypertrophy_readiness import readiness_concern


class ReadinessQuestionTests(unittest.TestCase):
    def test_mobility_descriptor_requests_capability_facts_without_clearing_hold(self):
        context={'profile':{'limitations':'Wheelchair user; training capabilities not yet recorded',
                            'baseline':''},'checkins':[]}
        result=readiness_concern(context)
        self.assertEqual(result['status'],'needs_information')
        self.assertTrue(any('accessible equipment' in question for question in result['questions']))

    def test_no_reported_limitation_has_no_free_text_concern(self):
        self.assertIsNone(readiness_concern({'profile':{'limitations':'no limitations','baseline':''},'checkins':[]}))


if __name__=='__main__':
    unittest.main()
