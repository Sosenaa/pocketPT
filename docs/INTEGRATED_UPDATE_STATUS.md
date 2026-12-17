# PocketPT integrated update status

Base `808fd9be574072f9e85e3c5181ae4f22e03d8d25` on `codex/stage9-private-alpha-foundation`. The last verified installable release is 0.5.6 (15). The local candidate is 0.5.7 (16). No live update, paid request, production migration, branch push or new build occurred.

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
| 3.4 Shopping and diary | Blocked | shopping_storage.py, meal_previews.py, ingredient_diary.py | Shopping checks preserved for unchanged quantities; changed quantities need recheck | 4954361 | Complete date and substitution demand reconciliation |
| 3.5 Food acceptance | Blocked | test_weekend_regressions.py, test_food_swaps.py | Atomicity, foreign-user rejection and lost confirmation covered | 4954361 plus last commit | Finish recipe and shopping requirements, then repeat after upgrade |
| 4.1 Shared Home date | Passed | PlanScreens.tsx, hooks.ts, training_diary.py | Dated Home data and exact Train intent | 4954361 | Check timezone boundaries on Android |
| 4.2 Home actions | Passed | PlanScreens.tsx, navigation.ts | Existing destinations for workout, meals and due checks | 4954361 | Verify all visible states and accessibility on Android |
| 4.3 Home acceptance | Untested | train-access.test.tsx, test_mobile_redesign.py | Partial automated Home and Train coverage | 4954361 | Walk all Home states on device |
| A. Protect accounts and data | Blocked | database.py, start-pocketpt-render.sh, test_weekend_regressions.py | Live mount read-only check and synthetic WAL restore passed | 4954361 | Approve backup destination and run production-equivalent restore rehearsal |
| B. Account lifecycle | Blocked | account_lifecycle.py, mobile_auth.py, AccountPrivacyScreen.tsx, MoreScreens.tsx | Synthetic recovery, replay, revocation, export and deletion passed. Offline sign-out distinguishes device clearing from server confirmation. Render SMTP host is absent. | 4954361 plus last commit | Configure mail and verify delivery. Approve deletion retention and support workflow. |
| C. Beyond the first week | Blocked | HypertrophyCoachScreen.tsx, ExerciseSets.tsx, WorkoutRestTimer.tsx | Existing history and programme states retained | f1501d8, 4954361 | Connect a reviewed end-of-block continuation and complete reminders testing |
| D. Privacy and operations | Blocked | app.py, account_lifecycle.py, private_alpha/generation.py | Route timing/redaction and test isolation. Live traffic, retention and alerts unverified. | 4954361 plus last commit | Review processor data flows and exercise alert/rollback handling |
| E. Android checklist | Blocked | app.json, package.json, .easignore | Original Expo identity resolves. Signed artifact and Play Console checks absent. | 4954361 | Confirm permissions, Play paperwork and signature continuity |
| J1 | Passed | test_hypertrophy_cohort.py, coaching-flows.test.tsx | Two mocked member journeys, three provider requests per successful job, stable acceptance replay | f1501d8, 4954361 | Repeat from signed fresh install |
| J2 | Passed | test_hypertrophy_cohort.py, workoutDate.ts | Pre-start preview, scheduled lookup and wrong-date rejection | f1501d8 | Repeat day boundary and first session on Android |
| J3 | Untested | ExerciseSets.tsx, test_mobile_redesign.py | Returning-diary automation. Signed upgrade with a partial session untested. | f1501d8, 4954361 | Exercise in-place upgrade and resume |
| J4 | Untested | test_hypertrophy_cohort.py, test_weekend_regressions.py | Owner isolation and session revocation covered separately | 4954361 | Switch accounts on Android during interrupted writes and alarms |
| J5 | Untested | test_mobile_setup.py, test_mobile_redesign.py, PlanScreens.tsx | Focused existing routes passed. Broad compatibility failures remain. | 4954361 | Complete old/new API and client matrix |
| J6 | Untested | test_food_swaps.py, test_weekend_regressions.py | Separate preview, retry, swap, actuals and shopping checks | 4954361 plus last commit | Complete combined food and shopping journey including restart |
| J7 | Blocked | test_integrated_hypertrophy.py, HypertrophyCoachScreen.tsx | Mocked generation controls and history only | f1501d8, 4954361 | Verify reviewed continuation, offline return and end-of-block behaviour together |
| J8 | Passed | test_weekend_regressions.py | Isolated outbox, two sessions, export isolation and disposable deletion | 4954361 | Verify real mail and app/browser fallback |
| Correctness gate | Failed | test-pocketpt-isolated.py | Focused suites passed. Full backend discovery has existing failures. | Last commit | Resolve the old compatibility suites and repeat discovery |
| Durability gate | Blocked | database.py, test_weekend_regressions.py | Synthetic SQLite restore and required-path failure verified | 4954361 | Upgrade/restart and full restore with ownership and deletion reconciliation |
| Privacy gate | Blocked | account_lifecycle.py, app.py | Isolation, revocation and redaction demonstrated locally | Last commit | Finalise policy, support, retention and link-delivery review |
| Coaching and nutrition gate | Blocked | Stage 8.4, ingredient_diary.py | Frozen engine retained. Qualified food-content and suitability issues open. | 4954361 | Complete catalogue review and qualified disposition |
| Usability gate | Untested | Original five tabs | Mobile tests and bundle export | Last commit | Android accessibility, permissions, keyboard, fold/unfold and lock checks |
| Performance gate | Untested | app.py | Route timing locally verified. No cold/resume or slow-network sample. | Last commit | Measure launch, save, search and history timings |
| Operations gate | Blocked | database.py, start-pocketpt-render.sh, account_lifecycle.py | Mount healthy read-only. Mail, restore and alerts pending. | Last commit | Rehearse rollback, restore and alert response |
| Delivery gate | Blocked | app.json, eas.json | Existing package/project, 0.5.7 (16), all 15 included Android builds used this period | Last commit | Confirm compatible backend, included quota and signing before submitting one APK |

