# Coaching corrective implementation roadmap

Audit/design established 8 December 2026; subsequent A–D implementation and its verification are recorded below. The [master specification](POCKETPT_MASTER_SPECIFICATION.txt) remains authoritative, with the owner's [9 December Stage 4 strategy](POCKETPT_STAGE_4_QUALITY_FIRST_DEVELOPMENT_STRATEGY.txt) setting current development priority. Each future slice needs a bounded change set, actual verification and preserved history.

## Current priority — 9 December 2026

Independent A–D quality verification and bounded repairs are on `codex/stage4-quality-verification`; no merge to main or production activation is approved. The existing 292-test suite passed before new adversarial checks exposed additional readiness, tolerance and progression-evidence defects. See [Stage 4 verification and retained failures](STAGE4_QUALITY_VERIFICATION_2026-12-09.md). The historical A–D results below describe their original tested scope, not a claim of professional validation or that all edge cases were covered.

Current subsequent sequence is **hypertrophy quality → general strength → powerlifting → adaptive coaching/athlete intelligence → training/nutrition integration**. New endurance development waits for resistance-quality evidence, qualified-coach assessment and real-world testing; working legacy endurance features remain intact. This priority supersedes the running/concurrent ordering in the original increment table retained below. Saving the strategy is not permission to start every later feature or make paid calls.

Stage 4 verification/repair result: **303 backend tests passed in 81.332 s**, including nine new adversarial methods and two additional API checks. Initial failures are retained. Readiness runs before the no-log optimisation through an optional generic capability; the hypertrophy specialist rejects contradictory tolerance evidence, preserves calibration for sparse unknown baselines, and prevents unsupported load increases when technique/difficulty reports are concerning. All 16 legacy variants and eight retained controlled examples remain unchanged. This closes the bounded software repair, **not** the qualified-coach/live-programme/real-world acceptance gate. Review branch only; no merge, activation, paid calls or release.

## Implementation status — 8 December 2026

The owner explicitly authorised A–D in [the follow-on brief](POCKETPT_NEXT_IMPLEMENTATION_INSTRUCTIONS.txt). No paid AI calls, production migrations/deployments or releases are authorised. New creation remains disabled pending review.

**Slice A verified.** `backend/coaching` now contains pure typed request/outcome/owner/provider contracts, a trusted registry with disabled-generation/historical-read separation, generic dispatch, a fixed-mini/deadline/call-bounded provider bridge with usage records and mocks, and an owner-scoped legacy history repository. `training_coach.generate_validated` calls the registered legacy adapter; the existing algorithm and wire payloads are preserved. Other legacy sports retain their previous routing inside that compatibility adapter.

A1–A6 passed: all 16 retained deterministic baseline variants preserve semantics; original versus registered full generation/validation/metadata agree using controlled mock selections; all **259 backend tests passed** (65.705 s, no skips reported); registry/version/disabled-history, provider failure/deadline/model/call bounds, ownership and pure-core import tests passed. Existing API/logging/hold-without-evidence regressions remain green. No production schema change. Test-only rowing dispatch is demonstrated as a seam, **not** the full Slice D proof.

The preserved baseline JSON is unchanged. Its strict `--check` now detects the intentional `training_coach.py` source hash change; semantic parity is tested separately in `test_coaching_foundation.py`. No claim of improved workout quality, new roadmap behaviour or professional validation is made by Slice A. B–D remain outstanding at this milestone. The creation gate accepts only an explicit application boolean and defaults off; environment/request strings do not opt in.

**Slice B verified (fixture provider, not live AI).** The registered hypertrophy capability now runs assessment -> independent constraints -> roadmap -> validation -> durable strategic revision -> detailed block -> independent structured review -> owned proposal. Explicit acceptance publishes a compatible dated training-plan projection atomically. New requests are claimed under unique owner/key with content checks; pending/completed/failed duplicates do not invoke the provider again. No provider is configured by default and no new migration runs at app startup.

B1–B7 passed in the scoped integration checks: one-, two-, three- and six-week current horizons, no invented ongoing-goal deadline, uncertain/infeasible outcomes before block generation, invalid-roadmap/failing-provider preservation, stale acceptance, cross-user rejection, dated actual logging, zero-provider missing-log hold, and accepted future-phase revision with original strategic revisions retained. The migration was applied repeatedly only to disposable fixtures, then creation disabled with new actuals/row identities preserved. Saved roadmaps and workout reads remain available when creation is disabled. Legacy four-week regression tests still pass. New roadmap plans use the new strategy review service; old review clients get an unchanged hold for missing logs or an explicit `roadmap_review_required` response for a substantive change, rather than silently creating a legacy replacement.

Full regression: **271 backend tests passed** (73.505 s); subsequent focused foundation/roadmap checks **18 passed** after typed port/provenance refinements. Web production build/typecheck passed. The isolated loopback-only preview was exercised in the browser: disposable login, distinct current/provisional phases, horizon explanation, milestones and expandable exit criteria. A readability issue found in the first preview was corrected and visually rechecked. The helper starts a fresh ignored database and blocks outbound network, and never opens production data.

At this milestone the block still deliberately uses the old dose constructor behind the new roadmap-first lifecycle; that is **not the Slice C quality correction**. New native horizon presentation has not been released. New generation/acceptance remains default-off for all real users. No paid AI request, production migration/deployment or Expo release occurred. Slice C and the full Slice D proof remain outstanding.

**Slice C verified (offline scope).** New registered hypertrophy proposals now own split, role, exercise selection, explicit sets/reps/rest/RIR within independently computed constraints; the old constructor remains only in legacy generation and explicitly labelled fixture helpers. Goal/context-aware candidates retain suitable incline, machine, hack/split and supported-row alternatives. Structured shortfall/fatigue explanations cannot waive ceilings, unsupported loads or available-time checks. Scoped fatigue repairs preserve unaffected sessions. Workload envelopes persist across new block dates; missing results cannot earn progression. Source verification, heuristic status and an independent-review reference rubric are recorded without a professional-validation claim.

Full regression: **287 tests passed in 76.600 s**, no skips reported. All **16 original legacy behavioural variants** remain unchanged. Eight controlled full-week comparisons include beginner/intermediate/advanced, priorities, equipment/time limits, unknown baseline and poor recovery, with personal roadmap horizons, detailed doses, timing, group/region ledgers and exceptions. [Slice C implementation/evidence](COACHING_SLICE_C.md), [full-week tables](fixtures/coaching-slice-c-comparisons.md), [numeric fixtures](fixtures/coaching-slice-c-comparisons.json). No paid call, production migration, deployment or Expo release. C1–C8 engineering gates passed at this fixture scope; live AI quality and qualified coach review remain pending. Full Slice D proof is next.

**Slice D verified (test-only rowing).** The extension now runs discovery -> declarative assessment/objective -> baseline constraints -> persisted roadmap/current block -> shared scheduling/publication -> existing seconds/metres presentation -> owned actual logging/metrics -> observation-based future-phase revision -> disabled creation with preserved history/logging. No rowing-specific core orchestration change or existing hypertrophy/internal alteration was necessary; the repeatable proof checks all **20 existing package files unchanged** from C. Permitted additions are the test module, trusted injected registration, fixtures/tests/proof runner and isolated preview registration option.

