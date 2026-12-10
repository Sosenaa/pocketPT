# Stage 6C.1 experimental coaching and objective specification

This defines implemented **offline heuristics**, not a clinical model, validated
fatigue score, evidence-based universal split, or prescription recommendation.
All numeric values are inspectable engineering trade-offs needing independent
coach review and sensitivity evidence. Shared production semantics are unchanged.

## Mandatory independent constraints

Frozen Stage 6C exact tenth-credit coverage, unchanged half-set material-shortfall
rule, workload ceilings, direct priority frequency, canonical identities,
eligibility, role validity, rest/effort options, time and preparation constraints,
lumbar/recovery safeguards and unknown-load preservation remain. Every incumbent
is checked against exact integer rows, then the unchanged specialist roadmap,
materialisation and block validators. `accepted` is always false.

## Contextual suitability

Eligibility is decided upstream. Suitability can rank but never re-enable an
excluded or unsafe variant. Costs and reasons are retained for **every** eligible
variant:

| Context | Cost | Rationale/limitation |
|---|---:|---|
| Intermediate/advanced, full gym, unweighted major squat/press/pull | +8 | Easier tracked external loading alternatives; not a universal bodyweight ban |
| Same, band variant | +6 | Repeatable resistance calibration; bands remain eligible |
| Beginner, unfamiliar higher skill | +4 | Calibration/technical coaching demand; not inferred inability |
| Beginner, supported setup | −1 | May simplify calibration; no equipment superiority claim |
| Recovery/calibration, higher systemic demand | +4 | Prefer manageable alternatives, not a measured fatigue effect |
| Exact-variant familiarity in actual results | −5 | No transfer of starting strength across variants |
| Explicit preferred identity | −12 | Athlete preference can outweigh generic ranking |
| Direct primary metadata matches requested region | −3 | Metadata match, not measured stimulus |

Stability, skill, lumbar/systemic demand and practical equipment come from the
existing categorical catalogue. Readiness and limitations stay authoritative;
this ranker is **not** a clinical suitability assessment. Home/bodyweight/band
contexts do not incur the full-gym penalty. Unknown loads remain null; exact
variant actuals are required by existing load rules.

Candidate reduction retains pattern × primary/support coverage × role classes,
two top-ranked entries per class, stability/skill/systemic representatives and
all preferred/familiar variants. Reduction changes the search domain, not
eligibility. Both complete eligible and modelled sets are saved. Production's
upstream candidate deduplication is not rewritten here.

## Joint session purpose and complementary coverage

One weekly template is chosen jointly with exercises and work: full body,
alternating upper/lower in either orientation, push/pull/legs, full/upper/lower
hybrid or restricted-time full body. No frequency selects a compulsory split.
Rest days remain permitted. Identical full-body/restricted-time signatures are
retained as explicit strategy alternatives, not different physiological designs.

Active full sessions need upper and lower work; upper needs push and pull;
lower/push/pull needs its stated non-core family. Core may accompany any purpose
but cannot fulfil it alone. Normally an active day has at least two exercises;
an explicit bounded strategy justification may allow a single-exercise purpose.
There is no minimum duration and no attempt to fill every available minute.

Soft contextual preferences include horizontal and vertical pulling and pressing
in a full gym; a hinge and knee flexion for non-beginners or hamstring focus;
squatting for quad focus when eligible. They are **not** hard universal movement
requirements. Ordering retains the existing deterministic priority/compound/
technical sequence. Actual adjacent group overlap is penalised, not declared a
biological recovery threshold. Explicit count/dose review flags supplement the
unchanged independent validator.

## Exact objective weights

Frozen baseline: deviation **1,000/tenth**, priority ×2; adjacent local 100,
daily peak 10, higher lumbar 20, systemic 8, exercise change 100, repeated pattern
40, one-working-set exercise 200, missing pattern 20, missing region 15, unused
day 15, preferred −10, familiar −3, maximum exercise dose 100, identity tie .0001.

Refinement components (full vectors retained per complete model through source):

| Component | Exact coefficients |
|---|---|
| Coherence | global maximum exercise dose ×200; repeated pattern ×80; one-working-set exercise ×200; selected exercise ×30; active day −30; each row beyond six/day ×500; each missing contextual complement ×5,000 |
| Suitability | selected ×50×max(0,rank+3); working sets ×10×max(0,rank+3); direct non-requested region of the same requested parent +50/set |
| Target distance | deviation variable in tenths ×10, existing priority multiplier ×2 |
| Recovery/practicality | daily group peak ×10; adjacent local overlap ×100; selected higher-lumbar variant ×30; selected higher-systemic variant +50 |
| Stable tie | selected variable's canonical model index plus one ×.0001 |

Validated strategy rankings −3…3 are subtracted from contextual rank. Weighted
uses each component once; rank-heavy doubles suitability; coherence-heavy doubles
coherence. Staged uses half the resource budget to minimise coherence, freezes
the achieved incumbent's coherence as an upper bound, then uses half for the full
weighted objective. This is **bounded staged**, not proven lexicographic optimum.
CP-SAT receives the previous incumbent as a hint; public SciPy MILP cannot.

CP-SAT scales objective coefficients by 10,000 and requires integral hard rows.
HiGHS solves the same integer domain using a floating LP backend and exact
post-check. Objective magnitudes/gaps from different formulations cannot be
compared as common coaching-quality scores.

## Regional overlay

Supported canonical regions: front/side/rear delts, lats, upper back. Requested
direct work must exist and exceed each unrequested sibling region's **direct**
count by at least one set. Shared supporting credits and parent targets remain
unchanged. This is explicitly proposed experimental semantics, not accepted
evidence of sufficient regional volume; mixed-goal priorities need review.

## Observable quality telemetry

Callback preferred-quality timing means only: at most eight exercises/day, no
unexplained singleton, no >6-set exercise dose, no rank ≥6 selected, and no
missing modelled contextual complement. It is **not** independent validation or
qualified assessment. Final reports additionally check regional emphasis,
loadability and missing complements. Retain flags even when all hard checks pass.

No arbitrary objective score is a professional acceptance gate.
