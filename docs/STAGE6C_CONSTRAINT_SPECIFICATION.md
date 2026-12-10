# Stage 6C constraint and objective specification

Status: **isolated offline prototype**, versioned source in `experiments/stage6c/`. Existing production policies and validators are unchanged. This specification describes the actual bounded experiment, not physiological certification.

## Inputs, eligibility and outcomes

Use exact frozen profile inputs and the existing specialist assessment/constraints. Preserve dates, per-day availability/limits, equipment, exclusions, phase, measured history and persistent workload anchors. New synthetic adversarial cases are separately labelled, never substituted into the frozen baseline. Unresolved symptoms/essential facts stop before solving; unsupported/changed scope receives review rather than a guessed prescription.

`maintain_existing` means incomplete actuals hold the existing routine, no solver/provider. Other unchanged-current-programme review is routed to the existing lifecycle rather than regenerating a successful plan. Only initial or explicitly justified new-planning inputs reach the prototype. All outputs have `accepted: false`.

Outcomes are distinct: `feasible_found` (full deterministic validation passed, critique/acceptance pending); `infeasible_under_model` (solver established no solution in this model, or existing optimistic necessary bounds fail); `search_exhausted` (no feasible incumbent and no infeasibility proof); `exception_required` (strict model infeasible in a phase with an existing exception-review basis, **not** a validated exception or global proof that no other prescription exists); `essential_information_missing`; scope/lifecycle review outcomes; and `validation_failed` (retain the actual candidate and rejection). A valid incumbent after a solver limit is feasible, not optimal. Raw solver status/message/gap remain visible, including backend limit statuses not mapped cleanly by the SciPy wrapper.

## Joint variables and exact accounting

For each available day/canonical exercise, binary selection plus integer working sets determine the prescription jointly. Selection/count linking prevents work on an unselected exercise; at most one prescription option/key/day and ten exercise rows/day. The integer dose upper domain reserves enough room for warmup sets within the existing thirty-total-sets contract. There is no mandatory two/three/four-set prescription.

Credits use **integer tenths**: direct 10, supporting 5, absent 0. This preserves half-set credits and existing tenth-valued targets/anchors without round-off loss. Direct precedence is copied from canonical policy; a group is never credited twice within an exercise. Warmups have zero working credit. Each solver incumbent is rounded only within integrality tolerance, then **exactly** checked against every model row/bound; it still faces independent production validation.

Weekly group ceiling is unchanged. The strict lower coverage row is `actual + 0.5 >= target`, matching the existing independent material-shortfall rule, not a new universal physiological minimum. Priority groups require direct exposure on two days when at least two are available, one otherwise. Requested side/rear-delt direct exposure retains the current regional check. Other regional breadth is a soft preference, not invented extra group targets.

## Time, roles, preparation and recovery

Current eligibility/equipment/preference exclusions and key-specific valid roles remain controlling. The only permitted role is assigned directly when singleton; multiple-role exercises get an available contextual role after ordering. Movement pattern and contextual programme role remain separate; calf taxonomy is not changed to rehabilitate the rejected live draft.

Existing catalogue rep/rest examples define real working options (e.g. compound 6–10/120s and isolation 10–15/75s); calibration/recovery compound options use a manageable 8–12/RIR 3 alternative. These are explicitly uncalibrated prototype choices, not mandatory scientific ranges. Working loads remain null; no initial maximum or unsupported load progression is prescribed.

Every active session includes the existing five-minute general-preparation allowance and sixty-second transitions. Compound ramp-up reservation depends on technical demand, experience and exact-variant load uncertainty, with light five-rep rehearsal/rest. Unknown-load isolation work reserves a light rehearsal too; merely reporting tolerated weekly volume does not establish a known starting load. Construction reuses prior pattern preparation, or already-prepared primary muscles for isolation work, and never exceeds the reservation. Not every exercise receives an identical warmup count. Working rest and highest planned reps are accounted, never schema-minimum one-rep/zero-rest assumptions. This policy remains coarse: actual load-specific ramping, joint-specific preparation and measured individual timing need coach assessment. Earlier weaker reservation runs remain retained separately.

