"""Synthetic checks for the optional cumulative testing cap exception."""
import os
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from coaching.private_alpha import cohort


class TestingCapTests(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(':memory:')
        self.con.row_factory = sqlite3.Row
        self.addCleanup(self.con.close)
        self.con.executescript('''
            CREATE TABLE users(id INTEGER PRIMARY KEY, username TEXT NOT NULL);
            INSERT INTO users VALUES(1, 'owner'), (2, 'other');
            CREATE TABLE alpha_generation_approvals(id TEXT, job_id TEXT, status TEXT, cap_nano INTEGER);
            CREATE TABLE alpha_generation_requests(job_id TEXT, status TEXT, cost_nano INTEGER, reservation_nano INTEGER);
        ''')
        self.env = patch.dict(os.environ, {
            'POCKETPT_TRAINING_SHARED_APPROVAL': '1',
            'POCKETPT_TRAINING_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO),
            'POCKETPT_TRAINING_TEST_CAP_BYPASS': '1',
            'POCKETPT_TRAINING_TEST_CAP_BYPASS_USERNAMES': 'OWNER',
        })
        self.env.start()
        self.addCleanup(self.env.stop)
        for n in range(5):
            self.con.execute('INSERT INTO alpha_generation_approvals VALUES(?,?,?,?)',
                             (str(n), str(n), 'consumed', cohort.MAX_BUDGET_NANO))

    def test_named_owner_bypasses_only_cumulative_gates(self):
        cohort.reserve_approval(self.con, 1, 2 * cohort.RESERVE)
        with self.assertRaisesRegex(ValueError, 'ceiling'):
            cohort.reserve_approval(self.con, 2, 2 * cohort.RESERVE)
        with self.assertRaisesRegex(ValueError, 'ceiling'):
            cohort.reserve_approval(self.con, 999, 2 * cohort.RESERVE)
        with self.assertRaisesRegex(ValueError, 'bounded generation job'):
            cohort.reserve_approval(self.con, 1, cohort.MAX_BUDGET_NANO)
        self.assertEqual(self.con.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0], 5)

    def test_disabled_or_invalid_budget_cannot_bypass(self):
        with patch.dict(os.environ, {'POCKETPT_TRAINING_TEST_CAP_BYPASS': '0'}):
            with self.assertRaisesRegex(ValueError, 'ceiling'):
                cohort.reserve_approval(self.con, 1, 2 * cohort.RESERVE)
        for value in ('0', '-1', 'invalid'):
            with self.subTest(value=value), patch.dict(os.environ, {'POCKETPT_TRAINING_TEST_BUDGET_NANO': value}):
                with self.assertRaisesRegex(ValueError, 'disabled'):
                    cohort.reserve_approval(self.con, 1, 2 * cohort.RESERVE)

    def test_default_off_allowlist_isolation_and_exact_job_reservation(self):
        with patch.dict(os.environ, {'POCKETPT_TRAINING_TEST_CAP_BYPASS': '0'}):
            self.assertFalse(cohort.testing_cap_bypass(self.con, 1))
        with patch.dict(os.environ, {'POCKETPT_TRAINING_TEST_CAP_BYPASS_USERNAMES': 'other'}):
            self.assertFalse(cohort.testing_cap_bypass(self.con, 1))
            self.assertTrue(cohort.testing_cap_bypass(self.con, 2))
        for value in (True, 0, cohort.RESERVE, 3*cohort.RESERVE):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError,'bounded generation job'):
                cohort.reserve_approval(self.con, 1, value)

    def test_concurrent_reservations_share_the_transactional_ceiling(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=os.path.join(tmp,'cap.sqlite')
            db=sqlite3.connect(path)
            db.executescript('''CREATE TABLE users(id INTEGER PRIMARY KEY,username TEXT);
                INSERT INTO users VALUES(1,'owner'),(2,'other');
                CREATE TABLE alpha_generation_approvals(id TEXT,job_id TEXT,status TEXT,cap_nano INTEGER);
                CREATE TABLE alpha_generation_requests(job_id TEXT,status TEXT,cost_nano INTEGER,reservation_nano INTEGER);''')
            db.close()
            def reserve(n):
                con=sqlite3.connect(path,timeout=10)
                con.row_factory=sqlite3.Row
                try:
                    with con:
                        con.execute('BEGIN IMMEDIATE')
                        cohort.reserve_approval(con,2,2*cohort.RESERVE)
                        con.execute('INSERT INTO alpha_generation_approvals VALUES(?,?,?,?)',
                                    (str(n),str(n),'consumed',2*cohort.RESERVE))
                    return True
                except ValueError:
                    return False
                finally:
                    con.close()
            with patch.dict(os.environ, {'POCKETPT_TRAINING_TEST_CAP_BYPASS_USERNAMES':'owner'}), ThreadPoolExecutor(max_workers=6) as pool:
                results=list(pool.map(reserve,range(6)))
            self.assertEqual(sum(results),cohort.MAX_MEMBERS)
            db=sqlite3.connect(path)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0],cohort.MAX_MEMBERS)
            db.close()


if __name__ == '__main__':
    unittest.main()
