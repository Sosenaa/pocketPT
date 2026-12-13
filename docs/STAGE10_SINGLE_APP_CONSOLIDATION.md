# Stage 10 — Single PocketPT app consolidation

13 December 2026. The owner chose the original PocketPT app and its existing account/backend. The mobile coaching screen now uses the standard PocketPT session and `/api/coaching/hypertrophy`; accepted plans and workout logs use the same `users.db` tables as the existing app. Access is account-allowlisted. Generation, acceptance and progression remain off unless separately enabled.

Removed the duplicate Expo package/build profile, web-only private-alpha screen, local standalone launcher/proxy and dedicated Render deployment files. Preserved the frozen Stage 8.4 coaching/validation implementation.

Before cleanup, the local preview database was integrity-checked and backed up with SQLite's online backup API. A DPAPI-encrypted archive was verified by decrypting it under the current Windows user and matching its SHA-256 to the source. The source database remains untouched. It contains an assessment, readiness answers and feedback only; it has no candidate, accepted plan, workout or set log. No live data transfer occurred.

Focused verification: mobile typecheck passed; 5 focused mobile tests passed; 52 backend private-alpha/integration tests passed. The UI tests still emit existing Expo notification and React `act(...)` warnings. No provider call was made.

**Not released:** Render has not received the integrated routes/schema, and Expo has not built the original app with this change. Production migration/feature activation and Expo release remain pending separate owner review. The existing account can use normal registration in PocketPT, but the coaching button will remain hidden until the integrated backend is deployed and that account is allowlisted.

The user-specific archive is ignored by Git at `.private-alpha/owner-preview/archive/owner-alpha-20261213T183832Z.sqlite3.dpapi.json`; its companion `.archive-info.txt` describes DPAPI recovery. It is decryptable only by the same Windows user profile. The unencrypted source remains at `.private-alpha/owner-preview/alpha.sqlite3` for now.
