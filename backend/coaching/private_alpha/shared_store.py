"""Shared PocketPT database adapter for the experimental hypertrophy module.

The experimental records are namespaced and owned by a real PocketPT user ID,
but plans, workouts and set logs live in the same users.db as the rest of the
application. Schema installation is explicit; importing this module never
migrates a database.
"""
from contextlib import nullcontext, closing
import argparse
from pathlib import Path
from datetime import datetime, timezone

import database

TRAINING_DDL = '''
CREATE TABLE IF NOT EXISTS alpha_state(owner_id INTEGER PRIMARY KEY,revision INTEGER NOT NULL DEFAULT 0,assessment_id INTEGER,screen_id INTEGER,active_candidate INTEGER,paused INTEGER NOT NULL DEFAULT 0,legacy_fallback_plan_id INTEGER);
CREATE TABLE IF NOT EXISTS alpha_assessments(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,body_json TEXT NOT NULL,digest TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS alpha_screens(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,assessment_id INTEGER NOT NULL,body_json TEXT NOT NULL,digest TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS alpha_candidates(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,request_key TEXT NOT NULL,digest TEXT NOT NULL,assessment_id INTEGER NOT NULL,screen_id INTEGER NOT NULL,state_revision INTEGER NOT NULL,roadmap_id INTEGER,plan_id INTEGER,status TEXT NOT NULL,bundle_json TEXT NOT NULL,validation_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,UNIQUE(owner_id,request_key));
CREATE TABLE IF NOT EXISTS alpha_human_reviews(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,candidate_id INTEGER NOT NULL,digest TEXT NOT NULL,body_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS alpha_events(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,kind TEXT NOT NULL,from_candidate INTEGER,to_candidate INTEGER,body_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
'''


class SharedDatabaseStore:
    def __init__(self, owner_id: int):
        if type(owner_id) is not int or owner_id < 1:
            raise ValueError("A valid PocketPT account ID is required.")
        self.owner_id = owner_id
        self.synthetic = False

    @staticmethod
    def connect():
        return database.get_db_connection()

    @staticmethod
    def scope():
        return nullcontext()


def install(owner_id: int):
    """Explicitly install the additive experimental schema for one account."""
    if type(owner_id) is not int or owner_id < 1:
        raise ValueError("A valid PocketPT account ID is required.")
    from coaching.adapters.lifecycle_store import migrate_lifecycle
    from .generation import DDL as GENERATION_DDL

    with closing(database.get_db_connection()) as con:
        if not con.execute("SELECT 1 FROM users WHERE id=?", (owner_id,)).fetchone():
            raise ValueError("The selected PocketPT account does not exist.")
        migrate_lifecycle(con)
        with con:
            con.executescript(TRAINING_DDL)
            con.executescript(GENERATION_DDL)
            columns={row[1] for row in con.execute('PRAGMA table_info(alpha_state)')}
            if 'legacy_fallback_plan_id' not in columns:
                con.execute('ALTER TABLE alpha_state ADD COLUMN legacy_fallback_plan_id INTEGER')
            con.execute("INSERT OR IGNORE INTO alpha_state(owner_id) VALUES (?)", (owner_id,))
    return SharedDatabaseStore(owner_id)


def install_cohort_schema():
    """Explicit additive installation for the shared testing cohort."""
    from coaching.adapters.lifecycle_store import migrate_lifecycle
    from .generation import DDL as GENERATION_DDL
    with closing(database.get_db_connection()) as con:
        migrate_lifecycle(con)
        with con:
            con.executescript(TRAINING_DDL)
            con.executescript(GENERATION_DDL)
            columns={row[1] for row in con.execute('PRAGMA table_info(alpha_state)')}
            if 'legacy_fallback_plan_id' not in columns:
                con.execute('ALTER TABLE alpha_state ADD COLUMN legacy_fallback_plan_id INTEGER')
            con.execute('''CREATE TABLE IF NOT EXISTS hypertrophy_test_members (
                user_id INTEGER PRIMARY KEY, joined_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id))''')


def ensure_application_schema():
    """Install the shared additive schema once, with a verified backup if needed."""
    import sqlite3
    import tempfile
    with closing(database.get_db_connection()) as con:
        present = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        required = {'alpha_state','alpha_assessments','alpha_screens','alpha_candidates','alpha_human_reviews',
                    'alpha_events','alpha_generation_jobs','alpha_generation_approvals','alpha_generation_requests',
                    'coaching_review_reports','coaching_decision_keys','coaching_block_revisions'}
        if required <= present:
            return
        filename = con.execute('PRAGMA database_list').fetchone()[2]
        if filename:
            source = Path(filename).resolve()
            stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
            backup = source.with_name(source.stem + '-pre-coaching-' + stamp + '.db')
            with closing(sqlite3.connect(backup)) as target:
                con.backup(target)
                if target.execute('PRAGMA quick_check').fetchone()[0] != 'ok':
                    raise RuntimeError('Coaching database backup failed verification.')
    install_cohort_schema()


def main():
    parser = argparse.ArgumentParser(description="Explicitly install experimental coaching tables in PocketPT users.db.")
    parser.add_argument("install", choices=("install",))
    parser.add_argument("--owner-id", required=True, type=int)
    args = parser.parse_args()
    install(args.owner_id)
    print("Experimental coaching schema installed in the current PocketPT database; existing records were not replaced.")


if __name__ == "__main__":
    main()
