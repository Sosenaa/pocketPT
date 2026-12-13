#!/usr/bin/env bash
set -euo pipefail
# One process owns the SQLite spending journal and in-process generation worker.
# No production application import, migration or publicly exposed dev server.
export PYTHONPATH=backend
export PYTHONDONTWRITEBYTECODE=1
python -B -m coaching.private_alpha.bootstrap install
exec gunicorn 'coaching.private_alpha.wsgi:create_app()' \
  --bind "0.0.0.0:${PORT:?PORT is required}" \
  --workers 1 --threads 4 --timeout 180 --graceful-timeout 30 \
  --access-logfile - --error-logfile -
