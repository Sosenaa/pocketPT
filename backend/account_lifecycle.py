"""Account-specific verification, session revocation and private exports."""
from contextlib import closing
from email.message import EmailMessage
import hashlib
import json
import os
import re
import secrets
import smtplib
import ssl
import time

from werkzeug.security import check_password_hash, generate_password_hash

import database


def migrate(con):
    con.execute('''CREATE TABLE IF NOT EXISTS account_security (
        user_id INTEGER PRIMARY KEY, session_version INTEGER NOT NULL DEFAULT 0,
        verified_email TEXT)''')
    con.execute('''CREATE TABLE IF NOT EXISTS account_tokens (
        digest TEXT PRIMARY KEY, user_id INTEGER NOT NULL, purpose TEXT NOT NULL,
        email TEXT NOT NULL, expires INTEGER NOT NULL, used INTEGER NOT NULL DEFAULT 0)''')
    con.execute('CREATE INDEX IF NOT EXISTS account_tokens_owner ON account_tokens(user_id,purpose,expires)')
    con.execute('''CREATE TABLE IF NOT EXISTS account_attempts (
        scope TEXT PRIMARY KEY, window INTEGER NOT NULL, attempts INTEGER NOT NULL)''')
    con.execute('CREATE TABLE IF NOT EXISTS deleted_account_tombstones(user_id INTEGER PRIMARY KEY, deleted_at INTEGER NOT NULL)')


def _digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def _attempt(con, scope, maximum=5):
    window=int(time.time())//900
    con.execute('DELETE FROM account_attempts WHERE window<?',(window-1,))
    key=_digest(scope)
    con.execute('''INSERT INTO account_attempts VALUES(?,?,1) ON CONFLICT(scope)
        DO UPDATE SET window=excluded.window,attempts=CASE WHEN window=excluded.window THEN attempts+1 ELSE 1 END''',
        (key,window))
    return con.execute('SELECT attempts FROM account_attempts WHERE scope=?',(key,)).fetchone()[0]<=maximum


def username_value(value):
    if not isinstance(value,str) or not 1<=len(value.strip())<=120:
        raise ValueError('Enter your username.')
    return value.strip().lower()


def email_value(value):
    if not isinstance(value,str) or len(value.strip())>254 or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',value.strip()):
        raise ValueError('Enter a valid email address.')
    return value.strip()


def password_value(value):
    if not isinstance(value,str) or not 8<=len(value)<=1024:
        raise ValueError('Use at least eight characters for your password.')
    return value


def mail_ready():
    return bool(os.environ.get('POCKETPT_SMTP_HOST') and os.environ.get('POCKETPT_SMTP_FROM'))


def send_code(email, code, purpose):
    message=EmailMessage()
    message['To']=email
    message['From']=os.environ['POCKETPT_SMTP_FROM']
    message['Subject']='PocketPT account code'
    action='change your password' if purpose=='recover' else 'verify your email'
    message.set_content(f'Use this code in PocketPT to {action}:\n\n{code}\n\nIt expires in 15 minutes. If you did not request it, ignore this email.')
    with smtplib.SMTP_SSL(os.environ['POCKETPT_SMTP_HOST'],int(os.environ.get('POCKETPT_SMTP_PORT','465')),
                          timeout=8,context=ssl.create_default_context()) as client:
        if os.environ.get('POCKETPT_SMTP_USERNAME'):
            client.login(os.environ['POCKETPT_SMTP_USERNAME'],os.environ['POCKETPT_SMTP_PASSWORD'])
        client.send_message(message)


def _verified(con,user_id,password):
    user=con.execute('SELECT * FROM users WHERE id=?',(user_id,)).fetchone()
    if (not user or not isinstance(password,str) or len(password)>1024
            or not check_password_hash(user['password'],password)):
        raise ValueError('Check your current password.')
    return user


def _save_code(con,user_id,purpose,email):
    code=secrets.token_urlsafe(24)
    con.execute('DELETE FROM account_tokens WHERE user_id=? AND purpose=?',(user_id,purpose))
    con.execute('INSERT INTO account_tokens VALUES(?,?,?,?,?,0)',(_digest(code),user_id,purpose,email,int(time.time())+900))
    return code


def request_recovery(username, address):
    username=username_value(username)
    recipient=None
    with closing(database.get_db_connection()) as con,con:
        con.execute('BEGIN IMMEDIATE')
        allowed_address=_attempt(con,'recovery-address:'+address,15)
        allowed_name=_attempt(con,'recovery-name:'+username)
        if allowed_address and allowed_name:
            user=con.execute('''SELECT u.id,u.email FROM users u JOIN account_security s ON u.id=s.user_id
                            WHERE u.username=? AND s.verified_email=u.email''',(username,)).fetchone()
            if user and mail_ready():
                recipient=user['email']
                code=_save_code(con,user['id'],'recover',recipient)
    if recipient:
        send_code(recipient,code,'recover')


