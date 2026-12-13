#!/usr/bin/env bash
set -euo pipefail
export PYTHONPATH=backend
export PYTHONDONTWRITEBYTECODE=1
# Requires approved, independently verified preservation of the existing database
# BEFORE any disk attachment/redeploy. Never create an empty replacement here.
preserved=/var/data/production/users.db
if [[ ! -s "$preserved" ]]; then
  echo 'Verified preserved production database required; refusing startup.' >&2
  exit 1
fi
if [[ -e users.db || -L users.db ]]; then
  if [[ "$(readlink -f users.db)" != "$preserved" ]]; then
    echo 'Unexpected production database path; refusing overwrite.' >&2
    exit 1
  fi
else
  ln -s "$preserved" users.db
fi
if [[ "${POCKETPT_PRIVATE_ALPHA_MOUNT:-0}" == '1' ]]; then
  if ! python -B -m coaching.private_alpha.bootstrap install; then
    echo 'Alpha bootstrap failed; disabling its mount and retaining ordinary routes.' >&2
    export POCKETPT_PRIVATE_ALPHA_MOUNT=0
  fi
fi
exec gunicorn --pythonpath backend 'coaching.private_alpha.shared:create_app()' \
  --bind "0.0.0.0:${PORT:?PORT is required}" --workers 1 --threads 4 --timeout 180
