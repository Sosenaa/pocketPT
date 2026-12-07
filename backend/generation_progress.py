"""Small owned progress snapshots for synchronous plan requests, shared across workers.

One row per account, no user notes or model text. Progress is presentation only:
it never controls persistence, retries or whether a plan is accepted.
"""
from functools import wraps
import logging
import re
import sqlite3
import time
from flask import g, has_request_context, jsonify, make_response, request, session
import database

STAGES = {'reviewing', 'building', 'checking', 'refining', 'saving', 'meals',
          'ready', 'needs_information', 'unchanged', 'failed'}


def valid_id(value):
    return isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_-]{16,80}', value) is not None


def report(stage):
    if stage not in STAGES:
        raise ValueError('Unknown generation stage.')
    if not has_request_context() or not getattr(g, 'generation_id', None):
        return
    try:
        con = database.get_db_connection()
        try:
            with con:
                con.execute('UPDATE generation_progress SET stage=?,updated_at=? WHERE user_id=? AND request_id=?',
                            (stage, time.time(), session['id'], g.generation_id))
        finally:
            con.close()
    except sqlite3.Error:
        # A decorative status update must never discard an otherwise valid plan.
        logging.getLogger(__name__).warning('Could not update plan generation progress.')


def track_generation(function):
    """Apply after authentication; old clients without the header keep working."""
    @wraps(function)
    def tracked(*args, **kwargs):
        request_id = request.headers.get('X-PocketPT-Generation')
        if request_id is None:
            return function(*args, **kwargs)
        if not valid_id(request_id):
            return jsonify({'error': 'Invalid plan request identifier.'}), 400
        try:
            con = database.get_db_connection()
            try:
                with con:
                    con.execute('''INSERT INTO generation_progress(user_id,request_id,stage,updated_at)
                        VALUES(?,?,'reviewing',?) ON CONFLICT(user_id) DO UPDATE SET
                        request_id=excluded.request_id,stage=excluded.stage,updated_at=excluded.updated_at''',
                        (session['id'], request_id, time.time()))
            finally:
                con.close()
        except sqlite3.Error:
            logging.getLogger(__name__).warning('Could not start plan progress display.')
            return function(*args, **kwargs)
        g.generation_id = request_id
        try:
            response = make_response(function(*args, **kwargs))
        except Exception:
            report('failed')
            raise
        data = response.get_json(silent=True) or {}
        decision = data.get('programme', {}).get('decision')
        stage = ('needs_information' if decision == 'needs_information' or data.get('requires_information')
                 else 'failed' if response.status_code >= 400
                 else 'unchanged' if decision == 'keep' else 'ready')
        report(stage)
        return response
    return tracked


def read(user_id, request_id):
    if not valid_id(request_id):
        return None
    con = database.get_db_connection()
    try:
        row = con.execute('SELECT stage,updated_at FROM generation_progress WHERE user_id=? AND request_id=?',
                          (user_id, request_id)).fetchone()
        # Stale requests are not evidence of current activity after a server restart.
        return dict(row) if row and row['updated_at'] >= time.time()-300 else None
    finally:
        con.close()
