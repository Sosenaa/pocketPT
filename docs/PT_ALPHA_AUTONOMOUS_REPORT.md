# Private-alpha correction checkpoint

Branch: `codex/stage9-private-alpha-foundation`. The original correction mission did not authorise commits, deployments or paid provider calls. The later 0.5.13 release instruction authorises a commit, push and signed APK; it still excludes deployment and paid requests.

## Initial state

Uncommitted mobile changes exist in `ExerciseSets.tsx`, `HypertrophyCoachScreen.tsx`, `MuscleMap.tsx` and `coaching-flows.test.tsx`; `private-alpha-corrections.test.tsx` is untracked. Unrelated untracked files, including database files, are present and must remain untouched. The prior HY4.1 findings are unverified evidence. The master specification and mobile instructions were read before editing.

## Issue status

| Issue | Status | Root cause / evidence | Modified files | Verification |
| --- | --- | --- | --- | --- |
| PT-001 | Locally verified; device check pending | Stable refs and removed `selectTextOnFocus` in pre-existing uncommitted changes | `ExerciseSets.tsx` | Focused Jest numeric entry passed; native keyboard not tested |
| PT-002 | Implemented locally; device check pending | SecureStore outcome was ignored; serialized draft now carries edit metadata, status follows current write | `ExerciseSets.tsx` | Focused Jest 9/9 incl failure/recovery; native behavior pending |
| PT-003 | Implemented locally; device check pending | Blur completion and inferred recovered edits could confirm defaults; Done is explicit and unconfirmed actuals are masked on server save | `ExerciseSets.tsx` | Focused Jest 9/9; server integration pending |
| PT-004 | Implemented locally; device check pending | Six-day horizon, earliest unstarted filter and whole-week completion blocked exercise guidance | `weekly_review.py` | Synthetic accepted-plan one-session later-preview test passed; full backend 601 passed |
| PT-005 | Implemented locally; device check pending | Alpha ignored compatible prior sets for input seeding | `ExerciseSets.tsx` | Focused Jest prior/recommendation test passed; exact identity remains server-scoped |
| PT-006 | Existing correction locally verified; device check pending | Effective plan now projects dated replacement name; coarse rules retain unknown warnings | `MuscleMap.tsx`, `service.py` | Focused Jest catalogue-name fixture passed; full backend passed |
| PT-007 | Existing correction verified in focused UI fixture; device check pending | Actual RIR remains per set in info panel, separate from targets | `ExerciseSets.tsx` | Focused Jest passed |
| PT-008 | Universal capability contract implemented locally; clinical review pending | Individual capability screen captures temporary/permanent duration, bilateral and unilateral limb facts, mobility, weight bearing, range, balance, grip, transfers, accessible equipment and exact exercise confirmations. Eligibility is intersected with equipment and conservative movement demands. | `coaching/capabilities.py`, readiness, authority, generation/import, progression, substitution and mobile readiness UI | Synthetic seven-profile rules and a mocked adapted accepted-plan journey passed; full final regression below |
| PT-009 | Implemented locally; broader API check pending | Profile changes did not version saved calculated targets; legacy plan fallback lacked explicit mode | `nutrition_preferences.py`, `app.py` | Isolated synthetic target-mode tests 2/2 passed |
| PT-010 | Replaced by the later global testing mode below; deployment check pending | The earlier named-account exception is superseded; exact per-job reservation remains required | `cohort.py`, `test_alpha_testing_cap.py`, `PT010_PRIVATE_ALPHA_TESTING_CAP.md` | Current synthetic registration, mode on/off and concurrent reservation checks are recorded below |
| PT-011 | Offline checks passed; device check pending | Shared Train had no catalogue replacement; replay key could acknowledge different replacement contents | `substitution.py`, `service.py`, `app.py`, `HypertrophyCoachScreen.tsx`, `test_hypertrophy_cohort.py` | Concurrent stale choice has one winner; foreign account denied; duplicate candidate excluded; changed replay key contents rejected; saved snapshot unchanged after replay |
| PT-012 | Offline checks passed; device check pending | Bulk save validated only newly completed rows, and failed bulk save left local completion ticks set | `ExerciseSets.tsx`, `private-alpha-corrections.test.tsx` | Existing completed-row validation, failed-save retry, and recovered draft tests passed; warm-up remains optional |

