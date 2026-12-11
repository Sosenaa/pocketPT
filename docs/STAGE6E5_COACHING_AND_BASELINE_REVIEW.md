# Stage 6E.5 — programme quality, attribution and baseline review

11 December 2026. Observational engineering review, not qualified-coach approval.
All athletes are synthetic. No claim of physiological effectiveness or superior
training outcomes is supported. No new mandatory criterion was introduced.

## Matching and ownership

All four source athlete and domain hashes match the retained Stage6E.1 authored
manual baselines exactly; all eight workload budgets match. `comparisons.json`
retains full before/after workload, order and choices, with complete readable
baseline and live prescriptions in adjacent `baselines/` and `programmes/` folders.
The comparisons are against retained actual offline solves, not new paid baseline
calls. No baseline result was injected into a live construction.

Luna supplies session purposes, optional eligible exercise rankings, optional
movement-family preferences and explanations/review requests. Python establishes
the saved goal, focus interpretation, workload targets, eligibility, constraints,
exercise dose, effort/rest, working/warmup allocation, actual order, calibration,
provisional roadmap and validation. Soft preferences can influence exercise choice;
they do not require inclusion or override independent constraints.

Seven of eight responses populated exercise preferences; five populated movement
families. Only BALANCED r1 left both empty. LOWER and REGIONAL rationales explicitly
referenced their priorities; BEGINNER identified calibration and supported options.
The broad splits were coherent: Balanced/Regional upper-lower-upper-lower, Lower
lower-upper-lower-upper, Beginner three full-body days. These are useful strategic
differences, not proof of advanced individualised PT judgement from four sparse
synthetic profiles without actual performance/tolerance histories.

`named-model-effectiveness.json` compares canonical named variable bounds,
constraints and nonzero objective coefficients, without new optimisation:

| Slot | Bounds/constraints vs manual baseline | Objective vs baseline | Changed nonzero coefficient entries |
| --- | --- | --- | ---: |
| BALANCED r1 | Different day purposes | Same | 0 |
| BALANCED r2 | Different day purposes | Different preferences | 48 |
| LOWER r1 | Same | Different preferences | 128 |
| LOWER r2 | Same | Different preferences | 80 |
| REGIONAL r1 | Different day purposes | Same | 0 |
| REGIONAL r2 | Different day purposes | Same | 0 |
| BEGINNER r1 | Same | Different preferences | 132 |
| BEGINNER r2 | Same | Different preferences | 54 |

This establishes executable model differences, not causal superiority. REGIONAL's
rankings/family match the manual baseline; its changed construction cannot be
credited to new ranking intelligence. A separate matched upper-first Balanced
control has **identical compiled strategy and named mathematical model to BALANCED
r1**, yet different set distribution/raw prescription. The finite time-limited
solver can choose different feasible incumbents across processes. This is a
material attribution limitation: programme/hash variation is not automatically
AI value or a rationale effect. The pure-build control proof is retained separately.

## Direct and indirect regional workload

Complete per-muscle direct/supporting/equivalent/frequency tables are in every
programme and `coaching-observations.json`. Credits are bookkeeping approximations,
not experimentally measured stimulus. Regional zeros are interpreted only within
available catalogue metadata; missing posterior-delt credit does not prove zero
physical involvement during all pulling movements.

| Slot | Front delts direct/support | Side delts direct/support | Rear delts direct/support | Biceps direct/support | Triceps direct/support |
| --- | --- | --- | --- | --- | --- |
| BALANCED r1 | 2/8 | 0/2 | 0/0 | 0/11 | 2/8 |
| BALANCED r2 | 2/8 | 0/2 | 0/0 | 0/11 | 2/8 |
| LOWER r1 | 0/11 | 0/0 | 0/0 | 0/11 | 2/9 |
| LOWER r2 | 2/8 | 0/2 | 0/0 | 2/10 | 2/8 |
| REGIONAL r1 | 0/8 | 4/0 | 0/0 | 0/11 | 2/8 |
| REGIONAL r2 | 0/8 | 4/0 | 0/0 | 0/11 | 2/8 |
| BEGINNER r1 | 0/7 | 0/0 | 0/0 | 0/7 | 0/7 |
| BEGINNER r2 | 0/7 | 0/0 | 0/0 | 0/7 | 0/7 |

