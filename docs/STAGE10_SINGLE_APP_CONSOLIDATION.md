# Stage 10 — Single PocketPT app consolidation

13 December 2026. The owner chose the original PocketPT app and its existing account/backend. The mobile coaching screen now uses the standard PocketPT session and `/api/coaching/hypertrophy`; accepted plans and workout logs use the same `users.db` tables as the existing app. Access is account-allowlisted. Generation, acceptance and progression remain off unless separately enabled.

Removed the duplicate Expo package/build profile, web-only private-alpha screen, local standalone launcher/proxy and dedicated Render deployment files. Preserved the frozen Stage 8.4 coaching/validation implementation.

Before cleanup, the local preview database was integrity-checked and backed up with SQLite's online backup API. A DPAPI-encrypted archive was verified by decrypting it under the current Windows user and matching its SHA-256 to the source. The source database remains untouched. It contains an assessment, readiness answers and feedback only; it has no candidate, accepted plan, workout or set log. No live data transfer occurred.

Focused verification: mobile typecheck passed; 5 focused mobile tests passed; 52 backend private-alpha/integration tests passed. The UI tests still emit existing Expo notification and React `act(...)` warnings. No provider call was made.

**Release status (13 December 2026):** commit `e9abab6a463d6d0902006dffd536c16c7c43be82` was manually deployed to the existing Render service `pocketPT` (deployment `dep-dcff2orncjis73b73ah0`). The live `/api/health` endpoint returned HTTP 200 with `status: ok`. The service uses `/var/data/production/users.db`; a pre-deploy SQLite online backup is at `/var/data/production/users-pre-single-app-20261213.db` and passed `quick_check` with matching per-table row counts. No database schema migration or experimental route activation was run.

The original PocketPT Android internal preview build succeeded on Expo: [build 4efc89ab](https://expo.dev/accounts/sosena/projects/pocketpt-mobile/builds/4efc89ab-8761-495d-b1c9-0279ed7ad6e4), app version `0.5.1` (Android version code `10`), source commit `e9abab6`. This used one included Expo build; it is an internal test APK, not a Play Store release. Install from the build page on the Android device. No new hosting add-on was purchased during this release.

The owner can create an account through normal PocketPT registration. Coaching remains unavailable until the owner provides the registered username for account allowlisting and the integrated schema is deliberately installed. Paid generation, acceptance and progression remain disabled. The archived owner-preview assessment was not copied; re-enter it in the original app. No AI calls were made.

The user-specific archive is ignored by Git at `.private-alpha/owner-preview/archive/owner-alpha-20261213T183832Z.sqlite3.dpapi.json`; its companion `.archive-info.txt` describes DPAPI recovery. It is decryptable only by the same Windows user profile. The unencrypted source remains at `.private-alpha/owner-preview/alpha.sqlite3` for now.
