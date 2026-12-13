#!/usr/bin/env bash
set -euo pipefail
export PYTHONPATH=backend
export PYTHONDONTWRITEBYTECODE=1
# Requires approved, independently verified preservation of the existing database
# BEFORE any disk attachment/redeploy. Never create an empty replacement here.
preserved=/var/data/production/users.db
seed=${POCKETPT_ALPHA_BOOTSTRAP_FILE:-/etc/secrets/pocketpt-alpha-bootstrap.json}
seed_args=()
if [[ -s "$seed" ]]; then
  # Safely quote and load only the owner-prepared, versioned seed variables.
  eval "$(python -B -m coaching.private_alpha.bootstrap print-seed-environment --seed "$seed")"
  seed_args=(--seed "$seed")
fi
if [[ "${POCKETPT_PRIVATE_ALPHA_MOUNT:-0}" == '1' && ! -s "$preserved" && -s "$seed" ]]; then
  # The seed path is supplied by Render's secret-file mount. The Python helper
  # verifies its manifest, restores SQLite atomically and loads alpha-only facts.
  python -B -m coaching.private_alpha.bootstrap restore-seed "${seed_args[@]}"
fi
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
  if ! python -B -m coaching.private_alpha.bootstrap install "${seed_args[@]}"; then
    echo 'Alpha bootstrap failed; disabling its mount and retaining ordinary routes.' >&2
    export POCKETPT_PRIVATE_ALPHA_MOUNT=0
  fi
fi
exec gunicorn --pythonpath backend 'coaching.private_alpha.shared:create_app()' \
  --bind "0.0.0.0:${PORT:?PORT is required}" --workers 1 --threads 4 --timeout 180
