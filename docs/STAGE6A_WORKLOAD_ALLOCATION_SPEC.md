# Stage 6A workload allocation contract

Authority: [owner brief](POCKETPT_STAGE_6A_INSTRUCTIONS.txt), within the unchanged [master specification](POCKETPT_MASTER_SPECIFICATION.txt). Implementation is local/offline, hypertrophy only, with the production engine disabled. No paid call, push, model change or deployment is authorised.

## Architecture and ownership

```mermaid
flowchart TD
  R[Validated strategic roadmap] --> W[Independent workload and information contracts]
  W --> P[Deterministic worksheet and complete candidate credit table]
  P --> A[Existing prescription AI call: allocation intent then detailed sets]
  A --> C[Compile intent and compare actual order and working counts]
  C --> V[Existing independent programme validation]
  W --> V
  V --> Q[Existing independent qualitative review]
  Q --> U[Proposal requiring explicit acceptance]
```

`coaching/disciplines/hypertrophy_allocation.py` owns the specialist worksheet, necessary capacity bounds, compact catalogue table and arithmetic compiler. It does not select exercises, initialise a fixed set count, grow sets greedily, solve a split, change an independent budget or publish a plan. No dependency/model call is added. The model owns contextual selection, split, order, individual working/warmup doses, reps, rest, RIR/effort and justification. Python owns identities, overlap arithmetic, correspondence, timing and constraint checks.

This is an intermediate **resource and prescription-intent representation**, not a separate paid planning stage. The worksheet is computed after roadmap validation and before the existing prescription call. That call returns allocation intent before detailed prescriptions in its structured response. The compiler runs after the response; it cannot privately calculate totals mid-response and feed them back without another interaction. Subsequent improvements in model compliance are unmeasured until a newly authorised live test.

The generic orchestrator only reads optional module-owned prompt-version metadata, preserving the old fallback for other modules. No hypertrophy policy enters the shared core. Canonical catalogue, shared contracts, independent budgets/timer/readiness and API/persistence adapters are preserved. New provider task names remain compatible, while module `2.2.0-stage6a-allocation` and prompt versions identify the changed instructions/schema.

## Before the call

`information_contract` distinguishes:

| Category | Treatment |
|---|---|
| Available days, existing valid per-day minutes (10–360), known facilities/equipment | Essential. Missing facts clarify before a provider call. |
| Reported unresolved symptom or restriction | Existing safety preflight remains controlling; no calibration permission bypasses it. |
| Recent routine, tolerated per-muscle workload, preferences and prior response | Useful personalisation. Absence alone is not a compulsory exact-kg questionnaire. |
| Variant-specific loads, actual reps and effort at those loads | May be established through explained initial training calibration; loads stay unknown until evidence supports them. |

Calibration permission changes neither the independently selected phase nor its targets. Known actual evidence is retained; nothing is invented. The roadmap prompt receives this explicit contract and is told not to repeat supplied history or defer solely for optional load/volume measurements. Legitimate uncertainty/essential clarification is preserved; old model text is never relabelled supported by code.

`planning_brief` retains each independently selected weekly target/ceiling, priority, existing priority-direct-frequency review requirement and available direct movement patterns. Arithmetic averages are aligned to `credit_day_count_options`; they are distribution alternatives, not required equal doses or a mandatory split. Supporting-credit days differ from direct frequency. Regional exposure is separate from group targets.

The candidate table is versioned `columns-and-rows-v1`. Its header declares canonical key, pattern, primary/supporting regions, allowed roles, stability/skill, lumbar/systemic labels, exact nonzero group credits and existing rep/rest examples. It preserves the entire justified candidate pool; no first-four truncation or evaluation-case-specific ranking is introduced. Repeated labels/prose and duplicated reference URLs are removed from this request; evidence/policy versions and source IDs remain. Existing rep/rest numbers are product examples, not mandatory scientific ranges.

`capacity_bounds` supplies **necessary bounds only**, for hitting all unmodified targets under this allocation contract. It uses deliberately optimistic schema-minimum rep/rest cost, existing timer overhead, at most ten exercise rows/day and thirty working sets/row. Muscle bounds are not summed because credits overlap. If even an optimistic bound exceeds available contract/time capacity, the assessment asks for a constraint/priority review; it does not reduce targets. Equipment trade-offs remain subject to existing exception review. Passing this screen is **not** a proof of joint feasibility, practical session duration, safe recovery or physiological suitability. It is not an optimisation solver. The single approved 20% duration upper allowance is not extra volume or a planning target.

## Response and compilation

New response properties: `assessment`, `split_rationale`, **`allocation`**, `workouts`, `exceptions`. Example data shape only (not a recommended workout):

```json
{"allocation":{"Monday":[{"exercise_key":"machine_chest_press","working_sets":4}],"Tuesday":[],"Wednesday":[],"Thursday":[],"Friday":[],"Saturday":[],"Sunday":[]}}
```

Each weekday explicitly contains up to ten ordered rows. Keys must be available and unique per day. `working_sets` is an integer 0–30; booleans, fractional/nonfinite/negative counts, duplicates, unavailable keys and missing days fail. Zero can represent a warmup-only occurrence; it cannot earn workload credit. Detailed canonical identities, order and total working counts must match intent exactly. Warmup counts cannot hide a working-set shortfall.

The compiler computes separate direct, supporting and equivalent sets, direct-day frequency, regional direct/supporting counts and per-session calculated seconds. Direct group credit takes precedence over supporting credit within the same exercise/group; a group is never counted twice. It neither sums regional targets onto their parent group nor interprets credits as measured biological stimulus. Unequal per-set reps/rest/RIR and supported/unknown loads survive conversion without flattening.

`strategy.generation_allocation` records the original intent/compiled accounting and version. It is not the current adaptive workload ledger or an acceptance flag. Scoped fatigue repairs retain sound sessions and recompute the effective composition trace, identifying retained days; this does not authorise unrelated dose edits. Adaptive reviews continue using current actual prescriptions and independent ledgers, not the historical intent snapshot.

Old four-property raw materialisation remains readable for legacy conversion. New `propose` responses require allocation; missing intent is a contract failure. Explicit offline fixtures now emit the new contract; old mutation/validator tests retain their original legacy input shape so the new correspondence check does not mask their original ceiling/fatigue tests. New tests cover both contracts. Stored historical plans and schemas require no migration.

## Independent acceptance and deferred choices

The full existing `validate`, `quality_issues`, `validate_exceptions` and `useful_set_fits` functions are unchanged. They recompute the actual prescription and retain all coverage, regional, fatigue, load, budget and timing rules. The allocation compiler is not their authority. Valid arithmetic can still yield a rejected programme. Qualitative review remains mandatory and repairs are never automatically accepted.

Alternatives considered: a separate AI planning call adds cost/latency and is unnecessary for this representation; silent deterministic set-filling risks recreating the original overlap/fatigue allocator and changing coaching intent; forced uniform splits/set counts suppress contextual decisions. This increment instead exposes choices and arithmetic and fails precisely when they disagree. A future bounded solver or richer baseline taxonomy needs its own evidence/review; none is disguised as completed here.

No new physiological numeric policy is adopted. Existing credits, fatigue labels, timing estimates and product workload bounds remain engineering assumptions requiring qualified assessment. Live first-pass quality, optional-question compliance, model ability to follow the compact table, output-token adequacy and professional programme quality remain open validation questions. The Stage 6 gate stays **CLOSED**.
