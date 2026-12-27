# PocketPT initial generation: one actual Luna Low programme

**Result:** Technical generation **PASS**; individual programme suitability **not established**. One owner-approved, paid `gpt-6-luna` Low run used the existing generator and an isolated synthetic SQLite store. It produced a valid candidate, then a separately owner-approved **synthetic** review and acceptance persisted plan 1. This receipt is not qualified human coaching review or authority for real-world use.

## Scope and trace

- Athlete: synthetic 32-year-old intermediate, hypertrophy, full gym, Monday/Tuesday/Thursday/Friday, preferred 60 minutes per session. No measured working loads, recovery trend, exercise preferences, limitations or specific muscle priority. Readiness self-report recorded no concerns. Initial date: 21 December 2026.
- Approved ceiling: **USD 1.794375** reserved across at most three requests. Exactly three Responses requests completed; conservative accounted cost **USD 0.007896900** (usage-rate estimate USD 0.007179000, not an invoice). The grant is consumed. No further provider calls occurred during review or acceptance. Pricing basis: [OpenAI model rates](https://developers.openai.com/api/docs/models/gpt-6-luna).
- Exact complete input and raw response for each call: [roadmap request](.training-evaluation/back_to_basics_20261220/01-roadmap-request_json.json) / [response](.training-evaluation/back_to_basics_20261220/01-roadmap-response_json.json); [draft request](.training-evaluation/back_to_basics_20261220/02-draft-request_json.json) / [response](.training-evaluation/back_to_basics_20261220/02-draft-response_json.json); [final request](.training-evaluation/back_to_basics_20261220/03-final-request_json.json) / [response](.training-evaluation/back_to_basics_20261220/03-final-response_json.json). Each phase also has a sibling `*-usage_json.json` file. [Prepared input and source identifiers](.training-evaluation/back_to_basics_20261220/prepared.json), [run/accounting record](.training-evaluation/back_to_basics_20261220/run-summary.json).
- [Draft diagnostic](.training-evaluation/back_to_basics_20261220/draft-diagnostic.json), [final candidate](.training-evaluation/back_to_basics_20261220/final-candidate.json), [independent validation](.training-evaluation/back_to_basics_20261220/final-validation.json), [persisted workout export](.training-evaluation/back_to_basics_20261220/accepted-plan.json), [persistence verification](.training-evaluation/back_to_basics_20261220/persisted-verification.json), [synthetic acceptance receipt](.training-evaluation/back_to_basics_20261220/synthetic-acceptance.json). The database is `.training-evaluation/back_to_basics_20261220/.private-alpha/intermediate/alpha.sqlite3`. Existing sealed evidence and production data were untouched.

## Actual persisted weekly workout

This **same week is stored six times**, 21 December 2026–31 January 2027. Figures below are **working sets × reps**, rest between sets and target repetitions in reserve (RIR). The persisted version also adds 24 warm-up sets per week; load targets are null pending calibration. Estimated durations include the implementation’s preparation calculation. Wednesday, Saturday and Sunday are rest placeholders.

| Day / estimated time | Exercise | Working prescription |
| --- | --- | --- |
| Mon / 69.75 min | Barbell bench press | 4 × 6–10; 180 s; RIR 3 |
| | Chest-supported dumbbell row | 4 × 8–12; 150 s; RIR 3 |
| | Assisted pull-up | 3 × 8–12; 150 s; RIR 3 |
| | Incline barbell press | 3 × 8–12; 150 s; RIR 3 |
| | Cable lateral raise | 3 × 12–20; 75 s; RIR 2 |
| | Barbell curl | 3 × 8–15; 90 s; RIR 2 |
| | Triceps rope pushdown | 3 × 10–15; 75 s; RIR 2 |
| Tue / 48.25 min | Barbell back squat | 4 × 6–10; 180 s; RIR 3 |
| | Leg press | 3 × 10–15; 150 s; RIR 2 |
| | Seated leg curl | 4 × 8–15; 90 s; RIR 2 |
| | Seated calf raise | 3 × 10–15; 75 s; RIR 2 |
| | Cable crunch | 2 × 10–15; 60 s; RIR 2 |
| Thu / 64.6 min | Machine chest press | 4 × 8–12; 150 s; RIR 3 |
| | Seated cable row | 4 × 8–12; 150 s; RIR 3 |
| | Dumbbell shoulder press | 3 × 8–12; 150 s; RIR 3 |
| | Cable chest fly | 2 × 12–20; 75 s; RIR 2 |
| | Machine lateral raise | 3 × 12–20; 75 s; RIR 2 |
| | Dumbbell overhead triceps extension | 3 × 10–15; 90 s; RIR 2 |
| | Resistance band curl | 3 × 12–20; 75 s; RIR 2 |
| Fri / 53.35 min | Hack squat | 4 × 8–12; 180 s; RIR 3 |
| | Barbell Romanian deadlift | 3 × 6–10; 180 s; RIR 3 |
| | Lying leg curl | 3 × 10–15; 90 s; RIR 2 |
| | Leg extension | 3 × 10–15; 75 s; RIR 2 |
| | Standing calf raise | 3 × 10–15; 75 s; RIR 2 |
| | Dead bug | 2 × 8–12; 60 s; RIR 3 |

## Findings

1. **Validation worked, but its pass does not establish suitability.** The first draft failed two catalogue role checks: seated and lying leg curls were labelled `secondary_compound` although their permitted roles are `isolation` or `accessory`. The diagnostic led to a corrected final prescription with zero mandatory failures. Offline revalidation matched the stored validation. The independent validator enforced the 72-minute hard ceiling, while 60 minutes remained a planning preference. The candidate was `valid_awaiting_qualitative_review`, not professionally approved.
2. **Duration and volume need review.** Monday is 9.75 minutes and Thursday 4.6 minutes above preference; both are within the 72-minute hard ceiling. Weekly dose is 79 working plus 24 warm-up sets, with 23/16/22/18 working sets by training day. The synthetic baseline supplies no measured tolerance or recovery. Reducing overlapping pressing or accessory work on the long upper days is a concrete first review option, while retaining the useful bench and major pulling anchors.
3. **Coverage is uneven in the implementation’s own accounting.** Direct weekly sets: chest 13, quads 14, hamstrings 10, glutes 14, calves 6, core 4, side delts 6; rear delts receive **zero direct or supporting credit**. Rows may train rear delts in practice, so this is a coverage signal, not proof of no stimulus. The plan contains pressing on both upper days and three chest press variants plus a fly; specific exercise overlap and recoverability need a qualified coach’s judgement. Reps, rests and RIR are internally coherent; actual load selection remains unresolved.
4. **The search domain is narrowed without an athlete reason.** This full-gym profile had 61 eligible aligned catalogue exercises, but the model saw 42. The suitability reducer excluded eligible dumbbell bench press and lat pulldown, among others, even though no limitation or preference required their removal. No evidence shows that either omission harmed this particular week; the restriction adds complexity and can remove useful options.
5. **The input duplicates content and spends calls on future structure.** The draft request serializes the coaching brief inside its authority export and also supplies the same brief as `instructions`; it also carries catalogue, schema and detailed policy data, producing a 101 KB request. The three-call roadmap → diagnostic draft → final path was useful here because the diagnostic found two role errors. A separate roadmap request produced a six-week horizon, but this one case does not show it improved the initial workout. Preserve independent validation and the correction gate while testing whether a shorter single-programme input and constrained role options can remove duplicate text and avoid avoidable round trips.
6. **Synthetic provenance is explicit but can be misread.** The actual provider calls are recorded in the isolated generation journal, yet an accepted plan in a `synthetic=True` store is labelled `origin=synthetic_test` / `provider_mode=synthetic_fixture`. That is intentional environment labelling in the current code, not evidence of a mock generation. The synthetic acceptance used a 20 December 2026 evaluation clock because the generated 21 December start was already the system date at acceptance; it does not alter the provider output or any live plan.

## Focused verification and next simplifications

**PASS:** two existing provider-free tests in `backend/test_mobile_alpha.py` (`test_saved_actual_assessment_is_the_only_generation_context`, `test_no_grant_no_paid_dispatch_and_stable_duplicate`); offline independent validation with provider blocked; persisted exercise order, working sets and duration matched validation across all six weeks; 24 training workouts and 18 rest placeholders stored; three accounted requests and no additional provider calls. **OPEN:** qualified individual assessment of the 60-minute preference, regional balance, recoverability and load calibration; one synthetic programme cannot establish typical generator quality or real-world effectiveness.

For a production simplification, **keep** saved assessment/readiness, explicit spend gate, catalogue eligibility, independent duration and prescription checks, recorded raw responses, and explicit review/acceptance. **Consolidate** duplicated brief/schema transmission and review the necessity of the separate roadmap for initial-only generation. **Remove or relax only after targeted evidence** the unexplained candidate reducer and avoidable role errors; the diagnostic cannot yet be deleted because it corrected this actual draft. No source change, deployment, push or production activation was made.