## Storage and rollback

Migrations 1 and 2 add meal preview and account lifecycle tables respectively. They are transactional and versioned. The verified prior backup is `/var/data/production/users-pre-normal-20261215T200704Z.db`. It does not include later writes. Before an authorised deploy, take a fresh transactionally consistent SQLite backup on the mounted store, verify its digest and integrity in a separate restore target and record its recovery timestamp. The synthetic backup test restored committed WAL rows and excluded pending writes. A proposed owner-approved schedule is a fresh backup before each migration and daily backups with a 24-hour recovery window and 14-day retention. The independent encrypted destination, recovery time and deleted-account restore procedure still need a rehearsal.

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

Once the release gates and included build allowance are confirmed, run `npm run build:android` in `pocketpt-mobile`. Verify the completed installer against the previous signing certificate before sharing it. On Android, require an **Update** prompt and keep the existing app installed. Verify the same account, dated training and partial set recovery, history, Food preview and shopping, Home links, notifications, and recovery. Verify a clean install separately.

## Verification commands

The Windows backend runner preloads Flask from a disposable directory, blocks dotenv and socket access and supplies synthetic credentials. Provider responses, mail and test accounts are synthetic. The candidate backend publishes additive `dated_home_training_v1`, `exercise_history_v1` and `meal_plan_preview_v1` capabilities locally. Render remains on the existing revision. The tests do not assert those capabilities are deployed. The focused command below passed 120 tests with zero failures or skips.

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/test-pocketpt-isolated.py test_weekend_regressions test_food_swaps test_daily_tracking test_mobile_redesign test_mobile_setup test_hypertrophy_cohort test_integrated_hypertrophy test_mobile_alpha test_weekly_catalogue test_ingredient_diary
.\backend\.venv\Scripts\python.exe -B scripts/test-pocketpt-isolated.py
```

Full discovery ran 445 tests, with 429 passes, 9 failures, 7 errors and zero skips. The unsuccessful cases cover historical roadmap, lifecycle and exercise-replacement flows, a frozen source/evidence check, an obsolete shared-alpha import and the rowing source assertion. An exported `808fd9b` run of the affected modules reproduced the same 15 non-rowing case identities. The rowing case was rerun from a base export with web and mobile sources included and reproduced the same source assertion failure. An earlier intentionally partial export missed some source files and is not used as comparable coverage.

The locked mobile dependency install passed in a temporary directory after network access was available. Mobile commands run in `pocketpt-mobile` include `npm run typecheck`, `npm test -- --silent` (54 passed across 9 suites, zero skips), `npm run check` and `npx expo export --platform android --output-dir <temporary-path>`. The Android export demonstrates JavaScript bundling. Device, native signing and update evidence are untested. Repository-root `npm run test:barcode` passed 3 tests and `npm run build` passed. The broad root `npm run lint` failed with 847 errors and 125 warnings, including existing archived/experimental folders and mobile rules. No charge incurred.
