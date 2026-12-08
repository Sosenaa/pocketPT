# Roadmap-first planning and specialist coaching policy

Proposed design, 8 December 2026, grounded in the [master specification](POCKETPT_MASTER_SPECIFICATION.txt). Numeric rules in the existing engine and examples in the specification are not automatically promoted to validated specialist policy. This audit adds no exercise/medical recommendations or newly verified research claims.

## Efficient assessment and feasibility

Keep shared questions brief: objective, recent training, actual availability by day, facilities, preferences and reported constraints. Preserve existing onboarding and offer progressive detail rather than a long questionnaire. If the client has no special focus, do not force them through competition questions. Distinguish new/unfamiliar discipline ability from general training experience.

Each trusted module declares a versioned schema with relevant required fields, units, optional fields, conditions and why an answer is needed. Ask only essential unresolved questions. Unknown lifting loads, pace, power or optional focus need not block a feasible effort-based calibration; reported safety/access problems may require clarification or deferral. Demographics do not establish ability or tolerance.

Represent goals explicitly with priorities and measurable parameters. An ongoing goal needs rolling review milestones, not an invented deadline. An event goal needs its date, demands and an appropriate recent baseline. Feasibility output records supported, uncertain or currently infeasible, with assumptions and alternatives. It cannot promise readiness, invent cutoffs or convert free time into current fitness.

## Strategic roadmap before detailed training

The roadmap captures baseline/evidence, goals, feasible trajectory, phase purposes, provisional horizons, milestone measures and decision gates. Validate it independently before requesting detailed prescriptions. Generate only the active appropriate block, with an explicitly justified horizon; future phases remain provisional rather than six months of daily exercises.

A phase has entry/exit criteria, not only start/end dates. For events, include relevant preparation, taper/event/recovery when supported. For ongoing hypertrophy or general fitness, use a rolling strategic horizon and reassessment triggers. Never require identical phases across disciplines, a universal four-week block or a calendar-driven fourth-week deload.

Routine checks preserve exercises, split and order if they are working. Complete evidence permits consideration of progression, not automatic progression. Missing actuals alone keep the prescription unchanged with no AI. A new constraint/report can trigger a scoped substitution, reduction or strategic review; safety concerns receive attention regardless of log completeness. Do not compensate for missed sessions with a sudden catch-up workload.

Preserve the purpose of current baseline/anchor workload protections while replacing the arbitrary 28-day coupling with an explicit workload-envelope revision and evidence window. A new block or changed calendar must not reset tolerance to generic defaults or repeatedly compound a permitted increment. The owner's temporary 20% **timing** allowance is separate: apply once to the smallest applicable session/day limit; target requested minutes, not the allowance.

## Specialist responsibilities

| Module | Baseline and prescription emphasis | Quality review must examine |
|---|---|---|
| Hypertrophy | Existing routine/tolerance, muscle priorities, direct and supporting work, comparable performance, practical effort and exercise preference. AI proposes role-specific dose and complementary choices within independent constraints. | Direct/regional as well as grouped coverage, useful set distribution, fatigue/redundancy, goal priority, recovery and time. Two-set work may be appropriate; neither universal set counts nor a universal optimum. |
| General strength | Goal lifts and technical familiarity, recent same-lift results and supported load references. | Specific practice, appropriate rep/rest/intensity intent, recoverable assistance, clear progression/hold/reduce and no fabricated 1RM/load. |
| Powerlifting | Distinct competition goal, relevant lift baselines, event/rule context, available gear and familiarity. | Lift-specific exposures and phases, heavy/light intent, competition specificity and recovery. Conventional deadlift can be appropriate; bodybuilding set targets do not define a strength peak. |
| Distance running | Actual recent duration/distance/frequency, long-run tolerance, relevant results, terrain/event/facilities. | Coherent easy/hard/long exposures, warmup/recovery/cooldown totals, baseline-to-goal feasibility and conditional adaptation. No invented pace or universal mileage-growth rule. |
| Sprinting | Target event, recent timed/high-speed exposure, technique/facilities and reported limitations. | Acceleration/max-speed/speed-endurance intent and recovery according to readiness; separate from distance-running mileage logic. Not currently a distinct implemented module. |
| Cycling | Recent riding, longest effort, event terrain and optional measured power/HR. | Appropriate duration/intensity distribution, supported zones or understandable effort alternatives, cumulative workload and taper if relevant. |
| Swimming / triathlon | Proficiency and safe facilities; separate swim/bike/run baselines for triathlon. | Safe access, technique/endurance prescriptions, transitions where useful and integrated resources rather than three concatenated plans. |
| General fitness / hybrid | Sustainable activity, preferences, available resources and ranked goals. | Balanced feasible demand and adherence; preserve maintenance goals without duplicating all workloads. |