Final regression: **292 backend tests passed in 79.842 s**, no skips reported; the five rowing acceptance tests/proof runner passed again after the final fixture wording. Web TypeScript/production build passed. Browser preview visibly reused the rowing Seconds/Metres inputs and strategic current/provisional view. The temporary server was stopped. [A–D handover, gate matrix, safe preview commands and limitations](COACHING_IMPLEMENTATION_A_D.md); [executed rowing proof](fixtures/rowing-extension-proof.json). A–D engineering scope is complete. Independent coach calibration, live AI programme quality and device testing remain rollout gates. New production creation remains disabled; no push, deployment, production migration, paid request or Expo release occurred.

## Initial deliverables index (master specification section 48)

| Deliverable | Repository evidence |
|---|---|
| 1. Current architecture and data flow | [Audit](COACHING_AUDIT_2026-12-08.md), current-flow diagram and source map |
| 2. Root cause / reproduction boundary | [Audit](COACHING_AUDIT_2026-12-08.md), [synthetic diagnostic fixture/report](baselines/coaching-2026-12-08.json), [repeatable script](../scripts/audit_coaching_baseline.py) |
| 3. Target architecture / alternatives | [Architecture](COACHING_ARCHITECTURE.md), ADRs 001–008 |
| 4. Versioned domain/API/storage / rollback | [Data contracts](COACHING_DATA_CONTRACTS.md) |
| 5. Typed capabilities / registry / module guide | [Architecture](COACHING_ARCHITECTURE.md), capability signatures and extension acceptance |
| 6. Roadmap, feasibility, phase and adaptation | [Planning policy](COACHING_PLANNING_POLICY.md) |
| 7. Efficient assessment / concurrent goals | [Planning policy](COACHING_PLANNING_POLICY.md), schema-driven assessment and shared scheduling |
| 8. Goal-specific programming / quality | [Planning policy](COACHING_PLANNING_POLICY.md), [validation strategy](VALIDATION_STRATEGY.md) |
| 9. Athlete observations / decision history | [Data contracts](COACHING_DATA_CONTRACTS.md), provenance and discriminated decisions |
| 10. Compatibility, privacy, ownership | [Data contracts](COACHING_DATA_CONTRACTS.md), migration/security gates |
| 11. Prioritised increments / acceptance | This document and [validation strategy](VALIDATION_STRATEGY.md) |
| 12. Risks, gaps and independent review | [Audit](COACHING_AUDIT_2026-12-08.md), validation limitations and risks below |

## Completed audit increment

- Rechecked current source rather than treating the master specification as an implementation report.
- Traced profile -> planning -> validation -> persistence -> API -> actual logging/review.
- Retained the reported single-session counts separately from synthetic assumptions; exact generation is not reproduced.
- Ran the 253 existing backend tests and 16 deterministic diagnostic variants; recorded zero paid AI requests.
- Documented target contracts, dependencies, migration/rollback, specialist policy, validation and extension gate.
- No production code, storage, user programme, app version or deployed behaviour changed. No paid evaluation, new schema or speculative empty modules introduced.

## Proposed increments

| Slice | Concrete scope | Acceptance and rollback gate |
|---|---|---|
| A — Contract/adapter seam | Version envelopes, pure contracts, trusted registry, provider/repository ports and one legacy resistance adapter. Extract behind existing endpoints without changing output. | Retained baseline and existing API/history tests agree; provider stays mini; no new active programme semantics. Default-off new creation flag can return to legacy path. |
| B — Roadmap vertical slice | One typed ongoing hypertrophy goal, baseline/feasibility, strategic roadmap and phase with a justified current-block horizon; additive persisted proposal and explicit acceptance. Provide API and a small readable client view while preserving existing daily screens. | Roadmap validated before block, history preserved, stale/idempotent publication tested, unknown baseline represented. No universal four-week assumption in new path; old four-week payloads still readable. Migration/rollback rehearsal must pass. |
| C — Hypertrophy quality correction | Enrich canonical metadata, goal-aware candidate pools, bounded role-specific AI prescriptions, direct/regional coverage and fatigue-aware review with structured exceptions. | Before/after outputs on original fixture if available or clearly labelled synthetic approximation; varied experience/time/equipment cases; valid two-set/recovery exceptions; no blanket set increase/deadlift ban/cap relaxation. Independent specialist criteria reviewed before professional-quality claims. |
| D — Prove extension | Test-only rowing module through assessment/roadmap/schedule/persistence/API/logging/review, reused renderer, disable generation while reading history. | No sport-specific core or existing-module changes. Required by the master specification before architecture is declared extensible; failure feeds back into A/B, not a hidden exemption. |
| E — Strength/powerlifting and distance running | Migrate existing strength/endurance functionality through specialist policies; lift-specific or running baselines, appropriate roadmaps and actual-performance reviews. | Existing plans/actuals stay interpretable; no bodybuilding-volume rules imposed on other sports; event/ongoing fixtures and reviewer assessment. Preserve existing cycling/swimming/triathlon adapters during migration. |
| F — Multi-goal coordination and intelligence | Typed secondary/maintenance objectives, finite shared scheduling, local-demand/recovery coordination, observation/decision provenance and training/nutrition interfaces. | Integrated schedule revalidated, conflicts explained, no concatenated full programmes or invented expenditure, no-log hold and continuity intact. |
| G — Further disciplines and mature UX | Independently reviewed cycling, sprinting, swimming, triathlon/general-fitness modules; declarative assessment, roadmap milestones and registered metric/render capabilities. | Each discipline passes its contract/quality/history gates; newly disabled modules keep historical readers. No whole-navigation rewrite for another supported sport. |
| H — Later advanced capabilities | Consent-aware wearable adapters, descriptive response learning, optional proactive/voice coach, live bounded adaptation, scenario simulation and later coach access. | Underlying data/policies validated, explicit activation/consent, same provider/validation services, simulations isolated from active plans. No speculative implementation now. |

Dependencies matter more than waterfall labels. C can begin designing reviewed catalogue metadata while B is built, but corrected new generation must enter through the roadmap/contract path. D should be developed alongside A/B and must pass before declaring that foundation complete. Each slice should be a working vertical increment, not merely moved files or interfaces with stub methods.

## First implementation slice in detail

The next bounded code change should be **A: a contract/legacy-adapter seam**. It should not alter the training prescription yet.

1. Add typed versioned request/result/error envelopes and explicit trusted registry with duplicate/disabled/version checks.
2. Wrap current resistance generation behind the interface; route existing calls through a compatibility adapter while leaving dates, IDs, targets and storage unchanged.
3. Inject provider and repository dependencies rather than creating clients or opening databases in pure domain functions. Pin `gpt-4o-mini`; ordinary parity checks use mocks.
4. Add ownership, no-log zero-provider, stable review, error and old-client contract checks. Compare deterministic construction to the retained baseline, with any changed source hash explained independently of behavioural parity.
5. Publish no new roadmap/phase tables until B needs them. Implement the smallest useful rowing fixture seam alongside the registry; do not claim full extension acceptance until the complete D flow exists.
6. Report changed files, semantic parity, tests, any changed constraints and rollback option. Seek direction only for unresolved product choices or broad scope changes, not routine implementation choices already authorised.

## Quality and operational risks

