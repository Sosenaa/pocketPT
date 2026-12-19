# PocketPT integrated update status

Base `808fd9be574072f9e85e3c5181ae4f22e03d8d25` on `codex/stage9-private-alpha-foundation`. The last verified installable release is 0.5.6 (15). The local candidate is 0.5.7 (16); one locally signed APK was built and verified on 19 December 2026 (see the final section). No live update, paid request, production migration, branch push or Expo cloud build occurred.

Two baseline probes reproduced incorrect +10 kg assistance and +20 kg across load conventions as strength gains and an ignored required database path. The focused regressions now cover both. A fresh read-only Render check confirmed that `users.db` resolves to `/var/data/production/users.db` on the persistent mount. SQLite `quick_check` returned `ok`, and the expected account, session, coaching job and grant tables were present.

A Passed row refers to the stated automated evidence. Physical-device evidence is tracked separately.

| Requirement | Outcome | Implementation | Test or observation | Commit | Remaining action |
| --- | --- | --- | --- | --- | --- |
| 1.1 Open the intended workout | Passed | workoutDate.ts, HypertrophyCoachScreen.tsx, private_alpha/http.py | Exact date intent, pre-start preview and scheduled lookup | f1501d8 | Repeat on Android |
| 1.2 Log with minimal taps | Passed | ExerciseSets.tsx, workoutDrafts.ts, training_diary.py | Actual sets, prior actuals and ambiguous-save reconciliation | f1501d8 plus last commit | Verify interrupted edits, keyboard and fold/unfold |
| 1.3 Rest timing | Untested | WorkoutRestTimer.tsx, session.tsx | Automated timer logic and notification mocks | f1501d8 | Test denial, lock, reboot and switching owners on Android |
| 1.4 Train acceptance | Untested | test_hypertrophy_cohort.py, coaching-flows.test.tsx | Isolated Train checks passed | f1501d8 | Record a complete device session |
| 2.1 Shared comparison | Passed | exercise_history.py, training_diary.py, progress_insights.py | test_assistance_and_per_hand_never_become_legacy_strength_gains | de87c25 | Preserve the compact response for installed clients |
| 2.2 History and records | Passed | ExerciseProgress.tsx, ProgressScreens.tsx, progress_storage.py | Focused history and record tests | de87c25 | Measure large-history rendering |
| 2.3 Comparison examples | Passed | test_weekend_regressions.py, test_mobile_redesign.py | More assistance is excluded from records. Unknown and incompatible observations stay separate. | de87c25 | Repeat exercise and unit selection on Android |
| 3.1 Active Food path | Passed | PlanScreens.tsx, DiaryScreens.tsx, meal_previews.py | Mobile preview and confirmation alongside prior client operations | 4954361 | Repeat on installed Android |
| 3.2 Ingredient identity and measurement | Blocked | ingredient_diary.py, catalog_loader.py, meal-catalogue-coverage.py | Source/version and measured edits covered. Qualified recipe coverage is incomplete. | 4954361 | Review preparation, suitability, allergens and portions before expansion |
| 3.3 Reversible planning | Passed | meal_previews.py, PlanScreens.tsx, DiaryScreens.tsx | Preview, cancel, confirmation, pins, replay and validated gram edits that regenerate the preview reference | 4954361 plus last commit | Verify the full editing sequence on Android |
| 3.4 Shopping and diary | Passed locally | shopping_storage.py, ingredient_diary.py, DiaryScreens.tsx, MoreScreens.tsx | Effective-date range, substitutions, quantity recheck, stale writes and owner separation | R4 below | Repeat on signed device |
| 3.5 Food acceptance | Blocked | test_weekend_regressions.py, test_food_swaps.py | Atomicity, foreign-user rejection, lost confirmation and dated demand covered | 4954361, 60d8d58, R4 below | Finish qualified recipe review and repeat after upgrade |
| 4.1 Shared Home date | Passed | PlanScreens.tsx, hooks.ts, training_diary.py | Dated Home data and exact Train intent | 4954361 | Check timezone boundaries on Android |
| 4.2 Home actions | Passed | PlanScreens.tsx, navigation.ts | Existing destinations for workout, meals and due checks | 4954361 | Verify all visible states and accessibility on Android |
| 4.3 Home acceptance | Untested | train-access.test.tsx, test_mobile_redesign.py | Partial automated Home and Train coverage | 4954361 | Walk all Home states on device |
| A. Protect accounts and data | Blocked | database.py, start-pocketpt-render.sh, test_weekend_regressions.py | Earlier live mount check, synthetic WAL restore and interrupted migration rehearsal | 4954361, R3/R4 below | Approve backup destination and run production-equivalent restore rehearsal |
| B. Account lifecycle | Blocked | account_lifecycle.py, mobile_auth.py, AccountPrivacyScreen.tsx, MoreScreens.tsx | Synthetic recovery, replay, revocation, export and deletion passed. Offline sign-out distinguishes device clearing from server confirmation. Render SMTP host is absent. | 4954361 plus last commit | Configure mail and verify delivery. Approve deletion retention and support workflow. |
| C. Beyond the first week | Blocked | HypertrophyCoachScreen.tsx, ExerciseSets.tsx, WorkoutRestTimer.tsx | Existing history and programme states retained | f1501d8, 4954361 | Connect a reviewed end-of-block continuation and complete reminders testing |
| D. Privacy and operations | Blocked | app.py, account_lifecycle.py, private_alpha/generation.py | Route timing/redaction and test isolation. Live traffic, retention and alerts unverified. | 4954361 plus last commit | Review processor data flows and exercise alert/rollback handling |
| E. Android checklist | Blocked | app.json, package.json, .easignore | Original Expo identity resolves. Signed artifact and Play Console checks absent. | 4954361 | Confirm permissions, Play paperwork and signature continuity |
| J1 | Passed | test_hypertrophy_cohort.py, test_mobile_setup.py, coaching-flows.test.tsx | Two mocked member journeys, stable acceptance replay, changed readiness and resumed leases covered | f1501d8, 4954361, R1–R3 below | Repeat from signed fresh install |
| J2 | Passed | test_hypertrophy_cohort.py, workoutDate.ts | Pre-start preview, scheduled lookup and wrong-date rejection | f1501d8 | Repeat day boundary and first session on Android |
| J3 | Untested | ExerciseSets.tsx, test_mobile_redesign.py | Returning-diary automation. Signed upgrade with a partial session untested. | f1501d8, 4954361 | Exercise in-place upgrade and resume |
| J4 | Untested | test_hypertrophy_cohort.py, test_weekend_regressions.py | Owner isolation and session revocation covered separately | 4954361 | Switch accounts on Android during interrupted writes and alarms |
| J5 | Untested | test_mobile_setup.py, test_mobile_redesign.py, PlanScreens.tsx | Focused existing routes passed. Broad compatibility failures remain. | 4954361 | Complete old/new API and client matrix |
| J6 | Passed locally | test_food_swaps.py, test_weekend_regressions.py, redesign-flows.test.tsx | Preview leaves shopping unchanged. Confirmed swap and portion edits update dated demand once and preserve intake and account boundaries. | 4954361, 60d8d58, R4 below | Test on a signed app across a device restart |
| J7 | Blocked | test_integrated_hypertrophy.py, HypertrophyCoachScreen.tsx | Mocked generation controls and history only | f1501d8, 4954361 | Verify reviewed continuation, offline return and end-of-block behaviour together |
| J8 | Passed | test_weekend_regressions.py | Isolated outbox, two sessions, export isolation and disposable deletion | 4954361 | Verify real mail and app/browser fallback |
| Correctness gate | Failed | test-pocketpt-isolated.py | Focused suites passed. Full backend discovery has existing failures. | Last commit | Resolve the old compatibility suites and repeat discovery |
| Durability gate | Blocked | database.py, test_weekend_regressions.py | Synthetic SQLite restore and required-path failure verified | 4954361 | Upgrade/restart and full restore with ownership and deletion reconciliation |
| Privacy gate | Blocked | account_lifecycle.py, app.py | Isolation, revocation and redaction demonstrated locally | Last commit | Finalise policy, support, retention and link-delivery review |
| Coaching and nutrition gate | Blocked | Stage 8.4, ingredient_diary.py | Frozen engine retained. Qualified food-content and suitability issues open. | 4954361 | Complete catalogue review and qualified disposition |
| Usability gate | Untested | Original five tabs | Mobile tests and bundle export | Last commit | Android accessibility, permissions, keyboard, fold/unfold and lock checks |
| Performance gate | Untested | app.py | Route timing locally verified. No cold/resume or slow-network sample. | Last commit | Measure launch, save, search and history timings |
| Operations gate | Blocked | database.py, start-pocketpt-render.sh, account_lifecycle.py | Mount healthy read-only. Mail, restore and alerts pending. | Last commit | Rehearse rollback, restore and alert response |
| Delivery gate | Blocked | app.json, eas.json | Existing package/project and 0.5.7 (16) confirmed locally. Earlier Expo usage showed 15 builds. | 60d8d58 | Confirm compatible backend, current allowance and signing before submitting one APK |