The Regional priority visibly produces four direct lateral-delt sets over two
days, first in each upper session. That differs appropriately from Balanced's zero
direct lateral work, but does not establish that four is the optimal dose. The
priority and its independent regional constraints already exist in Python.
Balanced's broad shoulder credits conceal unequal regional treatment; Low does
not remedy this simply by returning valid preferences. No automatic extra
exercise or mandatory direct-arm requirement was imposed during this pilot.

## Programme-by-programme observations

### BALANCED r1

55 working sets vs manual baseline 56. Chest 9 direct +2 supporting, back 11 direct,
quads 9 direct +2 supporting, hamstrings/glutes 10 direct each. No direct biceps,
side or rear delts. Monday places cable crunch before close-grip push-ups/pec deck;
Thursday includes both barbell bench and DB floor press. These may provide useful
variations but the generic rationale does not explain the overlap or priority
trade-off. Lower days combine hinge, unilateral knee/hip work, knee flexion and
calves; one conventional deadlift day has a different systemic/lumbar demand than
the supported upper choices. Calculated sessions 32.25–45 of 60 minutes. Empty
preference arrays leave identities and those trade-offs entirely to Python.

### BALANCED r2

56 sets, same main muscle totals as r1 except quads 10 direct. Six optional
preferences include two supported horizontal rows, leg press, leg curl, machine
press and machine lateral raise; five of these preferred identities appear, but
lateral raise does not. Monday includes both chest-supported and machine row,
while direct lats occur only Thursday (2 direct +9 supporting weekly) versus r1's
6 direct +5 supporting. This is meaningful regional variation hidden by identical
11-set broad back totals. Monday crunch precedes a final push-up; Thursday adds
cable fly after earlier pressing and crunch. Lower days use leg press twice and
one DB RDL exposure; supported work may reduce some stabilisation demand, but no
athlete tolerance evidence establishes the benefit. 31.5–45.25 of 60 minutes.

### LOWER r1

58 sets vs baseline 56; quads/hamstrings 12 direct each, glutes 10. The strategy
appropriately prioritises lower sessions Monday/Thursday with squat, extension,
flexion and hinge families. Both days repeat DB RDL, hack squat, leg extension
and lying curl, with different core work. This complementary pattern selection
avoids the baseline's two conventional-deadlift days, but repeated hinge plus squat
exposures still need actual recovery/technique evidence. Upper Tuesday has floor
press plus machine chest press; no direct shoulder or biceps work despite their
ranked options. Those choices fit the frozen numerical envelope without proving
balanced maintenance of every region. Lower sessions both calculate 47/60 minutes;
upper sessions 35 and 34.75. No volume was added to fill the spare time.

### LOWER r2

61 sets vs baseline 56 and r1 58, with the same 12 direct quad/hamstring targets.
The lower exercise sequence repeats exactly across both days. Upper-body choices
shift to barbell bench twice, one shoulder press, one barbell curl, cable fly,
one cable row and close-grip push-up. Direct biceps becomes 2 instead of r1's zero;
direct front delts becomes 2; direct lateral/posterior work remains zero. The
programme meets the same frozen priorities, but the extent of non-priority
variation deserves coach review rather than a claim of repeat equivalence.
Hinge precedes hack squat on priority days without a client-specific reason for
that ordering. 37.25–47 of 60 minutes.

### REGIONAL r1

59 sets vs baseline 57. Four direct cable lateral-raise sets across Monday and
Thursday are placed first, consistent with the side-delt priority. The stronger
machine lateral-raise preference was not selected; rankings remain soft. No
direct biceps or rear-delt work; triceps 2 direct +8 supporting. Monday combines
bench/fly; Tuesday puts crunch before leg extension/curl; Friday is a short
split-squat, calf-raise and sliding-curl session, with calves before hamstring curl.
These are practical ordering and distribution questions, not existing hard
failures. Only Tuesday has the DB RDL; Friday's different curl/setup needs usable
instruction/calibration. 31.5–48.5 of 60 minutes.

### REGIONAL r2

Exact same constructed raw programme, dose, order, regional coverage and durations
as r1; rationale differs. It independently completed its one real construction,
not a substituted baseline. The same strengths and concerns apply to this repeat.
Repeated coherence is encouraging but does not add independent physiological or
professional validation. Its optional preferences and mathematical model match
r1; the extra rationale/reasoning did not improve the prescription measurably.

### BEGINNER r1

