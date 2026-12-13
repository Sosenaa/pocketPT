# Continue the approved private release

13 December 2026. Keep this handoff short; do not repeat historical research/tests.

## Current state

- Owner explicitly approved the existing Render service's 1 GB disk at USD0.25/month,
  shared backend deployment, production backup preservation, private assessment/
  account transfer to Render, and one included Expo Android build.
- Paid AI generation is NOT authorised. Keep it disabled.
- Reviewed branch `codex/stage9-private-alpha-foundation` pushed through `a891661`.
  Vercel deployment disabled for this branch. No merge/main push.
- Existing production service remains unchanged on deployed commit
  `5fe61e69266041ffda2a80e81b2acdfa7cd1727c`.
- No disk attached, no backend deployment, no APK build submitted (last checked).
- Owner manually added the dedicated Render SSH public key. SSH works; actual
  runtime is Linux, Python 3.14.10. This is not full deployed-alpha verification.

## Verified backup and current blocker

Remote backup: `/tmp/pocketpt-approved-production-backup.sqlite3`.
SQLite integrity: `ok`; size: 200704 bytes.
SHA-256: `2fca0d0ca02157fb2192ad8c5e9239b8aa2819959d855a8f1781e1409af1d807`.
No individual database records were printed.

The owner subsequently explicitly approved the local download. It completed over
SSH; local SHA-256 matches the remote backup and SQLite integrity is `ok`.
Private operator seed `.private-alpha/deployment/pocketpt-alpha-bootstrap.json`
contains that backup plus the actual alpha environment. Never print, commit or
send it to Expo. The owner entered it as a Render secret file; verify that it was
saved with **Save only** before proceeding. The first-start consumer is now
implemented in `bootstrap.py` and `start-shared.sh`: it verifies the seed version,
SHA-256 and SQLite integrity, restores atomically only when the disk target is
absent, and refuses a conflicting existing database. Focused tests: 22 passed.

## Existing private operator files (never Git, Expo or chat)

- SSH private key: `.private-alpha/deployment/render_alpha_ed25519`.
- Known hosts: `.private-alpha/deployment/known_hosts`.
- SSH target: `srv-d6uq3icr85hc7390ai3g@ssh.frankfurt.render.com`.
- Owner export: `.private-alpha/owner-preview/render-owner.env` was generated
  without printing values. It contains actual assessment/screening and login hash;
  transfer only to the approved Render service. Generation/acceptance flags are 0.
- Backup helper: `.private-alpha/deployment/backup.py`; remote helper
  `/tmp/pocketpt-backup.py`. It refuses to overwrite an existing backup.

## Remaining essential sequence

1. Confirm the Render secret file is saved only. Recheck the latest production
   backup immediately before cutover, since production may have newer writes.
2. Provision only the authorised 1 GB disk; restore the verified database without
   schema changes. Alpha has a different database
   at `/var/data/.private-alpha/owner/alpha.sqlite3`.
4. Deploy reviewed source with `deploy/private-alpha/start-shared.sh`, one worker,
   four threads. Alpha namespace is `/private-alpha`. Preserve the existing
   production environment and model. Keep generation disabled. Refer to
   `docs/STAGE10_1_RELEASE_STATUS.md` for the data-safe rollback command.
5. Verify Linux alpha execution, HTTPS, owner/native authentication, separate
   stores, unchanged existing routes, persistence across restart, and rollback.
   Synthetic/mock checks only; do not generate an owner programme.
6. Configure Expo `EXPO_PUBLIC_ALPHA_API_URL` as
   `https://pocketpt.onrender.com/private-alpha` ONLY after it works. Use the
   `private_alpha` profile, package `com.sosenaa.pocketpt.alpha`, separate channel.
   Existing Expo account `sosena`; project `6290bf18-9b5f-466f-a098-40531616b7fe`.
   Last verified allowance: 8 of 15 Android builds used. Recheck before submission.
   Inspect upload contents: no private files, credentials, DBs or Git metadata.
7. Submit one internal APK within the existing allowance. Never change the
   production channel. Provide its real installation link after build verification.
8. Owner prepares the exact programme job in-app; separate explicit approval is
   required for the Luna Low three-request maximum USD1.794375 scope. No paid call
   or automatic acceptance may happen before that approval and individual review.

No additional ZIP, coaching development, broad regression matrix or new services.
