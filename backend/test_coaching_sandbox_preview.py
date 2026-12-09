from datetime import date
from flask import Flask,session
import unittest
from scripts.coaching_sandbox_preview import install_sandbox


class SandboxPreviewTests(unittest.TestCase):
    def setUp(self):
        self.app=Flask(__name__);self.app.secret_key='isolated-test-only';self.clock=[date(2026,11,24)]
        install_sandbox(self.app,lambda:(_ for _ in ()).throw(AssertionError('No database needed for denied test controls')),self.clock,date(2026,12,9))
        self.client=self.app.test_client()

    def test_guest_status_discloses_only_fixture_mode_and_denies_mutation(self):
        result=self.client.get('/api/coaching-sandbox/status').get_json()
        self.assertTrue(result['fixture_only']);self.assertFalse(result['paid_calls_enabled'])
        for path,body in (('/clock',{'date':'2026-12-09'}),('/seed-observations',{'confirm_synthetic':True})):
            self.assertEqual(self.client.post('/api/coaching-sandbox'+path,json=body).status_code,401)

    def test_clock_is_bounded_and_synthetic_seeding_requires_explicit_confirmation(self):
        with self.client.session_transaction() as s:s['id']=1
        for value in ('2026-12-10','2025-01-01','invalid'):
            self.assertEqual(self.client.post('/api/coaching-sandbox/clock',json={'date':value}).status_code,422)
        self.assertEqual(self.client.post('/api/coaching-sandbox/clock',json={'date':'2026-12-09'}).status_code,200)
        self.assertEqual(self.clock[0],date(2026,12,9))
        self.assertEqual(self.client.post('/api/coaching-sandbox/seed-observations',json={}).status_code,422)


if __name__=='__main__':unittest.main()
