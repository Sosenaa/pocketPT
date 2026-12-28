# PocketPT 0.5.8 hypertrophy — physical-device checklist

Candidate APK: `.staging/pocketpt-0.5.8-17-training-consolidation.apk` (116,282,698 bytes; SHA-256 `a038e66b8bf697f91bd950740d79926c2a7a3c8f0099022892572a0dda3b9874`; APK v2 signer `e7a08ee0ad4a288fe0831a92b16a60504d4692921418bc34b4e1e63cc4cbe212`; `com.sosenaa.pocketpt`, 0.5.8 / 17; embedded API `https://pocketpt.onrender.com`).

Use only on an authorised test backend serving the reviewed working-tree backend with a disposable SQLite copy. Record device model, Android version, installed and candidate version codes, signing SHA-256 and backend URL before starting. Mark each step Pass / Fail / Evidence.

| # | Hypertrophy user journey step | Expected result |
| --- | --- | --- |
| 1 | In-place update to signed `com.sosenaa.pocketpt` 0.5.8 (17), certificate `e7a08ee0…e212` | Installs as an update without uninstall; existing account and dated training/food history open |
| 2 | Sign out and back in; restart app; complete onboarding with **Build Muscle** and basic gym access | Profile saved atomically; Train shows readiness review, not a legacy generator |
| 3 | Record readiness, request a programme, wait for job status, review candidate and explicitly accept | Accepted Build Muscle programme appears in Train and Home with intact dates, exercises, working sets, reps, rest and effort |
| 4 | Open a scheduled workout; log a complete session, a partial session and a skip | Results appear once with the correct date and units; existing history retained |
| 5 | Interrupt a workout, then resume; go offline during a save and retry | Recovered results appear once with correct date and units after restart |
| 6 | Change resistance goal (e.g. Build Muscle → Strength) and back; try to accept a stale proposal | Stale candidates rejected; replacement requires fresh readiness and explicit acceptance; old workouts and actuals remain readable |
| 7 | Run weekly check-in / four-week continuation with recorded evidence | Evidence-backed continuation or explicit incomplete-evidence hold; no unapproved publication |
| 8 | Open Food history, record and edit a meal, check totals and scanner | Dated food history and nutrition totals remain consistent |

Stop and report if the backend returns 404 for `/api/training/programmes/*`, if acceptance/generation is disabled, if Android requests an uninstall, or if the signing fingerprint differs. Report pass, fail and evidence for every step.
