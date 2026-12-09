# Stage 6 source review — milestone 1

This is fresh developer/adversarial verification of Stage 5, **not an independent qualified-coach opinion or external peer review**. Baseline: `0d1e43e`; original master, Stage 5 artifacts and legacy baseline remain unchanged. The Stage 6 scope is [recorded separately](POCKETPT_STAGE_6_SCOPE.md).

Baseline regression: **337 tests passed, 96.547 seconds**. New adversarial tests retained failures before correction in `.training-evaluation/stage6-first-review.txt` and `stage6-capped-plateau-first.txt`.

| Finding | Severity / root | Correction and observed check |
|---|---|---|
| Calibration/recovery milestone accepted older prescriptions within the same phase after current set/rep/load targets changed | High development coaching correctness; comparison-policy gap | Shared resistance prescription matching is required for each current activity before phase completion. The new failing case now passes. |
| Repeated comparable below-target decline could be reported as a plateau elsewhere in the week | Material explanation/assessment gap | Repeated strictly declining comparable results with a latest missed minimum ask focused questions and retain targets. No automatic load/volume cut is inferred from reassuring but contradictory feedback. |
| A reviewed plateau's first extra-set candidate could breach a cap and fail the whole review | Material orchestration/policy gap, caught by existing hard validator | Trial candidates are screened against unchanged independent caps and requested time; undo an infeasible edit and assess another candidate or hold/clarify. Final full validation still applies. |
| Initial trial screening used the old anchor while final validation used an earned measured anchor | Detected regression during repair | Both paths now use the same pure, evidence-backed anchor context. The pre-existing earned-anchor trial test remains passing; no guard was loosened. |
| Below-target actual work could contribute to anchor evidence | Workload evidence-quality gap | Such measurements no longer earn an anchor revision. Recorded workload/history are preserved. |

The decline-review gate (three strictly falling comparable exposures and a missed minimum) is a transparent **engineering assessment heuristic**, not a research-derived physiological threshold or a prescription to deload. Missing/incomplete logs still hold without AI; active limitations still defer. Ambiguous assistance/band/bodyweight units receive no automatic kg progression.

After repairs: **21 focused lifecycle/adversarial tests passed, 2.898 seconds**; **340 full backend tests passed, 102.784 seconds**. Module version `2.1.1-stage6-review`; lifecycle policy `hypertrophy-lifecycle-2`. A new 26-week, 13-scenario replay adds declining performance to the previous 12 histories; its actual result must be reported separately when complete, not assumed from these tests.

Reviewed existing boundaries: performance progression, recovery reductions, plateau trial, phase/history transitions, earned anchors, compatible equipment substitution, roadmap-priority changes, owner/revision/fingerprint guards and future atomic publication. The existing initial-generation path still requires roadmap validation, deterministic full-block acceptance and structured critique. Source review and deterministic fixtures cannot establish live first-pass quality, stochastic consistency, professional programme quality or physical outcomes.

Remaining Stage 6 work: repeated-profile and generated-plan review evaluation; blinded full-programme coach packet; owner sandbox journey; common competitor protocol and evidence-led acceptance report. Paid calls, external coach assessment and owner sign-off remain unperformed pending their explicit prerequisites. Strength and endurance expansion remain deferred.
