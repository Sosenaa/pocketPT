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

## Integration review and corrective milestone

Further generated-block and application checks exposed these observed defects. No independent validator was relaxed:

| Root cause | Impact | Correction / regression evidence |
|---|---|---|
| Initial accepted-plan snapshot omitted exercise preferences; generic continuity did not recognise explicit preference changes | A requested alternative could be rejected as an unrequested routine redesign; fixture H11 also had incomplete fake-acceptance metadata | Persist initial preferences and compare avoid/prefer sets through the shared continuity/review helper. Fixture acceptance now faithfully preserves the same metadata. |
| Constraint fitter redistributed all sessions even for one changed variant | Previously valid adjacent fatigue distribution could become invalid | Preserve day/order/dose when day/minute constraints are unchanged; targeted substitution still runs complete independent validation. |
| Replacement choice did not exclude variants already in the same session | H08 preference-change probe failed with duplicate catalogue exercise | Exclude occupied variants before selection; a new regression replays the complete generated H08 block and checks every proposed session remains unique. No replacement remains a clarification condition. |
| Preference lookup shared a 56-day recovery-report horizon | An enduring avoidance could disappear despite no correction | Fetch latest non-superseded owned preference report independently of the observation window; owner/context/date safeguards remain. Regression verifies preferences survive 90 days. |
| Current roadmap exposed original strategy date after an accepted block revision | UI could load feedback against the older block | Add the owned linked block's `block_effective_from`, retaining original strategy dates/history; UI uses it for workouts/review targets. |

Actual final integration regression: **352 backend tests passed in 115.868 seconds**, after an earlier 351-test pass in 103.244 seconds. The 34-run matrix on the repaired source completed **196 generated-block review scenarios** with no failures. These are fixtures and scripted feedback, not live stochastic or physiological results. Version: specialist `2.1.2-stage6-integration`, lifecycle `hypertrophy-lifecycle-2.1`.

Exact fixes are in `backend/coaching/disciplines/hypertrophy_lifecycle.py:fit_changed_constraints`, `backend/training_review_policy.py:exercise_preferences_changed`, `backend/training_audit.py:continuity_reference`, `backend/coaching/adapters/sqlite_store.py:claim/accept/current`, `backend/coaching/adapters/lifecycle_store.py:context` and `src/components/CoachingRoadmap.tsx`. Tests: `test_stage6_coaching_review`, `test_stage6_evaluation`, `test_lifecycle_workflows`. The final verification report links retained failure traces and immutable successful artifacts. This review is developer source verification; external independent source/coach review is still outstanding.

Subsequent offline evaluation/packet, sandbox and evidence milestones are indexed in [the Stage 6 verification report](STAGE6_VERIFICATION.md). The earlier "remaining work" paragraph records milestone 1's state, not the final handover state. Live, qualified-coach, owner and real-world gates still require actual completion; neither these repairs nor the later software checks satisfy them.
