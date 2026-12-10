# Stage 6B live verification results — 10 December 2026

**Stopped on H06's first prescription contract failure. Stage 6A has not demonstrated sufficient live quality improvement; the hypertrophy gate remains CLOSED.** Two real GPT-4o-mini API requests were executed for the synthetic H06 athlete. H02, H08 and H12 were **not run**. No paid repair, model critique, subsequent paid run or corrective implementation followed the stop.

[Complete original/new H06 programmes and workload comparison](STAGE6B_H06_PROGRAMME_COMPARISON.md) · [Exact evidence and neutral reviewer packet](fixtures/stage6b-live-2026-12-10/README.md) · [Preflight](STAGE6B_PRE_EXECUTION.md) · [Approved protocol](STAGE6B_EXECUTION_PROTOCOL.md).

## Approval, source and execution

The owner explicitly approved the once-each **H06 → H02 → H08 → H12**, GPT-4o-mini-only pilot with a maximum total **US $0.25**, retaining all stop conditions and forbidding automatic follow-up paid runs/corrective implementation. The actual message, approval reference `owner-stage6b-2026-12-10-h06-first-usd025`, source/configuration and one-use ledger are retained in the evidence archive. This reference identifies that new approval; it does not reuse the historical Stage 6 allowance.

Executed commit **`285976c02c743806e2d36eeb17f91c74f4aee195`**, branch `codex/stage6b-controlled-live-verification`. All 42 preflight source hashes and four frozen input hashes were checked before dispatch. No application, prompt, profile, catalogue, validator, model or evaluation-harness source changed. Root configuration was loaded through the existing harness without printing or archiving secrets. Only synthetic cases and artifact repositories were used; no production database/service or publication endpoint was accessed.

One harness process ran with `--live --cases H06 H02 H08 H12 --max-cases 4 --repeats 1 --review-generated --max-cost-usd 0.25`, the new approval reference and a fresh output directory. Request bounds remained seven calls/profile, 110-second operation deadline, zero SDK retries and output maxima 2,200/5,000/1,600 for roadmap/prescription/critique. Both requests used `gpt-4o-mini`, reported `gpt-4o-mini-2024-07-18`, and completed without provider errors or truncation. The application engine and production flags were not activated. No push, deployment, Expo release, strength/endurance work or model change occurred.

## Actual outcomes and first-pass denominators

| Profile | Roadmap | First detailed prescription | Full independent validation / model critique | Final outcome |
|---|---|---|---|---|
| H06 | First roadmap passed structural validation and returned supported | Rejected at materialisation: calf exercise role not permitted | Both **not reached** | Failed; zero repairs, zero accepted/published programmes |
| H02 | Not run | Not run | Not run | Unrun because H06 stopped the pilot |
| H08 | Not run | Not run | Not run | Unrun because H06 stopped the pilot |
| H12 | Not run | Not run | Not run | Unrun because H06 stopped the pilot; no live safety-case result claimed |

Actual denominator: **one roadmap, one detailed draft, zero successfully materialised/fully validated programmes, zero model critiques, zero repairs**. There were zero new clarification outcomes and zero generated-block synthetic follow-up reviews, because no pipeline-approved proposal existed. Preflight's 21 fixture follow-ups are separate offline evidence, not live Stage 6B outcomes. No qualified assessments or real-athlete outcomes occurred.

The allocation compiler was **not reached in the live pipeline**, because detailed materialisation stopped first. A later offline read-only projection confirms declared order/count correspondence and overlap arithmetic; it also exposes inadequate/excessive allocation. Do not count this diagnostic compilation as first-pass allocation or prescription acceptance. A repaired outcome is not available and cannot be counted as first-pass success. The full raw JSON, validated roadmap and generated schedule remain retained even though no canonical block was produced.

## Spend, usage and latency

| H06 stage | Input / cached input / output tokens | Request latency | Usage-derived cost |
|---|---|---:|---:|
| Roadmap | 1,774 / 0 / 430 | 11.1572s | $0.00052410 |
| Prescription | 9,258 / 0 / 1,710 | 37.7755s | $0.00241470 |
| **Total** | **11,032 / 0 / 2,140** | **48.9327s** | **$0.00293880** |

