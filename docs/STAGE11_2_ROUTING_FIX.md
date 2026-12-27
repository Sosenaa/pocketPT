# Stage 11.2 — Hypertrophy routing correction

Date: 14 December 2026
Baseline: `7d7778c` (`Fix coaching access routing for PocketPT`)

## Root cause

The onboarding completion route called `trainingPlanGen()` whenever no training
plan existed and the account was not the configured Stage 8.4 allowlist member.
The account allowlist was incorrectly deciding which hypertrophy engine ran.
`trainingPlanGen()` then reached `training_coach.generate_validated()`, whose
baseline audit produced the message about supplying a current weekly routine or
entering “not sure”. The warning was evidence of the legacy call path, not a
missing answer in the athlete’s form. The available checkout does not include
the owner’s live account’s stored programme metadata, so the engine provenance
of each earlier generic programme cannot be independently established from
production records here.

## Changes

- The authenticated access response now classifies the requesting account’s
  own saved training goal and exposes `hypertrophy_required`, including when
  the account is not allowlisted or the account configuration is missing.
- Onboarding completes without generating a legacy hypertrophy plan. Existing
  diet generation remains available, and onboarding no longer promises a
  training plan will be created automatically.
- Both `trainingPlanGen()` and its internal legacy construction helper fail
  closed for hypertrophy. Legacy training, review, adjustment and replacement
  endpoints also reject hypertrophy requests. Goal changes are checked against
  current saved details/profile at request time.
- Current/future Train requests require an accepted Stage 8.4 programme.
  Previously saved legacy programmes remain readable on past dates and are
  marked `legacy_historical`; the stored legacy rollback pointer no longer
  selects a hypertrophy programme as active.
- Train distinguishes unsupported disciplines from hypertrophy access errors.
  More no longer offers a duplicate hypertrophy route or legacy generation for
  hypertrophy. The standalone `HypertrophyCoach` stack route was removed; the
  existing Stage 8.4 screen is entered through Train.
- No model, prompt, spending amount, policy, database schema or production
  feature flag was changed. No AI provider call was made.

## Verification

Focused backend tests cover account classification, onboarding completion,
legacy route rejection, nutrition preservation, current versus historical plan
selection and Stage 8.4 access. Focused mobile tests cover unallowlisted,
misconfigured, paused, expired-session and network-failure routing. Full app
tests and production deployment are recorded after release verification.

Local verification completed:

- 78 focused backend regression tests passed, including onboarding without a
  legacy hypertrophy generation call and direct legacy-endpoint rejection.
- Mobile TypeScript typecheck passed.
- Full mobile Jest suite passed: 9 suites, 51 tests.
- Android Expo bundle export succeeded (1,179 modules, 30 assets).
- `git diff --check` passed. Expo emitted existing non-blocking notification
  configuration and React `act()` warnings during the mobile test suite.

## Release verification

- Commit `45381cb01afccd6d58724a2dfeb18d46896276e9` was deployed to the
  existing Render service. Render reported `Deploy succeeded | Live` and
  `/api/health` returned HTTP 200 with status `ok`.
- Before deployment, the production database was backed up to
  `/var/data/production/users-pre-stage11-2-20261214-45381cb.db`. The backup's
  SQLite quick check returned `ok`; SHA-256:
  `5b376668a4df06830764a9db9dfc390662a6970e0eb0856bf2da895b9a472d7`. After
  deployment, the live database also passed `PRAGMA quick_check`; no experimental
  schema was installed and no alpha data was copied into production.
- The unauthenticated coaching access endpoint returned HTTP 401 as expected.
  No feature flags or account permissions were changed, and no paid AI request
  was made.
- Expo Android internal build `51ca9625-cd0e-4588-98f6-67bcf1b8012e` succeeded
  from commit `45381cb`, producing PocketPT `0.5.4` (version code `13`). The
  [build and installation page](https://expo.dev/accounts/sosena/projects/pocketpt-mobile/builds/51ca9625-cd0e-4588-98f6-67bcf1b8012e)
  provides the APK installation link and QR code. The Expo project is on the
  Free plan; the dashboard showed 12 of 15 included Android builds used and no
  upcoming charge at build time.

The owner account still needs to be identified by username before account-level
allowlisting, additive schema installation or Stage 8.4 activation. No password
is requested or recorded here. The account-specific coaching journey has not
been activated or end-to-end tested against an owner account.
