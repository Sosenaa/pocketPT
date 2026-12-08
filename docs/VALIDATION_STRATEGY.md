# Coaching validation strategy

Proposed acceptance strategy, 8 December 2026. The current executed baseline is in [the audit](COACHING_AUDIT_2026-12-08.md); tests listed below are future requirements unless explicitly reported as run. The [master specification](POCKETPT_MASTER_SPECIFICATION.txt) governs scope.

## Separate validity, coaching judgement and outcomes

Schema correctness, deterministic constraint compliance, independent specialist assessment and real-world usefulness are different evidence layers. Passing JSON/arithmetic tests does not certify a plan. Mocked AI decisions validate integration, not model judgement. Repeated synthetic generations do not measure muscle growth, race readiness, injury risk or professional equivalence.

Retain failed drafts, provider/budget stops, skipped checks and repair counts. Report first-pass and retained-after-retry results separately. A spending stop is not a programming-quality judgement. Record fixture assumptions and generator/module/policy/schema/prompt/model versions. Do not choose only successful seeds or erase awkward outcomes.

## Current executed baseline

On 8 December 2026: 253 existing backend tests passed, 16 offline controlled constructions passed current hard checks, zero paid calls. Source revision, input assumptions, per-case results and repeat command are retained in [baseline JSON](baselines/coaching-2026-12-08.json) and [diagnostic script](../scripts/audit_coaching_baseline.py). The original reported generation was not reproduced because its exact persisted inputs/week/version were unavailable. No new native build, phone test or specialist review was performed in this increment.

The historical live evaluation in `backend/training_evaluation_summary.json` remains historical: 20/20 retained initial outcomes and 40/40 retained reviews after fixes/retries; first full batches were 17/20 and 38/40 expected. Do not substitute those retained figures for a first-pass rate or a controlled professional-quality comparison.

## Automated acceptance layers

| Layer | Required coverage before enabling the relevant slice |
|---|---|
| Existing parity | Retain profile/plan/diary/setup APIs, history, ingredient logging, swaps, shopping, notifications and no-log hold. Legacy-adapter output comparison must show no accidental prescription changes. |
| Pure specialist rules | Known/unknown baselines, role/coverage accounting, units, warmup/optional separation, constraints and goal specificity. Valid two-set and lower-volume exceptions alongside cases needing redistribution or more specific work. |
| Contract/schema | Version negotiation, discriminated types, unsupported fields/versions, invalid AI JSON, nonfinite numbers, unknown keys, canonical aliases and distinct variants. |
| Roadmap | Ongoing goals without invented deadline, realistic/infeasible events, phase exit gates, changed dates, variable horizons, no automatic calendar progression and no indefinite event/taper replay. |
| Scheduler | Multiple priority goals, per-day availability, facility limits, adjacent-day recovery concerns, optional work, shortened/missed sessions and infeasible trade-offs. Recompute workload/time after every change. |
| Review/repair | Sufficient data does not automatically earn an increase; incomplete data holds with zero provider calls. Explicit pain/access/recovery concerns get scoped attention. Successful routines retain identities/order. Repaired drafts cannot raise independent caps or reset anchors. |
| Persistence/migration | Idempotent additive migrations, old/new readers/writers, historical row IDs/snapshots preserved, late logs, accepted/rejected/stale decisions, new actuals present during rollback. |
| Security/concurrency | Cross-user IDs/references/jobs/exports, unknown-version reads, stale acceptance, duplicate generation key, simultaneous logging/review, idempotent application and untrusted input. No model-controlled ownership or activation. |
| Provider/cost | Fixed approved model, bounded calls/time/output, explicit opt-in development spend cap including in-flight reservations, timeout uncertainty, provider failures and old-plan retention. Test production quotas separately from local evaluation counters. |
| UI/API | Declarative assessment, roadmap/current phase, supported prescription renderer, actual logging, meaningful explanations, loading/retry/offline states and compatibility for installed clients. |

