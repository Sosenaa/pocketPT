#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
export PYTHONPATH=backend
export PYTHONDONTWRITEBYTECODE=1

database=/var/data/production/users.db
export POCKETPT_DB_PATH="$database"
if [[ ! -s "$database" ]]; then
  echo 'Preserved PocketPT database on the Render disk is required; refusing startup.' >&2
  exit 1
fi

if [[ -e users.db || -L users.db ]]; then
  if [[ "$(readlink -f users.db)" != "$database" ]]; then
    echo 'Unexpected users.db path; refusing to replace it.' >&2
    exit 1
  fi
else
  ln -s "$database" users.db
fi

exec gunicorn --pythonpath backend app:app \
  --bind "0.0.0.0:${PORT:?PORT is required}" --workers 1 --threads 4 --timeout 180
