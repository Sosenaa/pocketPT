# Stage 7A — prioritised implementation proposal, A–H

Proposal only. Stage 7A does not authorise Stage 7B implementation, shared changes,
new paid evaluation or production activation. The existing architecture and
independent safeguards remain. Evidence identifiers refer to the reference
register; E/C/H/U/I classifications have the meanings in that register.

## A. Catalogue and metadata corrections — first dependency

- **Observed problem:** close-grip push-up receives isolation/accessory semantics;
  chin-up receives neutral grip; seated leg curl and incline variants vanish in
  candidate reduction. Fatigue/support credit is coarse.
- **Root hypothesis:** elbow-extension emphasis is conflated with single-joint
  action; generic enrichment and dedup/reduction signatures omit relevant anatomy
  or execution differences. Not all uncertain credits are demonstrably wrong.
- **Responsible code:** `backend/exercise_catalogue.py`, specialist
  `hypertrophy_catalogue.enrich/candidates`, C1 `suitability.reduce_candidates`,
  C/C2 option, preparation and dose-envelope consumers.
- **Proposed improvement:** explicit versioned specialist metadata corrections for
  the two demonstrated semantic issues; separate emphasis, joint complexity and
  role. Preserve stable exercise IDs/history and review candidate signatures for
  meaningful variants. Do not automatically change all row/delt credits.
- **Evidence:** R14/R17/R18 anatomical/professional instruction; R09/R16 show why
  some position differences deserve preservation, not universal superiority.
- **Risks:** changed role changes purposes, options, warmups, duration, caps and
  order; new candidates change search size and old result reproducibility.
- **Required tests:** explicit before/after entry diff; complete dependent
  prescription/role/preparation/timing tests; no identity/history migration;
  unavailable-equipment and units adversaries; full frozen/new holdout regression.
- **Dependencies:** catalogue audit trace and frozen baselines; specialist-local
  versioning before considering any shared correction.
- **Decisions:** owner approves bounded source scope; qualified coach reviews
  regional/support roles and meaningful variants. Do not bundle speculative
  fatigue or credit recalibration into the factual corrections.

## B. Hypertrophy workload and regional coverage — main coaching objective

- **Observed problem:** balanced physique outputs can satisfy shoulder/arm totals
  with anterior/supporting work while lateral/posterior/direct biceps are absent.
- **Root hypothesis:** parent totals plus only explicitly requested regional/direct
  gates leave balanced physique intent unspecified; weighted objectives need not
  choose additional complementary work. Candidate absence is not the whole cause.
- **Responsible code:** `resistance_policy.make_budget/credits/count_groups`,
  `hypertrophy_programming.quality_issues`, C1 focus/optimizer and C2 policy/engine.
- **Proposed improvement:** explicit specialist-owned **coverage intent** derived
  from known goals, experience, history and resources; expose direct/supporting/
  region ledgers and justification for omission. Evaluate bounded redistribution
  or substitution within unchanged total anchors/ceilings before adding volume.
  Do not impose universal isolation quotas, automatic advanced multipliers or
  a scientifically “optimal” regional minimum. New hard versus review-only
  requirements require an explicit policy decision and version.
- **Evidence:** R01–R03 volume and uncertainty; R07/R09/R16 meaningful regional
  variation; R15 cautions against translating acute activation into exact credit.
- **Risks:** time/recovery infeasibility, hidden total inflation, double-counting,
  mandatory isolations for novices and overfitting the original sixteen outputs.
- **Required tests:** balanced/chest/back/legs/side/rear/arms/novice/experienced,
  constrained equipment/time/recovery, established preferences and unknowns;
  all old independent validators; deliberate conflicts retained; no forced
  improvement by relaxing targets; new unseen qualified-reviewed examples.
- **Dependencies:** A semantics, explicit client intent, existing independent
  target authority, unchanged history/anchors and all full-week comparisons.
- **Decisions:** owner/coach define balanced physique intent and materiality;
  decide legitimate omissions and trade-offs without calling preferences laws.

## C. Exercise selection and session ordering — narrow companion to B

- **Observed problem:** overlapping presses/rows, core before later hypertrophy
  work and hinge before quad work can be selected without specific explanations.
- **Root hypothesis:** broad priority, compound/skill/key ordering and coarse
  diversity costs do not encode exercise-specific intent; reduction removes
  alternatives before strategy generation.
- **Responsible code:** C `optimizer.construct`, C1 optimizer/suitability, C2
  engine/policy, specialist catalogue and role metadata.
