# Coaching data, decisions and migration contracts

Proposal v1, 8 December 2026; **not a deployed schema**. Implements the design intent of master specification sections 8–16, 28–31, 41–42 and 48. Preserve current contracts until tested adapters are available. Related: [architecture](COACHING_ARCHITECTURE.md), [implementation gates](IMPLEMENTATION_ROADMAP.md).

## Domain records and lifecycle

All stored records have an authenticated owner scope, stable ID, schema version, created/observed/effective timestamps as appropriate and provenance. IDs originate in trusted code, not the model. Explicit revision counters protect concurrent writes. Version links belong to the same owner and are validated in code and database constraints.

| Record | Required meaning and links |
|---|---|
| Athlete assessment | Relevant body/training preferences plus discipline-specific assessment version. A snapshot is a report at a time, not an assertion of current ability forever. Avoid unnecessary copied personal data. |
| Goal | Stable discipline/objective ID, primary/secondary/maintenance priority, known target parameters/units, optional event date, status and revision. Goals may be ongoing without a finish date. |
| Roadmap revision | Goal revision links, baseline provenance, feasibility/uncertainty, provisional phases, milestones, review gates, assumptions, accepted constraints and predecessor revision. |
| Phase | Purpose, planned/actual dates or rolling horizon, entry/exit criteria, load/intensity intentions, milestone observation requirements and state. Do not use calendar arrival as earned progression. |
| Block revision | Roadmap/phase revision, justified horizon, planned sessions and prescriptions, validation report, module/policy/prompt/model provenance, effective dates and supersession links. |
| Session/activity | Stable logical identity distinct from each prescription revision, scheduled local date/timezone, required/optional status, discipline, typed prescription and original purpose. |
| Observation | Recorded actual measurement or user report, units, observed/received time, source and quality flags, original prescription/revision reference. Correct using linked revisions rather than silently overwriting prior evidence. |
| Metric/hypothesis | Calculated/estimated/derived status, observation IDs and window, calculation version, assumptions, uncertainty, last refresh and invalidation criteria. Never pass a hypothesis as measurement. |
| Coaching decision | Type, evidence, rationale, scoped before/after changes, uncertainty, policy versions, acceptance/rejection and review point. Link later observations without claiming causation. |

Roadmap states: draft -> validated proposal -> accepted active -> completed/superseded; rejected/expired proposals remain non-active. Phases may be planned, active, completed, delayed, revised or superseded. Block publication and active-pointer changes are transactional. Terminal failed generation cannot be mistaken for a saved block. Actual observations never change because a roadmap is superseded.

## Typed prescriptions and units

Use a version envelope such as `{schema: "resistance.sets", version: 1, payload: ...}`. Canonical exercise key and logical activity identity are separate from a human-facing name and stored row ID. Support a bounded list of individually prescribed sets/segments; repeated identical groups may be compact on the wire but must expand unambiguously.

| Type | Data and validation |
|---|---|
| Resistance sets | Working/warmup role, integer reps or rep range, optional supported load in kg, rest seconds, effort cue and optional RIR/RPE. Load provenance is mandatory for numeric suggestions; bodyweight/zero/external load semantics must be explicit. |
| Percentage strength | Reference to a tested or estimated lift-specific baseline, method/date and percentage, calculated kg and uncertainty. No percent prescription without a suitable reference. Round only by an explicit available-equipment rule. |
| Continuous endurance | Duration seconds and/or supported distance metres, discipline/activity, effort guidance and optional supported pace/HR/power reference. Distinguish planned range from actual point measurement. |
| Intervals | Ordered segments with repeat, work duration/distance, recovery duration, intensity reference and terminal-rest semantics. Include warmup/cooldown in total time; no hidden full-duration base session plus added intervals. |
| Technique/mobility | Task and duration/repetition semantics meaningful to that activity; no fabricated kg field. Capability/rendering version declares how it is logged. |

Canonical units: kg, metres, seconds, W, bpm and cadence with an explicit unit. Pace is seconds/metre internally if introduced; display min/km through conversion. Never compare unlike lift variants, pool conditions, measured versus estimated baselines or incompatible observation units as if identical. Unknown values are null with a reason, not zero. Actual zero external load remains valid where appropriate.

The current `kind` plus nullable `targets` representation remains a **legacy adapter**, not the new domain model. Existing mobile/web clients must still receive their understood fields. A new power/percentage/technique type cannot be flattened into misleading sets/reps; use a capability/version guard or withhold unsupported creation for that client while preserving readable history.

## Decisions, observations and confidence

Proposed discriminated decisions:

```text
Hold       {reason, evidence_gaps, current_block_revision, next_review_trigger}
Clarify    {essential_questions, affected_goal_ids, deferred_scope}
Adjust     {base_revision, scoped_changes, evidence_refs, reason, review_after}
Replan     {affected_goals, roadmap_proposal, preserved_history_refs, reason}
Defer      {reported_concern, appropriate_next_step, blocked_scope}
```

Every change decision additionally carries owner/request ID, module/knowledge/policy/prompt/model versions, validation result, expected revision, uncertainty and acceptance state. Separate proposed, accepted, applied, rejected, stale and expired statuses. Routine keep need not create a duplicate programme or expensive decision-history entry on every poll. Record significant reviews/changes and relevant rejected proposals according to retention policy.

