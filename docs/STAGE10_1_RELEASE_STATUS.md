# Stage 10.1 — Release status, 13 December 2026

- Existing Render service: `pocketPT`, Frankfurt, Starter USD7/month, 0.5 CPU,
  512 MB, one instance. Recent memory chart approximately 15%, CPU near idle;
  capacity appears sufficient for a bounded owner trial, not load-tested proof.
- Existing build: `pip install -r requirements.txt`; start:
  `gunicorn --pythonpath backend backend.app:app --bind 0.0.0.0:$PORT`.
  Source `main`, deployed commit `5fe61e69266041ffda2a80e81b2acdfa7cd1727c`.
- No disk, secret-file database or external DB configuration. Production uses
  relative `users.db`; current filesystem is ephemeral. No-cost persistent reuse
  therefore cannot satisfy the storage requirement as configured.
- Cheapest proposed suitable option: reuse compute and add a **1 GB disk,
  USD0.25/month extra**. Separate service remains an alternative at USD7.25/month
  extra. No disk/service/upgrade was purchased.
- Prepared shared WSGI mount `/private-alpha`, separate alpha database/secrets,
  optional mount kill switch, unchanged ordinary production routing. Mobile
  accepts the shared origin ONLY with this namespace and verifies alpha health.
  Root production API is still refused. Vercel auto-preview disabled for the
  development branch in its proposed source configuration; nothing pushed.
  Proposed deployment source: `codex/stage9-private-alpha-foundation`, with no
  merge into main and no production-model configuration change.
- Focused actual checks: three synthetic backend namespace/authentication/isolation
  tests pass; five mobile isolation/configuration tests pass; TypeScript passes.
  An alpha startup error is isolated to its namespace; existing routes stay up.
  Stage 10's 137 passing tests remain the baseline, not rerun unnecessarily.
- No Linux deployment test or physical-phone verification performed. No APK
  submitted, paid generation dispatched, owner programme prepared or activated.

Before any disk attachment/redeploy, preserve the existing production SQLite
database using its online backup API during an approved write freeze. Transfer
over authenticated encrypted SSH/SFTP to a private ignored local backup directory,
verify integrity/counts/hash, then restore the same data to
`/var/data/production/users.db` on the new disk. Do not proceed unless backup,
transfer access and restoration are verified. No production schema migration is
proposed. Alpha storage is separately `/var/data/.private-alpha/owner/alpha.sqlite3`.

The prepared shared start script refuses a missing preserved production database
and never overwrites an unexpected file. Restoring the old deployed commit must
retain the disk and use a start-command wrapper that links `users.db` to the
preserved disk file **before** starting the original Gunicorn command; simply
reverting the commit/start command would recreate an empty ephemeral database.
Turning off `POCKETPT_PRIVATE_ALPHA_MOUNT` removes alpha routing without changing
ordinary routes. Do not delete/reset data or journals for rollback.

Rollback start command after restoring the original deployed source commit:

```bash
test -s /var/data/production/users.db && (test -L users.db || ln -s /var/data/production/users.db users.db) && test "$(readlink -f users.db)" = /var/data/production/users.db && exec gunicorn --pythonpath backend backend.app:app --bind "0.0.0.0:$PORT"
```

Owner approval is needed for the USD0.25/month disk, that specific shared-backend
deployment and database-preservation procedure, and copying the private-preview
login hash/assessment/readiness via HTTPS into the existing service's private
environment/storage. No such transfer has occurred. After approval, verify SSH
access, Linux execution, persistence and HTTPS before using the existing free Expo
allowance to publish the separate `com.sosenaa.pocketpt.alpha` APK.

First programme remains separately opt-in: prepare the exact saved-assessment job
in the app; request owner approval for that job, Luna Low, three requests maximum,
USD1.794375 cap subject to current price/request preflight. No consumed approval
may be reused. Individual review and explicit acceptance remain mandatory.