| Risk / unknown | Required response |
|---|---|
| Original user inputs/version missing | Label synthetic approximation; obtain an authorised redacted export if available; do not invent exact reproduction. |
| Coaching assumptions unreviewed | Verify applicable primary sources and recruit discipline-specific qualified reviewers. Internal arithmetic tests are insufficient. |
| Expanding prescription freedom increases invalid output | Keep independent constraints, typed schema, actual-ledger review, bounded repairs and old-plan fallback; measure first-pass validity/cost. |
| Grouped budgets hide regional gaps | Preserve overlap caps while reviewing regional/direct exposure; do not multiply overall and subdivision targets. |
| New horizon breaks dated history/notifications | Add dated schedule resolver and compatibility projection; test old/current/future dates, actual snapshots, event expiry and reminders. |
| Roadmap import fabricates history | Label legacy origin and explicit new strategic revision; preserve historical programme unchanged. |
| Duplicate requests spend twice | Current progress snapshot is not a spend lock. Add request claims/idempotency and production quotas as part of lifecycle work. Evaluation process caps are not account-wide production controls. |
| SQLite migration/ephemeral hosting | Preserve current setup initially. Rehearse additive migration, backup/restore and new-actual-preserving rollback; no automatic PostgreSQL migration. |
| Concurrency/context growth | Current state fingerprint reads broad owner histories and schedule lookup runs per date. Establish bounded context/revision strategy with parity tests before serving larger histories. |
| Device assumptions | Test new native behaviour on Honor Magic V2; a successful cloud build does not establish lock-screen reliability. |
| Privacy and claims | Minimise sensitive payloads, enforce ownership/consent and obtain qualified UK/EU launch review. Do not claim certification, superiority or injury-free outcomes. |

## Deferred decisions and owner input

No owner input is required to finish this audit/design. An exact authorised plan/profile export would improve reproduction fidelity. The first user-facing roadmap presentation, handling of mixed priorities and independent coach-reviewed specialist policy should be reviewed at their corresponding slice, using concrete examples rather than a long speculative settings questionnaire.

No new paid tests, model changes, production migrations or APK release are authorised merely by saving this roadmap. Subsequent implementation should continue under explicit task scope and established model/data safeguards.

## Implemented status — bounded Stage 5, 9 December 2026

The proposed increments above remain the original design record. A–D implementation and retained measurements are indexed in [A–D handover](COACHING_IMPLEMENTATION_A_D.md); Stage 4 readiness/quality repairs are in [its verification report](STAGE4_QUALITY_VERIFICATION_2026-12-09.md). Later changes do not rewrite the original measured baseline.

The owner subsequently authorised bounded **adaptive hypertrophy Stage 5**, before strength/powerlifting or new endurance development. [Lifecycle implementation](STAGE5_HYPERTROPHY_LIFECYCLE.md) adds comparable measured progression, workload reduction, assessed plateaus, explicit phase reviews, earned anchor revisions, structured feedback, immutable owned decisions/future blocks and an isolated longitudinal simulator. [Stage 5 verification](COACHING_V2_VERIFICATION.md) records actual regression/simulation results and retained failures. [Stage 3 evaluation preparation](COACHING_V2_EVALUATION_PLAN.md) provides 17 synthetic profiles and a separately approval-gated mini-only pilot; [local testing](COACHING_V2_TESTING_GUIDE.md) requires disposable data.

New engine and lifecycle production flags remain off. No paid pilot, production migration, activation, merge, deployment or Expo release is authorised by these local milestones. Qualified-coach review, live programme/adaptive-behaviour assessment and consented real-world testing remain outstanding. Slices E–H and additional sports are not started by Stage 5.

## Stage 6 validation — bounded offline work

The owner next authorised [Stage 6](POCKETPT_STAGE_6_SCOPE.md). [Fresh source review](STAGE6_SOURCE_REVIEW.md) corrected phase-evidence, decline/plateau and preference/substitution/date integration defects. The [verification report](STAGE6_VERIFICATION.md) records actual regression/replay evidence and retained failures; [programme review](STAGE6_PROGRAMME_REVIEW.md) distinguishes deterministic fixture contrasts from unperformed live and professional assessments.

[Owner testing](STAGE6_APPLICATION_TESTING.md), a [common competitor benchmark](STAGE6_COMPETITOR_BENCHMARK.md) and [separately approval-gated live pilot](STAGE6_LIVE_EVALUATION_PROPOSAL.md) are prepared. The [hypertrophy acceptance gate and reuse inventory](STAGE6_ACCEPTANCE_GATE.md) remain closed/pending actual live, qualified-coach, owner and real-world evidence. Strength-specific implementation and endurance expansion have not started. Production flags, main, existing data/history and native releases are unaffected.

## Stage 6A — offline prescription intelligence, 10 December 2026

The [first approved live pilot](STAGE6_LIVE_PILOT_2026-12-10.md) stopped on H06's rejected initial prescription, after H02 clarified. It established unresolved generation problems, not live quality acceptance. The owner's [Stage 6A brief](POCKETPT_STAGE_6A_INSTRUCTIONS.txt) then authorised bounded offline correction only; it explicitly forbids further paid calls and branch pushes.

[Root-cause findings](STAGE6A_ROOT_CAUSE_2026-12-10.md) distinguish retained model output from hypotheses. The [allocation contract](STAGE6A_WORKLOAD_ALLOCATION_SPEC.md) makes independent budgets, candidate credits and per-session intent explicit inside the existing prescription call, checks arithmetic without filling doses, and distinguishes essential information from optional calibration. [Verification](STAGE6A_VERIFICATION.md) records **368 backend passes, 34 offline runs, 196 derived reviews**, unchanged frozen profiles/validator functions and retained failures. No additional paid call or model was introduced; the failed original dose remains rejected.

This is completed software/fixture work, not demonstrated live or professional improvement. A [new bounded mini-only verification proposal](STAGE6A_LIVE_VERIFICATION_PROPOSAL.md) is prepared and **unapproved**. The gate remains closed; no production activation, push, strength/endurance implementation, deployment or mobile release occurred.

## Stage 6B — controlled live verification preparation

The [Stage 6B brief](POCKETPT_STAGE_6B_INSTRUCTIONS.txt) authorises verification preparation, not automatic paid execution or feature development. [Preflight](STAGE6B_PRE_EXECUTION.md) records unchanged source/profile hashes, 19 fresh evaluation-guard tests and 13 allocation tests, plus an SDK/socket/SQLite-denied ordered dry run. [Proposed execution](STAGE6B_EXECUTION_PROTOCOL.md) reorders the original scope to H06 → H02 → H08 → H12, once each, mini only, proposed $0.25 process maximum. H08 is the original 25-minute full-gym profile; no profile has been changed.

No Stage 6B live result exists yet. Separate scope/cap approval is required. First-pass stages, repairs, clarifications and unrun profiles must remain distinct; any hard validation failure stops the paid pilot and requires offline evidence review before proposing further work. The hypertrophy gate stays closed; no engine changes, push, deployment, model change or release accompanies this preparation.

**Subsequent approved execution:** [Stage 6B actual results](STAGE6B_LIVE_RESULTS_2026-12-10.md), [complete H06 comparison](STAGE6B_H06_PROGRAMME_COMPARISON.md). Two mini-only H06 calls cost $0.0029388 from usage; first prescription rejected at the role contract, stopping before full validation/critique. H02/H08/H12 unrun, no paid repair or corrective implementation. Exact unmodified failure reproduced offline; broader workload and roadmap concerns documented beyond numerical compliance. Approval consumed/stopped, gate closed. A new owner instruction is required before corrective implementation or any additional paid scope.

