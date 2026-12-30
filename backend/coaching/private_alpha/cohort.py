"""Durable application-wide limits for bounded hypertrophy generation."""
from contextlib import closing
import os

import database
from .accounting import RESERVE

MAX_MEMBERS = 4
MAX_BUDGET_NANO = MAX_MEMBERS * 2 * RESERVE
LEGACY_GRANT_SOURCE = 'Owner-approved application-wide testing budget'
RESISTANCE_GRANT_SOURCE = 'Owner-approved shared resistance testing budget'
ACTIVITY_GRANT_SOURCE = 'Owner-approved shared activity testing budget'

def setting(name, legacy):
    """An explicit training setting takes precedence over a deployment's old key."""
    return os.environ.get(name, os.environ.get(legacy, '0'))


def training_enabled():
    return setting('POCKETPT_TRAINING_PROGRAMMES_ENABLED', 'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED') == '1'


def generation_enabled(goal='hypertrophy'):
    if goal not in ('hypertrophy', 'strength', 'maintenance', 'mixed', 'endurance'):
        return False
    approved_scope = goal == 'hypertrophy' or (
        os.environ.get('POCKETPT_TRAINING_GENERATION_ENABLED') == '1'
        and os.environ.get('POCKETPT_TRAINING_SHARED_APPROVAL') == '1'
        and 'POCKETPT_TRAINING_TEST_BUDGET_NANO' in os.environ)
    return (training_enabled()
            and approved_scope
            and setting('POCKETPT_TRAINING_GENERATION_ENABLED', 'POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED') == '1'
            and spending_enabled())


def acceptance_enabled(goal='hypertrophy'):
    enabled = (setting('POCKETPT_TRAINING_ACCEPTANCE_ENABLED', 'POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCEPTANCE_ENABLED')
               if goal == 'hypertrophy' else os.environ.get('POCKETPT_TRAINING_ACCEPTANCE_ENABLED'))
    return training_enabled() and enabled == '1'


def spending_enabled():
    return setting('POCKETPT_TRAINING_SHARED_APPROVAL', 'POCKETPT_HYPERTROPHY_SHARED_APPROVAL') == '1' and budget() > 0


def ensure_user(user_id):
    with closing(database.get_db_connection()) as con, con:
        if not con.execute('SELECT 1 FROM users WHERE id=?', (user_id,)).fetchone():
            raise ValueError('Account not found.')
        con.execute('INSERT OR IGNORE INTO alpha_state(owner_id) VALUES(?)', (user_id,))


def budget():
    try:
        value = int(setting('POCKETPT_TRAINING_TEST_BUDGET_NANO', 'POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO'))
    except ValueError:
        return 0
    return value if 0 < value <= MAX_BUDGET_NANO else 0


def testing_cap_bypass(con, user_id):
    """Opt-in cumulative-cap exception for named, authenticated test owners only.

    A numeric account ID is taken from the server-owned store, never request data.
    The username allowlist is resolved against that same connection.
    """
    if os.environ.get('POCKETPT_TRAINING_TEST_CAP_BYPASS') != '1':
        return False
    names = {item.strip().casefold() for item in
             os.environ.get('POCKETPT_TRAINING_TEST_CAP_BYPASS_USERNAMES', '').split(',')
             if item.strip()}
    if not names or not spending_enabled():
        return False
    account = con.execute('SELECT username FROM users WHERE id=?', (user_id,)).fetchone()
    return bool(account and account['username'].casefold() in names)


def reserve_approval(con, user_id, cap):
    """Record a grant inside the caller's transaction. Released grants no longer
    consume a slot, but their accounted provider costs remain charged to the ceiling."""
    ceiling = budget()
    if not spending_enabled():
        raise ValueError('Testing generation spending is disabled.')
    if type(cap) is not int or cap != 2 * RESERVE:
        raise ValueError('Reserve exactly one bounded generation job.')
    if testing_cap_bypass(con, user_id):
        return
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
