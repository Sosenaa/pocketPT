# Stage7C.5 — proposed product constraints and concise coaching brief

12 December 2026. **Future-policy review only.** No shared policy, prompt, catalogue,
validator, historical result or production behaviour is changed. The live benchmark
retained hard60min,53/56sets and every original numerical option.

## Classification and traceability

The ZIP's `stage7c5/proposed-policy/classifications.json` contains21 individually
identified requirements. Every record includes current source/validator, model-facing
communication, rejection behaviour, intended product purpose, proposed category,
required evidence/consent, consequences and future disposition. The offline source
is `scripts/stage7c5_future_policy.py:classifications`. Categories are:

| Category | Requirements | Proposed product treatment |
| --- | --- | --- |
| A mandatory | Screening/restrictions, identity, equipment/exclusions, explicit strict time, committed days, versioned workload ceiling/anchor, truthful loads/progression/units, correct accounting, execution/spend controls | Block acceptance or stop execution until legitimately updated authority; no model waiver |
| B preferences | Preferred time, preferred split/exercises, workload target/minimum, variety | Reviewed bounded deviations; negotiate material tradeoffs without overriding A |
| C contextual | Actual sequencing, regional/complementary coverage, fatigue distribution, accessory dosage/setup | Explain and review actual whole-week context; material concern remains unaccepted pending resolution |
| D experimental | Reference total cap, finite dose/role/option domain, restricted comparison catalogue, bounded text/output interface | Mandatory in the historical experiment; not automatically a permanent commercial rule |

Classification is attached to the **specific requirement**, not a whole field.
An exercise preference is B; its explicit exclusion is A. Regional emphasis is
contextually assessed, but a confirmed athlete objective cannot be silently ignored.
Rationale maximum length is an interface contract, not a biological threshold.
Routine dose envelopes contain contextual engineering assumptions but currently
fail early as a matched-domain rule; no band is weakened here. Workload ceilings
remain A under their current authority, while their exact numeric defaults still
need qualified review. Target minima are not universally biological safety minima:
this pilot nevertheless enforced every one, including calf/core5.5minimum.

Future target flexibility needs a versioned athlete-specific range, phase/baseline/
recovery evidence and documented tradeoff review. Lowering all targets or removing
calf/core requirements merely to pass these failed outputs is not justified.
An unresolved concern cannot be erased with favourable rationale or a quality score.

## Proposed duration policy v1

`stage7c5.proposed.duration.1` is an **unregistered offline example**, not a new app
policy. Distinguish preferred duration, strict maximum and unknown/ambiguous intent.
Preferred overrun requires explicit consent; target remains the selected duration.
Apply at most20% once and cap it by any smaller explicit session/day maximum. Unknown
consent does not invent availability. Explicit refusal/strict maximum cannot be
waived. Existing experimental `strategy.availability` already represents explicit
bounded flexibility, but the two historical profiles unequivocally specify hard60.
The proposed product consent workflow is new and requires separate review.

| Preferred60min, consent true | Proposed duration-only disposition |
| --- | --- |
| 55 or60 | Fully compliant |
| 60.5,65,70 or72 | Acceptable preference deviation |
| 73 | Material concern; revision required before activation |
| Strict60, actual60.5 | Mandatory rejection |
| Unknown consent, actual60.5 | Clarification required |

Exact Decimal seconds classify4320 at the consent boundary and4320.0001 beyond it;
3600.0001 exceeds strict60. An explicit50min cap still blocks55 even with a60min
preferred target. Nothing converts a mandatory failure into an acceptable deviation.
These classifications concern duration only and never accept a complete programme.

Twenty percent adds3min at15,6at30,12at60 and24at120. That is not automatically
equally sensible across appointments. Short sessions are sensitive to fixed setup;
long sessions may create an unacceptable24min extra commitment. Keep this a reviewed
initial ceiling, let the user choose a smaller absolute cap and gather actual timing
before considering a different band. Do not routinely target the full tolerance.

Timing must disclose mechanical warmup, working execution, rest, transitions, setup
and unilateral handling. The current formula is reps_max×3sec with set rest,300sec
base and60sec between exercises, plus order-derived ramps. It does not fully model
gym queues, load changes or side-specific execution; do not double unilateral time
without knowing how a target is encoded. Review supported variants and observed
actual duration before changing timing policy. Estimates are not completion guarantees.

Future independent outcomes: fully compliant; acceptable preference deviation;
material coaching concern; mandatory rejection; clarification required; human review
required. Precedence: integrity/safety/mandatory failures block; essential unknowns
need clarification; unresolved material concerns need review; only reviewed bounded
preference deviations can be acceptable. Human review/explicit acceptance remain
separate. AI and tool must receive exactly the same versioned boundaries before
generation. No favourable preference status overrides a stricter finding.

## Measured prompt opportunities — no frozen request changed

`prompt-size-analysis.json` measures canonical UTF-8 bytes/rows, **not billable tokens**.
Balanced/Lower initial requests are79107/81753bytes. Authoritative sections occupy
39455/39499bytes; original supplemental diagnostics15361/17377; original proposals
6558/7200; strict tool definitions8192each. Sections do not sum to request size
because nested JSON strings are escaped in the outer request.

Each authority includes42eligible exercises and42numerical option rows, but only
**two unique complete tuples**. Both tool schemas repeat an identical1438byte
exercise-item shape across four day schemas. This identifies real duplication,
not permission to remove anatomy, roles, options, exclusions or numeric limits.
Repeated supplement/shared workload diagnostics should be grouped by affected
requirement while preserving source IDs, exact actual/bound and all raw findings.

Proposed future brief, in this order:

1. **Client and current roadmap:** objective, phase, commitments, priorities,
   equipment, baseline/unknowns, screening, recovery and practical preferences.
2. **Mandatory boundaries:** identity, exclusions, hard availability, workload
   ceilings, required minima for this reviewed scope, option/dose domain and unknown
   load rules. Keep every mandatory rule available, not just detectable afterwards.
3. **Negotiable preferences:** duration mode/consent and any separately reviewed
   flexibility, preferred split/exercises; distinguish exclusions explicitly.
4. **Coaching considerations:** regional/direct/supporting stimulus, complementary
   movements, useful exercise dosage, actual order, fatigue, practical execution.
5. **Complete catalogue:** canonical IDs and semantic metadata. Intern repeated
   numerical tuples into one explicit option table with per-exercise permitted IDs;
   never let the model combine unrelated tuple components. Review shared schema
   definitions separately for API support and exact domain equivalence.
6. **Task/tool/output:** construct a full week; check it; revise your own allocation
   from factual gaps; return complete final choices. Essential unknown athlete facts
   justify clarification; asking the user to allocate sets is not a coaching repair.

Keep technical lineage hashes/source versions/ledger internals in the operator
envelope where AI does not need them, retaining required output identity tokens.
Do not supply the A solution, remove authoritative exercise data, hide minima or
silently change the frozen requests. Measure equivalent-rule coverage, byte/token
size, semantic comprehension and coaching results in any separately approved future
experiment. No paid prompt test or benefit claim is made here.
