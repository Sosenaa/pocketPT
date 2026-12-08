# Coaching architecture and module development guide

Design proposal, 8 December 2026. This is the target of incremental migration, not a claim that these interfaces/modules exist. Source of direction: [master specification](POCKETPT_MASTER_SPECIFICATION.txt), sections 5–16 and 48. Current behaviour: [audit](COACHING_AUDIT_2026-12-08.md).

## Decision record

| ADR | Proposed decision and rationale | Alternatives and consequences |
|---|---|---|
| 001 | Keep Flask, React, Expo and the current database initially; introduce a modular monolith behind current routes. | Microservices/Redis/queues now add operations without fixing programming quality. Repositories keep later database migration possible. |
| 002 | A trusted registry resolves capability interfaces by stable discipline ID. Core never contains a growing sport switch. | Current `if sport` branching is convenient now but makes every added sport a core change. Do not dynamically execute athlete/model-supplied modules. |
| 003 | Strategic roadmap and phase are persisted separately from detailed current blocks. | Longer fixed daily plans cost more, stale quickly and do not provide adaptation. Four weeks remains possible only when justified; legacy four-week plans remain readable. |
| 004 | AI proposes meaningful structures and prescriptions within independently established constraints; deterministic code calculates and enforces acceptance. | Rigid slot-only selection cannot express coaching choices; unconstrained generation cannot own safety, units, identity or publication. |
| 005 | Preserve planned, adjusted and actual records, plus evidence-linked decisions and revisions. | Overwriting the active plan loses why it changed and breaks dated logs. Avoid a distributed event-sourcing rewrite; use transactional records. |
| 006 | Default review is hold without progression or AI when actual evidence is insufficient, unless an explicit concern/constraint warrants assessment. | Calendar progression and weekly regeneration lose successful routines. A reported safety concern is not dismissed as missing data. |
| 007 | Adopt additive APIs/tables and tested compatibility adapters before switching creation traffic. | A flag without old-client projections and rollback tests is insufficient. Legacy readers must survive new writes or new writes remain disabled. |
| 008 | Shared provider interface pins `gpt-4o-mini`, uses bounded calls/cost reservations and deterministic mocks. | Model upgrades and provider fallbacks require owner confirmation. A global production quota is separate from today's process-local evaluation cap. |

These are proposed decisions for the next scoped implementation. An accepted/deferred/superseded status and date will be recorded when each is implemented or changed. Saving this design does not authorise a broad rewrite.

## Boundaries and dependency direction

```mermaid
flowchart TD
    UI[Expo / React] --> API[Authenticated API and application services]
    API --> O[Coaching orchestrator]
    O --> REG[Trusted discipline registry]
    REG --> MOD[Specialist capabilities]
    O --> SCH[Integrated scheduler]
    O --> PORT[Provider and repository ports]
    MOD --> DOM[Versioned shared domain contracts]
    SCH --> DOM
    PORT --> AD[OpenAI / SQLite adapters]
    API --> LOG[Existing logging and dated projections]
```

Core owns workflow, evidence gates, validation sequencing, resource coordination and atomic publication, not the methodology of a marathon or powerlifting peak. A discipline owns assessment, baseline interpretation, roadmap/phase proposals, prescription rules, metrics, coaching knowledge and specialist validation. Shared code owns units, identity, version envelopes, schedule constraints and decision provenance. Infrastructure implements ports; pure domain functions do not import Flask, OpenAI or SQLite.

Nutrition and training consume a shared `TrainingDemand`/`RecoveryContext` interface through application services. Neither imports the other's planning internals. Existing verified food and diary services remain authoritative; no synthetic calorie expenditure or macros are invented to connect them. Wearables and future voice are adapters to the same observation/decision services, not alternate programme writers.

Proposed initial files should be only those needed by a working slice: `coaching/contracts.py`, `registry.py`, `orchestrator.py`, `adapters/legacy.py`, provider/repository adapters and one registered legacy resistance adapter. Avoid creating the entire conceptual tree from the master specification. Split specialist files when real functionality needs it.

## Versioned capability contract

Conceptual Python signatures, not imported production code:

```python
class DisciplineManifest:
    id: str                         # stable, e.g. hypertrophy
    module_version: str
    contract_version: int
    assessment_schema_id: str
    objectives: tuple[str, ...]
    prescription_schemas: tuple[str, ...]
    metric_definitions: tuple[str, ...]
    knowledge_version: str
    generation_enabled: bool

class PlanningCapability(Protocol):
    def assess(self, request: AssessmentRequest) -> AssessmentResult: ...
    def establish_constraints(self, context: AthleteContext) -> Constraints: ...
    def propose_roadmap(self, request: RoadmapRequest, ai: CoachingAI) -> RoadmapProposal: ...
    def propose_block(self, request: BlockRequest, ai: CoachingAI) -> BlockProposal: ...
    def validate(self, proposal: BlockProposal, constraints: Constraints) -> ValidationReport: ...

class ReviewCapability(Protocol):
    def review(self, request: ReviewRequest, ai: CoachingAI) -> CoachingDecision: ...

class MetricsCapability(Protocol):
    def calculate(self, observations: ObservationBatch) -> MetricBatch: ...
```

Use separate optional capabilities for duties a discipline does not support; do not add meaningless stub methods. Pure calculations run without AI. `CoachingAI` exposes structured tasks, approved model, token/cost budget, deadline, bounded retries and mock implementation; it cannot write athlete records. Repository interfaces take authenticated owner scope and a unit of work, never a model-supplied user ID.

Every result carries contract/schema version, request ID, origin/module versions and typed status: ready, needs_information, unsupported or deferred as relevant. A programme proposal is distinct from a persisted/active programme. Discriminated decision types and errors are specified in [the data contracts](COACHING_DATA_CONTRACTS.md).

Registry registration is explicit/trusted configuration. Reject duplicate IDs and incompatible contract versions. A disabled module must reject new planning, while historical payload readers/renderers remain registered. An unavailable renderer returns an intelligible unsupported-version response while preserving stored data. No untrusted executable schemas or remote module discovery.

## Orchestration lifecycle

1. Authenticate, deduplicate the request and capture athlete/active-plan revisions.
2. Resolve typed goals and modules; run the existing no-evidence hold gate before any AI planning.
3. Ask only essential missing questions; record uncertainty, availability and relevant observation provenance. Resolve safety concerns before issuing prescriptions.
4. Establish independent workload/facility/time constraints, then request and validate a strategic roadmap. For ongoing goals use review gates, not invented deadlines.
5. Choose an active phase and a justified block horizon. Modules submit candidate sessions with time/recovery/priority requirements.
6. Coordinate finite days/minutes and competing demands; if infeasible, return explicit trade-offs or questions. Never concatenate full sport plans.
7. Validate typed prescriptions, specialist quality and integrated schedule, calculate totals, then independently review the actual proposal and roadmap. Repair only identified issues within the same independent constraints.
8. Publish only an accepted proposal under a transaction and compare-and-swap revision. Preserve history and dated activation. Progress messages reflect actual states; stale UI polls cannot publish or retry spending.
9. Log actuals through existing owned/revision-checked services. Subsequent reviews retain structure unless evidence or constraints justify changes; record decisions and phase revisions.

Initial migration retains synchronous generation and current progress endpoints. A durable job table/idempotency claim can be introduced when implementing the new lifecycle; a background queue is a later operational choice, not a prerequisite for sound interfaces.

## Module development and extension acceptance

To add a discipline, implement a manifest, declarative assessment schema, pure baseline/constraint functions, roadmap/block capability, specialist validator, metrics and review capability as supported. Register it in trusted configuration; reuse existing prescription types/renderers when suitable. Supply known/unknown baseline, facility, time, recovery, safety, review/hold and compatibility fixtures. New prescription semantics require their own versioned schema and renderer, not nullable fields added to every sport.

Before declaring the architecture extensible, implement a **test-only rowing module** exercising registration -> assessment -> roadmap -> scheduled block -> persistence -> API projection -> timed/distance logging -> review/adaptation. Then disable its generation and confirm its historical plan remains readable/loggable. Permitted changes: module files, fixture registration/config and a genuinely new renderer if required. Fail acceptance if core orchestration or existing specialist internals need rowing-specific changes. This test is specified now; it has not yet been implemented or passed.

## Integration and rollback strategy

First wrap current behaviour in a legacy adapter without changing prescriptions, using the retained baseline as a parity check. Introduce the registry/contract behind a default-off creation flag, leaving read/logging paths unchanged. Add roadmap storage and an API vertical slice before permitting flexible new horizons. Keep legacy active plans as legacy plans; attaching a roadmap later is an explicit revision, not a fabricated historical roadmap.

Rollback stops new generation/activation, retains all versions, and serves the last compatible active prescription. The previous application binary can only be restored after proving it can read new writes; otherwise use a forward-compatible maintenance release. Do not delete new rows or roll a database snapshot back over newly logged actuals. Migration rehearsal and compatibility evidence are required before enabling traffic.