## Next action

PT-008 now has a bounded, individual capability contract described in [PT008_CAPABILITY_CONTRACT.md](PT008_CAPABILITY_CONTRACT.md). The synthetic adapted journey verifies software eligibility, not universal clinical suitability. PT-011 and PT-008 still need physical-device checks and qualified review. Then perform the physical Android checklist below and separately authorised deployment verification. Do not read local database files or enable the PT-010 flag under this handoff.

## Checks so far

- `backend/.venv/Scripts/python.exe -B -m unittest test_alpha_testing_cap`: 2 passed.
- `backend/.venv/Scripts/python.exe -B -m unittest test_shared_alpha test_hypertrophy_cohort test_alpha_testing_cap`: 27 passed before later new tests.
- `backend/.venv/Scripts/python.exe -B -m unittest test_weekly_review test_daily_tracking`: 22 passed.
- New focused shared recommendation and substitution tests: 1 passed each after correcting a test fixture setup note and a missing import. Those initial failures are retained in this checkpoint.
- `backend/.venv/Scripts/python.exe -B -m unittest test_alpha_nutrition_targets`: 2 passed.
- `npm test -- --runTestsByPath __tests__/private-alpha-corrections.test.tsx --silent`: 9 passed. Initial 3 expected failures reflected tests for old blur/status behavior; expectations were updated for explicit Done and real write status.
- `npm run typecheck`: passed before the last UI picker edit; rerun in final checks.

## Final verification

- Full backend: `PYTHONPATH=..;.` with `backend/.venv/Scripts/python.exe -B -m unittest discover -p 'test_*.py'` from `backend`: **601 passed**, 349.564 s. An earlier attempt without repository-root `PYTHONPATH` reported 12 import errors and three historical assertion failures; its output was preserved in the execution record, and the corrected run passed. The later cap and substitution boundary edits were covered by focused reruns; the added readiness question test also passed separately.
- Full mobile: `npm test -- --silent`: **83 passed, 10 suites**. After a final draft-only save guard and substitution remount change, both affected suites reran: **33 passed**. The added guard test passed in the final focused run.
- Final TypeScript: `npm run typecheck` passed.
- Final web: `npx expo export --platform web --output-dir .training-evaluation/pt-alpha-web` passed.
- Final Android JavaScript bundle: `npx expo export --platform android --output-dir .training-evaluation/pt-alpha-android` passed. This is not a signed APK or physical-device result.
- `git diff --check` passed. No commit, push, deployment, paid provider request, schema installation on a live database or production configuration change was made. Pre-existing unrelated untracked files were left alone.

## Independent correction review — 29 December 2026

The current uncommitted diff was reviewed without resetting or staging any file. Existing database and evidence files were left untouched. Tests used temporary synthetic SQLite stores and blocked network/provider access where generation behavior was exercised.

The first concurrent substitution fixture failed because worker threads did not inherit the test connection scope. One worker briefly opened the default local `backend/users.db`, reached an empty owner-state lookup, and rolled back; it made no committed change. The fixture was corrected to copy the isolated test context into each worker, then passed. No remote or production database was connected.

