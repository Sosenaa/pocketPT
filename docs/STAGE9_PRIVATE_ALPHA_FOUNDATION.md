# Stage 9 — isolated private-alpha foundation

12 December 2026. Bounded local implementation. Public and owner-activation gates
remain **CLOSED**. No paid requests, new generation benchmark, production database
access/migration, production deployment, push or Expo release.

The owner's latest direction is to enter the actual athlete assessment in the app.
No personal preferences, screening answers or owner programme have been supplied or
generated. Development fixtures are explicitly synthetic. Autonomous generation and
automatic progression remain disabled. A full generation journey cannot be claimed
until separately authorised generation is integrated and tested.

## Implemented pathway

`/PrivateAlpha` is a separate, unlinked browser route. All requests use the local
`/api/private-alpha` prefix, ignoring production API environment settings. The
off-by-default standalone Flask factory does not import `app.py`, migrate at startup
or register a production coaching engine. An immutable server-side owner allowlist,
separate hashed preview account/session cookie, CSRF token, same-origin checks and
strictly contained store protect the experimental pathway. A separate activation
flag is false by default; the owner preview CLI always keeps it false.

The app saves blank-by-default athlete details, experience, routine, equipment,
selected days, preferred minutes, explicit day limits and optional priorities.
Permission for up to 20% extra time is an explicit choice. Actual limitations and
readiness questions are persisted with dated provenance and assessment identity.
Unknown/affirmative concerns block acceptance. This is a conservative self-report
triage receipt, **not** a validated medical screening instrument or certification.
Qualified readiness review remains an activation requirement where appropriate.
The inherited experimental receipt names are retained internally; they do not imply
clinically verified clearance. Latest structured restrictions also block imports.

A reviewer supplies a strategic roadmap and programme start, then downloads the
authority/schema/catalogue/brief for that exact saved assessment. No AI call occurs.
A complete versioned JSON programme is independently assessed using the explicit
`pocketpt.private-alpha.stage84.v1` import policy. Synthetic-origin bundles are
refused by real-owner stores. Rejections and findings are retained. An immutable
import key/digest prevents accidental duplicate or conflicting imports. Validation
does not activate a programme. Individual human-review attestations bind the exact
candidate and assessment; professional credentials are not independently verified.
Explicit acceptance is separately locked and revalidates transactionally against
current screening, reports, actuals and revision. Stale or duplicate acceptance
fails. No owner programme has been activated.

Accepted synthetic test fixtures exercise existing roadmap and training projection
services. The reviewed phase horizon is explicit (not an automatic four-week plan).
Presentation preserves exercise order, warmups versus work, repetition ranges,
rest, planned RIR, calculated duration and unknown starting loads. Existing
`CoachedExerciseRow` and `training_diary.py` record actual per-set load, reps and
optional actual RIR. Null effort remains unknown; zero RIR is meaningful. Unit and
variant identity are server bound. Per-hand kg, machine stack, assistance, bodyweight
and band setup are distinguished; unsupported total-volume arithmetic is withheld.
Completing a checkbox without actual measurements is rejected. Working completion
does not require completing optional warmups. Corrections retain before/after actuals
and their dated prescription in the same transaction.

Recovery/technique/limitations use existing structured reports. Missing effort,
partial sets or unlogged scheduled exercises hold progression. Reported concerns
request manual review; no provider or autonomous adjustment is invoked. A successful
routine stays stable. Exercise substitution is currently a new individually reviewed
whole-programme import, preserving old actuals and units; there is no autonomous
single-exercise substitution button in this foundation.

## Minimal shared changes and policy preservation

`database.py` gains a request-scoped connection factory (ContextVar); its normal
database behaviour is unchanged outside an explicit preview scope. `training_diary`
adds tightly tagged alpha-only actual RIR/unit/set-identity/audit handling. Ordinary
legacy food/workout routes and databases are not redirected globally.