34 sets vs baseline 35. Three full-body days with machine chest press and leg press
on each, lying curl on each, supported row once and assisted pull-up twice.
Seven direct chest/back, six direct quads/hamstrings/glutes, four calves/core.
Supported variants and repetition of skills are plausible calibration choices,
but the novice still needs setup/load/technique instruction and cannot be assumed
to estimate RIR accurately. No hinge selected despite the soft hinge preference;
no direct delts/arms, which calls for contextual review rather than treating an
intermediate's preferred accessory coverage as a universal novice requirement.
Crunch is placed before curl/calves on two days. 31.7–41.7 of 45 minutes.

### BEGINNER r2

34 sets with identical broad muscle totals but row twice/pull-up once, dead bug
instead of cable crunch, and different per-day distribution. Direct lats become
2 +5 supporting vs r1's 5 +2; upper-back distribution reverses accordingly.
Preference arrays favour supported/simple options and calibration, with no
movement-family list. Hip thrust/lateral raise preferences do not result in those
exercises being included. Some core precedes curl/calves; this should reflect
session priorities if retained for a real novice. 34.1–41.7 of 45 minutes.

## Dose, fatigue, calibration and roadmap across every output

Working compound targets are 6–10 reps, RIR2, 120-second rest for intermediates;
Beginner uses 8–12, RIR3, 120 seconds. Accessory/isolation targets use 10–15,
75 seconds with the applicable effort. Warmup rows and reuse plans are retained
explicitly in every complete prescription. These are existing deterministic
options; their consistency is not evidence of individually chosen rest/repetition
programming by Luna. Real performance may require different rest/effort management;
this pilot supplied no observed sets to establish that need.

Weekly role ledger (primary + secondary compounds / isolation / accessory):
Balanced r1 29/14/12, r2 29/15/12; Lower r1 30/16/12, r2 28/21/12;
Regional both 29/18/12; Beginner both 20/6/8. These are catalogue role totals,
not a perfect anatomical compound/isolation classification (for example a
close-grip push-up's assigned role); per-exercise patterns and muscles are retained
to allow a reviewer to challenge that classification rather than accepting labels.

Adjacent-day upper/lower alternation and rest gaps are coherent; unilateral leg
work and hinging can still create local/systemic fatigue not captured by broad
weekly counts. Candidate stability, skill, lumbar/systemic demand metadata and
complete order are exported, explicitly labelled engineering heuristics. No
measured recovery, fatigue response, equipment queue or gym timing was available.
Calculated spare minutes do not demonstrate insufficient stimulus or authorise
arbitrarily filling the session. Optimisation gaps are not quality ratings.

All loads remain null where unknown. Explicit calibration guidance avoids maximal
tests or transferring numbers between exercise variants. Assistance/bodyweight
load-unit limitations are retained and still require an appropriate logging
contract. The roadmap is a bounded two-week provisional evidence-review window;
its exit depends on review, not time/completion. It is not a mature individualised
long-term periodisation programme. Progression/hold/reduction explanations are
generic deterministic evidence rules, not eight live adaptive coaching reviews.
This pilot did not test longitudinal changes, actual training responses or mobile
application usability. Those gates remain outstanding.

## Repeat consistency and Medium recommendation

All pairs retain coherent broad structures and priority targets. Regional's raw
prescriptions match; Balanced/Lower/Beginner do not. Lower changes 58→61 sets,
direct arms/shoulders and upper identities; Balanced changes lat/upper-back
distribution; Beginner changes pull distribution/core while preserving broad dose.
Four pairs are too few to estimate a population reliability rate. A finite
time-limited solver is an additional source of variation, not just the model.

Recommend **review these Low programmes before approving Medium**. Medium might
offer a useful future matched strategy comparison, but stronger reasoning cannot
be presumed to change frozen Python-owned regional allocation, order or roadmap.
There is no demonstrated quality benefit from this pilot that justifies calling
Medium automatically. A future owner-approved scope should retain equivalent
profiles, full evidence and independent/qualified review. No new execution,
remediation or policy expansion is authorised by this recommendation.

Eight neutral packets provide full inputs, prescriptions, roadmap, warmups,
calibration and workload without model/repeat identifiers; the mapping is separate.
Their review fields remain null. The original twelve C2 neutral packets remain
unchanged and unassessed. Hypertrophy gate CLOSED; no professional certification
or comparative superiority is claimed.