Module separation does not require duplicate low-level arithmetic. Share resistance set primitives between hypertrophy/strength/powerlifting and interval units between endurance modules. Keep the programming/validation rationale discipline-owned. Existing running/cycling/swimming/triathlon adapters must continue working while each is migrated.

## Immediate hypertrophy correction design

1. Extend canonical catalogue entries without changing their keys: exercise role, goal suitability, stability/skill, relevant fatigue demands, region coverage, complementary alternatives and goal-specific prescription preferences. Store explicit heuristic provenance/limitations and seek specialist review; do not pretend these are precise measured fatigue units.
2. Replace static first-four truncation with explainable goal/context ranking that preserves relevant options. Equipment/safety constraints remain hard; a preference is not a ban. Include appropriate machine/incline/hack/split choices when available. Keep variant-specific measured loads separate.
3. Let the structured proposal express split/selection and role-specific sets, reps, rest and effort inside independent workload, timing and safety constraints. Python recomputes totals from canonical data and rejects invalid changes. Do not let the proposal choose its own ceiling or justify any dose merely with generated text.
4. Keep grouped accounting for overlap caps and regional/direct ledgers for coverage review. Use an explicit accounting convention and do not add overall shoulder totals to full side/rear targets as cumulative obligations. Treat fractional supporting credits as modelling conventions.
5. Consider same-session squat/hinge demands and adjacent-day loading before adding sets. Compare reallocation/substitution as well as volume increases. Avoid a universal ban on conventional deadlift or a blanket increase from two to three/four sets.
6. Give material shortfalls structured exception records: affected goal/muscle, proposed versus reference dose, constraint, evidence/uncertainty, alternatives considered and review trigger. Generic boilerplate is insufficient; conservative time/recovery/calibration exceptions remain possible.
7. Review the actual roadmap/current week and calculated direct/regional/group ledgers. Repair the specific defect within the same independent constraints and preserve accepted parts. Do not loosen guardrails to make an output pass.

No new numeric volume ranges, fatigue weights, intensity zones or prescription defaults are accepted by this document. Refresh/verify the existing evidence sources, assess applicability, and obtain qualified discipline-specific review before adopting changed policy. Source URLs in the master specification and `training_evidence.json` are a starting index, not fresh verification in this audit.

## Shared scheduling and recovery

Each module submits goal priority, candidate sessions, duration ranges, required facilities, hard constraints, local demand labels and recovery preferences. The shared scheduler allocates finite per-day capacity and resolves collisions across adjacent days/weeks. It returns an integrated schedule plus explainable conflicts, not a scientifically unsupported universal fatigue score.

Initial implementation may use a deterministic feasible search over a small bounded proposal set; do not add an optimisation framework before demonstrating a need. Hard constraints include availability/facilities and validated safety limits. Soft trade-offs include preferred days, interference/recovery heuristics and maintenance exposure. Revalidate total work after every coordination change. If primary/secondary demands cannot fit, ask for prioritisation, revise scope or timeline; never quietly exceed capacity.

## Athlete intelligence and nutrition interface

Start with descriptive observations and comparable metrics. Store evidence windows, units, provenance, uncertainty, invalidation and decision history as defined in [data contracts](COACHING_DATA_CONTRACTS.md). A few improving lifts do not prove hypertrophy or causation. Unknown data stays unknown and stale hypotheses must be revised.

Expose only relevant current/upcoming training demand to nutrition: goal/phase, session types/times, supported workload signals, stated recovery/weight objectives and provenance. Nutrition returns relevant observed intake/weight/recovery information through an application interface. Do not infer expenditure from set count or automatically alter calories because a phase/date changed. Preserve ingredient logging, macro mode, barcode, generated meals and shopping behaviour.

Wearables, individual experiments, voice coaching, live set adjustments, scenario simulation and a professional-coach platform remain future capabilities. They must reuse the same validated services and explicit acceptance boundaries, not directly mutate plans from conversational text.