The final process ledger reports $0.002939 after rounding, zero pending reservations and no accounting issues/provider-limit flag. Rates used by the approved budget were $0.15 input, $0.075 cached input and $0.60 output per million tokens, checked against the official model page during preflight. Cost is calculated from returned usage, not reconciled against a provider invoice/account balance. The sum of request latencies is not total wall-clock runtime or a service-performance estimate. The unused allowance is **not permission to run the remaining profiles** after the hard stop.

## Reproduced failure and attribution

The saved event sequence is assessment → independent constraints → validated roadmap → **`block_contract_failed`** (attempt 1, `invalid_block`, “Use an available canonical exercise with an appropriate role.”). The observer retained the event and aborted; the process exited 1 with `critical_evaluation_failure`. The raw response and usage were saved before materialisation. This is a model-produced semantic prescription/role-contract conflict, not a provider schema refusal, incomplete response or spending failure.

Both `seated_calf_raise` and `standing_calf_raise` were available canonical candidates. Their actual request metadata permitted **accessory**; the draft used **isolation**. The first seated calf raise caused the observed rejection; offline enumeration identifies the second occurrence too. The response schema allows role values globally, while the independent materialiser enforces key-specific roles. This is the existing contract boundary, not evidence that calf isolation itself is physiologically unsuitable. Whether the catalogue's narrow role taxonomy is the best professional representation remains a separate review question; it was not changed to rescue this draft.

Offline replay of the exact unmodified raw response reproduces the same `invalid_block` message, with SDK/socket/SQLite access denied. No role was corrected, proposal retried or failure converted to acceptance. A separately labelled read-only projection preserves the original invalid roles and dose to run existing count/timer/budget arithmetic. Those diagnostics are **not full pipeline validation**. They reveal substantive workload deficiencies beyond the first contract error, so changing a role label alone would not resolve programme quality.

## Direct H06 comparison with frozen Stage 6

Same profile and independent budget; separate live model roadmaps. The original pilot ordered H02 first, while this one ordered H06 first as approved. This is a descriptive two-draft comparison, not a controlled ablation or statistically established improvement.

| Finding | Original H06 | Stage 6B H06 |
|---|---|---|
| First draft outcome | Materialised, rejected by independent programme validation | Rejected before full materialisation |
| Exercise doses | All 16 exercises: three working sets; 48 total | 15 exercises: 2–4 working sets; 47 total |
| Hamstrings, target 12 | 3 equivalent/direct sets, one direct day | 10 equivalent/direct sets, three direct days; still short |
| Core, target 6 | 0 | 0 |
| Back, target 10 | 9 | 3 |
| Biceps, target 6 | 4.5 equivalent | 1.5 equivalent |
| Chest / triceps, targets 10 / 6 | 12 / 6 | 6 / 3 |
| Calves, target 6 | 6 | 4, with role conflicts |
| Glutes, ceiling 20 | 12 equivalent sets | **25**, exceeds unchanged ceiling |
| Quads, target 12 / ceiling 20 | 12 | 18 |
| Active-session calculated minutes, requested 60 | 35.2 / 38 / 36.2 / 38 | 28.25 / 33.5 / 29 / 23.5 |
| Unknown working loads | Remained null | Remained null |
| Same-stage H06 input / output tokens | 10,498 / 2,625 | 11,032 / 2,140 |
| Same-stage H06 total cost / summed latency | $0.00314970 / 28.5250s | $0.00293880 / 48.9327s |

New doses are variable and hamstring exposure is broader. Those observed changes support only a narrow partial improvement, not overall coaching quality. Other coverage worsened and a workload ceiling is exceeded. Reduced token cost reflects fewer output tokens in this sample, not proven prompt efficiency or acceptable quality. The previous whole pilot cost ($0.0037134) included an extra H02 roadmap; compare H06 to H06 rather than claiming that unequal scope is cheaper/better. Stage 6A's prior request-byte comparison was offline and is not a measured live token-saving result here.