def request_email(user_id,password,email):
    email=email_value(email)
    if not mail_ready():
        raise RuntimeError('Email verification is temporarily unavailable.')
    with closing(database.get_db_connection()) as con,con:
        con.execute('BEGIN IMMEDIATE')
        permitted=_attempt(con,f'email:{user_id}')
    if not permitted:
        raise ValueError('Wait before requesting another email code.')
    with closing(database.get_db_connection()) as con,con:
        con.execute('BEGIN IMMEDIATE')
        _verified(con,user_id,password)
        code=_save_code(con,user_id,'email',email)
    send_code(email,code,'email')


def _consume(con,code,purpose,user_id=None):
    if not isinstance(code,str) or not re.fullmatch(r'[A-Za-z0-9_-]{32}',code.strip()):
        raise ValueError('Enter the full code from your email.')
    digest=_digest(code.strip())
    entry=con.execute('SELECT * FROM account_tokens WHERE digest=? AND purpose=? AND used=0 AND expires>?',
                      (digest,purpose,int(time.time()))).fetchone()
    if not entry or (user_id is not None and entry['user_id']!=user_id):
        raise ValueError('The code is invalid or has expired.')
    con.execute('UPDATE account_tokens SET used=1 WHERE digest=?',(digest,))
    return entry


def _revoke(con,user_id):
    con.execute('DELETE FROM mobile_sessions WHERE user_id=?',(user_id,))
    con.execute('''INSERT INTO account_security(user_id,session_version) VALUES(?,1)
        ON CONFLICT(user_id) DO UPDATE SET session_version=session_version+1''',(user_id,))


def reset_password(code,password,address):
    password=password_value(password)
    with closing(database.get_db_connection()) as con,con:
        con.execute('BEGIN IMMEDIATE')
        permitted=_attempt(con,'reset:'+address,12)
    if not permitted:
        raise ValueError('Wait before trying another code.')
    with closing(database.get_db_connection()) as con,con:
        con.execute('BEGIN IMMEDIATE')
        entry=_consume(con,code,'recover')
        verified=con.execute('''SELECT 1 FROM users u JOIN account_security s ON u.id=s.user_id
            WHERE u.id=? AND u.email=? AND s.verified_email=u.email''',(entry['user_id'],entry['email'])).fetchone()
        if not verified:
            raise ValueError('The code is invalid or has expired.')
        con.execute('UPDATE users SET password=? WHERE id=?',(generate_password_hash(password),entry['user_id']))
        _revoke(con,entry['user_id'])


def change_account(user_id,password,*,new_password=None,code=None):
    with closing(database.get_db_connection()) as con,con:
        con.execute('BEGIN IMMEDIATE')
        _verified(con,user_id,password)
        if code is not None:
            entry=_consume(con,code,'email',user_id)
            con.execute('UPDATE users SET email=? WHERE id=?',(entry['email'],user_id))
            con.execute('''INSERT INTO account_security(user_id,verified_email) VALUES(?,?)
                ON CONFLICT(user_id) DO UPDATE SET verified_email=excluded.verified_email''',(user_id,entry['email']))
            con.execute("DELETE FROM account_tokens WHERE user_id=? AND purpose='recover'",(user_id,))
        elif new_password is not None:
            con.execute('UPDATE users SET password=? WHERE id=?',(generate_password_hash(password_value(new_password)),user_id))
            con.execute("DELETE FROM account_tokens WHERE user_id=?",(user_id,))
        _revoke(con,user_id)


EXPORT_TABLES=('user_details','nutrition_preferences','food_diary_entries','food_day_status',
               'daily_nutrition_targets','exercise_completions','completed_workouts','weight_checkins',
               'weekly_checkins','tracking_preferences','personal_barcode_foods','shopping_custom_items',
               'coaching_review_reports','daily_diet_plans','diets','training_adjustments',
               'exercise_logs','exercise_replacements','coaching_profiles','coaching_reviews',
               'coaching_requests','coaching_roadmaps','coaching_decisions',
               'coaching_roadmap_revisions','coaching_block_revisions','alpha_assessments',
               'alpha_screens','alpha_candidates','alpha_human_reviews','alpha_events',
               'shopping_plan_checks','shopping_range_checks','meal_plan_commits','issue_reports')

EXPORT_OWNER_COLUMN={name:('owner_id' if name.startswith('alpha_') else 'user_id') for name in EXPORT_TABLES}
EXPORT_OWNER_COLUMN['coaching_requests']='user_id'
EXPORT_OWNER_COLUMN['coaching_roadmaps']='user_id'
EXPORT_OWNER_COLUMN['coaching_decisions']='user_id'
EXPORT_OWNER_COLUMN['coaching_roadmap_revisions']='user_id'
EXPORT_OWNER_COLUMN['coaching_block_revisions']='user_id'


