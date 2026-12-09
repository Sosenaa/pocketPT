# A–D implementation handover — 8 December 2026

**Later verification:** the [9 December Stage 4 review](STAGE4_QUALITY_VERIFICATION_2026-12-09.md) adds adversarial checks, records newly exposed defects and bounded corrections, and sets the resistance-first quality priorities. Counts/proofs below retain their original historical scope; they are not launch approval. In particular, the original rowing hash proof refers to its original Slice C/D source, not to all subsequent legitimate specialist changes.

The four engineering slices are implemented and verified in isolated offline workflows. **The new engine remains disabled for production.** No paid AI calls, production data access/migrations, deployments, model changes, pushes or Expo releases occurred during A–D. Existing gpt-4o-mini policy is unchanged. Professional programme quality is **not established** by these tests; independent coach review and explicitly authorised live proposal evaluation remain rollout gates.

## Architecture delivered

A modular monolith retains Flask/SQLite/React/Expo. `backend/coaching` provides versioned contracts, trusted capability registration and sport-independent lifecycle services. Adapters own provider configuration, owner-scoped persistence/transactions and additive HTTP routes. The legacy registered adapter preserves existing generation semantics. Specialist modules own assessments, constraints, strategy, prescriptions, validation and review. No request can dynamically import a module.

The new path runs assessment → independently established constraints → validated, persisted strategic roadmap → justified current phase/horizon → detailed specialist proposal → deterministic validation → independent critique/bounded repair → explicit owned acceptance → compatible dated programme → actual logging → conditional review. Future phases are provisional intentions. A block is not the whole long-term roadmap and is not universally four weeks. Missing results hold the prescription without calling the provider; reported concerns can receive scoped review.

SQLite migrations are explicit and additive, never run automatically by the new engine at startup. Proposal claims prevent owner/key duplicates and conflicting replay. Acceptance compares owner, revision, context fingerprint and start date, and atomically publishes legacy-compatible workout rows with provenance. Failed/stale proposals leave current plans unchanged. Revisions and dated actual snapshots remain available. Disabling creation does not remove historical readers or normal daily logging.

The corrected hypertrophy specialist proposes real split/selection/role/dose choices instead of fixed slots and a universal two-set allocator. Independent calculations review direct/supporting/regional/grouped work, timing, exact identities, known-load evidence and contextual fatigue combinations. Structured exceptions need actual constraints and alternatives. An AI approval cannot override hard violations. Workload envelopes do not renew simply because a new calendar block starts. See [Slice C details and sources](COACHING_SLICE_C.md).

The architecture supports later observation/metric services and independent disciplines through explicit inputs, provider/repository ports, stable versioned prescriptions and decision history. It does **not** implement athlete intelligence, adaptive nutrition, live voice coaching or goal simulation now; the existing verified nutrition functionality remains intact. Mature coordination of competing goals is a later increment, not two concatenated complete plans.

## Verified milestones and actual results

| Milestone | Local commit | Executed gate |
|---|---|---|
| A — contracts/compatibility | `96ed81f` | 259 backend tests passed, 65.705 s; 16 retained behavioural variants unchanged; registered full legacy generation parity; provider/registry/ownership/history/import checks |
| B — roadmap vertical slice | `a7e923e` | 271 backend tests passed, 73.505 s; focused foundation/roadmap 18 passed after port refinements; web build and isolated browser roadmap check |
| C — hypertrophy correction | `0849162` | 287 backend tests passed, 76.600 s; 14 specialist tests; 16 old semantic variants + 8 new controlled examples; no changed canonical IDs |
| D — rowing extension | Separate local milestone following this report | 292 backend tests passed, 79.842 s; five rowing flow tests passed; repeated proof runner five passed, 1.859 s, after final fixture wording; web TypeScript/production build passed |

Commands actually executed from the repository root:

```powershell
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p 'test_*.py'
.\backend\.venv\Scripts\python.exe -B scripts/compare_coaching_programmes.py --output docs/fixtures/coaching-slice-c-comparisons.json
.\backend\.venv\Scripts\python.exe -B scripts/verify_rowing_extension.py --output docs/fixtures/rowing-extension-proof.json
npm run build
git diff --check
```

No skips were reported. Final full-run output is retained locally in ignored `.training-evaluation/slice-d-tests.txt`; it contains expected warnings from deliberate failure-path tests, with final `OK`. Earlier milestone logs are retained there too. The committed machine-readable reports make the comparison and extension gates repeatable without paid requests or real athlete data.

The original audit baseline file was not rewritten. Its strict whole-file `--check` detects the intentional `training_coach.py` source hash change from A/B adapter/horizon compatibility. The comparison runner separately requires equality of **all 16 behavioural results**; it does not ignore a changed prescription. Existing food, diary, shopping, progress, training adjustments and logging regressions remain in the full suite.