## Stage 6C — isolated constraint optimisation

The owner's [new brief](POCKETPT_STAGE_6C_INSTRUCTIONS.txt) authorises an offline proof of concept, not production integration. [ADR](STAGE6C_ARCHITECTURE_DECISION.md), [constraint/objective specification](STAGE6C_CONSTRAINT_SPECIFICATION.md), [source findings](STAGE6C_SOURCE_INVESTIGATION.md), [verification](STAGE6C_VERIFICATION.md) and [prototype commands](../experiments/stage6c/README.md) document the joint selection/integer-dose experiment and limitations. All 368 existing backend tests and 16 final prototype tests pass. Final 29-case evaluation retains 22 fully validated candidates, strict-model infeasibility/exception/safety outcomes and existing lifecycle routes. No optimality or professional-effectiveness claim is made; qualified review and deployment/runtime questions remain.

The production architecture, workload policies/anchors, catalogue, validators, profiles and prior evidence are unchanged. No production dependency or route is added. [Future live protocol](STAGE6C_FUTURE_LIVE_PROTOCOL.md) is proposed only; new owner approval is required for integration or paid verification. Gate closed; no push, deployment, mobile release or additional discipline development.

## Stage 6C.1 — offline coaching-quality refinement

The owner authorised the [retained brief](POCKETPT_STAGE_6C_1_INSTRUCTIONS.txt).
[Verification](STAGE6C1_VERIFICATION.md), [root causes](STAGE6C1_ROOT_CAUSE.md),
[experimental policy/weights](STAGE6C1_COACHING_SPECIFICATION.md),
[solver comparisons](STAGE6C1_SOLVER_BENCHMARKS.md),
[time/exception investigation](STAGE6C1_RESTRICTED_TIME.md),
[architecture/strategy](STAGE6C1_ARCHITECTURE_AND_STRATEGY.md) and
[deployment feasibility](STAGE6C1_DEPLOYMENT_FEASIBILITY.md) retain measured results.
All 368 backend and 35 combined prototype tests pass; 48 protected source hashes
match. The main 29-case matrix has 22 validated proposals and explicit other
outcomes. Nine predefined holdouts produce six numerical passes, including a
material concentration failure, and three strict-domain infeasibilities. Full
programmes, failed attempts, independent findings and 38 neutral review forms are
retained in the [evidence index](fixtures/stage6c1/README.md).

Stage 6D integration is **not recommended yet or authorised**. Shared regional
budget/validator changes, session-purpose limitations, holdout/catalogue/time
conflicts, exception compromises, qualified assessment and actual Linux testing
need review. No application/shared policy, production dependency/flag, data,
history, model, paid usage, push, deployment, mobile or sport expansion change.

## Stage 6C.2 — offline quality policy and hybrid strategy

