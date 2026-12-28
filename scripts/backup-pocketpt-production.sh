test -n "$POCKETPT_DB_PATH" && test -d /var/data/production && python - "$POCKETPT_DB_PATH" /var/data/production <<'POCKETPT_BACKUP_PY'
"""Create and verify a PocketPT SQLite backup without starting the application."""
import argparse
import hashlib
import json
import os
import shutil
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory


def inspect(path):
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise SystemExit("SQLite integrity check failed")
        if db.execute("PRAGMA foreign_key_check").fetchone() is not None:
            raise SystemExit("SQLite foreign-key check failed")
        tables = {
            row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")
        }
        counts = {}
        for name in sorted(tables - {name for name in tables if name.startswith("sqlite_")}):
            quoted = '"' + name.replace('"', '""') + '"'
            counts[name] = db.execute(f"SELECT COUNT(*) FROM {quoted}").fetchone()[0]
        migrations = []
        if "pocketpt_schema_migrations" in tables:
            migrations = [row[0] for row in db.execute(
                "SELECT version FROM pocketpt_schema_migrations ORDER BY version"
            )]
    return counts, migrations


def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            checksum.update(block)
    return checksum.hexdigest()


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("backup_directory", type=Path)
args = parser.parse_args()
source = args.source.resolve(strict=True)
directory = args.backup_directory.resolve(strict=True)
if not source.is_file() or source.stat().st_size == 0 or not directory.is_dir():
    raise SystemExit("Select the existing PocketPT database and persistent backup directory")
required = {"users", "training_plans", "weekly_diet_plans", "mobile_sessions"}
stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
backup = directory / f"users-pre-issue-reports-{stamp}.db"

with closing(sqlite3.connect(source.as_uri() + "?mode=ro", uri=True, timeout=15)) as live:
    tables = {row[0] for row in live.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not required <= tables:
        raise SystemExit("The selected source is missing the established PocketPT schema")
    os.close(os.open(backup, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    with closing(sqlite3.connect(backup)) as saved:
        live.backup(saved, pages=128)
        if saved.execute("PRAGMA journal_mode=DELETE").fetchone() != ("delete",):
            raise SystemExit("Backup could not be finalized as a standalone SQLite file")

with backup.open("r+b") as handle:
    os.fsync(handle.fileno())
if os.name == "posix":
    parent = os.open(directory, os.O_RDONLY)
    try:
        os.fsync(parent)
    finally:
        os.close(parent)

counts, migrations = inspect(backup)
checksum = digest(backup)
with TemporaryDirectory(prefix="pocketpt-restore-check-", dir=directory) as temporary:
    restore = Path(temporary) / "restore.db"
    shutil.copyfile(backup, restore)
    if digest(restore) != checksum or inspect(restore) != (counts, migrations):
        raise SystemExit("Independent restore verification failed")

print(json.dumps({
    "backup_path": str(backup),
    "backup_utc": stamp,
    "bytes": backup.stat().st_size,
    "sha256": checksum,
    "integrity": "ok",
    "foreign_key_violations": 0,
    "restore_verified": True,
    "schema_versions": migrations,
    "table_counts": counts,
}, indent=2, sort_keys=True))
POCKETPT_BACKUP_PY