Failures found and resolved rather than weakening gates: a first local preview registered Flask static routes too late (moved before fixture requests); local sandbox networking initially prevented browser access (used the approved loopback process); first roadmap typography was hard to read (scoped readable font and visually rechecked); candidate deduplication accidentally omitted deadlift alongside RDL (added distinct systemic-demand signature). Hard constraints, ownership checks and quality tests were retained.

## Acceptance matrix

| Gate | Result and evidence |
|---|---|
| A1 | Passed: 16 unchanged retained semantic variants plus controlled old/registered full generation parity; source hash change explained separately |
| A2 | Passed: full suite, registry duplicate/version/disabled history, provider failures/deadline/model bounds, owner-scoped reads |
| A3 | Passed: missing logs hold with zero provider tasks; explicit concerns take scoped review without earned progression |
| A4–A6 | Passed: old API/dates/logging retained, no A schema requirement, registered capability exercised through orchestration |
| B1 | Passed: persisted roadmap-before-block, acceptance, dated projection, actual logging and review |
| B2–B3 | Passed: justified 1/2/3/6-week horizons, no invented ongoing deadline; invalid/uncertain/infeasible roadmaps stop before detailed block |
| B4–B5 | Passed: stale/failed/foreign proposals cannot overwrite active plans; existing four-week plans/history remain readable/loggable |
| B6 | Passed in disposable SQLite: additive/idempotent migration, preserved row IDs/actuals, rollback by disabling creation; no destructive down-migration |
| B7 | Passed: separate strategic phase UI with purpose, horizon reason, milestones and review criteria, visibly distinct from old weekly intent |
| C1 | Passed at labelled synthetic scope; exact screenshot replay remains unavailable without authorised original profile/full week/provenance |
| C2–C4 | Passed: available incline/machine/hack/split/supported options; varied clients and role-specific 2/3/4-set examples; lower/redistributed doses and explicit limitations |
| C5–C6 | Passed: overlap alone cannot waive demanding combinations; contextual deadlift retention permitted; coverage exceptions and critical constraint rejection tested |
| C7 | Passed: complete before/after weekly tables, all days, sets/reps/rest/effort/time, regional/group ledgers and exceptions |
| C8 | Reference rubric established; **independent qualified coach calibration and physical-outcome validation pending**, no equivalence claim |
| D1–D9 | Passed at test-only scope: registration/discovery → typed assessment/objective → baseline → roadmap/block → schedule/persist → reused presentation contract → owned actuals → metrics/review/adaptation → disabled generation with retained history/logging |

No engineering gate was skipped or weakened. Live provider acceptance/quality, specialist approval, native device interaction and real-world outcomes are explicitly **unverified**, not silently counted as passes.

## Before/after and personalised roadmap examples

[Full-week comparison tables](fixtures/coaching-slice-c-comparisons.md) and [complete numeric inputs/ledgers](fixtures/coaching-slice-c-comparisons.json) retain controlled before/after results for identical labelled inputs. The deterministic fixture helper is never registered as a production generator. It proves the new mechanism can validate these prescriptions, not that live mini will choose them or that extra sets improve outcomes.

- Intermediate 4 × 60 min: old controlled variants 62/59 working sets; new 66, using complementary options and varied role-specific dose within unchanged independent caps. Three-week evidence-review horizon.
- Advanced chest priority with reported tolerance: 73/70 → 76; six-week stable window with earlier concern-triggered review. Numeric loads remain unknown until supported by actuals.
- Poor recovery: 46 → 46, reduced relative to the balanced build case; one-week reassessment instead of forced progression.
- Only 2 × 25 min: 20 → 20, ten explicit coverage exceptions; two-week feasibility/adherence review. The engine does not pretend a larger weekly dose fits.
- Unknown advanced baseline: labelled one-week calibration, then a provisional development phase subject to measured performance/recovery criteria. No invented completion date.

Each example includes phase purposes, assumptions, milestones, entry/exit criteria and reasons for its horizon. These are illustrative strategic fixtures, not event-preparation promises. Powerlifting and mixed-goal cases have no fabricated new-specialist success; legacy functionality remains available while specialist migration/coordination are later work.

## Rowing extension proof

[Machine-readable executed proof](fixtures/rowing-extension-proof.json) contains test identities, actual metrics, review outcome and normalized hashes of **all 20 existing core/adapter/specialist files**, verified unchanged from Slice C. No rowing-specific core branch or alteration to hypertrophy was required.