- PT-008: Two invented, non-sensitive wheelchair-user capability descriptions elicited individualized questions. An integrated account fixture saved one description as an assessment limitation and attested a symptom-free screen. Generation still refused the screening, and the provider request table remained empty. This verifies the hold, **not** an adapted programme. The current free-text input cannot establish exercise eligibility, transfer constraints, usable range of motion, or clinician restrictions. Adapted generation remains unverified pending a reviewed structured contract and independent coaching assessment; removing the hold to force a programme would weaken the current safety gate.
- PT-010: Four synthetic cap tests verified default-off behavior, exact named-account isolation, zero/malformed budgets, exact per-job reservation, and six concurrent approval attempts under `BEGIN IMMEDIATE`: four reservations succeeded and two were refused at the shared ceiling. Existing integrated tests cover same-key start retries and bounded initial/correction requests; code inspection confirmed the per-job count and reservation check before dispatch. The bypass was not enabled outside test fixtures; no provider call or production spending was tested.
- PT-011: A replacement replay now rejects the same request ID when its exercise key or prior revision differs. Synthetic accepted-plan tests verified one winner for two concurrent substitutions, account ownership, candidate duplicate exclusion, stale revision rejection, and byte-identical logged-set snapshots after an idempotent replay. Route-level limitation handling and physical-device behavior remain unverified.
- PT-012: Completed alpha rows now receive the same bounded actual-value checks during every save. A failed bulk save restores every local completion tick to its previous value, so retry remains explicit. Jest covers invalid edits to previously completed sets, failed bulk retry, and recovery of a phone draft whose completion bits were never saved on the server. Native SecureStore timing and device interaction remain unverified.

Final checks after the corrections: full backend `unittest discover -p 'test_*.py'` with `PYTHONPATH=..;.` **607 passed** in 301.663 s; full mobile Jest **87 passed in 10 suites**; TypeScript `npm run typecheck` passed; `git diff --check` passed. Earlier 601-backend and 83-mobile counts above are prior checkpoint results, not the final totals. No paid application AI request, production database access, commit, push, deployment or APK build was performed.

## PT-008 universal capability implementation — 29 December 2026

This supersedes the earlier PT-008 safety-hold-only finding. The [individual capability contract](PT008_CAPABILITY_CONTRACT.md) is generic across physical limitations. The readiness form and server collect duration, mobility, each leg's weight bearing, each limb's range of motion, balance, each hand's grip, transfers, accessible equipment, exact confirmed and avoided catalogue exercises, and setup attestation. Unknown or missing facts produce targeted questions and a generation hold. No ability is derived from wheelchair use, an injury label, or another diagnosis. Current symptoms, uncertain readiness and clinician limits remain holds.

One mocked integrated journey saved an individual balance limitation with confirmed exercise setups, generated a different lower-body selection, passed independent validation, accepted the reviewed candidate, and made an eligible catalogue substitution. A second mocked proposal containing exercises outside the changed eligibility set was rejected while the accepted plan remained intact. Seven synthetic capability scenarios cover wheelchair use, one functional leg, one functional arm, limited mobility, balance limits, a temporary knee restriction and combined restrictions. These checks establish software behavior only; they do not establish clinical suitability or professional programme quality.

The same eligibility intersection is applied to current initial generation, older import and acceptance boundaries, progression review, repeat suppression after a new readiness screen, and shared exercise substitution. The current prescription format does not identify a trained side, so conservative rules exclude some potentially viable one-sided exercises until that format and its coaching review are developed. Physical-device checks and qualified assessment remain outstanding.

The test database guard now rejects an unscoped `database.get_db_connection()` when `POCKETPT_REQUIRE_SCOPED_DB=1`, including in worker threads. The cohort suite explicitly configures this guard and a temporary SQLite connection. A historical progress test held a direct `diet_storage` connection alias; its fixture now patches that alias to its temporary database. A regression verifies an unscoped worker fails before opening the local default database. The first guarded full backend run found this alias and a no-limitations readiness regression; both were repaired and passed focused reruns. A punctuated no-limitations phrase received its own regression. The earlier failed and interrupted runs are retained as review history, not counted as final passes.