def export_account(user_id,password):
    with closing(database.get_db_connection()) as con,con:
        con.execute('BEGIN')
        user=_verified(con,user_id,password)
        export={'schema_version':2,'account':{key:user[key] for key in ('username','name','lastname','email')}}
        tables={row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        for table in EXPORT_TABLES:
            if table in tables:
                owner=EXPORT_OWNER_COLUMN[table]
                columns={row[1] for row in con.execute(f'PRAGMA table_info({table})')}
                if owner not in columns:raise RuntimeError('Account export ownership contract changed.')
                rows=[dict(row) for row in con.execute(f'SELECT * FROM {table} WHERE {owner}=?',(user_id,))]
                if table=='coaching_requests':
                    rows=[{k:v for k,v in row.items() if k not in ('context_json','result_json')} for row in rows]
                if table=='alpha_candidates':
                    rows=[{k:v for k,v in row.items() if k not in ('validation_json',)} for row in rows]
                export[table]=rows
        export['training_plans']=[dict(row) for row in con.execute('SELECT id,user_id,plan_name,effective_from,created_at,coaching_json FROM training_plans WHERE user_id=?',(user_id,))]
        export['weekly_diet_plans']=[dict(row) for row in con.execute('SELECT id,user_id,plan_json,created_at FROM weekly_diet_plans WHERE user_id=?',(user_id,))]
        linked={
            'workouts':('SELECT w.* FROM workouts w JOIN training_plans p ON p.id=w.plan_id WHERE p.user_id=?',),
            'exercises':('SELECT e.* FROM exercises e JOIN workouts w ON w.id=e.workout_id JOIN training_plans p ON p.id=w.plan_id WHERE p.user_id=?',),
            'diet_days':('SELECT d.* FROM diet_days d JOIN diets p ON p.id=d.diet_id WHERE p.user_id=?',),
            'meal':('SELECT m.* FROM meal m JOIN diet_days d ON d.id=m.diet_day_id JOIN diets p ON p.id=d.diet_id WHERE p.user_id=?',),
            'ingredients':('SELECT i.* FROM ingredients i JOIN meal m ON m.id=i.meal_id JOIN diet_days d ON d.id=m.diet_day_id JOIN diets p ON p.id=d.diet_id WHERE p.user_id=?',),
        }
        for table,(query,) in linked.items():
            export[table]=[dict(row) for row in con.execute(query,(user_id,))] if table in tables else []
        export['readiness']=[json.loads(row['body_json']) for row in export.get('alpha_screens',[])]
        return export


def delete_account(user_id,password):
    if os.environ.get('POCKETPT_ACCOUNT_DELETION_ENABLED')!='1':
        raise RuntimeError('Online deletion is temporarily unavailable.')
    with closing(database.get_db_connection()) as con,con:
        con.execute('BEGIN IMMEDIATE')
        _verified(con,user_id,password)
        tables={row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if 'alpha_generation_jobs' in tables and con.execute(
            "SELECT 1 FROM alpha_generation_jobs WHERE owner_id=? AND status IN ('running','queued')",(user_id,)).fetchone():
            raise ValueError('Training is being prepared. Wait until it finishes before deleting your account.')
        con.execute('INSERT INTO deleted_account_tombstones VALUES(?,?)',(user_id,int(time.time())))
        # Keep only anonymous reservation amounts so deleting an account never replenishes the shared allowance.
        if 'alpha_generation_approvals' in tables:
            grants=con.execute('SELECT id,job_id FROM alpha_generation_approvals WHERE owner_id=?',(user_id,)).fetchall()
            for grant in grants:
                con.execute('DELETE FROM alpha_generation_requests WHERE job_id=?',(grant['job_id'],))
                con.execute("UPDATE alpha_generation_approvals SET owner_id=0,job_id=?,source='Deleted account reservation' WHERE id=?",
                            (secrets.token_hex(16),grant['id']))
        con.execute('DELETE FROM ingredients WHERE meal_id IN (SELECT m.id FROM meal m JOIN diet_days d ON d.id=m.diet_day_id JOIN diets p ON p.id=d.diet_id WHERE p.user_id=?)',(user_id,))
        con.execute('DELETE FROM meal WHERE diet_day_id IN (SELECT d.id FROM diet_days d JOIN diets p ON p.id=d.diet_id WHERE p.user_id=?)',(user_id,))
        con.execute('DELETE FROM diet_days WHERE diet_id IN (SELECT id FROM diets WHERE user_id=?)',(user_id,))
        con.execute('DELETE FROM exercises WHERE workout_id IN (SELECT w.id FROM workouts w JOIN training_plans p ON p.id=w.plan_id WHERE p.user_id=?)',(user_id,))
        con.execute('DELETE FROM workouts WHERE plan_id IN (SELECT id FROM training_plans WHERE user_id=?)',(user_id,))
        # Only schema-owned identifiers are interpolated and every deletion is owner scoped.
        for table in sorted(tables-{'users','deleted_account_tombstones','alpha_generation_approvals','sqlite_sequence'}):
            if not re.fullmatch(r'[a-z_][a-z_0-9]*',table):
                continue
            columns={row[1] for row in con.execute(f'PRAGMA table_info({table})')}
            column='user_id' if 'user_id' in columns else 'owner_id' if 'owner_id' in columns else None
            if column:
                con.execute(f'DELETE FROM {table} WHERE {column}=?',(user_id,))
        con.execute('DELETE FROM users WHERE id=?',(user_id,))
