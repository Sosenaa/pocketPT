# Stage7C.5 — minimum reviewed-programme private alpha specification

12 December 2026. **Specification only; implementation and activation require
separate authorisation.** Intended owner trial window:14–20December2026, subject
to the gate below, not a release promise. Public acceptance remains separate.

Use a reviewed programme import; keep autonomous experimental generation disabled.
The failed D pilot does not need to prevent useful personal display/logging testing.
No new construction framework, sports, broad dashboard redesign or advanced athlete
intelligence is needed for this first trial.

## Four implementation steps for approval

**1. Owner-only isolated preview and screening.** Reuse Flask login/session and
`coaching/adapters/http.py` ownership checks. Add an explicit server-side immutable
owner-ID allowlist and off-by-default private-alpha flag on every experimental
read/write/import/accept/review/substitution endpoint; hiding a mobile button is not
access control. Normalise owner identity through existing typed Owner contracts.
Tests must deny guest/other-user access even if IDs or flags are supplied by clients.
Use a separate configuration/connection factory and disposable experimental store,
never the production database by default. Existing schema bootstrap is explicit,
not a startup migration; target any future additive migration only at that store.

Persist a versioned appropriate screening receipt with completion status, dated
provenance, limitations/restrictions and review status. Reuse existing structured
resistance assessment/report types; do not interpret blank limitations as clearance.
Restrictions or incomplete screening block activation, while workout records remain
readable. Screening is not medical certification. Do not copy a synthetic passed
receipt to the owner account or fabricate performance/recovery observations.

**2. Reviewed import and explicit acceptance.** Reuse `PlanningService`, domain
contracts, `SQLiteCoachingRepository`, lifecycle repository and legacy projection;
add a narrow provider-free import service rather than calling `propose` with its
three-attempt/critique path. Supply exact versioned athlete/goal/roadmap, catalogue,
prescription, origin/checksum and assessment state. Independently validate under a
separately approved product policy and retain the complete findings. Current failed
pilot prescriptions are not eligible to import unchanged. A valid A witness is not
individual human approval either.

Store candidate, complete roadmap/current phase, screening/validation receipts and
dated reviewer decision separately from active state. Require idempotent import key,
owner checks, expected revision/state token and explicit acceptance after review.
Reuse transactional `accept`; stale/double/ineligible acceptance must fail atomically.
Do not alter completed history or activate merely because an import has no numerical
errors. No automatic A fallback or regeneration after an unsuitable candidate.

**3. Reuse display and actual logging.** Keep `PlanScreens.tsx`, `ExerciseSets.tsx`,
typed target projection and `training_diary.py` dated per-set history/snapshots. Verify
actual exercise IDs/order, warmups versus work, ranges/rest/planned RIR and unknown
load display. Record actual load and repetitions, then completion; a tick alone is
not performance evidence. Add optional **actual RIR** with explicit unknown/0meaning
and retained provenance; do not silently equate it with stored RPE. If an optional
RPE adapter is chosen later, preserve scale and declared conversion provenance.
Missing effort should permit ordinary logging and hold progression.

Start with a reviewed supported load convention: explicit kg for a known exact
variant; distinguish total barbell load, per-hand dumbbell load, machine stack,
assistance and bodyweight. The current “0kg for bodyweight” UI is not comparable
measured strength. Either support a variant/unit properly or exclude it from automatic
progression, not from truthful logging. Never transfer historical weights across
variants or assume a generated starting load.

Reuse CoachScreen and structured reports for recovery/technique/limitations with
unknown permitted. New concerning symptoms or restrictions require review, not an
automatic increase. Reuse substitution and lifecycle services, but revalidate the
whole affected week, unit compatibility and actual timing before acceptance. Preserve
old completed actuals and clear unsupported loads. Missing/partial observations mean
hold/no AI call; successful routines stay stable. For the first trial use manual
weekly review; automatic progression can remain disabled until comparable results
and recovery evidence justify it.

**4. Linux owner journey and rollback.** Build a separate Linux preview using
declared dependencies; do not import the research tree or silently add SciPy to
production. Run authentication/isolation/import/acceptance/history/logging/substitution/
review tests there. Freeze actual Linux source/runtime and exercise the real client
journey with synthetic data before the authorised owner trial. Windows evidence does
not demonstrate Linux hosting or physical-phone behaviour.

The kill switch denies new experimental imports/acceptance/revisions and paid
generation while retaining access to existing dated logs/history. Test an interrupted
import, failed validation, wrong owner, stale revision and switched-off flag without
partial publication. Rollback restores routing to the previous reviewed active
version, with revisions/observations preserved; do not reset/delete the experimental
database or rewrite history. Keep a pre-trial store snapshot/export and verify
restore in a disposable store. No production migration/deployment or Expo is approved.

## Private-alpha gate and current evidence

| Criterion | Reusable support now | Still required before owner activation |
| --- | --- | --- |
| Owner-only authenticated access | Login and repository ownership | Allowlist on all experimental paths; denial tests |
| Experimental isolation/status | Existing flags default false | Dedicated preview configuration/store and visible experimental status |
| Completed appropriate screening | Profile limitations and structured assessments | Persisted truthful completed receipt and any restriction review |
| Valid reviewed programme | Independent validators and retained candidates | Suitable owner-specific whole-week review and exact import validity |
| Explicit acceptance | Transactional revision/state checks | Imported-candidate gating, stale/double acceptance proof |
| Correct display | Existing typed workout renderer | Imported roadmap/current phase/warmups/unknown loads on real client |
| Supported measurement interpretation | Variant/unit calibration guards | Reviewed actual unit convention and unsupported-variant hold |
| Reliable dated logs | Per-set snapshots/history and existing tests | New programme logging/read-back/corrections, actual effort and recovery |
| Incomplete evidence safety | Focused hold tests pass; no completion-only progression | End-to-end trial confirms no unsupported progression or AI call |
| Valid substitutions | Existing replacement/history mechanisms | Experimental proposal whole-week revalidation and history proof |
| Production preservation | Stage7C.5 changes no app/database | Isolated journey and rollback prove production cannot be selected |
| Kill switch/rollback | Existing disabled engine and history readers | New preview kill switch, interrupted/stale cases and restore test |
| Linux/client operation | Source supports Flask and Windows test environment | Actual Linux preview and owner-device journey, not yet performed |

All activation criteria must be evidenced; “existing support” is not a completed
owner-alpha gate. Obtain explicit activation authorisation only after presenting
the concrete programme, screening status, tested environment and rollback evidence.
Qualified/broader real-world assessment remains necessary for public claims.

Application-specific paid generation spend reservation, durable owned jobs,
idempotency, cancellation/timeouts and no accidental legacy retries are prerequisites
**only before enabling autonomous paid generation**. They can be deferred while the
server demonstrably denies that path in the reviewed-import trial. Consumed research
approval is not an application entitlement. Do not make the owner wait for a complete
autonomous-coach system merely to test a reviewed programme.

Recommended next authorisation: these four bounded implementation steps, with
provider disabled and no production/Expo release. Then review the concrete private
alpha gate and separately approve activation. Advanced plateau/phase intelligence,
new sports and another model/tool experiment remain deferred.
