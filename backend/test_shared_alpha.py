"""Single-app integration checks replacing the removed Stage 10 preview dispatcher.

The old compose/mount contract described a second application that no longer
exists. These checks exercise the original app's authenticated namespace.
"""
import unittest
import test_integrated_hypertrophy as integrated
from coaching.private_alpha.integrated import PREFIX


class SharedTests(unittest.TestCase):
    setUp = integrated.IntegratedHypertrophyTests.setUp
    tearDown = integrated.IntegratedHypertrophyTests.tearDown
    _identity = staticmethod(integrated.IntegratedHypertrophyTests._identity)

    def test_native_session_is_scoped_to_original_coaching_namespace(self):
        paths={rule.rule for rule in self.app.url_map.iter_rules()}
        self.assertIn(PREFIX+'/status',paths)
        self.assertNotIn('/api/private-alpha/status',paths)
        denied=self.client.get(PREFIX+'/status',headers={'Authorization':'Bearer unknown'})
        self.assertEqual(denied.status_code,401)
        allowed=self.client.get(PREFIX+'/status',headers={'Authorization':'Bearer owner-token'})
        self.assertEqual(allowed.status_code,200)

    def test_generation_and_acceptance_remain_independently_disabled(self):
        access=self.client.get(PREFIX+'/access',headers={'Authorization':'Bearer owner-token'})
        self.assertEqual(access.status_code,200)
        self.assertFalse(access.json['generation_enabled'])
        self.assertFalse(access.json['acceptance_allowed'])

    def test_another_account_cannot_read_owner_candidate(self):
        other=self.client.get(PREFIX+'/candidates/1',headers={'Authorization':'Bearer other-token'})
        self.assertIn(other.status_code,(403,404))

    def test_existing_application_route_survives_coaching_gate(self):
        self.assertEqual(self.client.get('/api/register').status_code,200)
        self.assertEqual(self.client.get(PREFIX+'/access',headers={'Authorization':'Bearer invalid'}).status_code,401)


if __name__=='__main__':unittest.main()
