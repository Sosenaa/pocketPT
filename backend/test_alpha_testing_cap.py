"""Synthetic checks for the default-off global private-alpha testing mode."""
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
            'POCKETPT_TRAINING_TEST_BUDGET_NANO': '0',
            'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE': '1',
        })
        self.env.start()
        self.addCleanup(self.env.stop)
        for n in range(5):
            self.con.execute('INSERT INTO alpha_generation_approvals VALUES(?,?,?,?)',
                             (str(n), str(n), 'consumed', cohort.MAX_BUDGET_NANO))

    def test_all_existing_and_new_accounts_bypass_only_cumulative_gates(self):
        cohort.reserve_approval(self.con, 1, 2 * cohort.RESERVE)
        cohort.reserve_approval(self.con, 2, 2 * cohort.RESERVE)
        self.con.execute("INSERT INTO users VALUES(3, 'newly_registered')")
        cohort.reserve_approval(self.con, 3, 2 * cohort.RESERVE)
        with self.assertRaisesRegex(ValueError, 'authenticated PocketPT account'):
            cohort.reserve_approval(self.con, 999, 2 * cohort.RESERVE)
        with self.assertRaisesRegex(ValueError, 'bounded generation job'):
            cohort.reserve_approval(self.con, 1, cohort.MAX_BUDGET_NANO)
        self.assertEqual(self.con.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0], 5)

    def test_disabling_mode_restores_normal_limits(self):
        with patch.dict(os.environ, {'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE': '0',
                                     'POCKETPT_TRAINING_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO)}):
            with self.assertRaisesRegex(ValueError, 'ceiling'):
                cohort.reserve_approval(self.con, 2, 2 * cohort.RESERVE)
        for value in ('0', '-1', 'invalid', str(cohort.MAX_BUDGET_NANO + 1)):
            with self.subTest(value=value), patch.dict(os.environ, {'POCKETPT_TRAINING_TEST_BUDGET_NANO': value}):
                self.assertTrue(cohort.spending_enabled())
                with patch.dict(os.environ, {'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE': '0'}):
                    self.assertFalse(cohort.spending_enabled())
                with self.assertRaisesRegex(ValueError, 'disabled'):
                    with patch.dict(os.environ, {'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE': '0'}):
                        cohort.reserve_approval(self.con, 1, 2 * cohort.RESERVE)

    def test_default_off_old_exemption_ignored_and_exact_job_reservation(self):
        with patch.dict(os.environ, {'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE': '0',
                                     'POCKETPT_TRAINING_TEST_CAP_BYPASS': '1',
                                     'POCKETPT_TRAINING_TEST_CAP_BYPASS_USERNAMES': 'owner',
                                     'POCKETPT_TRAINING_TEST_BUDGET_NANO': str(cohort.MAX_BUDGET_NANO)}):
            self.assertFalse(cohort.private_alpha_testing_mode())
            with self.assertRaisesRegex(ValueError, 'ceiling'):
                cohort.reserve_approval(self.con, 1, 2 * cohort.RESERVE)
        with patch.dict(os.environ, {'POCKETPT_TRAINING_SHARED_APPROVAL': '0'}):
            with self.assertRaisesRegex(ValueError, 'disabled'):
                cohort.reserve_approval(self.con, 1, 2 * cohort.RESERVE)
        for value in (True, 0, cohort.RESERVE, 3*cohort.RESERVE):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError,'bounded generation job'):
                cohort.reserve_approval(self.con, 1, value)

    def test_mode_does_not_require_a_cumulative_budget_variable(self):
        with patch.dict(os.environ, {'POCKETPT_TRAINING_PROGRAMMES_ENABLED':'1',
                                     'POCKETPT_TRAINING_GENERATION_ENABLED':'1'}):
            os.environ.pop('POCKETPT_TRAINING_TEST_BUDGET_NANO',None)
            self.assertTrue(cohort.generation_enabled('hypertrophy'))
            self.assertFalse(cohort.generation_enabled('strength'))
            with patch.dict(os.environ, {'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE':'0'}):
                self.assertFalse(cohort.generation_enabled('strength'))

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
            with patch.dict(os.environ, {'POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE':'0',
                                         'POCKETPT_TRAINING_TEST_BUDGET_NANO':str(cohort.MAX_BUDGET_NANO)}), ThreadPoolExecutor(max_workers=6) as pool:
                results=list(pool.map(reserve,range(6)))
            self.assertEqual(sum(results),cohort.MAX_MEMBERS)
            db=sqlite3.connect(path)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0],cohort.MAX_MEMBERS)
            db.close()

    def test_mode_allows_concurrent_new_accounts_past_historical_slots(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=os.path.join(tmp,'cap.sqlite')
            db=sqlite3.connect(path)
            db.executescript('''CREATE TABLE users(id INTEGER PRIMARY KEY,username TEXT);
                CREATE TABLE alpha_generation_approvals(id TEXT,job_id TEXT,status TEXT,cap_nano INTEGER);
                CREATE TABLE alpha_generation_requests(job_id TEXT,status TEXT,cost_nano INTEGER,reservation_nano INTEGER);''')
            db.executemany('INSERT INTO users VALUES(?,?)',[(n,f'new-{n}') for n in range(1,7)])
            db.commit()
            db.close()
            def reserve(n):
                con=sqlite3.connect(path,timeout=10)
                con.row_factory=sqlite3.Row
                try:
                    with con:
                        con.execute('BEGIN IMMEDIATE')
                        cohort.reserve_approval(con,n,2*cohort.RESERVE)
                        con.execute('INSERT INTO alpha_generation_approvals VALUES(?,?,?,?)',
                                    (str(n),str(n),'consumed',2*cohort.RESERVE))
                    return True
                finally:
                    con.close()
            with ThreadPoolExecutor(max_workers=6) as pool:
                self.assertEqual(list(pool.map(reserve,range(1,7))),[True]*6)
            db=sqlite3.connect(path)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM alpha_generation_approvals').fetchone()[0],6)
            db.close()


if __name__ == '__main__':
    unittest.main()