## Storage and rollback

Migrations 1 and 2 add meal preview and account lifecycle tables respectively. Local migrations 3 and 4 add a setup-attempt counter and dated basket checks. They are transactional and versioned. The verified prior backup is `/var/data/production/users-pre-normal-20261215T200704Z.db`. It does not include later writes. Before an authorised deploy, take a fresh transactionally consistent SQLite backup on the mounted store, verify its digest and integrity in a separate restore target and record its recovery timestamp. The synthetic backup test restored committed WAL rows and excluded pending writes. A proposed owner-approved schedule is a fresh backup before each migration and daily backups with a 24-hour recovery window and 14-day retention. The independent encrypted destination, recovery time and deleted-account restore procedure still need a rehearsal.

Keep the known-good backend revision `808fd9b` and additive schema available for application rollback. Disable the affected optional functionality or roll back the backend code first. Restore a database only after reconciling writes, tombstones, sessions and generation reservations, with the restored target still isolated. Roll forward a corrected Android binary using the same package, signing identity and a higher version code if necessary.

## Data flows and operations

| Data | Purpose and observed destination | Access, retention or remaining review |
| --- | --- | --- |
| Identity, credentials and sessions | Account authentication on Render, existing SQLite store and mobile secure storage | Server password and session digests, user-controlled sign-out. Authenticated export excludes credentials. Mail delivery and retention review pending. |
| Readiness, training priorities, workouts, meals and weight | Save user inputs and logs to the existing Render service for planning, display and history | Owner-specific authorised records, export and gated deletion. Review health-data retention and processor locations before public use. |
| Programme generation | Existing configured AI provider receives the frozen planning context when generation is explicitly authorised | Spend and access gates retained. Review actual payload, provider processing and retention before wider access. No dispatch in this work. |
| Food search and scans | Device camera reads a barcode. Food search can pass a product code or search terms to the configured food source. | Camera permission and manual entry available. Verify third-party country, transfer and retention details. |
| Notifications | Optional on-device workout timers and reminders | Discreet lock-screen message. Confirm dismissal, rescheduling and account switch on physical Android. |
| Diagnostics, support and backups | Route template, method, status, duration and opaque reference in existing server logs. Backup verified on the Render mount. | New diagnostics omit query, body and bearer values. Live alert routing, support delivery and independent backup retention are open. |
| Build and signing | Existing Expo project and credential store | Build access, signing continuity and Play key enrolment require account review. Personal account data stays outside the build input. |

