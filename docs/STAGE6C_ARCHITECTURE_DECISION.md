# ADR: Stage 6C isolated constraint-based prescription prototype

Authority: [owner brief](POCKETPT_STAGE_6C_INSTRUCTIONS.txt), preserving the [master specification](POCKETPT_MASTER_SPECIFICATION.txt) and quality-first strategy. **Offline investigation/prototype only. No production integration/dependency, paid API execution or activation.**

## Decision

Use the already-installed **SciPy 1.18.1 / NumPy 2.5.5**, through `scipy.optimize.milp` and HiGHS, for a bounded joint-selection experiment in `experiments/stage6c/`. No application module imports or registers it; no requirements file is changed. Retain the independent specialist's assessment, budget/anchors, catalogue policy, materialiser and full validator as authorities. A solver incumbent is never accepted or published: it must pass integer checks and full independent deterministic validation, and still awaits qualitative critique and explicit owner acceptance.

Python owns feasible construction; an eventual AI interface would provide validated strategy/phase objectives, suitability/preferences, calibration and explanations. The prototype's immutable prescription fingerprint prevents a returned annotation from silently changing counts, identities, timing, loads or roadmap. Textual contradictions still require independent review; a hash is not a semantic safety guarantee. An actual proposed prescription edit must trigger re-optimisation and validation. No new provider/model call is implemented.

## Alternatives and trade-offs

| Approach | Strengths | Limits / actual evidence |
|---|---|---|
| Standard-library bounded integer search | Transparent finite domains, exact arithmetic and exhaustive infeasibility proof when completed; minimal dependency footprint | Implemented as a tiny exact oracle in `bounded_search.py`, with independent MILP comparisons. Combinatorial growth makes it unsuitable as an unexamined full-profile fallback. A node limit returns unknown/exhausted, never infeasible. |
| Mixed-integer programming, SciPy/HiGHS | Joint selection/counts, sparse linear constraints, explicit solver status/gap, already available in this development environment | Implemented and measured. Floating LP arithmetic requires exact rounded-incumbent rechecks and separate programme validation. Weighted quality search frequently reaches a node/time limit without proof of optimality. Native wheels, memory and version compatibility need separate deployment investigation. |
| OR-Tools CP-SAT | Integer constraints, rich Boolean/scheduling representation, distinct optimal/feasible/infeasible/unknown statuses | Plausible next comparator; **not installed, downloaded or benchmarked** here. Would introduce another native dependency and an independently maintained formulation. No claim that it is faster/better for this workload. |

Official references checked 10 December: [SciPy MILP API](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html), [CP-SAT integer/status contracts](https://developers.google.com/optimization/cp/cp_solver), [OR-Tools distribution metadata](https://pypi.org/project/ortools/). They support API/capability statements, not PocketPT coaching quality. No timing or dependency-size number is invented for an uninstalled alternative.

Record installed distribution size separately from fresh-worker peak RSS. Native process memory includes Python/imports/HiGHS and validation, not just solver allocations. Current Windows/Python 3.14 measurements are not Linux/Render compatibility proof. No new production dependency should be adopted until wheel availability, startup/RSS/concurrency, licence/maintenance and operational limits are reviewed against the owner's deployment environment. The installed dependency makes this a low-impact investigation, not a deployment recommendation.

## Why this is not the earlier greedy allocator

The model chooses all day/exercise selections and integer working doses jointly, with coupled group ceilings, target/frequency constraints, timing, warmups, available roles and recovery terms. It does not select a fixed split then greedily fill muscle deficits. It does not maximise total volume or use a universal set count. Existing candidate examples define a bounded realistic rep/rest domain, not a new physiology rule. The initial broader two-option experiments and poor but validator-passing solutions are retained to expose search/quality trade-offs.

The first target-only experiment concentrated ten sets in single exercises despite passing validation. It was not declared good coaching. A weighted target-distance objective plus dose/daily concentration, redundancy and setup costs replaced that incomplete objective. This is experimental engineering regularisation, not a validated fatigue/stimulus formula. All intermediate results remain available; do not select only the most attractive programme.

## Deliberate bounds

The main experiment uses one explicit catalogue/phase rep-rest option per eligible exercise, free integer dose within the existing total-set contract, conservative warmup reservations and the existing **no-exception** validation branch. It uses the current validator-compatible candidate pool. This omits valid possibilities involving different reps/rest, warmup sharing, catalogue deduplication changes or specifically justified exceptions. **Infeasibility is only under that finite model**, not over every acceptable training prescription.

The code does not relax targets, consume the 20% duration allowance, invent tolerance evidence, revise anchors or manufacture exceptions to produce a solution. A calibration/recovery basis can flag exception review; no underdosed programme is automatically accepted. Changed constraints and complete review evidence belong to the existing adaptive specialist; missing actuals hold the routine without solver or model calls.

## Integration proposal — not implemented

1. Owner reviews prototype evidence, complete weeks and qualified coaching findings before selecting a solver/domain/objective policy.
2. Add a specialist strategy contract for phase/evidence criteria, preferences, exclusions and calibration. Validate semantics before optimisation; keep unknowns explicit.
3. Add an injected specialist-only prescription-construction port behind existing proposal flow, default off. Preserve registry, budget/anchors, repository, public API and histories. Do not add hypertrophy policy to `PlanningService`.
4. Use the solver output as immutable prescription data. A future AI call may explain it or request a traceable edit; a requested edit must be re-solved and independently validated, never patch numeric fields directly.
5. Keep existing independent deterministic checks and critique/acceptance gates. Define reviewed exception handling rather than silently changing the strict search domain. Preserve legacy reads and failed evidence.
6. Rehearse deployment/runtime and isolated application compatibility, then obtain a **new** mini-only scope/cap approval for any paid verification. No integration, migration, strength/endurance work, branch push or release is authorised by this ADR.