Observation provenance distinguishes `user_report`, `device_measurement`, `recorded_actual`, `calculated`, `estimate`, `hypothesis` and `unknown`. Confidence is descriptive with supporting evidence and invalidation rules initially; do not invent a statistically calibrated probability. Corrections, backfills or changed conditions invalidate affected derived metrics and pending reviews. Imported observations need source IDs and idempotent deduplication.

## API proposal and compatibility

Keep `/api/trainingCoach/profile`, `/review`, review `/apply`, `/generateTrainingPlan`, `/getTrainingPlan`, diary and setup endpoints operational through adapters. Preserve existing status/error semantics for old clients where possible. No route or payload is changed by this documentation increment.

Proposed additive endpoints:

| Endpoint family | Contract |
|---|---|
| `GET /api/coaching/v1/disciplines` | Trusted enabled manifests and supported schema/render versions; historical readers independent of generation enablement. |
| `GET/PUT /api/coaching/v1/goals` | Owned typed goal revisions, expected revision and validation. Old single-profile form maps through a documented compatibility rule. |
| `POST /api/coaching/v1/roadmap-proposals` | Assessment/goal revisions, client capabilities and idempotency key; proposal/job reference, never premature activation. |
| `GET /api/coaching/v1/roadmaps/current` | Active roadmap with provisional phases/milestones and current block references. Unknown legacy strategy is labelled, not fabricated. |
| `POST /api/coaching/v1/proposals/{id}/accept` | Owner scope, expected active revision, accepted constraints and effective date. Idempotent atomic publication or stale conflict. |
| `POST /api/coaching/v1/reviews` | Explicit concern or sufficiently supported actuals, scoped decision and evidence links. Missing evidence alone returns hold before provider call. |

Use a standard request/response envelope containing contract version and request ID. Typed errors: invalid_input, unsupported_version, unknown/disabled_discipline, needs_information, infeasible_constraints, stale_revision, budget_exhausted, provider_unavailable, validation_failed, not_found and forbidden. Adapt to HTTP 4xx/5xx without disclosing another user's record existence. Model text cannot choose HTTP status, owner ID or database writes.

Jobs, if introduced, need durable pending/running/needs_information/succeeded/failed/cancelled states, per-user ownership, claimed request uniqueness and bounded provider reservations. A repeated accepted idempotency key must return the same proposal/job, not spend again. Cancellation cannot assume an already submitted provider call was free. Current generation progress is one display snapshot per user with five-minute TTL; it is not a durable job queue or duplicate-spend lock.

## Additive persistence plan

Existing authoritative rows remain: `coaching_profiles`, `training_plans.coaching_json`, `workouts.week_index`, `exercises.prescription_json`, dated `exercise_completions.snapshot_json`, `coaching_reviews`, `training_adjustments`, `exercise_replacements`, weight/weekly check-ins and food records. Do not rewrite them into guessed historical roadmaps.

Introduce only the tables needed by the next slice: `coaching_schema_migrations`, `athlete_goals`/goal revisions, `coaching_roadmap_revisions` and `coaching_block_links` initially, then phase/session/observation/decision tables as their behaviour is implemented. Names are proposed. Store validated versioned JSON for evolving content and relational keys/indexes for owner/revision/active selection. Avoid one giant untyped blob or an empty table for every future feature.

Each migration has an ordered ID/checksum, preconditions, transactional steps and a tested compatibility/rollback strategy. Current `create_tables`/PRAGMA column additions provide no complete migration ledger or downgrade process. `database.get_db_connection` does not explicitly enable SQLite foreign-key enforcement; new migrations must test existing data and enforcement on every relevant connection before relying on cascade/reference declarations. Do not flip enforcement on production without rehearsal and integrity checks.

For old/new activation parity, link a new block to a compatible `training_plans` projection in the same transaction. Preserve all existing exercise/workout IDs referenced by actuals. New logical IDs must map to historical row IDs; do not delete/reinsert logged exercises merely to tidy the schema. Future variable horizons need dated schedule resolution rather than blindly extending `week_index` arithmetic. Support explicit rest/no-session dates, late logs, superseded plans and event completion.

## Migration rehearsal and rollback

1. Use redacted/disposable schema fixtures representing legacy uniform sets, v2/v3 prescriptions, adjustments, substitutions and incomplete/complete logs. No real user database is required for ordinary tests.
2. Record logical rows, snapshots, counts, owner links and dated API projections before migration. Take an approved backup before production migration, including a tested restore path.
3. Apply additive migration twice to verify idempotency. Check constraints, cross-owner reference rejection, historical reads, current logging and old-client projections.
4. Enable new writes only after old-reader/new-writer compatibility is demonstrated. Use an explicit creation flag and a small accepted scope, not silent replacement of active programmes.
5. Rehearse rollback with new actuals present. Disable creation and keep the compatibility reader; do not restore an old database over newer observations. If the previous binary cannot read new writes, use the compatible fallback release instead.

## Privacy and security acceptance

Authenticate every assessment, proposal, job, observation, export and notification operation. Scope queries and linked IDs by owner; test guessed IDs and cross-user joins. Provider input includes only task-relevant data; omit names/contact details by default. Treat feedback/imports/model output as untrusted data. Store secrets outside repository/fixtures; diagnostics use redacted IDs and no raw sensitive notes. Proposed permissions, retention/correction/export/deletion and UK/EU launch obligations require a separate qualified review; they are not declared solved by this architecture.

No automatic access to another athlete for coaching review. No arbitrary executable module/schema/UI. No model-controlled activation, destructive database migrations or weakening of current concurrency/history protections. Consent for wearables, voice and professional-coach access must be explicit and revocable when those features are implemented.
