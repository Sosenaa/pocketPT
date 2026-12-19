"""Durable application-wide limits for bounded hypertrophy generation."""
from contextlib import closing
import os

import database
from .accounting import RESERVE

MAX_MEMBERS = 4
MAX_BUDGET_NANO = MAX_MEMBERS * 3 * RESERVE


def spending_enabled():
    return os.environ.get('POCKETPT_HYPERTROPHY_SHARED_APPROVAL') == '1' and budget() > 0


def ensure_user(user_id):
    with closing(database.get_db_connection()) as con, con:
        if not con.execute('SELECT 1 FROM users WHERE id=?', (user_id,)).fetchone():
            raise ValueError('Account not found.')
        con.execute('INSERT OR IGNORE INTO alpha_state(owner_id) VALUES(?)', (user_id,))


def budget():
    try:
        value = int(os.environ.get('POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO', '0'))
    except ValueError:
        return 0
    return value if 0 < value <= MAX_BUDGET_NANO else 0


def reserve_approval(con, user_id, cap):
    """Record a grant inside the caller's transaction. Released grants no longer
    consume a slot, but their accounted provider costs remain charged to the ceiling."""
    ceiling = budget()
    if not spending_enabled():
        raise ValueError('Testing generation spending is disabled.')
    count, total = con.execute(
        """SELECT
             (SELECT COUNT(*) FROM alpha_generation_approvals WHERE status!='released'),
             (SELECT COALESCE(SUM(cap_nano),0) FROM alpha_generation_approvals WHERE status!='released')
             + (SELECT COALESCE(SUM(COALESCE(CASE WHEN r.status='accounted' THEN r.cost_nano END,r.reservation_nano)),0)
                  FROM alpha_generation_approvals a JOIN alpha_generation_requests r ON r.job_id=a.job_id
                 WHERE a.status='released')"""
    ).fetchone()
    if count >= MAX_MEMBERS or total + cap > ceiling:
        raise ValueError('The shared testing spending ceiling has been reached.')
