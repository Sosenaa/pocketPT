"""Shared-code access and durable spending limits for the private test cohort."""
from contextlib import closing
from hmac import compare_digest
import os

import database
from .accounting import RESERVE

MAX_MEMBERS = 4
MAX_BUDGET_NANO = MAX_MEMBERS * 3 * RESERVE


def enabled():
    return os.environ.get('POCKETPT_HYPERTROPHY_TEST_COHORT') == '1'


def budget():
    try:
        value = int(os.environ.get('POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO', '0'))
    except ValueError:
        return 0
    return value if 0 < value <= MAX_BUDGET_NANO else 0


def member(con, user_id):
    return bool(con.execute('SELECT 1 FROM hypertrophy_test_members WHERE user_id=?', (user_id,)).fetchone())


def join(user_id, code):
    secret = os.environ.get('POCKETPT_HYPERTROPHY_TEST_CODE', '')
    if not enabled() or len(secret) < 24 or not isinstance(code, str) or not compare_digest(code, secret):
        raise ValueError('The testing access code is unavailable or incorrect.')
    with closing(database.get_db_connection()) as con, con:
        con.execute('BEGIN IMMEDIATE')
        if not con.execute('SELECT 1 FROM users WHERE id=?', (user_id,)).fetchone():
            raise ValueError('Account not found.')
        if not member(con, user_id):
            if con.execute('SELECT COUNT(*) FROM hypertrophy_test_members').fetchone()[0] >= MAX_MEMBERS:
                raise ValueError('All four testing places are in use.')
            con.execute('INSERT INTO hypertrophy_test_members(user_id) VALUES(?)', (user_id,))
        con.execute('INSERT OR IGNORE INTO alpha_state(owner_id) VALUES(?)', (user_id,))


def reserve_approval(con, user_id, cap):
    """Called inside the existing immediate approval transaction. Never refund grants."""
    ceiling = budget()
    if not enabled() or not ceiling or not member(con, user_id):
        raise ValueError('Testing generation spending is disabled.')
    count, total = con.execute('SELECT COUNT(*),COALESCE(SUM(cap_nano),0) FROM alpha_generation_approvals WHERE owner_id IN (SELECT user_id FROM hypertrophy_test_members)').fetchone()
    if con.execute('SELECT 1 FROM alpha_generation_approvals WHERE owner_id=?', (user_id,)).fetchone():
        raise ValueError('This account has already used its testing generation approval.')
    if count >= MAX_MEMBERS or total + cap > ceiling:
        raise ValueError('The shared testing spending ceiling has been reached.')