The model targets the **smallest requested session/day limit**, without spending the timing tolerance. Actual construction must remain within the reserved realistic time; final independent checks retain their original single 20% tolerance. No volume/load progression allowance is inferred from that tolerance. Session labels use actual day limits; weekly availability remains independently checked.

Existing lumbar/deadlift fatigue combinations are modelled in a no-exception search branch. Adjacent demanding lumbar days are excluded in that branch, and deadlift/squat/knee-flexion combinations retain the existing fatigue logic. That is not a new production ban: established-tolerance exceptions remain available only through the unchanged evidence/validation mechanism, outside this experiment's strict branch.

Local group exposure on adjacent days is represented by touch indicators, plus daily concentration penalties. Systemic/lumbar metadata adds contextual costs. These are **engineering heuristics**, not measured recovery time, stimulus, fatigue or injury probability. A binary touch term does not model dose-dependent recovery or prove that consecutive training is unsuitable. Report all such limitations rather than calling a low score professionally optimal.

## Objective and trade-offs

Mandatory constraints are enforced before any objective. The final experiment is **weighted**, not a claimed lexicographic optimum:

| Term | Weight |
|---|---:|
| Absolute deviation per tenth-equivalent set from weekly target | 1,000; double for priority groups |
| Adjacent local group exposure pair | 100 |
| Maximum daily group exposure, per tenth-equivalent set | 10 |
| Maximum exercise working dose | 100 per set |
| Exercise selection/setup | 100 |
| One-working-set occurrence | 200; legitimate single-set work is allowed |
| Extra same-pattern selection/day | 40 |
| High-lumbar / high-systemic occurrence | 20 / 8 |
| Missing available movement pattern / selected regional breadth | 20 / 15 |
| Idle available day | 15 |
| Reported preferred / familiar exercise | −10 / −3 |
| Canonical rank tie term | 0.0001 × stable rank |

These weights make target distance expensive while balancing competing practical features; they are not independently validated coaching priorities. There is no objective to maximise volume. Peak-dose terms penalise concentration without hardcoding a universal four-set limit. A one-set penalty discourages fragmented variety without forbidding legitimate small accessory doses. Pattern breadth is soft because not every possible pattern is necessary. Exact target distance zero proves that component's minimum, not optimality of the full quality objective. Numerical scores are never presented as biological measurements.

Candidates and model construction are canonically ordered. Single solver worker and fixed seed aid reproducibility; fixed node-budget tests distinguish order effects from wall-clock truncation. A time-limited run may return a different incumbent with different machine load/version. Do not claim cross-platform deterministic programmes from a same-machine comparison.

## AI/roadmap interface and independent validation

`roadmap.py` investigates structured horizon, evidence window, review opportunity and calibration criteria. Contradictory observation/review windows and unexplained maximal testing fail its prototype criteria checks. Text-pattern findings on historical prose request explanation; they do not solve general natural-language semantics. Offline example horizons are measurement scaffolding, not a new fixed programme duration or automatic transition policy. Actual future AI strategy criteria and explanations require separate integration and validation.

The immutable annotation contract includes full weeks, workload budget and roadmap. Only bounded explanation/calibration strings can be attached; identities/doses/timing edits require re-optimisation and full validation. Text could still be misleading and requires critique. All constructed programmes go through existing roadmap validation, `materialise` and the complete independent specialist validator. No monkeypatch, target reduction, automatic exception, fake qualitative approval or publication is allowed.

The future integration proposal and remaining policy questions are in the [architecture decision](STAGE6C_ARCHITECTURE_DECISION.md). The actual [verification report](STAGE6C_VERIFICATION.md) must report all candidates, failures, limits, runtime/memory and complete programme examples, not just favourable outputs.