## Complete-programme judgement beyond arithmetic

The following is **developer assessment of the retained output**, not an independent qualified-coach assessment or physiological proof:

- **Personalisation versus balance:** leg priority influenced the split, but three lower-body days displaced upper-body work. Friday has two chest presses and only one row; no vertical pulling, direct arm work or core appears. No exceptions justify the undercoverage. The athlete requested leg priority, not abandonment of balanced work.
- **Fatigue and recovery:** Monday and Tuesday both load quads/glutes; Tuesday contains split squat, RDL, bridge and leg press. Three leg exposures and 25 glute credits lack measured tolerance evidence. The rationale claims maximised recovery without explaining the overlapping adjacent sessions. This does not prove physiological harm, but it needs professional justification and contradicts the unchanged envelope.
- **Exercise suitability and redundancy:** available gym options and plausible hypertrophy exercises were used, with unknown kg preserved. However, the lateral raise rationale claims lower-body stability support, and duplicate pressing competes with missing pulling/core work. These are weak objective-specific explanations, not merely numerical omissions.
- **Duration and practical execution:** every active session declares 60 minutes, yet existing estimates are 23.5–33.5. Setup/wait/tempo are unmeasured, but under this timer time is not exhausted. No requirement exists to fill all minutes. No explicit warmup set groups appear; a calculated preparation allowance is not an individual warmup prescription.
- **Effort, rest and progression:** all working groups use RIR 2 with generic cues; compounds generally use 6–10 reps/120s and isolation work 10–15/75s. These are plausible numbers in isolation, but the week lacks adequate individual load/calibration and response criteria. Phase 1 has a two-week horizon yet an exit criterion refers to six leg sessions over four weeks. Later milestone wording accepts 75% of target sets and mentions a possible 1RM reassessment without showing relevance. Structural roadmap validation did not establish semantic coaching quality.

No accepted programme-specific progression was materialised or applied. The complete generated roadmap text is retained for review; existing hold-with-incomplete-actuals and evidence-based progression safeguards were not changed or exercised on a published plan. H02's calibration-versus-essential-question behaviour remains **untested** in Stage 6B. H08/H12 effectiveness/safety cannot be inferred from their preflight fixtures.

## Evidence, limitations and next-stage recommendation

Exact live requests, raw outputs, all usage/provider/request IDs/latency/status, events, failure, approval, ledger, offline replay, complete original/new schedules and roadmap text are retained. The existing exporter correctly emitted a neutral failed-run packet but had no canonical block because materialisation failed early. An **evidence-only supplement** adds the complete unchanged raw rejected prescription and readable schedule/roadmap, with a separate exact-source mapping. No exporter or application code was changed. Forms remain blank; one attempted-profile packet is not one accepted programme or completed professional assessment. Three unrun cases stay outside the reviewer denominator.

This pilot **does not demonstrate reliable initial generation or material overall improvement**. It cannot establish model capability limits, causality, population reliability, physical effectiveness or professional certification. Both requests completed under their output caps; this particular failure was not truncation. The original failed evidence and all 42 source hashes remain unchanged. Preflight's 19 guard/export and 13 allocation tests remain actual software passes; no new regression pass is invented for this documentation-only analysis.

**Recommend an owner-reviewed bounded correction investigation, not a broader live run or another discipline.** Address the whole-week priority/maintenance/overlap/ceiling problem and roadmap semantic inconsistencies alongside the exercise-role representation. Do not treat taxonomy relabelling, more sets everywhere, lower targets, a model change or silent deterministic repair as sufficient. Any implementation requires a new instruction; any further paid verification requires new scope/cap approval. Qualified-coach assessment of these full examples is still needed. No corrective implementation or additional paid execution has begun.

The approval is consumed/stopped. The gate stays **CLOSED**. No branch push, production activation, deployment, model change, mobile release, strength or endurance development is authorised by these results.
