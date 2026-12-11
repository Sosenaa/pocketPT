# Stage 6D — what strategy fields actually do

These are controlled source/model comparisons, not live-model effectiveness or
physiological evidence. Exact inputs/results are retained with the offline matrix.

| Field | Implemented effect | Evidence / limit |
| --- | --- | --- |
| Saved athlete priorities and constraints | Independent workload budget and canonical regional focus | Derived before the provider; cannot be replaced by a strategy label |
| `session_purposes` | Hard day-purpose and composition restrictions | Same H06 input, controlled upper/lower change alters model rows/variables |
| `exercise_rankings` | Bounded suitability/objective preference | Same H06 input, one rank changes objective |
| `preferred_families` | Bounded preference offset | Same H06 input, one family changes objective; not a hard movement requirement |
| `single_sessions` | Evidence-gated identity and calibration-only structure | Existing C2 evidence contract; not a prose waiver for a singleton workout |
| `weekly_intent` | Context validation and explanation | Matched valid label changes leave the numerical model identical |
| `priority_muscles` | Validated labels/explanation | Omitting the strategy list does not remove saved priorities; contradictory additions rejected |
| `maintenance_muscles` | Validated metadata | Does not reduce independent workload targets |
| `calibration_requirements` | Recording guidance | Does not independently change kg prescriptions or calibration eligibility |
| `phase_objective` | Phase-matched validation and explanation | Does not choose or advance a phase |
| `exception_review_requests` | Review metadata | Does not execute or approve a time/equipment exception |
| `recovery` | Fixed `preserve_assessed` guard | Not an adjustable model opinion on recovery |
| `version`, `objective` | Contract/scope guards | No numerical personalisation |

`field_effects.py` compares every model name, lower/upper variable limit, row,
constraint bound and objective coefficient; it does not infer causality from a
different output hash. Five accepted metadata variants produce identical models;
three direct fields produce actual model changes. Phase/version/recovery guards
are not free optimisation controls. No accepted field is silently described as
implemented numerical personalisation when it is only retained metadata.

`field_solve.py` independently constructs complete BALANCED prescriptions for the
baseline and one-field rank, family and purpose changes. All use the same athlete
input hash. Raw prescriptions and final dispositions are retained, including any
unsuccessful outcomes. A changed prescription is not proof of improved quality;
a bounded search may return different incumbents even where quality is similar.
The exact model comparison is the primary field-effect evidence.

All four solved BALANCED comparisons returned unaccepted candidates awaiting
qualitative review, with distinct raw prescription hashes. A separate matched
saved-assessment control changes only H06 `specific_focus` from `Legs` to
`Balanced`: canonical focus, independently derived workload budget and exact
construction model all change. The complete paired inputs/budgets are retained
in `saved-focus-effects.json`. This demonstrates the saved-assessment pathway;
it does not imply that changing only a strategy priority label changes targets.

The strategy prompt now explicitly provides canonical focus and warns that intent,
maintenance, phase and calibration labels do not directly alter the optimiser.
There is no hidden translation that turns a model's arbitrary priority declaration
into a new independent workload budget.
