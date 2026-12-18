"""Resumable first-time setup. Generation leases do not hold SQLite locks."""
import time
import database


class SetupBusy(ValueError):
    pass


def migrate(con):
    con.execute('ALTER TABLE mobile_setup ADD COLUMN attempt INTEGER NOT NULL DEFAULT 0')


def require_claim(con, user_id, attempt):
    if attempt is not None and not con.execute(
        "SELECT 1 FROM mobile_setup WHERE user_id=? AND status='running' AND attempt=? AND lease_until>?",
        (user_id,attempt,time.time()),
    ).fetchone():
        raise SetupBusy('Setup was resumed in another request. Open your saved setup status.')


def renew(user_id, attempt):
    con=database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            require_claim(con,user_id,attempt)
            con.execute('UPDATE mobile_setup SET lease_until=? WHERE user_id=?',(time.time()+180,user_id))
    finally:
        con.close()


def pending(con, user_id):
    row = con.execute('SELECT status FROM mobile_setup WHERE user_id=?', (user_id,)).fetchone()
    return bool(row and row['status'] != 'complete')


def state(user_id):
    con = database.get_db_connection()
    try:
        row = con.execute('SELECT * FROM mobile_setup WHERE user_id=?', (user_id,)).fetchone()
        return {'status': row['status'] if row else 'not_started',
                'needs_meals': bool(row and row['needs_meals']),
                'training_ready': con.execute('SELECT 1 FROM training_plans WHERE user_id=? LIMIT 1', (user_id,)).fetchone() is not None,
                'meals_ready': con.execute('SELECT 1 FROM weekly_diet_plans WHERE user_id=? LIMIT 1', (user_id,)).fetchone() is not None}
    finally:
        con.close()


def begin(user_id, mode):
    if mode not in ('macros', 'meal_plan'):
        raise ValueError('Choose how you want to track nutrition.')
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            row = con.execute('SELECT * FROM mobile_setup WHERE user_id=?', (user_id,)).fetchone()
            if row and row['status'] == 'running' and row['lease_until'] > time.time():
                raise SetupBusy('Your plans are still being prepared. Wait a moment and retry.')
            if not row or row['status'] != 'complete':
                con.execute("INSERT INTO mobile_setup(user_id,status,needs_meals,lease_until) VALUES(?,'pending',?,0) ON CONFLICT(user_id) DO UPDATE SET status='pending',needs_meals=excluded.needs_meals,lease_until=0", (user_id, mode == 'meal_plan'))
    finally:
        con.close()
    return state(user_id)


def claim(user_id):
    con = database.get_db_connection()
    try:
        with con:
            con.execute('BEGIN IMMEDIATE')
            row = con.execute('SELECT * FROM mobile_setup WHERE user_id=?', (user_id,)).fetchone()
            if not row:
                raise ValueError('Save your setup details before preparing plans.')
            if row['status'] == 'complete':
                return None
            if row['status'] == 'running' and row['lease_until'] > time.time():
                raise SetupBusy('Your plans are still being prepared. Wait a moment and retry.')
            if not con.execute('SELECT 1 FROM user_details WHERE user_id=?', (user_id,)).fetchone():
                raise ValueError('Save your personal details first.')
            if not con.execute('SELECT 1 FROM nutrition_preferences WHERE user_id=?', (user_id,)).fetchone():
                raise ValueError('Save your nutrition preferences first.')
            attempt=row['attempt']+1
            con.execute("UPDATE mobile_setup SET status='running',lease_until=?,attempt=? WHERE user_id=?",
                        (time.time()+180,attempt,user_id))
            return attempt
    finally:
        con.close()


def finish(user_id, attempt, success):
    con = database.get_db_connection()
    try:
        with con:
            updated=con.execute("UPDATE mobile_setup SET status=?,lease_until=0 WHERE user_id=? AND status='running' AND attempt=? AND lease_until>?",
                                ('complete' if success else 'pending',user_id,attempt,time.time()))
            return updated.rowcount==1
    finally:
        con.close()
