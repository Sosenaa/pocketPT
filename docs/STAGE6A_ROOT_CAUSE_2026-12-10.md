# Stage 6A root-cause investigation

Base checkout `da0da7e`; [retained real pilot](STAGE6_LIVE_PILOT_2026-12-10.md), [exact-byte evidence](fixtures/stage6-live-2026-12-10/README.md). No new paid requests, production data or model changes were used. The owner's existing unstaged edit to that report is preserved separately. The original evidence, profiles, master and earlier baselines are not rewritten.

## Observed versus hypothesised

| Question | Observed evidence | Interpretation / uncertainty |
|---|---|---|
| Why three sets everywhere? | Raw H06 provider JSON already contains three working sets for all 16 exercises; Python materialisation copies those counts. Schema allowed variable integers and the prompt rejected universal defaults. | The uniform choice originated in model output, not the legacy universal-two constructor. A familiar model template/prior is plausible; its internal cause is unobservable from one sample. |
| Why targets missed? | The request included per-muscle budget and primary/supporting catalogue data. Output had hamstrings 3 vs 12, back 9 vs 10, biceps 4.5 vs 6 and core 0 vs 6; hamstring direct frequency was one. The prose claimed sufficient leg allocation. | Missing translation from weekly priorities/overlap into an explicit per-session dose, caught by independent validation. Not evidence that a target was absent or that prose validates physiology. |
| Planning/selection order? | Two quad choices on each lower day; one curl occurrence, no second hamstring occurrence, no core; pressing repeated while some other work was absent. There was no typed allocation worksheet between roadmap and prescriptions. | Adding the missing stimulus was not equivalent to increasing every exercise's sets. A whole-week allocation/selection problem is supported; the exact causal contribution of output order needs live comparison. |
| Duration pressure? | H06 declared four 60-minute sessions. Existing timer recomputation is **35.2 / 38.0 / 36.2 / 38.0 minutes**, including warmups/rest/transitions. | Under this timer, time was not exhausted. A same-profile/same-roadmap fixture control passes the unchanged constraints. Real setup/wait/pace are unmeasured; do not claim exact human durations or fill time for its own sake. |
| Output cutoff? | Provider status completed; 2,228 output tokens against 5,000 maximum. | This observed dose failure was not a truncated response. Other profiles/output shapes may still hit limits. |
| Prompt complexity? | H06 used 8,941 input tokens; one call mixed selection, overlap arithmetic, fatigue, timing, rationale and detailed fields, with repeated catalogue/reference prose. | Cognitive load and implicit arithmetic are hypotheses, not a demonstrated causal ablation. A compact explicit worksheet can be tested; extra words alone are not proof of improvement. |
| H02 clarification? | Readiness had already allowed generation; profile stated regular four-day lifting but exact loads/volume response were unknown. The roadmap requested those metrics and recent history even though calibration was permitted. | Optional metrics were not explicitly distinguished in the payload from essential unknowns. Some prior-tolerance questions may help; missing kg alone must not be fabricated or treated as universally essential. Qualified review remains necessary. |

## Reproduction and corrective boundaries

`scripts/evaluate_stage6a_prescription.py` reads the frozen archive directly and denies SDK/network/SQLite access. Original H06, both as legacy raw data and with an honest explicit allocation of the **same dose**, still produces the same five independent issues. Its independent budget is asserted equal to the frozen live budget. A labelled fixture control passes with the same profile and live roadmap. This is feasibility/contract evidence, not a repaired live result, new AI success or recommended programme.

H02's old uncertain response remains uncertain when replayed; code does not convert it into an accepted roadmap. New readiness/prompt information contracts distinguish essentials, optional personalisation and calibration measurements. Whether the model now avoids those optional questions is unmeasured without new authorised live execution.

The implemented [allocation contract](STAGE6A_WORKLOAD_ALLOCATION_SPEC.md) exposes weekly resources, candidate credits, distribution alternatives and intended exercise-specific counts in the existing call. Python computes the numbers and rejects mismatches; independent validation/review retain authority. No target was lowered, failed profile modified, model upgraded, universal set dose imposed or evaluation-case exception introduced.

## Cost/context comparison

For retained H06, exact serialised prescription-request size changed from **39,230 to 37,115 UTF-8 bytes** (about 5.4% smaller) while adding the worksheet/intent contract. This is not measured new provider token usage, stochastic quality or a guarantee for every profile. A first implementation expanded that request to 50,264 bytes; explicit candidate-table headers and compact distribution vectors removed repeated labels without pruning candidates. Both measurements are retained, rather than claiming the original design was already optimal.

The normal workflow remains roadmap, prescription and independent critique (three calls); existing bounded repairs remain within their original limit. Stage 6A itself made **zero paid calls**. The [new pilot proposal](STAGE6A_LIVE_VERIFICATION_PROPOSAL.md) requires separate approval. The acceptance gate stays **CLOSED**.
