# Stage 5 — adaptive hypertrophy implementation

Authorised scope: [Stage 5](POCKETPT_STAGE_5_SCOPE.md), within the retained [master specification](POCKETPT_MASTER_SPECIFICATION.txt). The newly supplied [Stage 3 verification brief](POCKETPT_STAGE_3_VERIFICATION_AND_EVALUATION.txt) supplies evaluation requirements; its earlier stop-before-development instruction is superseded only by the owner's explicit bounded Stage 5 approval. No strength, powerlifting or additional endurance module is introduced.

## Architecture and behaviour

`PlanningService` discovers an optional adaptive-review capability. Core orchestration and owned storage contain no hypertrophy methodology. Reusable `coaching/resistance` functions interpret versioned reports, comparable measured sets and bounded prescription edits. The hypertrophy specialist owns its lifecycle, phase milestones, plateau policy, candidate preferences and independent workload constraints. The existing generation provider remains **gpt-4o-mini only**. Adaptive reviews here are deterministic and make **zero model requests**.

| Evidence or circumstance | Bounded coaching response |
|---|---|
| Missing/incomplete actuals or uncertain recovery/technique | Maintain; no progression or AI call. Expired blocks may offer the unchanged prescription for explicit future acceptance. |
| Repeated comparable upper-target performance, manageable reported effort and good recovery | Calibrate supported external load from measured sets, use an explicitly declared practical increment inside the existing review bound, or trial a rep target within the existing bracket. Never flatten unequal set weights. |
| Comparable unchanged performance | Ask about effort, technique, recovery and nutrition consistency. Explicit easy effort can justify a rep trial; an explicitly reviewed plateau can justify one scoped set inside unchanged caps. Completion alone earns neither. |
| Poor recovery, low energy or unsure technique | Reduce working exposure and enter recovery. Persistent concerns retain that manageable prescription rather than repeatedly subtracting sets. Active unassessed limitations defer prescription. |
| Changed availability, facilities or preferences | Redistribute compatible existing work within requested minutes, substitute available canonical variants without transferring another variant's load, and repair material coverage where useful work actually fits. |
| Changed muscle priority | Revise the strategic emphasis; retain useful exercises and accepted workload while response is assessed. No automatic specialisation-volume jump. |
| Explicit extended interruption | Recalibrate from current ability; old ability and absent logs do not establish current tolerance. |
| Contradictory high recorded effort and reassuring feedback | Hold and clarify; do not earn progression, phase completion or a higher anchor. |
| Repeated current-phase evidence meets the phase milestone | Propose a strategic transition while retaining useful training. Post-recovery/calibration dose is not automatically restored to the old build target. |

Comparable measurements require the same canonical variant, phase, working-set count, actual load vector and prescribed rep brackets. Future/optional/warmup/malformed/unfinished observations cannot earn progression. Accepted edits retain consumed observation references so the same results cannot repeatedly earn changes. The old generic kg field cannot reliably distinguish assistance, band tension or bodyweight setup: those variants receive no automatic kg calibration/increment until an explicit unit/direction contract exists. Existing historical payloads are preserved.

Workload-anchor revision requires complete positively reported, non-overlapping measured windows in the current phase, with no contradictory report or high-effort measurement. The new anchor is the **minimum work actually demonstrated** across those windows, never the proposed next trial. References and the before/after anchor are retained. Calendar expiry, phase labels and increased available time do not reset an allowance. Existing hard workload and duration checks still run against every proposed block.

The two/three-exposure gates, three tolerance windows, 21-day interruption review and effort thresholds are **explicit engineering review heuristics**, awaiting qualified calibration. They are not research-derived universal schedules or proof of an optimal training dose. Evidence provenance, applicability and limitations remain in [Slice C](COACHING_SLICE_C.md), `backend/coaching/disciplines/hypertrophy_evidence.json` and the [coach worksheet](COACHING_COACH_REVIEW_WORKSHEET.md). No new numeric claim of physiological effectiveness is introduced.

## Persistence, compatibility and publication

The explicit additive v2 migration adds immutable reports/corrections, idempotent review keys and parent-linked block revisions. No startup migration runs. Reports and decisions are owner scoped; acceptance checks current data fingerprint, roadmap revision, feature flags and a future effective date. New actuals or corrected reports stale a proposal. Publication is atomic through the existing compatible plan writer, with previous plans and actual snapshots retained. Holds, questions and accepted decisions preserve dates, input counts, evidence references, policy/module versions and before/after explanations. The review date is part of idempotency, allowing a later unchanged continuation without replaying an expired proposal.

`COACHING_V2_ENABLED` and `COACHING_LIFECYCLE_ENABLED` both remain **false by default**. Rolling the flags back disables new creation/adaptation without deleting readable historical data. The web preview adds structured feedback, explicit proposal review/acceptance and history; native source is unchanged. The residual legacy continuity helper now selects the last week from the actual variable block length rather than assuming a four-week block. Existing four-week semantics remain covered by the retained baseline comparison.

## Verified milestones

- `b06242b`: reusable comparable observations and structured reports; 3 focused tests passed after the 303-test baseline.
- Adaptive policy/storage milestone: 28 focused policy, observation and real API/persistence tests passed (5.872 seconds). Longitudinal simulation, complete regression and review artifacts are recorded separately in the final verification report; these focused results alone do not establish lifecycle completion.

## Limits requiring further review

This remains an opt-in development implementation. The deterministic policy deliberately prefers conservative questions/holds. Muscle-priority changes revise strategy while future dose changes still require evidence; there is no immediate wholesale exercise/volume rewrite. Nutrition consistency is assessed through questions rather than a validated causal diagnosis. Assistance/band/bodyweight numeric progression needs a richer contract. The simple engineering gates and categorical fatigue bookkeeping need independent coach assessment. No live programme-quality results, real athlete adaptations or professional mastery are claimed.
