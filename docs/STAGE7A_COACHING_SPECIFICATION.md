# Stage7A — proposed hypertrophy coaching-quality specification

Version `stage7a-quality-draft1`. Investigation/specification only; **not installed
as shared policy, validator, prompt or acceptance logic**. Read the master
specification sections9,12,17–19,25–26,31,43 and47 alongside this document.
Luna Low remains provisional for development; no production model change or paid
request. Every programme remains subject to independent and qualified review.

## Authority and interpretation

Use [evidence labels and exact references](STAGE7A_EVIDENCE_REGISTER.md): E research,
C coaching preference,H engineering approximation,U unknown,I existing invariant.
Research describes distributions and uncertainty. It does not prescribe one
optimal week for an athlete from age/weight/experience labels. Principles below
state intended future coaching behaviour and the actual current code boundary.

| ID / topic | Proposed principle and evidence classification | Actual implementation, proposed application and unresolved decision |
| --- | --- | --- |
| H01 — experience | E/C/U: assess recent consistency, skill, tolerance, interruptions and observed performance, not merely years or self-label. R01,R02,R10. | `resistance_policy.make_budget/phase` uses experience defaults and simple baseline/report signals. Preserve those bounds during research; future assessment should distinguish an experienced returning athlete from a novice and an experienced physique specialist from a generic muscle-gain client. Exact dose multipliers are H. |
| H02 — objectives/priorities | C/I: preserve explicit goals and rank competing aims. A balanced goal needs an explained distribution; specialisation must not silently discard everything else. | `parse_focus`, V3 authoritative facts and budget priorities are independently owned. A model cannot invent priorities. Define the intended meaning of balanced bodybuilding with the owner/coach before imposing regional requirements. |
| H03 — regional development | E/C/U: inspect represented regions and movement functions, not only parent totals. R07,R09,R14,R16. | Shoulder/back budgets group regions; explicit regional checks only run on requested regions. Proposed contextual review should explain absent lateral/posterior coverage for physique-oriented clients without requiring isolation work for every beginner or equipment-limited client. No regional numeric minimum is adopted. |
| H04 — direct/indirect stimulus | E/H/U: retain separate direct, supporting and equivalent ledgers, with counting assumptions visible. R03,R15. | `credits/count_groups` uses1.0primary,0.5supporting, once per group; all are H approximations. They must not erase a region or establish a measured stimulus. Do not double-count shoulder totals plus subdivisions or relabel all row work as rear-delt direct sets. |
| H05 — exercise choice | E/C/I: choose eligible, tolerable, practical movements with explainable goal relevance; preserve successful/familiar variants where useful. R07,R08. | `available`, `candidates` and `reduce_candidates` determine choices before V3. Proposed catalogue/candidate review must preserve meaningful variants and stable IDs; no arbitrary rotation or universal deadlift ban. |
| H06 — complementary patterns | E/C/H: examine distinct actions, joint positions and ranges that serve the athlete. R07,R09,R16. | Existing hard/soft weekly pattern requirements are H, not a universal anatomy checklist. Assess whether extra rows/presses add useful exposure; same family can contain purposeful alternatives, while different names can be redundant. |
| H07 — sequencing | E/C/U: prioritise important outcomes while considering complexity, stabilisation, fatigue and logistics. R06. | Constructor sorts broad-priority direct credit, compound status, skill and canonical key. Proposed priority-specific ordering needs exceptions: lateral work first can be intentional; core first can also be deliberate. Alphabetical order is not coaching evidence. |
| H08 — fatigue | C/H/U: consider local effort, overlapping stabilisation and adjacent sessions using actual recovery/technique where available. | Existing systemic/lumbar labels, adjacency penalties and caps are H. Do not claim a scientific universal fatigue score or equate a set of each exercise. Review demand versus stimulus and available alternatives without declaring conventional deadlifts universally unsuitable. |
| H09 — exercise dosage | E/C/H: allocate recoverable useful working sets across the week and exercises; distinguish starting dose, target and ceiling. R01,R03. | Defaults, half-set tolerance, dose-envelope caps and weighted costs are H. Two sets can be appropriate; advanced experience alone does not earn more. Proposed redistribution should compare alternatives before adding volume and respect existing anchors/ceilings. |
| H10 — repetitions | E/C/H: use feasible rep brackets that fit exercise, effort, skill and response. R13. | Frozen standard domain offers one option/exercise: build compounds6–10, calibration/recovery8–12; others10–15. Those examples are not physiological bounds. Future bounded option review must account for timing/effort and avoid pretending V3 currently controls reps. |
| H11 — rest | E/C/H: permit enough recovery for intended performance and technique within real session capacity. R05. |75/120s are H defaults. A performance drop may warrant rest review before load/volume changes; not everyone needs longer. Extra rest consumes time and must be revalidated rather than silently borrowing the20% allowance. |
| H12 — effort/failure | E/C/H/U: sufficiently challenging work need not mean mandatory failure. Interpret RIR with measurement uncertainty. R04,R10. | RIR2build/RIR3calibration/recovery are H options. Do not infer actual effort from a prescribed target or completion tick. Unknown effort cannot earn progression, and calibrating effort does not require routine failure/max testing. |
| H13 — warmups | E/C/H: task-specific, graded preparation should reflect unfamiliarity, load and prior preparation. R11. | `warmup_reservation/construct` uses fixed ramp counts and reuse; five reps/RIR5/rest60 and75s timing per ramp are H. Preparation of one pattern does not prove readiness for every variant. Changes must preserve exact time/working-set accounting. |
| H14 — practical equipment | E/C/I/U: use known facilities and feasible setups, respecting preferences and available instructions. R08,R14. | Eligibility is a hard boundary; supported/machine defaults are not proof of superiority. Preserve bodyweight/band options where suitable, and do not infer a bench/anchor from a generic home label. Missing essential pulling access requires information. |
| H15 — individual recovery | C/H/I: distinguish missing data, a reported concern and measured deterioration; maintain, reduce or clarify according to evidence. R12 supports consensus framing only. | Recovery phase reduction/caps are H and existing safeguards remain. Do not add accessory work simply to satisfy a balanced benchmark during poor recovery or make up missed sessions as catch-up volume. |
| H16 — calibration and units | I/U: unknown loads remain unknown; exact exercise/setup and supported units are prerequisites for numeric reuse. | `external_load_supported`, observations and calibration guard assistance/bands/bodyweight. Proposed typed setup/unit work precedes progression for unsupported variants; no invented kg, demographic estimates or cross-variant transfer. |
| H17 — progression | I/C/H: repeat effective prescriptions; hold when comparable actuals, technique or recovery are insufficient. | Existing lifecycle can progress/reduce/substitute under evidence gates; its counts are H. Completion is not measured performance. Stage7A does not add automatic load/set increases, paid calls for missing logs or a new engine. |
| H18 — plateau/phase adaptation | C/H/U: investigate adherence, measurement, effort, rest, setup and recovery before interpreting stagnation as inadequate volume. | Existing `HypertrophyLifecycle.plateau/phase_ready` provide bounded rules, separate from live hybrid generation. The hybrid scaffold materialises1week in calibration/recovery and2in build. Future roadmap phases need response-based milestones; no automatic fourth-week deload or calendar-only transition. |