- **Proposed improvement:** bounded priority-aware ordering with explicit exceptions,
  practical fatigue/setup review and complementary-selection explanations. Prefer
  stable successful choices; distinguish purposeful repeated practice from
  redundant exposure. Retain valid accessory-first and repeated-session cases.
- **Evidence:** R06 order evidence primarily supports strength priority, not
  universal hypertrophy superiority; R07/R08 variation/modality uncertainty.
- **Risks:** order changes preparation reuse and total timing; “compound first”
  can defeat regional priority; forced variety may degrade adherence/comparability.
- **Required tests:** compound/regional-first exceptions, bench/floor press and
  similar rows justified/unjustified examples, quad/hinge intent, core exceptions,
  adjacent sessions, exact post-order warmup/timing revalidation and stable IDs.
- **Dependencies:** A and B plus existing sequenced-preparation contracts.
- **Decisions:** coach defines acceptable exceptions and material fatigue concerns;
  owner bounds which ordering rule is in the first implementation.

## D. Repetitions, rest and effort — separate later scope

- **Observed problem:** one working option per exercise limits contextual adaptation.
- **Root hypothesis:** frozen finite domain, not model reasoning depth, owns numbers.
- **Responsible code:** C `prescription_options/warmup_reservation`, C2 dose
  envelopes, timing and independent typed-prescription validation.
- **Proposed improvement:** a small reviewed exercise/context option domain;
  measurable performance/technique/recovery may select an alternative. Keep
  uncertainty and calibration, never mandatory failure or arbitrary weekly changes.
- **Evidence:** R04/R05/R10/R13 support flexibility with important limitations.
- **Risks:** enlarged search space, inconsistent time, spurious precision,
  unsupported RIR estimates and fatigue from failure prescriptions.
- **Required tests:** phase/experience distinction, heavy/technical versus supported
  accessories, rest-performance scenarios, exact timing, unsupported units and
  no progression from completion alone; independent workload preservation.
- **Dependencies:** valid metadata, actual comparable performance and measured
  runtime impact; A–C baselines should first be stable.
- **Decisions:** qualified review of candidate options and triggers; owner separate
  authorisation. No universal exact rep/rest table is adopted now.

## E. AI strategic contribution — separate interface refinement

- **Observed problem:** some responses interpret no recorded likes as no expert
  ranking, or explain a desired feature without an executable choice.
- **Root hypothesis:** preference wording/provenance ambiguity plus soft ranks;
  rationale has no model effect and unavailable choices cannot be invented.
- **Responsible code:** V3 domain/provider/wire/compiler; C2 rank costs;
  Stage6D critique; isolated replaceable model adapter.
- **Proposed improvement:** distinguish client facts from expert recommendations
  in instructions/explanations, retain finite eligible domains and neutral lists
  when justified. Link intended recommendations to compiled effects and actual
  selection. No artificial nonempty arrays, AI sets, validator waiver or fallback.
- **Evidence:** original raw/compiled/effect comparisons; engineering authority
  analysis, not an exercise-science efficacy claim.
- **Risks:** invented facts, unjustified certainty, decorative output, forced
  rankings, additional tokens and model-specific coupling.
- **Required tests:** missing likes with legitimate recommendation, neutral list,
  contrary client avoidance, ineligible option rejection, rank-not-requirement,
  rationale-only no effect, day/exercise issue relationship in critique.
- **Dependencies:** approved policy meaning and refreshed frozen offline fixtures.
- **Decisions:** owner approves later prompt/schema scope and separately any paid
  test cap. Qualified reviewer judges recommendation quality, not array length.

## F. Practical calibration and logging — prerequisite for reliable adaptation

- **Observed problem:** unknown loads, assistance/bands/bodyweight and technique
  cannot be adequately interpreted as interchangeable external kg.
- **Root hypothesis:** conservative unsupported-unit guards are correct, but setup
  and instruction are not yet a complete practical measurement workflow.
- **Responsible code:** C2 calibration, resistance observations/prescriptions/
  assessment, catalogue units and application logging boundary.
- **Proposed improvement:** typed assistance direction, band/setup, bodyweight
  variant/ROM and supported external-load measurements with exercise-specific
  instructions and uncertainty. Preserve old observations; do not infer loads
  from demographics or translate variants without compatible evidence.
- **Evidence:** R10/R11 and measurement/provenance invariants; exact setup increments
  remain H/U, not established training constants.
- **Risks:** reversed assisted-load progression, incompatible kg reuse, excessive
  onboarding and historical observation corruption.
- **Required tests:** null working loads, assistant direction, band identity,
  setup mismatch, bodyweight progressions, novice RIR uncertainty, migration-free
  legacy reads and safe hold when measurements cannot be compared.
