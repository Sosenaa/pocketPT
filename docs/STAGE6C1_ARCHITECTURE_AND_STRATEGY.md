# Stage 6C.1 architecture and proposed AI strategy seam

Status: implemented isolated offline prototype; **no integration approved**.

## Pipeline and ownership

```
Saved synthetic assessment + dated results + previous anchors
  → unchanged specialist readiness and constraints
  → experimental canonical focus and validated strategy
  → unchanged eligible catalogue + contextual rankings + reduced search pool
  → joint weekly purpose / identity / integer working-set model
  → explicitly chosen solver, bounded resource budget, exact row post-check
  → deterministic frozen Stage 6C materialisation (not legacy greedy allocator)
  → unchanged roadmap / block / workload / exception validators
  → separate regional and observable coaching findings
  → retained proposal, critique/qualified review/explicit acceptance pending
```

The new modules live only under `experiments/stage6c1`. The shared coaching core
has no hypertrophy heuristics added. Production imports, storage, APIs, history,
feature flags and requirements are unchanged. Old successful prescriptions are
not regenerated when existing lifecycle review is required. Missing actuals
hold without a solver or AI call; unresolved symptoms defer to assessment.

The frozen Stage 6C model and constructor are reused rather than copied and
diverged. New constraints and objective components are layered onto the finite
model; workload arithmetic and canonical role construction remain shared with
that retained experiment. The prototype remains intentionally coupled to the
frozen model's variable/row contract. Time/coverage row identities are asserted;
if the old representation changes, it fails rather than relaxing another row.
A production integration would replace this coupling with typed model contracts.

## Solver comparison

HiGHS uses the existing research SciPy environment. CP-SAT is an explicit
optional comparator in an ignored separate target, never a fallback. Both solve
the same reduced integer prescription domain; CP-SAT objective scaling preserves
.0001 tie coefficients. HiGHS uses time **and** MIP-node limits; CP-SAT branches
are not interchangeable with MIP nodes and only a time cap is used. Comparisons
are bounded observations on this machine, not general solver rankings.

No global optimum is required for an inspectable feasible proposal. Exact hard
post-check, unchanged independent validation and additional observable review
findings are separate layers; none replaces qualified coaching assessment.

Staged optimisation freezes an achieved first-stage coherence value, not a
proven optimal value. If stage two cannot produce an incumbent it retains the
valid stage-one candidate and reports both attempts. Non-minimised auxiliary
slack can inflate its later scalar objective; evaluate actual ledgers and full
programmes, not just that score. A hint is not an acceptance override.

## Proposed bounded strategy interface (implemented offline validation)

Example request, with no provider execution:

```json
{
  "version": 1,
  "session_structures": ["upper_lower", "priority_hybrid", "full_body"],
  "exercise_rankings": {"chest_supported_row": 2, "barbell_bench": 1},
  "calibration_guidance": "Confirm exact-variant technique and actual load before progression.",
  "phase_objective": "Prioritise reported muscle goals within retained workload anchors.",
  "exception_review_requests": ["time"],
  "single_exercise_justifications": {}
}
```

All keys are closed; unknown fields fail. Version is exactly 1. Structure choices
must be unique members of the five documented kinds. Rankings are integer −3…3
of **currently eligible** canonical identities. Guidance/objective strings are
bounded to 1,000 characters. Exception requests are from time/equipment/
calibration/recovery and are **requests only**. Single-exercise purposes require
an available day and a 30–300-character explicit justification. The prototype
validates its presence/shape, not the clinical truth of an AI explanation.

No sets, reps, loads, rests, budget, model, horizon, validator or acceptance field
can be supplied. Canonical focus is derived from the saved assessment and cannot
be overwritten. Explanatory calibration/phase text is retained, not executed as
numerical instructions. An exception request does not trigger automatic relaxation
in the normal path; a separately selected experiment constructs candidate-specific
requests which the unchanged validator may reject.

Future AI would rank/contextualise within this contract, using GPT-4o-mini only,
with explicitly approved spending, bounded prompts, schema validation, input
fingerprints, usage ledger and retained rejected outputs. It would not rewrite a
solved prescription. No live effectiveness, consistency, cost or quality result
is claimed for this proposed strategy seam.

## Proposed production integration, pending review

Keep an orchestration/provider-independent typed optimiser boundary returning a
proposal or explicit hold/clarification/unsolved/infeasible outcome. The hypertrophy
specialist owns focus interpretation, workload/coherence/ranking policy and
exception eligibility. Shared resistance infrastructure owns identity contracts,
dated evidence, scheduling primitives and ledger mechanics; other sports must not
inherit these hypertrophy assumptions.

Use isolated background processes with explicit per-job CPU/wall/memory limits,
bounded concurrency, idempotent input fingerprints, cancellation and separate
result validation. Persist only a reviewable proposal under existing ownership
and acceptance rules. Preserve anchors and dated history. Feature-gated disposable
app testing, qualified review, migration design and owner authorisation must
precede production integration. No production implementation occurs in Stage 6C.1.