## Context-dependent coverage decisions

For each important goal/region, a future review should identify: what the client
actually wants; which available movements provide represented direct/supporting
work; the full weekly distribution; known tolerance and effort; and practical
constraints. It can then retain, clarify, redistribute/substitute or propose a
bounded adjustment. It must explain trade-offs and the point at which they will
be reassessed. No recommendation is executed in Stage7A.

- Beginner/general muscle gain: skill practice, manageable exposure and useful
  whole-body patterns may justify a simple programme with little direct arm work.
- Balanced intermediate bodybuilding: repeated absence of represented lateral/
  posterior work and direct arms deserves explicit whole-programme review,
  especially when time/equipment alternatives exist. It is not automatically a
  physiological deficit or hard validator failure.
- Experienced physique specialist: use reported priorities, history and observed
  response to justify regional detail. Do not copy novice simplicity or increase
  every target solely because experience says advanced.
- Restricted time/equipment/recovery: preserve constraints, acknowledge what cannot
  be established and consider goal/resource trade-offs. Do not silently redefine
  success or relax time/volume bounds to make a prescription pass.

## Decision process and reviewable evidence

1. Existing mandatory validation gates first; a favourable critique cannot waive
   them. Retain failures/unknowns with exact source and calculations.
2. Review complete weeks and roadmap. Distinguish planned work, completed work,
   actual performance and response. Warmups are not hypertrophy working sets.
3. Evaluate goal-specific dose/regions, selection, order, fatigue, preparation,
   practicality and progression with the six-class rubric. Do not sum a quality
   score and call it professional certification.
4. If improvement is justified, compare a small number of meaningful alternatives,
   prioritising reallocation/substitution before extra work. Recalculate all
   affected ledgers, timing and constraints. This is a future implementation step.
5. Retain uncertainty, alternatives and reviewer disagreement. A neutral AI choice
   can be acceptable; elaborate rationale without executable benefit is not proof
   of additional coaching quality. Qualified acceptance remains a separate gate.

## Explicit non-rules

No compulsory3/4sets per exercise; no universal10–20sets per region; no requirement
to fill session minutes, perform an isolation for every muscle, vary exercises
weekly, train every set to failure, privilege a machine/free-weight modality,
deload on a fixed calendar or progress from ticks. There is no new scientific
claim that the current heuristics or proposed preferences are individually optimal.

Review artifacts include all16live programmes/five manual controls and16new
predeclared synthetic contexts. Their outcomes test software/domain behaviour
and expose trade-offs; they do not validate this proposed standard professionally
or physiologically. No proposal changes current generation or acceptance.