Permitted changes are the new test-only `coaching/testing/rowing.py` module and deterministic roadmap fixture, injected trusted registration, isolated acceptance tests/proof runner, and a rowing registration option in the disposable preview helper. Default bootstrap does **not** register rowing. No new renderer or production sport enum was needed: the existing `kind=other` projection already exposes seconds/metres.

Executed flow: discover `comfortable_indoor_rowing`; validate declared ergometer access and reported 600 s comfortable baseline; persist a roadmap before block generation; accept a three-week dated plan; preserve null unknown distance/pace/load; record **590 s / 1800 m** actual work with **0 kg resistance volume**; resolve specialist metrics; hold with zero new provider calls when logs are insufficient; report a harder-than-expected session; accept a provisional future-phase review horizon of one week while retaining current workouts and original dated history. Foreign ownership, stale publication, malformed assessment, invented distance, and disabled generation were rejected. Existing history and actual logging still work when generation is disabled.

Browser verification used only the isolated loopback fixture. It visibly rendered the rowing day in the existing workout page with **Seconds / Metres / RPE** inputs and rendered the separate current/provisional strategic phases. No rowing-specific UI edits were made. Browser server was stopped afterwards. Existing generic workout copy/summary still emphasizes resistance volume; sport-specific polish remains later work. Native renderer contract was inspected/tested, **not exercised on a phone**.

This demonstrates extension for a small single-discipline ongoing objective. It does not establish validated rowing methodology or prove that complex event sports/concurrent goals need no further generic capabilities.

## Safe local testing

Use the committed offline commands above first. They use disposable databases and fixtures. **Do not enable the flag on Render/Vercel, point these tests at real data, or run production migrations.** No live provider is configured by default; the feature gate alone cannot silently opt into spending.

For a readable browser preview, run from the repository root in PowerShell:

```powershell
$env:VITE_API_BASE_URL='http://127.0.0.1:5188'
npm run build
Remove-Item Env:VITE_API_BASE_URL
.\backend\.venv\Scripts\python.exe -B scripts/run_coaching_preview.py --discipline hypertrophy --port 5188
```

Open `http://127.0.0.1:5188/Login`. Disposable credentials: **coaching-demo / demo-only-local**. Then open `/CoachingPreview` for the strategic view, or `/TrainingPlan` and select an available training day after tomorrow's start date. The new plan is accepted only in this temporary process; the normal app's production gate stays off. Future dates are previews, not permission to log future actuals. The automated tests exercise dated actuals using their isolated fixed clock.

Stop with Ctrl+C. To test the extension, restart the same helper with `--discipline rowing`. It injects only the test module into this disposable registry. The helper creates a fresh ignored `.training-evaluation/coaching-preview-*/fixture.db`, patches DB access to that file, binds only loopback, denies outbound socket connections and disables live providers. It never opens `users.db`. Demo state is deliberately disposable. Rebuild normally with `npm run build` after testing if you need default local web assets again.

Rollback for an eventual approved local rollout is **disable creation, retain tables and readers**. Never drop the new schema or old actuals to roll back. Production rollout needs its own backup/migration rehearsal on authorised infrastructure, coach-quality review and explicit approval. An eventual live mini evaluation also needs an explicit process spending cap; this task authorises none.

## Remaining limitations and next bounded scope

1. Independent coach calibration, live gpt-4o-mini schema acceptance/first-pass programme quality, latency/cost and real-world response are not measured. A valid fixture is not a successful live coaching outcome.
2. Product workload defaults, categorical fatigue labels and text-parsed self-reported baselines need specialist review. Supporting credits are accounting conventions. Exact original screenshot reproduction remains unavailable.
3. New specialist creation covers one ongoing hypertrophy objective. Rowing is test-only. New strength/powerlifting/running specialists, event feasibility and integrated multi-goal scheduling remain later slices; existing legacy support is preserved.
4. Future-phase revision is implemented. Mature automatic current-block adaptation, earned anchor-reset policy, milestone completion/phase advancement and athlete response learning are not implemented. Missing logs hold by default. The current weekly prescription repeats within its justified horizon without automatic overload.
5. New native roadmap/horizon UX, phone interaction, lock-screen controls for new modules and sport-specific summary wording are not released or device-verified here.
6. SQLite's current broad state fingerprint and synchronous provider lifecycle need bounded-context/account quotas/operational scaling work before wider rollout. Evaluation caps are not account-wide spend protection. Provider remains explicitly unconfigured in the new production path.
7. Adaptive nutrition, live coaching, goal simulation and external measurements are future capabilities; this increment establishes ownership/versioning/metric seams without inventing these systems or physiological measurements.

The next bounded step is owner/qualified-coach review of the retained full-week fixtures and rubric, followed only with explicit authorisation by a small capped mini-only live evaluation in an isolated environment. Keep production creation off until that evidence and the rollout review are satisfactory.
