"""Shared PocketPT database adapter for the experimental hypertrophy module.

The experimental records are namespaced and owned by a real PocketPT user ID,
but plans, workouts and set logs live in the same users.db as the rest of the
application. Schema installation is explicit; importing this module never
migrates a database.
"""
from contextlib import nullcontext, closing
import argparse

import database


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
    from .http import EXPERIMENTAL_DDL

    with closing(database.get_db_connection()) as con:
        if not con.execute("SELECT 1 FROM users WHERE id=?", (owner_id,)).fetchone():
            raise ValueError("The selected PocketPT account does not exist.")
        migrate_lifecycle(con)
        with con:
            con.executescript(EXPERIMENTAL_DDL)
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
    from .http import EXPERIMENTAL_DDL
    with closing(database.get_db_connection()) as con:
        migrate_lifecycle(con)
        with con:
            con.executescript(EXPERIMENTAL_DDL)
            con.executescript(GENERATION_DDL)
            columns={row[1] for row in con.execute('PRAGMA table_info(alpha_state)')}
            if 'legacy_fallback_plan_id' not in columns:
                con.execute('ALTER TABLE alpha_state ADD COLUMN legacy_fallback_plan_id INTEGER')
            con.execute('''CREATE TABLE IF NOT EXISTS hypertrophy_test_members (
                user_id INTEGER PRIMARY KEY, joined_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id))''')


def main():
    parser = argparse.ArgumentParser(description="Explicitly install experimental coaching tables in PocketPT users.db.")
    parser.add_argument("install", choices=("install",))
    parser.add_argument("--owner-id", required=True, type=int)
    args = parser.parse_args()
    install(args.owner_id)
    print("Experimental coaching schema installed in the current PocketPT database; existing records were not replaced.")


if __name__ == "__main__":
    main()