Before launch, verify data handling and applicable UK GDPR conditions with a qualified adviser, establish age policy, retention and support ownership, confirm transfers, review privacy notices and Play declarations and complete the Android release checklist. [ICO special category guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/special-category-data/what-are-the-rules-on-special-category-data/) · [Play health requirements](https://support.google.com/googleplay/android-developer/answer/16679511) · [Account deletion](https://support.google.com/googleplay/android-developer/answer/13327111) · [Target API](https://developer.android.com/google/play/requirements/target-sdk)

Operational owner checks before release include startup/SQLite contention, save failures/latency, provider failure and stuck reservations, and backup age/restore. Stop deployment on a failed mount check, authentication regression, suspect owner isolation, or possible data or spending duplication. Keep existing programmes readable where policy allows and disable new generation if a reservation cannot be reconciled. Alert routing and rollback rehearsal are still pending.

## Food catalogue coverage

The audit found 51 breakfast, 50 lunch, 50 dinner and 6 snack catalogue entries. Six in each category are enabled. Fully calculable counts were 8, 10, 6 and 6 respectively. The audit flagged 43, 40, 44 and 0 for missing checked nutrition, and 45, 44, 44 and 0 for unclear serving limits. Preparation steps and allergen review are outstanding. The update keeps the existing enabled recipes. The new preview declines automatic selection if suitability cannot be verified for declared restrictions. Manual logging stays available.

## Android delivery

Effective Expo configuration resolves to owner `sosena`, project `pocketpt-mobile` (`6290bf18-9b5f-466f-a098-40531616b7fe`), package `com.sosenaa.pocketpt`, scheme `pocketpt`, 0.5.7 (16) and the existing HTTPS Render API. OTA updates are disabled. Expo usage showed 15 Android builds in the current period, which uses the previously verified Free allowance. No new signed artifact, download hash, signing digest or phone result is available. [Expo pricing](https://expo.dev/pricing) · [APK delivery](https://docs.expo.dev/build-reference/apk/)

Superseded 19 December 2026: a locally signed APK is available with the recorded hash and matching signing digest in the final section. No Expo cloud build or plan upgrade was used. Production backend deployment and physical-device update checks remain pending.

Once the release gates and included build allowance are confirmed, run `npm run build:android` in `pocketpt-mobile`. Verify the completed installer against the previous signing certificate before sharing it. On Android, require an **Update** prompt and keep the existing app installed. Verify the same account, dated training and partial set recovery, history, Food preview and shopping, Home links, notifications, and recovery. Verify a clean install separately.

## Verification commands

The Windows backend runner preloads Flask from a disposable directory, blocks dotenv and socket access and supplies synthetic credentials. Provider responses, mail and test accounts are synthetic. The candidate backend publishes additive `dated_home_training_v1`, `exercise_history_v1` and `meal_plan_preview_v1` capabilities locally. Render remains on the existing revision. The tests do not assert those capabilities are deployed. The focused command below passed 120 tests with zero failures or skips.

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/test-pocketpt-isolated.py test_weekend_regressions test_food_swaps test_daily_tracking test_mobile_redesign test_mobile_setup test_hypertrophy_cohort test_integrated_hypertrophy test_mobile_alpha test_weekly_catalogue test_ingredient_diary
.\backend\.venv\Scripts\python.exe -B scripts/test-pocketpt-isolated.py
```

Full discovery ran 445 tests, with 429 passes, 9 failures, 7 errors and zero skips. The unsuccessful cases cover historical roadmap, lifecycle and exercise-replacement flows, a frozen source/evidence check, an obsolete shared-alpha import and the rowing source assertion. An exported `808fd9b` run of the affected modules reproduced the same 15 non-rowing case identities. The rowing case was rerun from a base export with web and mobile sources included and reproduced the same source assertion failure. An earlier intentionally partial export missed some source files and is not used as comparable coverage.

The locked mobile dependency install passed in a temporary directory after network access was available. Mobile commands run in `pocketpt-mobile` include `npm run typecheck`, `npm test -- --silent` (54 passed across 9 suites, zero skips), `npm run check` and `npx expo export --platform android --output-dir <temporary-path>`. The Android export demonstrates JavaScript bundling. Device, native signing and update evidence are untested. Repository-root `npm run test:barcode` passed 3 tests and `npm run build` passed. The broad root `npm run lint` failed with 847 errors and 125 warnings, including existing archived/experimental folders and mobile rules. No charge incurred.

## 18 December correction and verification

The correction started at `60d8d58d9364be12f981f8dfc236d20b372e182f`, which contains 59 changed paths from `808fd9be574072f9e85e3c5181ae4f22e03d8d25`. Git confirmed the ancestry. Two unrelated modified Stage 11.2 and Stage 6 reports and the attachment directory were kept outside the work. The earlier verification counts above describe the original update. The same external runner was applied to complete tracked exports of both commits. It reported **436 discovered, 401 passed, 28 failures, 7 errors** at `808fd9b`, and **445 discovered, 429 passed, 9 failures, 7 errors** at `60d8d58`. All 16 unsuccessful case identities at `60d8d58` also appeared at `808fd9b`.

| Case | Original observation | Local reproduction before fix | Implementation commit | Automated verification | Device observation | Residual blocker |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | Setup reused an old all-clear | Changed answer reached the generation wrapper after a simulated meal interruption | `2d96dae` | `test_changed_readiness_after_interrupted_setup_blocks_generation` and `test_readiness_replay_and_changed_answers_invalidate_pending_review` verify replays, malformed attestation, concerns and rejection of an older candidate | Untested | Test the readiness update path in the signed app |
| R2 | A denied start left an ungranted job which the app could not start | Synthetic exhausted budget left an `awaiting_authorisation` row | `2d96dae` | `test_exhausted_budget_can_retry_exact_start_when_permitted` and `test_shared_start_recovers_undispatched_prepared_job_and_preserves_grant` verify rollback, recovery and one dispatch owner | Untested | Exercise the existing kill switch and operator reconciliation in an authorised staging drill |
| R3 | An expired setup worker finished another worker's claim | Two requests at the 180-second boundary saved two meal plans. A separate late failure returned 502 after a newer request finished. | `2d96dae` | Expiry and late-failure route tests, both finish orders, guarded writes and repeatable interrupted-migration restore | Untested | Rehearse recovery with a production-equivalent synthetic snapshot and signed relaunch |
| R4 | Shopping selected a future plan early | Legacy GET chose the scheduled plan, and the mobile screen ignored a selected Food date | `2d96dae` | `test_shopping_uses_the_effective_plan_and_reconciles_portions`, expanded signed-swap replay and mobile dated-revision test cover cross-plan ranges, changed quantities, ownership, recheck and stale writes | Untested | Verify signing, restart and the in-place update |
| Storage | Interrupted startup must permit a safe retry | Injected migration failure left SQLite locked in the same process | `2d96dae` | `test_interrupted_additive_migration_rolls_back_and_reopens_previous_data` checks rollback, repeat migration, owner/session retention and a separate integrity-checked restore | Untested | Reconcile deletion records and generation reservations in the full restore rehearsal |
| Legacy exercise replacement | Several old API tests returned provider errors before validation | Provider construction occurred before evaluating past-date, stale-revision and duplicate requests | `2d96dae` | Existing exercise-replacement suite and corrected concurrent-plan fixture validate conflicts without provider construction or paid dispatch | Untested | Verify old installed client with the compatible backend |

Recovery of a historical prepared shared job is local to an explicit Start request and uses the same owner, authority, start, budget and still-valid shared grant when one exists. Generation preparation, reservation and queue ownership now commit in one transaction. A denied transaction leaves zero new reservations and no prepared job. Jobs already queued or running follow the existing startup stop procedure. For operator reconciliation, inspect job status, grant status and the request ledger together on an isolated copy. Treat any `dispatch_started` record without final accounting as unresolved, retain its reservation, and stop before a repeat dispatch. Keep the read-only status separate from Start and preserve historical grants.

The original 36 outcomes above continue to distinguish automated coverage from Android evidence. Legacy roadmap/lifecycle expectations, the historical shared-alpha import, the frozen source replay and the old rowing source assertion remain visible in full discovery. Stage 8.4 still has no approved automatic continuation after the final block. Current holder history and review stay accessible. Qualified recipe and allergen review, public privacy and support review, real recovery email, deleted-account restore reconciliation, alerting, device performance and store checks remain open. The catalogue audit produced the same counts as before.

### Final correction results

Correction code commit is `2d96dae4956e7408dcd02aa36498259c3f53b964`.

- Final isolated backend discovery ran **454 tests in 134.120 seconds, with 442 passed, 5 failures and 7 errors**. The 12 unsuccessful case identities also failed on the baseline. This is not an all-green regression result. They include historical roadmap/lifecycle and audit expectations, the removed shared-alpha import, frozen semantic replay and the rowing source assertion. The earlier 151-test focused run passed. Following the shopping fixture correction, the relevant 40-test subset also passed.
- During verification, seven shopping fixture setup errors left test patches active and caused unrelated account-test failures. The fixture now uses the central database connection scope and cleanup-safe contexts. Those failures were resolved before the final discovery above; they are not included in the 12 remaining unsuccessful cases.
- Mobile TypeScript checking passed. **56 tests across 9 suites passed**, with zero skips. The added Train test verifies changed readiness removes stale programme acceptance. The final product-code Android JavaScript export passed; this is not a signed APK or physical-device test.
- Root barcode tests passed **3/3**, and the web build passed. Expo dependency checking passed using installed local metadata with network checks disabled. Effective configuration remains **0.5.7 (16)** in the original project.
- Broad root lint remains failing, with **845 errors and 125 warnings**, including archived and experimental paths. Comparable tracked-file scans using the same tooling reported **132 errors/14 warnings** at `808fd9b`, **138/18** at `60d8d58`, and **138/18** in the correction working tree. These counts do not establish a clean lint gate.
- No paid API calls, external email, production migrations, push, deployment or Expo build were performed during the correction. Unrelated modified reports and attachments remain outside the correction commits.

**Release decision remains on hold.** This is local source and verification. Render, the production database and installed 0.5.6 are unchanged. The existing Expo project resolves to 0.5.7 (16). Current Expo usage, signed APK, device update and public readiness remain unverified. Resolve the remaining supported legacy coverage and rehearse a fresh backup on an isolated copy before authorising any backend rollout or build.

## 18 December pre-release brief, local recovery increment

The independently reviewed remote HEAD was `63787541c80159ebf33ec2a4302c52d9419864f9`; original Expo identity remains `sosena/pocketpt-mobile`, project `6290bf18-9b5f-466f-a098-40531616b7fe`, Android package `com.sosenaa.pocketpt`, candidate 0.5.7 (16). The owner requested no build yet. Unrelated modified Stage 11.2/Stage 6 reports and local attachments were not part of this increment.

| Requirement | Finding and correction | Evidence | Still open |
| --- | --- | --- | --- |
| Expired unaccepted programme | A saved `awaiting_review` job was selected solely by state token, even after the requested start date changed. A consumed grant for that job then blocked a new request. Explicit Start now compares the exact input digest; a new future start obtains a separate, bounded job and atomically supersedes the old pending candidate after reservation. Read-only status causes no dispatch. | Controlled two-day clock shift, old acceptance rejection, duplicate Start sharing one new job, preserved first grant/three provider calls and second-account fixture setup: `test_expired_unaccepted_candidate_requires_explicit_new_request`. Focused cohort suite 7/7 and integrated subset 22/22. | Provider-free rescheduling is deferred because the current contract ties the candidate digest, roadmap, authority, assessment and human review to the original start; changing the date in place would bypass that contract. The explicit replacement uses the existing approved budget and may be denied by the kill switch or cap. Device and midnight boundary tests remain. |
| Mobile recovery | The old candidate hid the generation action. The programme page now shows an expired-start explanation, disables its acceptance and offers explicit Generate training again. Foreground return refreshes status, including after overnight return. | Coaching UI suite 6/6, TypeScript check passed. | Signed-device reopen, timezone and network interruption still untested. |

**Private-build gate remains NO-GO.** The broader pre-release brief's staging backend, full compatibility matrix, account export/deletion inventory, current full regression and lint gate, migration/restore rehearsal, end-of-block disposition, qualified food review and signed-device checks remain open. No staging service, paid generation, production operation or Expo build is implied by this increment. Keep installed 0.5.6 as the known-good release.

## Pre-release continuation: staging, recovery and export

The current development branch began at `b47fb9a`. This section records locally tested changes only. A private build is still blocked.

### Replacement generation and the four-grant cap

`MAX_MEMBERS=4` currently means **at most four durable grants globally**, each reserving the same three-request Stage 8.4 bound. The ledger does not refund a consumed or stopped grant. If an athlete lets an unaccepted candidate expire, explicitly requesting a replacement reserves **another of the four grants** before the old candidate is superseded. With four distinct accounts each generating once, there is no fifth grant for replacement. A user can also consume more than one grant, reducing the number of accounts that can generate. This is a material testing limitation, not permission to increase the cap. The new boundary regression fixes the ceiling at one already-used grant and verifies that replacement is denied without a provider request or candidate supersession; the normal four-grant fixture permits a second grant. The owner must decide how to allocate the existing four slots or separately authorise a changed cap before multi-account overnight testing. No change to limits was made.

The controlled clock test now treats the original tomorrow start as expired as soon as the London calendar advances one day; status reads on day three still leave the original job unchanged. Explicit Start alone can reserve and queue a replacement. This is deterministic date-boundary evidence, not a physical-device timezone test.

### Staging compatibility

The original mobile application identity is unchanged. `pocketpt-mobile/eas.json` preview resolves `EXPO_PUBLIC_API_BASE_URL=https://pocketpt.onrender.com`. `src/api.ts` defaults to the same live URL when the variable is absent. Therefore the current build profile is **not an isolated staging configuration**, and a 0.5.7 APK built with it would exercise the live backend. The candidate backend advertises `dated_home_training_v1`, `exercise_history_v1` and `meal_plan_preview_v1` at `/api/health`; a previously deployed backend cannot be assumed to provide those routes. Keep the old 0.5.6 client and production database on their existing service.

An isolated candidate deployment needs a separate API URL, separate existing SQLite database path, independent secret/flags, synthetic accounts, and verified no-charge hosting or explicit owner approval for cost. The server's required `POCKETPT_DB_PATH` fails closed when absent/empty or missing the established schema. Set an explicit staging API URL before any candidate build; never rely on the current preview profile or its production fallback. No staging service was created, and no complete installed-client compatibility matrix can honestly pass until one is available. Existing synthetic route suites cover registration/setup, Train, Home, Food previews, shopping and account export against the candidate backend; old-client and installed-build crossings remain unverified.

### Data recovery and export

`export_account` now identifies schema version 2 and exports owner-scoped legacy plans, linked workouts/exercises/set logs, diet days/meals/ingredients, dated logs, preferences, shopping checks, coaching assessments/candidates/reviews/decisions and adjustments. Linked rows are joined through an owned parent plan or diet. Credential/session/token and raw generation request tables are excluded. The two-owner regression checks reauthentication, `no-store`, linked records and absence of the other owner's data. Any export schema change should preserve version 1 consumers or explicitly migrate them; this version change needs a mobile export contract check before release.

Prior synthetic backup evidence proves committed WAL rows restore, incomplete writes do not, an interrupted migration rolls back, and versions 1–4 can restart. The remaining full production-equivalent rehearsal must include deletion tombstones, held/uncertain generation reservations, digest and restored counts, and code rollback without discarding subsequent writes. This has not been performed on production data. No owner backup, migration or restore was executed.

### Current local verification results

- Isolated backend complete discovery: **456 tests, 444 passed, 5 failures and 7 errors** after the corrected budget assertion. The 12 remaining unsuccessful case identities match the prior 0.5.7 discovery. This is not a green backend gate. The first run of this increment had one additional failure because its test assumed the expired candidate was still unreviewed after an attempted acceptance; that test assertion was fixed. The 18-test focused recovery/export subset then passed.
- Mobile TypeScript passed. All **57/57 tests across 9 suites** passed, with no skips. The current Android JavaScript export passed; there is no signed installer or phone observation.
- Root barcode tests passed **3/3**; the web build passed. Offline Expo dependency check reported dependencies up to date using the local map and warned that offline validation is less reliable.
- Active mobile `src` lint: **96 errors, 18 warnings across 44 inspected files**. This is a failing gate; archived and experimental lint is broader. No lint standard or rule was weakened.
- Baseline exported runs already retained in this report: `808fd9b` 436 tests, 401 passes, 28 failures, 7 errors; `60d8d58` 445 tests, 429 passes, 9 failures, 7 errors. These are independently captured prior results, not newly rerun during this increment.

**Decision: NO-GO for a private build.** A compatible isolated staging endpoint and installed-client matrix, full recovery rehearsal, active lint, signed artifact and Android checks are still outstanding. No permission for a build or a higher generation cap was assumed.

### Focused recovery rehearsal after the full run

A new synthetic two-account snapshot test was added after the 456-test complete discovery. It deletes one account, verifies its tombstone remains after backup and restore, and verifies a second account's `dispatch_started` request and consumed grant remain unresolved. The copied SQLite file passes `quick_check`, `foreign_key_check` and a SHA-256 stability check; only the non-deleted user remains. The focused `test_weekend_regressions` suite passed **12/12**. This is still an isolated rehearsal, not a production backup or proof of independent off-host retention. The next complete discovery will contain 457 tests; do not relabel the previous 456-test result as that run.

### Local candidate backend staging preparation

Run `backend/.venv/Scripts/python.exe -B scripts/start-pocketpt-local-staging.py --smoke` from the repository root on Windows. It passed health/capabilities, unauthenticated access rejection, synthetic registration, mobile login, authenticated account and disabled coaching-generation checks using the original Flask app, a distinct ignored `.staging/local/users.db`, an ephemeral session secret, no provider key and disabled generation spending. Without `--smoke` it binds the same app to `127.0.0.1:5011` for local browser/API exploration only. It refuses a Render host environment and never touches the production DB path. A separate-shell HTTP loopback probe did not complete in this managed environment, so browser connectivity is **unverified**. This local configuration is not an Android-accessible HTTPS service and does not satisfy the private-build staging gate. A real candidate URL, independent durable storage and secrets, installation controls and an installed 0.5.6/0.5.7 compatibility matrix still require owner review before any build. The existing Expo preview profile continues to point at production and was not changed.

### Final source state and regression disposition

After adding the restore rehearsal, a fresh complete isolated run reported **457 tests in 142.285 seconds: 445 passed, 5 failures and 7 errors**. The 12 unsuccessful case identities are the same as the prior 454-test candidate run. No new product regression was observed by that comparison. The historical roadmap/lifecycle and audit cases exercise legacy planning paths that now return a gated 409 or lack the old workout shape; the exact old-to-current compatibility contract still needs a deliberate decision, so they remain failures. `test_shared_alpha` imports removed preview support. The frozen semantic replay requires a prior schema/evidence shape and must not be rewritten to fit current output. The rowing case asserts an older renderer source string. These are classifications for review, not automatic waivers or passes. Supported end-of-block continuation and old-client compatibility remain genuinely unresolved.

Local milestone commits on this branch are `f642e74` (account export and four-grant check), `a080f56` (synthetic restore), `bed9485` (isolated backend launcher) and `f037266` (registration/login smoke). They are local only. Unrelated modified reports and attachments remain untouched. The private-build gate remains **NO-GO** until compatible isolated Android staging and the remaining supported readiness checks are verified. The public gate remains closed.

## 18 December independent continuation audit and legacy-evidence fix

Commit `2374410` was independently checked with a fresh isolated run: **461 tests in 114.750 seconds, OK** (`.staging/backend-baseline-20261218.txt`). This baseline and the correction below are local only. Mobile TypeScript/Jest/lint/export results recorded in `docs/FOUR_WEEK_CONTINUITY_AND_REGRESSION_2026-12-18.md` were not re-run in this audit and are not presented as independently verified here.

### Confirmed gap and minimal correction

The continuation flow was exercised end-to-end with synthetic data. After a completed Stage 8.4 block with every required exercise logged, `manual_review()` reported `incomplete_performance_evidence: false` and an explicit `POST /api/private-alpha/start-training` queued the next programme (202). Inserting one pre-Stage-8.4 `exercise_completions` row — whose snapshot schema never stored `is_complete` — flipped `manual_review()` to `incomplete_performance_evidence: true` permanently, so continuation returned 422. The active programme's evidence was otherwise complete, and no API path backfilled the legacy key.

`Service.manual_review()` now uses `completion_recorded(snapshot)` for both the history scan and the scheduled-exercise check (`backend/coaching/private_alpha/service.py`):

- A snapshot that stores `is_complete` counts as complete only when the value is `true`; `false` or another value remains incomplete.
- When `is_complete` is absent, it defaults to complete only for the recognised legacy snapshot shape (no `sets`, no `alpha_policy`, and `name`/`planned_sets`/`planned_reps` present).
- Set-level or Stage 8.4 snapshots missing `is_complete` remain incomplete. Missing active-plan logs remain incomplete.

No frozen Stage 8.4 methodology, validator, roadmap, spending control or progression rule was changed. Continuation is still an explicit Start request; incomplete evidence still returns 422 with no provider call.

### Regression coverage and verification

- `test_hypertrophy_cohort.test_completed_block_requires_evidence_and_explicit_next_request` no longer mocks `Service.manual_review`. It verifies that an explicit request without evidence returns 422, then logs complete active evidence plus a legacy snapshot and verifies the real review is complete and explicit Start queues the next job (202) with the initial three-provider fixture count unchanged.
- `test_incomplete_active_evidence_blocks_continuation_despite_legacy_history` verifies missing and partial Stage 8.4 evidence still return 422 with legacy history present, with no extra job and no extra provider request.
- `test_completion_evidence_is_scoped_to_each_account` verifies each owner's review sees only its own completions and that an unstated set-level snapshot for another account does not flip completed evidence.
- `test_private_alpha.test_legacy_history_is_recognised_but_unstated_set_completion_is_not` verifies the legacy default, then confirms a set-level snapshot missing `is_complete` is incomplete and only becomes complete when `is_complete: true` is recorded.
- Focused modules `test_private_alpha` and `test_hypertrophy_cohort`: **39 tests, OK** in 34.123 seconds (`.staging/focused-continuity-fix-20261218.txt`).
- Complete isolated backend discovery: **464 tests in 122.521 seconds, OK** (`.staging/backend-final-20261218.txt`). This is three tests more than the 461-test baseline.

Only synthetic and mocked data was used; no live-AI quality check was made. No paid provider call, production database access/migration, flag change, deployment, Expo build or push occurred. Unrelated modified reports (`docs/STAGE11_2_ROUTING_FIX.md`, `docs/STAGE6_LIVE_PILOT_2026-12-10.md`) and `.codex-attachments/` remain untouched. Earlier security candidates (login throttling, CORS origin matching, debug binding, secret validation and OneDrive/PII backup location) remain unchanged and outside this fix.

**Private-build gate remains NO-GO.** Isolated Android-accessible staging, the installed-client/device matrix, production-equivalent restore/deletion rehearsal, qualified food review, live AI quality checks and remaining lint/build/store checks are still open. The public gate remains closed.

## 18 December continuation evidence-scope correction

The remaining issue at commit `3717f61` was independently reproduced. Three focused regression cases were added before changing the code; all three failed with `incomplete_performance_evidence: true` despite every required exercise in the current accepted programme being complete (`.staging/continuation-scope-repro-20261218.txt`). A partial completion row from an earlier programme date and a partial logged optional exercise each held the active programme's evidence gate; the continuation route uses that field to reject an explicit Start request.

`Service.manual_review()` now scopes the performance-evidence gate to required exercises scheduled on or before `current_day()` in the active programme (`backend/coaching/private_alpha/service.py`):

- Each due required exercise must still have a recorded completion (`completion_recorded()` is unchanged), and every completed working set must still have RIR and reps.
- Missing required logs, incomplete required snapshots, or missing effort on a completed required working set still set `incomplete_performance_evidence: true`.
- Earlier-programme records and optional work remain stored and returned in `logs`; they neither hold nor satisfy the active programme's required-evidence gate.
- No historical records were deleted or rewritten, and no completion was fabricated.
- The separate concern gate is unchanged: poor recovery, unsure technique or active limitations still produce `action: manual_review_required` even when required performance evidence is complete. Rollback concern checks, explicit continuation, shared reservations/spending controls, frozen Stage 8.4 methodology/validators and `automatic_progression: false` are unchanged.

Regression coverage and verification:

- `test_private_alpha.test_historical_partial_does_not_block_completed_required_evidence` logs all required active evidence, inserts an earlier partial completion, confirms it remains visible in `logs` with `is_complete: false`, and confirms `incomplete_performance_evidence: false`. It then posts a poor-recovery-only report and separately an active-limitation-only report (with recovery good); each independently keeps `incomplete_performance_evidence: false` while setting `action: manual_review_required`.
- `test_private_alpha.test_partial_optional_exercise_does_not_block_required_evidence` marks an active exercise optional, logs complete required evidence plus a partial optional log with missing effort, and confirms `incomplete_performance_evidence: false` while the optional entry stays visible with `is_complete: false`. Removing RIR from a completed required working set then makes evidence incomplete again.
- `test_private_alpha.test_legacy_history_is_recognised_but_unstated_set_completion_is_not` now removes `is_complete` from an active required snapshot to verify it is incomplete, and verifies adding `is_complete: true` restores completion while the legacy history default remains covered.
- `test_hypertrophy_cohort.test_partial_history_and_optional_work_do_not_block_required_continuation` combines complete required evidence with a historical partial row and partial optional work; `manual_review()` is complete, explicit `start-training` queues a new job (202), the current plan remains active, and provider requests stay at the existing three.
- Focused new regression cases after the correction: **3 tests, OK** in 5.199 seconds (`.staging/continuation-scope-focused-20261218.txt`).
- Focused modules `test_private_alpha` and `test_hypertrophy_cohort`: **42 tests, OK** in 38.725 seconds (`.staging/focused-continuity-scope-20261218.txt`).
- Complete isolated backend discovery: **467 tests in 127.626 seconds, OK** (`.staging/backend-final-scope-20261218.txt`). This is three tests more than the 464-test run at `3717f61`.

Only synthetic and mocked data was used; no live-AI quality check was made. No paid provider call, production database access/migration, flag change, deployment, Expo build or push occurred. Unrelated modified reports (`docs/STAGE11_2_ROUTING_FIX.md`, `docs/STAGE6_LIVE_PILOT_2026-12-10.md`) and `.codex-attachments/` remain untouched. Earlier security candidates remain unchanged and outside this fix.

**Private-build gate remains NO-GO.** Isolated Android-accessible staging, the installed-client/device matrix, production-equivalent restore/deletion rehearsal, qualified food review, live AI quality checks and remaining lint/build/store checks are still open. The public gate remains closed.

## 19 December 2026 pre-build checks and local signed build

Expo Free Android build allowance remained **15/15** used for the billing period ending `2027-01-01T00:00:00.000Z`; Starter was not purchased, no new Expo application was created and no Expo cloud build was requested.

Before building, the reviewed commit `d2942401889918a8bb2d8c81161ebf5050ea3a41` was verified on this machine:

- Isolated backend discovery passed **467 tests** in 165.701 seconds with no paid provider calls.
- Mobile TypeScript passed; active `pocketpt-mobile/src` lint passed with **0 errors and 0 warnings**; Jest passed **59/59 tests across 9 suites**; Android JavaScript export passed; `expo install --check` reported dependencies up to date; `expo-doctor` reported **18/18** checks passed.
- Effective Expo configuration was 0.5.7 (16), package `com.sosenaa.pocketpt`, project `6290bf18-9b5f-466f-a098-40531616b7fe`, original owner/project name and updates disabled. Archive inspection after excluding `.staging/` found 70 clean mobile files with no database, environment, key, test or private file.
- Production snapshot rehearsal used a read-only snapshot copied to a disposable file (SHA-256 `c1a7f515fa8321cfefaff0d2b60a87a25ce9def2608e0aa8d0940f13059bde87`, 2,818,048 bytes, 7 users). Candidate startup on that disposable copy passed integrity/quick checks with **0 foreign-key violations**, retained original account/record counts and credential digest, added migrations 1–4 and was idempotent on a repeat startup. No production database was modified.

### Local build and toolchain

Local build feasibility was confirmed without WSL, Docker or a Windows-incompatible `eas build --local` path. The build ran on Windows in a disposable copy outside the repository using a portable toolchain outside the repository: Microsoft OpenJDK 17.0.21.1, Android SDK platform 36, build-tools 36.0.0, platform-tools 37.0.3, NDK 27.1.12297006, CMake 3.22.1, Gradle 8.14.3 and Ninja 1.13.2. The original EAS-managed Android keystore was retrieved through the owner's Expo account and kept outside the repository; the generated disposable `android/app/build.gradle` read keystore settings from environment variables. No keystore or password was written into the project, archive or documentation.

The first compile pass stopped in `arm64-v8a` native codegen because the SDK's bundled Ninja 1.10.2 rejects object paths over 260 characters on Windows. Swapping only that local `ninja.exe` for the compatible official Ninja 1.13.2 binary allowed the same release task to complete (`BUILD SUCCESSFUL`, `assembleRelease`). No application source, frozen Stage 8.4 coaching rule or repository Gradle configuration was changed; the only repository changes are `.easignore` (excludes `.staging/`) and this status record.

### Artifact verification

The single local artifact is `.staging/pocketpt-0.5.7-16.apk` (git-ignored and excluded from the EAS archive by `.easignore`). Verification output is recorded in `.staging/local-build-verification-20261219.txt`; build logs are `.staging/local-build-20261219-attempt1.log` and `.staging/local-build-20261219.log`.

| Check | Result |
| --- | --- |
| Size / SHA-256 | **116,276,597 bytes**; `43274197c50e29875b2f7b46de32fb29f6dccb698c44ca5e2b24e4462bc965be` |
| Zip integrity | 1,348 entries; `testzip` **ok**; no environment, keystore, SQLite database or private deployment files found |
| Package metadata (`aapt2`) | `com.sosenaa.pocketpt`; `versionName 0.5.7`; `versionCode 16`; label `PocketPT`; minSdk 24; target/compileSdk 36; launchable `MainActivity` |
| Native ABIs | `arm64-v8a`, `armeabi-v7a`, `x86`, `x86_64` (same four as 0.5.6 (15)); 80 native libraries |
| Signature (`apksigner`) | **Verifies**; APK Signature Scheme v2 true, v1/v3 false; one signer |
| Signer certificate SHA-256 | `e7a08ee0ad4a288fe0831a92b16a60504d4692921418bc34b4e1e63cc4cbe212` — identical to the downloaded **0.5.6 (15)** APK and the existing EAS keystore record |
| Embedded app config | `version 0.5.7`; `android.versionCode 16`; `updates.enabled false` |
| Embedded JS bundle | `assets/index.android.bundle`, 1,936,200 bytes, SHA-256 `ab2338ad8866a559d98b3c9fad20a97f8099371450095ddd97f500a199119ecf`; references `https://pocketpt.onrender.com`; no `localhost`, `127.0.0.1` or `10.0.2.2` endpoint |
| Source parity | Disposable build copy `src/` hashes matched commit `d294240`; only prebuild's `package.json` script updates and generated `android/` differed |

The matching package, higher versionCode and identical signer support an in-place **Update** over 0.5.6 (15) with account and records retained; the physical-device Update prompt and data-preservation check have not yet been performed.

### Remaining gate and next actions

The APK is a locally built, correctly signed update candidate, but it is **not yet ready to install as the 0.5.7 update**. Production Render `pocketpt` still runs `808fd9be574072f9e85e3c5181ae4f22e03d8d25`; its `/api/health` lacks the candidate's new capabilities and `/api/home/training` is absent. Full 0.5.7 compatibility requires an approved production deployment of `d294240`; no Render control API key or deploy hook is available locally, so an owner-triggered dashboard deploy (or privately supplied deployment hook/key) is required after explicit approval.

No production change, deployment, push, paid call, subscription, new app or Expo build occurred. Once deployment is approved and verified live (health/capabilities and key routes), install this APK over 0.5.6 (15), confirm the **Update** prompt, then verify the same account, dated training and partial set recovery, history, Food preview/shopping, Home links, notifications and data preservation before recording the update as complete.
