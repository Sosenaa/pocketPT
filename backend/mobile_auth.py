"""Revocable device sessions; only token hashes are persisted on the server."""
import hashlib
import re
import secrets
import time
import database
from werkzeug.security import check_password_hash

LIFETIME_SECONDS = 30 * 24 * 60 * 60


def _hash(header):
    if not isinstance(header, str) or not re.fullmatch(r"Bearer [A-Za-z0-9_-]{43}", header):
        return None
    return hashlib.sha256(header[7:].encode()).hexdigest()


def login_mobile(payload):
    username, password = payload.get("username"), payload.get("password")
    if not isinstance(username, str) or not isinstance(password, str) or not 1 <= len(username.strip()) <= 120 or not 1 <= len(password) <= 1024:
        raise ValueError("Enter your username and password.")
    con = database.get_db_connection()
    try:
        user = con.execute("SELECT id,username,name,password FROM users WHERE username=?", (username.strip().lower(),)).fetchone()
        if not user or not check_password_hash(user["password"], password):
            raise ValueError("Invalid username or password.")
        token, now = secrets.token_urlsafe(32), int(time.time())
        token_hash = _hash(f"Bearer {token}")
        with con:
            con.execute('BEGIN IMMEDIATE')
            latest=con.execute('SELECT password FROM users WHERE id=?',(user['id'],)).fetchone()
            if not latest or latest['password']!=user['password']:
                raise ValueError("Invalid username or password.")
            con.execute("DELETE FROM mobile_sessions WHERE expires_at<=?", (now,))
            con.execute("INSERT INTO mobile_sessions(token_hash,user_id,expires_at) VALUES(?,?,?)", (token_hash, user["id"], now + LIFETIME_SECONDS))
        has_profile = con.execute("SELECT 1 FROM user_details WHERE user_id=? LIMIT 1", (user["id"],)).fetchone() is not None
        from mobile_setup import pending
        return {"token": token, "expires_at": now + LIFETIME_SECONDS, "has_profile": has_profile,
                'setup_pending': pending(con, user['id']),
                "user": {"id": user["id"], "username": user["username"], "name": user["name"]}}
    finally:
        con.close()


def mobile_identity(header):
    token_hash = _hash(header)
    if token_hash is None:
        return None
    con = database.get_db_connection()
    try:
        row = con.execute("""SELECT u.id,u.username FROM mobile_sessions s JOIN users u ON u.id=s.user_id
            WHERE s.token_hash=? AND s.expires_at>?""", (token_hash, int(time.time()))).fetchone()
        return dict(row) if row else None
    finally:
        con.close()


def logout_mobile(header):
    token_hash = _hash(header)
    if token_hash:
        con = database.get_db_connection()
        try:
            with con:
                con.execute("DELETE FROM mobile_sessions WHERE token_hash=?", (token_hash,))
        finally:
            con.close()
