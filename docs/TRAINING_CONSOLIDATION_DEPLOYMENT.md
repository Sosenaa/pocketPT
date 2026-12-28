# PocketPT training consolidation — controlled private-alpha deployment

Prepared for operator approval only. **Nothing has been pushed, deployed or activated, and no paid provider request is authorised here.**

## 1. Target and prerequisites

- Service: existing Render `pocketpt` (Frankfurt, Starter USD7/month, 0.5 CPU / 512 MB), deployed from branch `codex/stage9-private-alpha-foundation`.
- Start command and process model are unchanged: `scripts/start-pocketpt-render.sh`, `gunicorn --pythonpath backend app:app --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 180`; persistent DB `/var/data/production/users.db`.
- Before any push: confirm Render **Auto-Deploy is Off** and no deploy is queued; record the currently live commit (`d38a2224d334ff9060a12278048d819ca87bb6fa` at last verification); confirm `POCKETPT_DB_PATH` resolves to `/var/data/production/users.db` and `/var/data/production` has room for a backup plus restore check.
- Operator read-only check required: effective production env vars (training flags and `POCKETPT_DB_PATH`), queued/running `alpha_generation_jobs`, and `alpha_generation_approvals` reservations. No operator credentials were available to this preparation.

## 2. Database backup (before deployment)

Run the byte-identical verified online-backup command `scripts/backup-pocketpt-production.sh` in the Render **Shell** tab:

```bash
test -n "$POCKETPT_DB_PATH" && test -d /var/data/production && python - "$POCKETPT_DB_PATH" /var/data/production < scripts/backup-pocketpt-production.sh
```

It opens the live DB read-only, uses SQLite's online backup API, writes a `0600` backup named `users-pre-issue-reports-<UTC stamp>.db` in `/var/data/production` (historical filename retained so the verified command is unchanged), checks `integrity_check`, `foreign_key_check`, table counts and migration rows, then verifies an independent temporary restore. Save the emitted JSON manifest privately; confirm `integrity: "ok"`, `foreign_key_violations: 0`, `restore_verified: true`, expected migrations `[1,2,3,4,5]` and account/training/food counts (27 Dec baseline: 9 accounts, 19 user details, 5 plans, 154 workouts, 512 exercises, 10 diary entries, 6 weekly diet plans). Stop if checks fail or counts are unexpected. Keep the verified backup on the persistent disk; use only an approved encrypted destination for any off-host copy.

## 3. Configuration flags — exact set

New names take precedence over legacy keys; an explicit `0` stays off (`backend/coaching/private_alpha/cohort.py`). Leave legacy keys unset or `0`. Provider is pinned in code to `gpt-6-luna`; no model override is required.

| Flag | Value for route deployment only | Value for separately approved hypertrophy live verification | Gate |
| --- | --- | --- | --- |
| `POCKETPT_TRAINING_PROGRAMMES_ENABLED` | `1` | `1` | Activates `/api/training/programmes/*` and `/api/training/programmes/access` |
| `POCKETPT_TRAINING_GENERATION_ENABLED` | `0` (or unset) | `1` | Paid generation; requires shared approval + budget |
| `POCKETPT_TRAINING_ACCEPTANCE_ENABLED` | `0` (or unset) | `1` only after candidate qualitative review | Explicit candidate publication |
| `POCKETPT_TRAINING_SHARED_APPROVAL` | `0` (or unset) | `1` | Spending ledger gate |
| `POCKETPT_TRAINING_TEST_BUDGET_NANO` | `0` (or unset) | `1196250000` (USD 1.19625 = one job; hard max `4785000000` / USD 4.785) | Durable reservation ceiling |

Route deployment without these four spending/acceptance flags leaves all existing accounts, programmes and logs functional and disables paid generation and acceptance.

**Scope limitation (must be acknowledged by the operator):** when `POCKETPT_TRAINING_TEST_BUDGET_NANO` is present with the generation and approval flags, `cohort.generation_enabled(goal)` also permits `strength`, `maintenance`, `mixed` and `endurance` goals — there is no flag that allows only hypertrophy generation. Therefore:

1. Perform paid hypertrophy live verification on the **separate authorised HTTPS test backend** with a disposable copy of the preserved DB, a one-job cap (`1196250000`) and only approved Build Muscle test accounts; keep production generation/acceptance flags off.
2. If a production paid test is ever approved instead, require explicit acknowledgement of this limitation, check zero outstanding reservations/jobs first, permit only one Build Muscle account/job, stop when the single reservation is committed, and verify `alpha_generation_approvals.source = 'Owner-approved application-wide testing budget'` with no other-goal grants.
3. No retries, no other training categories, no owner programme activation, no reuse of consumed approvals, and no further paid scope without a fresh explicit cap.

## 4. Rollback

- **Application rollback (preferred):** set the training generation/acceptance/approval/budget flags back to `0`, then manually redeploy the previous live commit `d38a2224d334ff9060a12278048d819ca87bb6fa`. Keep `/var/data/production/users.db` and all additive `alpha_*` / `coaching_*` tables; do not delete tables, reset journals or remove the persistent disk. Health must still show `issue_reports_v1`.
- **Data restore (only if corruption is proven):** freeze writes, create a fresh backup of the current state, then restore the verified pre-deploy backup using SQLite's online backup API to a temporary file, verify checksum, integrity, foreign keys and baseline row counts before atomically replacing the DB path. Never overwrite an unexpected file; review all writes made after the backup before discarding them.

## 5. Deployment and post-deployment verification checklist

Record Pass / Fail / Evidence for every item; stop at any failure.

| # | Check | Expected result |
| --- | --- | --- |
| 1 | Pre-deploy backup manifest | `integrity ok`, 0 FK violations, `restore_verified true`, expected counts/migrations |
| 2 | Render Auto-Deploy and target commit | Auto-Deploy Off; exact reviewed commit selected for manual deploy |
| 3 | Public `GET /api/health` | HTTP 200, `status: ok`, `issue_reports_v1` present |
| 4 | Unauthenticated training endpoints | `/api/training/programmes/access` and `/status` → 401; `/api/coaching/hypertrophy/access` → 401 |
| 5 | Effective env flags (read-only, no secrets printed) | Route flag `1`; generation/acceptance/approval/budget `0` unless separately approved |
| 6 | Schema and data preservation | Required 12 `alpha_*`/`coaching_*` tables present; `pocketpt_schema_migrations` `[1,2,3,4,5]`; `integrity_check ok`, FK violations 0; baseline account/training/food counts unchanged |
| 7 | Account-scoped hypertrophy read | Authorised test account sees `enabled` matching flags; no `queued`/`running` jobs; no unexpected approvals |
| 8 | Paid hypertrophy verification (separate approval only) | Single Build Muscle job under `1196250000` cap; candidate validated and qualitatively reviewed before acceptance; no other-goal grants or retries |
| 9 | Android release pairing | Verified 0.5.8 (17) APK (`.staging/pocketpt-0.5.8-17-training-consolidation.apk`, signer `e7a08ee0…e212`) on an authorised test backend; follow `docs/TRAINING_CONSOLIDATION_DEVICE_CHECKLIST.md` |

Deployment remains blocked pending explicit operator approval of the commit, backup, flags and any paid scope.
