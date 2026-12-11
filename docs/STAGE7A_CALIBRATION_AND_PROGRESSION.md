# Stage7A — practical calibration and progression proposals

Investigation only. Existing lifecycle code is present; Stage7Adoes not create
another progression engine or claim these initial live pilots tested adaptation.
`hypertrophy_lifecycle.py`, `resistance/observations.py` and
`resistance/prescriptions.py` remain unchanged.

## Practical boundaries

| Limitation | Existing behaviour | Prioritised proposal and evidence boundary |
| --- | --- | --- |
| Assisted exercise | `external_load_supported` rejects automated generic-kg reuse for assisted pull-up | Record assistance direction/setting, machine identity, bodyweight contribution as appropriate; less assistance differs from more external load. Do not reverse signs implicitly. |
| Band work | No generic external-kg inference | Record band identity, anchor/setup/stretch convention; repeat comparable setup before assessing progression. No invented tension conversion. |
| Bodyweight | No automatic kg calibration | Record variant, leverage, ROM and supported added load separately; body mass alone is not working external load. |
| Unilateral work | Identity exists, side-counting semantics remain coarse | Clarify per-side sets/reps/load/completion without doubling historical credits or combining incomparable sides. |
| Unknown working load | Null maintained; controlled manageable calibration guidance | Provide practical setup/technique/effort cues and suitable stopping/clarification handling. Never infer from age/weight or another exercise. |
| RIR estimation | Prescribed reserve is not measured reserve | R10supports explicit uncertainty; do not assume experience guarantees accuracy or require routine failure tests. Retain technique/recovery feedback. |
| Actual-result interpretation | Typed comparable exposures, exact identity and effort/recovery gates | Preserve source observations and unknowns; unsupported units/setup changes invalidate numeric comparisons without deleting history. |

Mechanical unit requirements are contract needs, not physiological outcome claims.
No kg examples are prescribed for an actual athlete in these proposals.

## Existing lifecycle versus the hybrid roadmap scaffold

`HypertrophyLifecycle.review` already holds when results/reports are insufficient,
handles changed constraints, recovery concerns, explicit interruptions, plateau
review, demonstrated tolerance and phase decisions. Its2progress exposures,
3plateau exposures,3tolerance weeks and21-day reported-break threshold are
engineering gates, not universal laws. Preserve comparable actuals, technique,
recovery, ceilings/anchors, version history and bounded change explanations.

The hybrid initial constructor uses a separate provisional evidence-review
roadmap. **Actual materialisation is one week for calibration/recovery and two
weeks for build**, with one unchanged prescription week repeated where applicable.
The four live Beginner programmes each contain one week; the12intermediate live
programmes contain two. Earlier shorthand “two-week scaffold” must not be read as
all16having two weeks. Historical reports/artifacts are preserved unchanged; this
audit records the precise distinction and the path needing future continuity.

There is no evidence here of completed long-term development phases, qualified
review, real tolerance learning or physical hypertrophy. Initial generated
programme validity does not establish those capabilities in application use.

## Proposed staged continuity work, not implemented

1. Establish usable variant/setup/unit logs and uncertainty first. Distinguish
   prescribed targets, completion, actual sets/effort and recovery observations.
2. Map the hybrid roadmap/current block onto the existing lifecycle/history
   contracts in an isolated journey; verify identifiers and stored evidence
   remain compatible. Reuse existing code rather than build a second engine.
3. For comparable successful actuals, consider a justified small rep/load or
   workload change while retaining exercises. Missing data alone means hold,
   with no AI request or automatic progression. Reported problems still deserve
   assessment even when logs are incomplete.
4. For a plateau, examine adherence, measurement/variant comparability, effort,
   rest, technique and recovery before adding sets. Deteriorating recovery can
   call for reduction/clarification rather than more stimulus.
5. Revise workload anchors only from supported demonstrated tolerance under the
   existing safeguards. A user tick or free-text claim is not an earned increase.
6. Make future phase purpose, milestones, exit evidence and reassessment explicit.
   A review date is an opportunity, not automatic progression/completion. R12is
   coach consensus, not evidence for mandatory fourth-week deloads. Preserve
   incomplete-data holds and stable successful prescriptions through transitions.

Dependencies are F(unit/logging), qualified coaching decisions and a separately
approved G(application/lifecycle continuity)scope in the Stage7Bproposal. No new
longitudinal engine, migration, production flag or real-user test was introduced.
Q16demonstrated the current missing-actuals guard returning an existing-plan hold
before any authored strategy/solve; other cases are initial-programme reviews,
not simulated physiological responses or a new24-week lifecycle validation.