The [owner's brief](POCKETPT_STAGE_6C_2_INSTRUCTIONS.txt) authorises an isolated
quality layer rather than further unrestricted objective tuning.
[Verification](STAGE6C2_VERIFICATION.md), [policy](STAGE6C2_COACHING_POLICY.md),
[strategy/dispositions](STAGE6C2_STRATEGY_AND_DISPOSITION.md),
[comparative findings](STAGE6C2_EXTREME_DOSE_AND_HYBRID_FINDINGS.md),
[region/time proposals](STAGE6C2_REGIONAL_AND_TIME_PROPOSALS.md),
[load calibration](STAGE6C2_LOAD_CALIBRATION.md) and
[retained evidence](fixtures/stage6c2/README.md) distinguish implementation,
proposed shared semantics and unverified coaching assumptions.

Actual checks: 368 backend +59 combined prototype passes. Sixty-eight first
outcomes preserve an independent load-identity rejection, conflicts and exhaustion;
later targeted corrections remain separate. Six of eight predeclared fresh
holdouts await qualitative review; two conflict. Twelve neutral packets remain
unassessed. No shared policy, catalogue, targets, validators, history or production
behaviour is changed. Review the [Linux plan](STAGE6C2_DEPLOYMENT_PLAN.md) and
[unapproved live protocol](STAGE6C2_PROPOSED_LIVE_PROTOCOL.md) before any next scope.
No integration, paid call, model change, push, deployment, Expo or new sport is
authorised by this work. The acceptance gate remains closed.

## Stage 6D — authorised isolated hybrid sandbox

The [latest owner brief](POCKETPT_STAGE_6D_INSTRUCTIONS.txt) authorises experimental
integration only, superseding older statements that this stage had no authority.
[Architecture](STAGE6D_ARCHITECTURE.md) connects assessment/lifecycle, mocked closed
strategy, unchanged C2 construction, independent/quality validation, explanations
and fingerprint-bound mocked critique. All outcomes remain unaccepted/unpublished.
[Field effectiveness](STAGE6D_FIELD_EFFECTIVENESS.md) distinguishes numerical
influence from metadata. [Runtime investigation](STAGE6D_RUNTIME.md) preserves
failed cleanup and launcher-only memory evidence; final Windows tree measurements
do not establish Linux compatibility. [Verification](STAGE6D_VERIFICATION.md)
records actual tests and review gaps. Existing neutral reviewer packets remain
unassessed. Shared regional/minimum-dose policies remain proposals. The frozen
[Stage 6E protocol](STAGE6E_PRE_EXECUTION_PROTOCOL.md) is prepared, not approved.
No production integration, paid request, model change, push, deployment, release
or sport expansion is authorised. The hypertrophy gate remains CLOSED.
## Stage 6E - live execution readiness, no paid execution

The [owner brief](POCKETPT_STAGE_6E_INSTRUCTIONS.txt) authorises isolated adapter
and durable approval/accounting preparation. [Readiness](STAGE6E_READINESS.md)
records 368 backend +128 prototype passes (37 new controls) and a final eight-slot
transport-free rehearsal using unchanged C2. Candidates await qualitative review;
no favourable mock critique is attached. Stage 6D, policies, catalogue, validators,
app/data/flags and master specification remain unchanged. [Ledger controls](STAGE6E_LEDGER_SPECIFICATION.md),
[evaluation](STAGE6E_EVALUATION_PROTOCOL.md), [public preflight/migration](STAGE6E_MODEL_PREFLIGHT_AND_MIGRATION.md)
and [execution guide](STAGE6E_EXECUTION_GUIDE.md) are prepared. The $0.05 mini-only
pilot still needs separate owner approval. Remote acceptance may be tested by the
first authorised request; do not require an unapproved success first. Linux,
qualified review and the hypertrophy gate remain outstanding. No paid request,
model change, production action, push, deployment, release or new sport authorised.
## Stage 6E live pilot - stopped at first semantic rejection

The owner approved one maximum USD 0.05 frozen serial pilot. [Actual report](STAGE6E_LIVE_PILOT_2026-12-11.md)
records one BALANCED r1 provider-completed response: schema valid, semantic
priority/maintenance contradiction rejected. Seven slots unrun, zero construction,
repair or critique. Actual reported usage: 3,926 input +387 output tokens;
standard-rate cost USD 0.0008211. [Comparison](STAGE6E_LIVE_PROGRAMME_COMPARISON_2026-12-11.md)
retains complete original offline baselines without substituting them for a live
programme. Evidence and standalone review ZIP preserve exact requests, raw output,
consumed approval, durable journal and source. No corrective implementation or
second run occurred. Approval consumed/stopped; new review required before further
work/spending. Production, policy/model, deployment and sport scope unchanged.
Hypertrophy gate remains CLOSED.

## 11 December: Stage 6E.1 isolated interface refinement

Owner-authorised offline correction is implemented under `experiments/stage6e1`:
independent athlete/policy authority, contextual closed choices, strict v3 compiler
and explicit unchanged-C2 bridge. [Verification](STAGE6E1_VERIFICATION.md) records
368 backend +171 prototype passes and13 authored outcomes (10 review-only,1 bridge
rejection,1 finite conflict,1 search exhaustion). [Matched effects](STAGE6E1_STRATEGY_EFFECTIVENESS.md)
demonstrate actual strategic construction influence and no rationale-only model
effect. Original failed live evidence/approval and179-file baseline are unchanged.
Missing active-day compatibility remains rejected and unresolved. No paid calls,
model change, optimiser/policy tuning, production integration, branch push or
deployment. Model comparison/live protocols are proposals requiring fresh review
and explicit spending approval. Qualified review and hypertrophy gate remain open
requirements; gate CLOSED. This addendum does not revise the master specification.

## 11 December: Stage6E.2 Luna scopes and day-commitment alignment

The full owner brief plus model amendment authorise offline preparation only.
[Readiness](STAGE6E2_READINESS.md) records separate Luna low/medium eight-slot
manifests, unchanged V3/C2 contracts, explicit caller-owned requested frequency and
selected training days, durable single-use approval/accounting and no fallback.
Available days are not automatically mandatory. Missing selected sessions still
conflict; original regional rejection is preserved. A fresh explicit three-of-five
schedule passes independent checks.368 backend +218 prototype tests pass;16 recorded
execution paths are not model-quality evidence. Source milestone ebcab09; local
review branch only. Proposed$0.50 per scope/$1 total remains UNGRANTED. No paid
execution, production model replacement, integration, push or deployment. Mini is
historical; Luna is the primary new candidate under the amendment. Master content
unchanged; qualified assessment and hypertrophy acceptance gate remain CLOSED.

## 11 December: Stage6E.3 approved low-only pilot stopped at accounting

The owner authorised maximumUSD0.50 for the exact frozen Luna Low scope. One
BALANCED-r1 request completed remotely; frozen accounting rejected documented
nonzero30-minute cache-write details before live strategy validation/construction.
Seven slots remain UNRUN. [Report](STAGE6E3_LUNA_LOW_LIVE_RESULTS_2026-12-11.md)
and [comparison](STAGE6E3_LUNA_LOW_COMPARISON_2026-12-11.md) retain actual raw usage,
consumed approval/journal, source identities, complete old baselines and unassessed
strategy-only packet. Standard-rate post-stop arithmeticUSD0.00055305 is not ledger
reconciliation;USD0.309375 reservation remains held. Approval consumed/stopped;
no unused allowance transfers. No live programme, post-stop solve, repair, retry,
Medium run or implementation correction. Exact original response passes a labelled
offline schema/compiler replay only. Preparation missed normal nonzero TTL details
in successful mocks. Defer Medium; any compatibility work or paid rerun needs
separate owner review/authorisation. Frozen engine/contracts/policies, production
and master specification unchanged. Hypertrophy gate CLOSED.

## 11 December: Stage6E.4 narrow accounting correction and offline recorded replay

The owner authorised explicit30-minute cache TTL support with strict known-field,
integer/sum/disjointness checks;12-hour writes remain unsupported. Existing rates,
reserves, reasoning/premium accounting and programme guards unchanged. Only config.py
and a representative response test fixture changed in the existing Stage6E.2 source.
[Verification](STAGE6E4_VERIFICATION_AND_NEXT_LOW_PROPOSAL.md) retains368backend +245
prototype passes, first probe/render failures and exact original response replay.
One fresh unchanged C2 solve produced55working sets across the four committed days,
all existing checks passed, awaiting review. The fresh result equals its retained
authored upper-first control; no result was substituted and no extra preferences
were invented. [Review](STAGE6E4_REPLAY_AND_PROGRAMME_REVIEW.md) keeps coaching
questions about regional/arm work, order, units and roadmap explicit. Original
real approval/journals/reservation remain unchanged; corrected553050/608355nanoUSD
results belong only to disposable offline replay. No new API spend. Fresh Low-only
$0.50 proposal/source identities are UNGRANTED; Medium deferred. No production,
model/prompt/schema, solver/policy redesign, deployment/push or new sports. Gate CLOSED.
# 11 December 2026 — Stage6E.5 controlled corrected Low execution

Owner-approved eight serial frozen Low slots completed first-pass, all programmes
awaiting qualitative review. [Report](STAGE6E5_LUNA_LOW_LIVE_RESULTS_2026-12-11.md)
and [coaching comparisons](STAGE6E5_COACHING_AND_BASELINE_REVIEW.md) retain complete
inputs/prescriptions, direct/supporting/regional workloads, raw envelopes and
meaningful attribution limits. Standard usage-derived USD0.003713470; conservative
USD0.004084818. New approval consumed; no extra calls or Medium scope authorised.
Frozen source/manifest/policy unchanged. Original stopped records/reserve intact;
canonical append-only journal has new scope events. Historical full-journal-hash
test fails26/27; do not hide it or relabel previous245passes as current. Twelve new
read-only evidence checks pass. All eight searches retain feasible incumbents at
time limits; no optimality/professional effectiveness claim. Eight neutral packets
unassessed; quality questions and controlled/qualified review remain. No production,
push, deployment, integration, mobile, migration or new sport. Gate CLOSED.

## 11 December: Stage6E.6 controlled Medium comparison completed

Owner-authorised test-only correction replaces an obsolete whole-private-journal
hash expectation with exact sealed-prefix/hash-chain/approval/reservation/evidence
checks;20new adversarial cases, original failed source/result retained. No live
ledger or engine change. [Correction report](STAGE6E6_LEDGER_REGRESSION_CORRECTION.md)
records265prototype and368backend preflight passes plus earlier harness failures.
Eight frozen Medium-only initial slots completed first-pass; all programmes await
qualitative review. Standard usage-derived USD0.004876470; conservative USD0.005364118
under USD0.50. New approval consumed/completed; no additional calls permitted.
[Live report](STAGE6E6_MEDIUM_LIVE_RESULTS_2026-12-11.md) retains original Low files,
raw responses, full prescriptions, solver limits,89-event append-only journal,
post-run47+12passed checks and unassessed paired neutral packets.
[Matched review](STAGE6E6_LOW_MEDIUM_COACHING_COMPARISON.md) finds more identical
Medium repeats but no demonstrated overall coaching advantage; prefer Low
provisionally for development, with no production change. Named-model comparison
separates ranking/constraint effects from finite-search variation. Seven time
limits and one HiGHS solution-limit incumbent do not prove optimality.
[Prioritised proposals](STAGE6E6_REVIEW_PROPOSALS.md) are unimplemented discussion
items. No prompt/schema, optimiser/workload/catalogue/progression or acceptance
threshold change, push/deployment/Expo, migration or new discipline. Gate CLOSED.

## 11 December 2026 — Stage7A coaching-quality specification

Offline whole-programme review covers all16 live and five authored controls
(37 materialised weeks); eighteen primary/professional references distinguish
evidence, preferences, approximations and unknowns. [Findings](STAGE7A_FINDINGS.md)
trace regional omissions to broad credits/conditional gates and competing selection;
candidate analysis separates available regional choices from lost variants.
[Specification](STAGE7A_COACHING_SPECIFICATION.md) covers18 coaching principles
without universal isolation quotas or false physiological constants. All16 new
predeclared contexts retain first outcomes:11 programmes await review,3 finite-model
conflicts,1 clarification,1 hold before strategy/solve.16 evidence tests pass;
first import-path harness failure retained. Original application/policy/history
files and spending journals unchanged. [Stage7B A–H proposal](STAGE7A_STAGE7B_PROPOSAL.md)
recommends a bounded metadata/coverage-intent/necessary-selection slice, subject
to owner and qualified decisions. It is not authorised implementation. No paid
requests, production/model changes, pushes, deployment, release or new sports.
Original neutral packets and blank qualified forms retained; gate CLOSED.

## 12 December 2026 — Stage7B authorised offline experiment

Versioned specialist-local semantics and coverage implementation is isolated under
experiments/stage7b.19 focused tests pass after retaining two corrected test-fixture
failures. [Architecture](STAGE7B_ARCHITECTURE_AND_SEMANTICS.md) exposes canonical
compound-role/seated-candidate incompatibilities without changing validators.
[Coverage](STAGE7B_COVERAGE_CONTRACT.md) remains contextual/soft, with matched
total-working-set caps. [Evaluation](STAGE7B_EVALUATION_PROTOCOL.md) freezes45
contexts, five configurations and nine repeats; historical inputs/source unchanged.
This entry records authorised implementation/preparation, not completed comparative
results or coaching acceptance. No paid requests, production/model/shared-policy
changes, push/deployment/mobile or new disciplines. Gate CLOSED.

### Stage7B verified results and bounded reference correction

[Findings](STAGE7B_FINDINGS_AND_NEXT_SCOPE.md) report225 first outcomes:195 valid
proposals,12 finite conflicts,8 missing-reference dependencies,5 information and5
holds;9 controlled repeats match their first model/programme. A v1 reference bug
allowed fresh caps above original prescriptions in3contexts;6 separate predeclared
v2 corrections include ALL valid before references and pass tighter caps. All
first evidence is retained. [Verification](STAGE7B_VERIFICATION.md) records368
backend passes,58 targeted/evidence passes,265 historical prototypes under explicit
fixture clock and current-date/confinement guards. Original clock-dependent failed
run and new test-fixture fixes remain. The historical helper is never live readiness.
Quality remains mixed: regional presence improves in many cases but demanding
allocation often rises; do not promote D/E or treat counts as qualified approval.
Local metadata incompatibilities remain blocked.210 valid numerical outcomes
include repeats/corrections, all unaccepted. Qualified review and a separately
approved narrow stimulus/fatigue policy scope are proposed; no automatic next
stage. No paid calls, shared/application changes, push, deployment, release,
migration or new sport. Gate CLOSED.

## 12 December2026 — Stage7B.1 focused offline selection study

[Root investigation](STAGE7B1_OBJECTIVE_INTERACTIONS.md) exactly rebuilds20 prior
models/actual incumbents, with no solve. [Demand specification](STAGE7B1_EXERCISE_DEMAND_SPECIFICATION.md)
separates metadata, preferences and unknowns; one fixed soft reference-relative
term is evaluated without changing coverage weight, independent targets or v2caps.
16 contexts/three types maximum/four repeats replace broad matrix expansion.
[Authored comparison](STAGE7B1_COMPARISON_CONTRACT.md) revalidates actual records
and cannot override constraints or accept/publish. Compatibility boundaries stay
quarantined. Full results/verification and neutral review remain separate from
professional/real-world acceptance. No paid calls, production/shared/model changes,
push/release/migration or new discipline. Gate CLOSED.

### Stage7B.1 verified focused results

[Results](STAGE7B1_SELECTION_AND_FEASIBILITY_RESULTS.md):48 first outcomes across16
contexts,33 valid records incl2 model reuses,31 different raw prescriptions within
contexts;4 selected repeats match. No broad225 construction rerun. One fixed soft
reference-demand term reduces that diagnostic in5 pairs, leaves5 equal and raises1,
but singleton choices rise8→16. Qualified whole-programme preference is unresolved;
no candidate becomes a default. [Verification](STAGE7B1_VERIFICATION.md) records124
relevant passes, unchanged1404 prior files/two journals and1101 working hashes.
Failed adversaries, metadata/comparison repairs and an explicit old-report erratum
remain; numerical construction is unchanged and source-snapshotted. Seven priority
review packets and authored comparison fixtures are not professional/AI coaching
validation. No paid calls or production/shared/model/push/release/new-sport action.
Qualified review and separately approved next scope remain pending; gate CLOSED.

## 12 December 2026 — Stage7B.2 catalogue alignment and review gate

[Contract](STAGE7B2_CATALOGUE_CONTRACT.md) implements an explicit isolated
legacy/aligned specialist provider for CAT01 compound roles, chin-up grip,
seated/prone distinctions and inherited incline semantics. Independent
materialisation rederives eligibility without modifying shared sources. The
existing v2 matched volume cap is preserved; initial omitted-cap results and
ranking-import failure remain alongside exact source snapshots and corrections.
[Verification](STAGE7B2_VERIFICATION.md): eight matched contexts,14 complete valid
programmes,2 finite conflicts,178 relevant passes,21 exact historical packet
replays. Same seven neutral packets/forms plus factual supplements; no professional
assessment supplied. [Review gate](STAGE7B2_REVIEW_GATE.md) records the original
comparison adapter's legacy-only limitation and unresolved coaching judgements.
No new weights/quotas, K/R/T promotion, paid calls, production/shared/model change,
push/release/migration or new sports. Qualified review first; gate CLOSED.

## 12 December 2026 — Stage7C qualitative intelligence and bounded revision

[Contract](STAGE7C_REVIEW_AND_REVISION_CONTRACT.md) implements independently
reconstructed legacy/aligned review facts, six closed decisions and evidence-bound
strategic recommendations through unchanged V3. Caller-owned versions/caps and
single-use revision slots prevent authority bypass or recursive repairs.
[Results](STAGE7C_VERIFICATION_AND_RESULTS.md):12 retained contexts/seven authored
variants/two authored followups; only2 actual revision constructions, both valid
and both original-retained. Targeted changes produce non-local trade-offs; no
coaching improvement established.265 tests pass,18 rejected adversaries retained;
same7 reviewer packets remain byte-identical and professionally unassessed.
[Guide/proposal](STAGE7C_REVIEW_GUIDE_AND_PILOT_PROPOSAL.md) prepares exact future
Luna Low qualitative requests and separate USD1.25 cap proposal, approved false.
No live sender, paid execution, new weights, production/shared-policy/model change,
push/deployment/Expo, migration or new sports. Gate CLOSED; genuine review and any
future paid execution need separate owner decisions.

## 12 December 2026 — Stage7C.1 architecture-neutral prescription benchmark

[Audit](STAGE7C1_ARCHITECTURES_AND_VALIDATION_AUDIT.md) separates mandatory facts,
workload/resources and evidence guards from constructor ordering/options and
uncertain contextual policies. Unregistered A/B/C benchmark preserves the optimiser;
B/C exercise/order/working prescriptions are independently materialised without
silent solving or dose replacement. C shares B's exact initial and one request-bound
revision. [Results](STAGE7C1_BENCHMARK_RESULTS.md):4 original6E profiles,4 fresh A
controls, authored B order controls, successful/failed correction demonstrations,
336 relevant tests passed. Old scope-alias/replay defects/source remain; no live
quality or architectural superiority established. [Proposal/protocol](STAGE7C1_LIVE_READINESS_AND_REVIEW_PROTOCOL.md)
prepares8 Low/Medium initial requests and separately conditional revision scope;
USD5 each remains UNGRANTED. ExistingUSD1.25 qualitative pilot deferred. Same7
human-review packets preserved;4 new blinded fixture pairs unassessed. Expanded
numbers await reviewed policy. No paid calls, production/shared/model changes,
push/deploy/Expo, migration or new sports. Gate CLOSED.

## 12 December 2026 — Stage7C.2 isolated live execution readiness

[Audit](STAGE7C2_REQUIREMENTS_AUDIT.md) exposes existing parent credits, tolerance,
frequency/regional/purpose, preparation and timing requirements without changing
policies, validators, matched numbers or the four fresh A controls. A separate
Responses sender and canonical single-use journal retain raw evidence before
interpretation, full reservations, validated usage and terminal operational stops.
Ordinary candidate rejection may proceed to the next exact initial after verified
completion/accounting. [Readiness](STAGE7C2_READINESS.md) and
[operator procedure](STAGE7C2_OPERATOR_PROCEDURE.md) govern newly frozen Low/Medium
identities and independent UNGRANTED USD0.75 scopes (combined USD1.50), retaining
USD0.598125 full reservation and cap-before-completion. Old USD5 initial proposal
superseded; USD5 revision and USD1.25 qualitative proposals remain ungranted.
Transport-free regressions, original test-setup error, interrupted performance
investigations and exact historical strategy-envelope replay are retained. No live
AI-led programme evidence, paid request, production/shared-policy/model change,
push/deployment/Expo, migration or new discipline. Gate CLOSED; separate exact
scope approval and same-day public preflight precede any actual live benchmark.

## 12 December 2026 — Stage7C.3 actual live AI-led prescription benchmark

[Actual verification](STAGE7C3_LIVE_VERIFICATION_2026-12-12.md): eight exact approved
initial calls, Low2rejections+2clarifications; Medium2rejections+1clean numerical
Regional candidate+1clarification. No retries, repairs, fallback or paid critique.
Both independent scopes complete and consumed; residual caps cannot be reused.
[Cost](STAGE7C3_COST_AND_LATENCY.md): standard usage-derived USD0.028878150,
conservative accounted USD0.031765966, not invoices. All raw bytes, complete weeks,
questions, exact inputs, approvals/journal and timings retained. Eight offline
replays/Decimal reconciliations agree; original frozen implementation unchanged.
[Comparison](STAGE7C3_PROGRAMME_COMPARISON.md) retains matched fresh A controls;
allocation failures, missed120/250 focus contract, explicit short-cue/dose failures
and ambiguous screening clarifications remain distinct. Supplemental unmodified-
choice arithmetic does not repair or accept rejected programmes. One valid week
does not prove coaching superiority; controls also retain qualitative concerns.
Four neutral whole-profile packets and blank qualified forms, exact-initial C
revision proposal UNGRANTED. No corrective engine work, extra spend, production/
model/policy change, migrations, push/deploy/Expo or new sport. Gate CLOSED.

## 12 December 2026 — Stage7C.4 offline tool-assisted revision readiness

[Readiness](STAGE7C4_READINESS.md): new unregistered one-check/one-final Responses
adapter, caller-owned authority, corrected120-character session rationale and
explicit screening receipts. Python returns factual workload/eligibility/dose/
coverage/preparation/timing/day diagnostics, never replacement programmes; final
validation is fresh. Actual108focused tests pass, original SQL-fixture guard failure
retained; four authored mock pairs include two rejections and prove fresh checking,
not live AI quality. Historical1548source/656evidence files and consumed journal
remain byte-identical. No broad construction matrix rerun.

[Separate proposed scopes](STAGE7C4_SPENDING_AND_OPERATOR_PROPOSAL.md) bind only
Balanced/Lower rejected Low and Medium initials, original bodies/authority and
conditional correlated continuation. Both UNGRANTED; no key lookup or paid call.
USD0.598125/request and USD1.19625pair reserved beforefirst; guaranteed eight-request
capacity USD4.785 exceeds USD1.50target. Do not lower reservations or borrow old caps.
[Owner-alpha plan](STAGE7C4_PRIVATE_ALPHA_GAPS.md) proposes narrow authenticated
preview/store/screening/reviewed import, effort/units/logging, spend controls and
Linux journey/rollback; none is activated. Existing production model/flags/history,
shared policies and optimiser unchanged. No push, deployment, migration, Expo or
new sports. All programmes remain unaccepted; hypertrophy gate CLOSED.

## 12 December 2026 — Stage7C.5 Low tool-assisted benchmark and alpha preparation

[Actual verification](STAGE7C5_LIVE_VERIFICATION.md): exact approved Low scope4requests,
Balanced clarification and Lower rejection with unchanged clinical allocation after
one diagnostic check each. Both original caps/hard60 and all frozen interfaces
unchanged. No accepted/active programme. Scope consumed, USD0.013685475standard
usage/USD0.015054024conservative accounted, not invoices; Medium ungranted. Full
original/draft/final/A weeks, raw responses, arguments/results, independent replay,
Decimal accounting, neutral packets and failed local analysis/test evidence retained.
44focused tests pass; no broad optimiser matrix.

[Coaching/architecture review](STAGE7C5_COACHING_AND_ARCHITECTURE.md) finds genuine
draft improvements but no successful post-tool programme correction; A also has
qualitative limitations. C remains untested, D not fresh-generation evidence.
[Constraint/duration/prompt proposal](STAGE7C5_CONSTRAINTS_AND_PROMPT_PROPOSAL.md)
classifies21requirements and tests separately labelled consent/strict/unknown
boundaries; no historical/shared policy changes. [Private-alpha specification](STAGE7C5_PRIVATE_ALPHA_SPECIFICATION.md)
prioritises owner allowlist/off flag/isolated store/screening/reviewed import/explicit
acceptance, existing logging with effort/units/recovery, Linux journey and rollback.
Autonomous provider remains disabled. Implementation and activation require new
owner approval; no production integration/migration/model change, push/deploy/Expo
or new sports. Both public acceptance and private-alpha activation gates closed.

## 12 December 2026 — replacement Stage8 simplified benchmark preparation

Latest [owner brief](POCKETPT_STAGE_8_SIMPLIFIED_BENCHMARK_INSTRUCTIONS.txt) supersedes
prior Stage8 private-alpha/scoring scope. No partial alpha code existed; nothing
blindly reverted. New unregistered experimental [policy/brief](STAGE8_SIMPLIFIED_POLICY_AND_BRIEF.md)
removes historical whole-body reference caps, precise minima, working tuples and
routine dose envelopes while retaining existing mandatory safeguards. Explicit new
preferred-plus20pct scenarios preserve original facts and old hard-time results.
No minimum time, scoring or volume-reward objective.

[Readiness](STAGE8_SIMPLIFIED_READINESS.md):43focused tests pass after retained
regional-priority diagnostic/preflight-test failures; four authored mock transcripts
are not live AI evidence. Four fresh Low requests/authorities and311-source/runtime
manifest frozen; no A solution sent. UNGRANTED USD4.785conservative eight-request
scope; no live sender. Minimal fresh manifest/request/tool/final-assessor binding
into a verified version of the existing durable adapter remains before paid use;
no general orchestration rewrite or old grant reuse.1586prior files,539evidence
files and4journals protected. No paid calls, Medium, shared/production policy or
UI change, alpha implementation/activation, migration, push/deployment/Expo or
new sports. Both acceptance/activation gates remain closed.

## 12 December 2026 — Stage8.1 final execution readiness

[Bounded scope](STAGE81_SCOPE.md)/[readiness](STAGE81_READINESS.md): truthful exact
calculated duration, separate preference, private whole-minute structural view
with no second tolerance; unchanged shared validator code/globals. Complete65–72min
passes,72:01and strict maxima reject, shorter sessions remain valid. Only Stage8
experimental diagnostic changed; pre-correction source/outcomes retained.

Proven Stage7C.4 receive/sender/journal/session controls reused, with narrow fresh
callback/cardinality/root/grant binding under experiments/stage81.63focused tests
pass; four-profile/eight-response mock is not live quality evidence. Final manifest
d82ac166f79414475fe2a0cf20e4a754fc3f56c698c9efe1520a5d0012cf8a88 and
USD4.785maximum Low scope UNGRANTED. First request bodies equal Stage8 preparation.
1602prior files,30prior evidence files and4journals preserved. No new architecture,
policy restriction, scoring or broad matrix. No paid call, key lookup, production
change, migration, deployment/push/Expo or extra functionality. Next action: separate
owner paid approval and same-day preflight for the frozen live benchmark; both
acceptance/activation gates remain closed.


## 12 December 2026 - Stage8.2 live simplified benchmark completed

[Actual verification](STAGE82_LIVE_VERIFICATION.md), [all draft/final workouts](STAGE82_COMPLETE_WORKOUTS.md),
[historical workload/duration comparisons](STAGE82_PROGRAMME_COMPARISONS.md),
[recent Low tool comparison](STAGE82_RECENT_TOOL_COMPARISON.md), [accounting](STAGE82_REQUEST_ACCOUNTING.md)
and [qualitative assessment](STAGE82_COACHING_ASSESSMENT.md). Eight serial Luna Low provider
requests/four Python checks under the exact d82ac166... manifest and new single-use
stage81-owner-stage82-low-20261212-01 grant; terminal complete_awaiting_review.
Four first-pass drafts/four finals pass mandatory validation. No final changed
exercise identity, order, working sets/reps/rest/RIR; explanations changed only.
Final weekly working sets50/51/50/24. All screening incomplete; no working load,
recovery or performance fabricated. Four paired offline replays and eight independent
Decimal reconciliations match; final8focused evidence checks pass. Failed evidence
analysis/harness runs retained separately. No runtime/application source changed.
Actual usage-derived USD0.021467325, accounted upper USD0.023614060 against USD4.785cap.
Approval CONSUMED; unused cap is not authority. Both gates CLOSED. Review actual
programmes, modest lower priority, shorter intermediate sessions and side-delt
tradeoffs before any separately authorised isolated owner application test.
No new paid experiments, production integration/model change, policy changes,
optimisation, push/deployment/migration/Expo or acceptance authorised.


## 12 December 2026 - Stage8.3 focused coaching-brief readiness

[Brief comparison](STAGE83_BRIEF_COMPARISON.md), [readiness](STAGE83_READINESS.md),
[exact manifest/spending proposal](STAGE83_EXECUTION_AND_SPENDING_PROPOSAL.md).
Only instructions change in two fresh requests; same authority, build phase,
roadmap, catalogue, policy/credits, timing, diagnostic/validators and operational
code objects. New scripts privately bind the existing flow; no application changes.
Final10focused checks pass; initial9pass/1test-exception error and first ungranted
freeze retained. Old Stage8.2 response replay is not new model quality evidence.
318existing sources,1633tracked-file hashes,199historical evidence and5journals
preserved. Canonical paid journal46events unchanged; zero paid calls/key lookup.
New proposed scope stage83-focused-fresh-low-v1, final manifest
5f378ffbab7a7039356b22d07628688adcb82f5360ad331fd6cae48a93207245,
Balanced then Lower, Luna Low, max4requests/USD2.3925 remains UNGRANTED.
Next intended step is separately approved Stage8.4 actual programme comparison,
not more architecture or automatic alpha activation. Both gates remain CLOSED.


## 12 December 2026 - Stage8.4 focused live benchmark completed

[Actual verification](STAGE84_LIVE_VERIFICATION.md), [all actual workouts](STAGE84_COMPLETE_WORKOUTS.md),
[Stage8.2 comparison](STAGE84_PROGRAMME_COMPARISON.md), [coaching assessment](STAGE84_COACHING_ASSESSMENT.md)
and [accounting](STAGE84_REQUEST_ACCOUNTING.md). Exact5f378ffb...7245 Luna Low scope,
new grant stage81-owner-stage84-low-20261212-01, four paid requests/two diagnostics,
all first drafts/finals independently valid, no retry or extra tools. Grant consumed;
no residual authority. Usage-derived USD0.012855350/accounted upper USD0.014140886.
Balanced71/Lower69working sets, clearer direct coverage and quads12/14; broader
leg priority, busier upper sessions, recoverability and real gym duration remain
unverified. Balanced final replaces chin-up with assisted pull-up; dose unchanged.
Lower final clinical choices unchanged. Two complete exact offline replays/four
Decimal reconciliations and eight evidence groups/96readable exercise rows pass.
No engine/policy/validator/source change; canonical46event prefix/old states preserved
in70event journal. Archived cold whole-file journal guard is stale by authorised
append; post-run checks rebuild full manifest and verify prefix, never edit old
baseline or seed a cache. No broad application regression matrix was necessary.
Both gates CLOSED. Recommended next step is separately approved focused private-alpha
implementation after reviewing actual prescriptions/screening, not an extended
synthetic experimentation cycle. No new paid calls, integration/deploy/migration,
push, Expo or alpha activation authorised. Technical package verified and retained.

## 12 December 2026 — Stage9 private-alpha foundation

Authorised bounded local implementation now supports in-app actual assessment and
readiness, provider-free versioned reviewed import, individual review and separately
locked explicit acceptance. Reuses roadmap/history/projection and actual-set logging
with exact units, optional actual RIR and warmup/work distinctions. Missing evidence
holds; no automatic progression or AI calls. Separate owner auth/storage, persistent
pause, rollback and snapshot restore preserve existing production functionality.
25 focused alpha +43 existing regression tests pass; frontend build/lint pass.
Frozen Stage8.4 results/brief preserved with exact four-programme parity and LF hash
identity. Browser loopback connectivity and actual Linux execution remain blocked;
real-device and qualified/individual review still pending. Both gates CLOSED.
Owner will supply actual information via the app; no personal preferences or owner
programme were generated or activated. CLI acceptance remains locked.
See STAGE9_PRIVATE_ALPHA_FOUNDATION.md and STAGE9_PREVIEW_AND_IMPORT_GUIDE.md.
No push/deploy/Expo/paid generation authorised. Local implementation milestones:
d6d5c37 (services/logging) and cc5d667 (interface/checksum portability).