Use properties/metamorphic tests where helpful: reducing availability must not increase a hard time ceiling; renaming an exact alias must not change canonical identity; a different variant must not inherit load; adding optional/warmup work must not inflate required working volume; changing current policy must not rewrite historical actuals. These are invariants, not tests that every client gets the same workout.

## Quality evaluation and evidence review

Maintain a versioned case set across experience levels, goals, equipment, time, events, recovery and missing data. The initial 16 baseline constructions diagnose mechanisms only; they are not representative AI samples. Future comparisons must use the same labelled input assumptions, deterministic totals, first-pass/repair outcomes and independent issue categories. Do not encode one illustrative 17-set lower workout as the only valid answer.

For each actual generated proposal, review:

- Goal alignment and justified client-specific differentiation.
- Candidate suitability, complementary selection, relevant lift/skill specificity and preferences.
- Direct, supporting, equivalent and regional exposure without duplicate counting.
- Useful set/rep/interval distribution, practical effort/rest and unsupported-load avoidance.
- Local/systemic/adjacent-session fatigue concerns using transparent, reviewable heuristics.
- Baseline, milestone, event and schedule feasibility; phase-specific rationale.
- Progress/hold/reduce evidence gates, continuity and understandable exceptions.

Return structured `hard_failure`, `requires_explanation`, `accepted_exception` and `information` issues with affected IDs, evidence, policy version and remediation. Critical ownership/safety/constraint violations cannot be overridden by an aggregate score. No uncalibrated 85/100 pass rule. A generic rationale does not resolve a material issue; reviewer acceptance needs a relevant reason and evidence or an explicit uncertainty/review gate.

Research policy changes require primary-source verification and applicability review: population, training status, outcome, uncertainty, consensus versus trials, modelling convention versus physiological fact. Existing sources cover selected resistance topics, not a complete specialist library for every sport. Use discipline-specific source review and qualified reviewers rather than extrapolating hypertrophy set studies to marathon/sprint programming. No updated research claims are made by the source-only audit.

Develop an independently coach-reviewed reference set (the specification proposes around 50 cases as an initial organisational target, not statistical sufficiency). Record reviewer discipline/criteria, disagreements, adjudication and unresolved limitations. Do not call this completed until reviewers inspect actual outputs. Later consented longitudinal testing should measure adherence, usability, recovery and comparable performance with an appropriate protocol; keep efficacy and causal claims proportionate to evidence.

## Extensibility gate

Before declaring the core extensible, execute a test-only rowing module end to end: trusted registration, assessment, baseline, roadmap, shared schedule, block, persistence, API, reused timed/distance renderer, actual results, review and adjustment. Disable generation and retain historical readability/logging. Reject acceptance if rowing-specific changes are needed in core orchestration or existing discipline internals. New trusted registration/configuration and a genuinely new schema/renderer are permitted and must be documented.

This acceptance test has **not been implemented** by the audit. A registry that only imports modules is not sufficient proof.

## Operational and release gates

Establish latency, validation/repair counts, provider token/cost counters, duplicate-request handling and load behaviour in non-production. Avoid logging raw sensitive feedback. Check current deployment commit/build identity before attributing an observed result to a version; health capability flags alone do not establish exact commit provenance.

A new native release requires Expo compatibility/type/build checks and focused device flows, especially notification completion ownership, revision, prepared actuals, app background and lock-screen behaviour on Honor Magic V2. No universal unlock-bypass claim. A backend-only change must still preserve installed-client contracts. Release records must state source commit, migrations/flags, actual checks, unresolved concerns, rollout and rollback method.

Live evaluations stay opt-in under a **new explicit task spending cap**; earlier development approvals are not permission for unlimited future tests. Use `gpt-4o-mini` only unless the owner confirms otherwise. No paid requests are needed for ordinary source audit, parity fixtures or migration rehearsal.