Final verification after all PT-008 corrections: full backend `unittest discover -p 'test_*.py'` with `PYTHONPATH=..;.` and `POCKETPT_REQUIRE_SCOPED_DB=1` **613 passed** in 307.222 s; full mobile Jest **88 passed across 10 suites**; `npm run typecheck` passed; `git diff --check` passed. These replace the earlier checkpoint counts for the current working tree. No paid application AI request, production database access, commit, push, deployment or APK build was performed. Only synthetic fixtures and mocked provider responses established the adapted journey.

## Ordered physical-device retest

1. On Android, enter `80`, `100`, `22.5`, `12`, `20` with cursor edits/deletion in working, warm-up and RIR fields; confirm keyboard focus and layout remain stable.
2. Type quickly, background/foreground, navigate away/back and restart. Confirm draft status only says saved after persistence, and edits recover without marking any set Done.
3. Review midpoint and any compatible prior load/reps. Blur and Save changes must keep unconfirmed sets open. Tick individual Done, then use Complete all sets; check missing weight validation, optional warm-ups and blank RIR.
4. Log one compatible exercise session. Preview a later session before the week ends; check last performance, cautious guidance, and no incompatible load transfer.
5. Switch Build muscle to Lose weight, then back; check calculated targets, custom mode preservation, reload and meal-plan target handoff without changing dated food history.
6. Open the replacement picker on an unlogged shared exercise. Check alternatives, no duplicate bench alias, changed muscle map, cleared incompatible load, preserved surrounding sets, and rejection after logging.
7. Enter individual capability screens for temporary and permanent, unilateral and bilateral limitations. Confirm targeted questions, legitimate holds and an eligible adapted programme only where the recorded setup supports its exact exercises.

## 0.5.13 (22) release preparation — 30 December 2026

The final staged diff contains PT-001 to PT-012 corrections, regression tests, the PT-008 contract, the PT-010 cap guide, this checkpoint and the mobile version increment from 0.5.12 (21) to 0.5.13 (22). `git diff --cached --check` passed. Databases, archives, credentials, local OpenCode configuration and generated build files are outside the staged set.

- Guarded backend release suite: `POCKETPT_REQUIRE_SCOPED_DB=1`, `PYTHONPATH=..;.`, `python -B -m unittest discover -p 'test_*.py'` from `backend`: **613 passed** in 392.125 seconds. The guard rejects unscoped database access, including worker threads.
- Mobile release suite: `npm test -- --silent --runInBand`: **88 passed in 10 suites**. `npm run typecheck` and `npx expo install --check` passed; the latter used Expo's local dependency map while networking was disabled.
- Signed release build: `.staging/pocketpt-0.5.13-22.apk`, 116,297,274 bytes, SHA-256 `3bb7c8254f1e78c1c662516e9ad62541fd36f81e06068a8112633c6ab0d4d7be`. `apksigner verify` passed with v2 signing and certificate SHA-256 `e7a08ee0ad4a288fe0831a92b16a60504d4692921418bc34b4e1e63cc4cbe212`, identical to the existing 0.5.12 (21) APK. `aapt2` reports `com.sosenaa.pocketpt`, version 0.5.13 (22), and the same four native ABIs. The release bundle contains `https://pocketpt.onrender.com`. Matching package and signer plus increasing version code meet Android's in-place upgrade conditions; installation over the prior version is still a device check.
- The first build attempts were blocked by Gradle cache access and a Windows reparse file, not source or test failures. The established signed build succeeded using the existing local Android toolchain and its regular-file Gradle cache. No APK was pushed or deployed.

### Render deployment preparation

Read-only Render inspection found the service tracking `codex/stage9-private-alpha-foundation`, **Auto-Deploy Off**, no queued deployment, and live commit `a0cbd7b9af8993e44f863a19d24694fcedd73dc8`. The release commit SHA is supplied in the final handoff after committing. No environment variable or production database was changed or read.