Pure frozen Stage 8.4 dependencies are materialised into `coaching/private_alpha`,
with exact original function bodies and narrowed import paths. This avoids importing
the research tree, SciPy, a solver or a paid provider. `frozen_provenance.json` records
original source/body hashes and 13 runtime-file hashes; the importer refuses changed
frozen runtime files. `.gitattributes` preserves their LF bytes across checkouts.
The shared existing assessment, catalogue, workload, structural validation, timing,
roadmap and history implementations are reused unchanged. Full-context/catalogue
and block/measurement/preparation/calibration/mandatory-result parity was checked
against all four retained Stage 8.4 draft/final prescriptions. The original Stage8.4
brief is exact. Frozen historical timing prose still describes its experiment;
the Stage9 authority adds actual caller-owned strict/flexible time commitments.
No optimiser, score, new volume minimum, fixed dose tuple or new coaching restriction
has been introduced.

## Verification and limitations

- **25/25** focused private-alpha tests, 25.025 seconds in the final run. All provider
  construction, outbound socket connections and DNS blocked. Auth/isolation,
  default-off/activation locks, screening, exact policy/units, rejection retention,
  review/acceptance, stale inputs/actuals, actual RIR zero/null, warmups, bands and
  bodyweight, per-hand/assistance totals, interrupted import, history, restore,
  persistent pause and incomplete-data holds are covered. The latest concern test
  also denies restoring an old programme after a reported restriction.
- **43/43** focused existing daily tracking, adjustment, foundation and roadmap
  regression tests, 13.797 seconds. Paid provider and outbound network blocked;
  `experiments`, SciPy and NumPy imports blocked. Existing provider tests use mocks.
- TypeScript/Vite build passes (322 modules); scoped frontend ESLint passes.
  Receipts and original failed source are retained in the evidence archive.
- Initial generator checksum mistakenly included its own manifest; corrected with
  an explicit 13-file list. Initial frontend type errors were corrected. First
  legacy runner lacked repository import path (37 tests passed + one loader error);
  its source/result are retained, then all 43 passed without changing tests.
- Checkout inspection exposed Windows newline translation changing frozen byte
  identities: the worktree passed but its initially committed LF copies would not
  match the CRLF checksums. The generator now explicitly writes LF, the manifest
  was rebuilt, LF invariants added, and all 25 tests passed again. The old manifest
  is retained. This is a source-packaging correction, not a coaching-policy change.
- Initial ZIPs omitted the legacy `test_progress` helper and non-Python frozen
  runtime files. Dependency inspection and an extracted-source run caught these
  packaging defects (20 alpha errors from missing frozen manifest; source retained).
  The corrected isolated copy passes 25/25 alpha and 43/43 legacy tests, respectively
  24.909 and 17.571 seconds. The final export explicitly includes the omitted files
  and verifies every archived frozen runtime hash. Earlier archives are retained
  separately. These Windows checks still do not establish Linux/browser operation.
- Browser integration is **NOT verified**: both in-app browser and local Opera,
  plus shell HTTP requests, timed out to loopback services even after a local-only
  elevated launch. Vite/Flask reported ready, but no page was successfully loaded.
  Servers were stopped. The first synthetic server launch blocked its own loopback
  DNS; the test-only harness now permits loopback lookup while blocking outbound
  connections. An existing Vite cache permission error was avoided with a separate
  alpha-only cache. No firewall or system security settings were changed.
- **Linux execution NOT performed**: Docker is unavailable; WSL inventory fails
  with “The file cannot be accessed by the system.” Windows/import checks do not
  prove Linux hosting. The container recipe is provided for a later authorised
  isolated environment. Phone, accessibility, keyboard and real gym duration testing
  remain pending. No mobile code changed.
- No live programme quality, physiological effectiveness, professional qualification
  or readiness clearance is claimed. Existing Stage8.4 evidence remains experimental.

Owner activation blockers: complete actual in-app assessment; appropriate readiness
screening/review; separately prepared and individually reviewed owner programme;
successful browser and Linux journey; explicit environment/activation approval.
Autonomous generation needs separate authorisation and remains unavailable.

See [operator guide](STAGE9_PREVIEW_AND_IMPORT_GUIDE.md),
[Linux recipe](stage9/LINUX_VERIFICATION.md) and retained test receipts. The technical
ZIP includes a START_HERE, complete relevant sources, dependencies, before versions,
synthetic parity fixtures, failure evidence and checksum manifest; no databases or
real-user records are exported.