- **Dependencies:** equipment/unit contracts and separate UI authority; no mobile
  implementation is part of Stage7A or the recommended first slice.
- **Decisions:** owner/coach choose minimum useful fields and instruction burden.

## G. Longitudinal progression and adaptation — reuse existing lifecycle

- **Observed problem:** short materialised horizon is not evidence of complete
  coaching; actual observation quality and hybrid/lifecycle integration remain
  unverified through real application use.
- **Root hypothesis:** existing lifecycle rules are conservative engineering gates,
  distinct from the hybrid scaffold; synthetic passes cannot validate physiology.
- **Responsible code:** `hypertrophy_lifecycle.py`, resistance observations/
  assessment, `training_review_policy.py`, C roadmap and orchestration contracts.
- **Proposed improvement:** trace comparable actuals through maintain/progress/
  reduce/substitute/clarify/phase decisions; review short horizons against
  evidence milestones, preserving exercise continuity and decision explanations.
  No replacement engine, calendar deload or missing-log provider call.
- **Evidence:** existing decision history and Stage5 simulations; R12 is coach
  consensus, not proof of fixed deload schedules; R01–R04 contextual principles.
- **Risks:** tick-based progression, false plateaus, chronic plan churn, calendar
  transitions and claim inflation from synthetic histories.
- **Required tests:** successful/stalled/conflicting/incomplete actuals, measurement
  changes, interruptions, recovery, changed facilities/availability and priorities;
  anchors only revised with demonstrated tolerance, all decisions explainable.
- **Dependencies:** F plus stable prescriptions, qualified assessment and controlled
  application tests before any acceptance claim.
- **Decisions:** coach assesses triggers/alternatives; owner separately authorises
  integration scope and eventually real-world application testing.

## H. Runtime and production readiness — deferred integration gate

- **Observed problem:** valid bounded incumbents are not optimality or runtime
  guarantees; research dependencies and historical live execution are not a
  production service or a completed qualitative-review workflow.
- **Root hypothesis:** finite-search variance, expanding candidate domains,
  unqualified results and unintegrated sandbox boundaries remain.
- **Responsible code:** experimental solver/orchestration, independent validators,
  model adapter, spending journal and current feature-gated application boundary.
- **Proposed improvement:** preserve dependency isolation; profile approved finite
  changes with cold/warm bounds, conflicts/timeouts and post-construction checks;
  explicit cancellation/idempotency, no surprise paid retries or acceptance.
- **Evidence:** retained raw status/gaps, Stage6 runtime/ledger evidence; engineering
  requirements only, not coaching efficacy.
- **Risks:** serving invalid/unfinished plans, duplicated charges, deployment/DB
  surprises, optional dependency leakage and loss of original failed evidence.
- **Required tests:** source/hash preservation, cancellation/budget/failure isolation,
  disposable journey/backward compatibility and full appropriate regressions at
  future integration; no benchmark run should activate production.
- **Dependencies:** approved quality changes, qualified gate evidence, separate
  spending/integration/deployment authority.
- **Decisions:** owner approves each external or production action explicitly.

## Smallest coherent proposed Stage 7B

Recommend **one bounded specialist-local slice**: (1) the demonstrated catalogue
semantic corrections with downstream-effect tests, (2) an explicit contextual
balanced-physique regional-intent contract and review disposition, and (3) only
the selection/ordering adjustments necessary to realise that intent. Prefer
redistribution/substitution under unchanged total anchors, constraints and
independent validation. Preserve the frozen engine as the comparison baseline.

Before implementation, owner/qualified review must resolve the meaning of balanced
physique coverage, hard versus review-only requirements, acceptable exceptions and
which metadata changes are sufficiently supported. If these remain unresolved,
implement only the approved factual metadata boundary and review-only diagnostics;
do not invent numeric regional quotas to finish the slice. This is a decision
dependency, not an automatic new permission request in Stage7A.

Compare complete prescriptions against all historical controls, the sixteen new
contexts and unseen cases; retain every infeasible/search-limited/materially
concerning result. Require independent constraints to remain intact, intended
coverage/selection effects to be demonstrated, and unrelated dose, history and
units behaviour to remain stable. Human assessment must distinguish improvement
from legitimate alternatives; no arbitrary quality score establishes certification.

Defer D–H implementation and broad candidate/solver expansion to separate scopes.
Do not change AI prompt/model or spend money merely to test A–C. Stage7B requires
new owner approval; no acceptance, push, deployment or release is implied.