The correction diff introduces no new persistent schema migration. Existing additive startup schema checks remain: `backend/database.py` creates established tables, including `exercise_replacements`; `ensure_application_schema()` backs up and installs missing coaching tables if needed. Before manual deployment, confirm the existing `POCKETPT_DB_PATH` is `/var/data/production/users.db`, freeze writes for the snapshot, check free disk space, and run `bash scripts/backup-pocketpt-production.sh` in the Render Shell from the repository root. Retain its private JSON manifest and backup path; require integrity `ok`, zero foreign-key violations, `restore_verified: true`, expected migration versions and plausible account/training/food counts before deployment. Stop if any check fails. The historical `users-pre-single-app-20261213.db` is not a substitute for a fresh pre-release backup.

For rollback, first set generation, acceptance and spending flags to `0` or remove them, then manually redeploy the last live commit recorded immediately before this release. Keep the persistent database and all `alpha_*` and `coaching_*` tables and journals. Restore a verified backup only for proven corruption, after preserving any intervening writes and freezing new writes; verify the restore before replacing the database. Do not roll back the database merely to roll back application code.

The PT-010 configuration in this original 0.5.13 handoff was superseded by the later global testing-mode correction below. Do not set either old `POCKETPT_TRAINING_TEST_CAP_BYPASS` variable. The per-job reservation remains exactly `1196250000` nano-USD, with request accounting and safety gates intact. Acceptance has its own `POCKETPT_TRAINING_ACCEPTANCE_ENABLED` gate. No variables were set in Render during release preparation.

### Remaining validation

The 0.5.13 APK has not been installed on a physical device. Synthetic capability fixtures and mocked provider responses verify software gates and an adapted journey, not clinical suitability, exercise quality for every disability, or real training outcomes. Side-specific prescriptions remain conservative, so some individually feasible unilateral work is excluded. The owner must confirm the live pre-deploy backup and inspect effective production flags, jobs and reservations before triggering Render deployment. No paid provider call, production data mutation, deployment or physical-device/clinical validation was performed in this release preparation.

## PT-010 correction — global private-alpha testing mode, 30 December 2026

The named-account cumulative-cap exception above is retired. The server now recognises only `POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE=1` for a global testing exception. Old `POCKETPT_TRAINING_TEST_CAP_BYPASS` and `POCKETPT_TRAINING_TEST_CAP_BYPASS_USERNAMES` values are ignored. All authenticated accounts can receive an automatically recorded, account-owned grant for an explicitly requested job after normal readiness and safety checks; no new account needs a username entry or individual operator grant. Testing mode skips the historical approval-slot count and cumulative budget ceiling. The global programme, generation and shared approval flags remain required. A cumulative budget variable is not required while testing mode is on. Acceptance remains independently gated. Each job still reserves exactly `1196250000` nano-USD for at most two provider requests, with usage accounting, request-key replay and active-job concurrency checks unchanged.

Synthetic route verification registered a third account, authenticated it, completed setup, and used a mocked provider to reach a validated programme candidate after four historical grants had filled the normal slots. A fifth account-owned grant and one accounted request were recorded. An unauthenticated client was rejected. Unit checks covered six concurrent new-account reservations in testing mode, exact per-job cap rejection, an unknown account, old-variable non-activation, invalid normal budgets, and restoration of the normal cumulative ceiling when the mode is disabled. The [PT-010 operator guide](PT010_PRIVATE_ALPHA_TESTING_CAP.md) has the current configuration and shutdown procedure.

Final backend regression with `POCKETPT_REQUIRE_SCOPED_DB=1` and `PYTHONPATH=..;.`: **616 tests passed** in 310.869 seconds. Focused PT-010 checks: **7 passed**. `git diff --check` passed. No mobile source changed, so the signed 0.5.13 (22) APK above was not rebuilt. No production environment variable, production database, paid provider, deployment or device was used for this correction.
