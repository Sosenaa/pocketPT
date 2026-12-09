# Hypertrophy reference review worksheet

**Status: pending qualified review; no acceptance judgments entered.** This worksheet supports the Stage 4 quality gate. It does not confer approval, certification or equivalence to a personal trainer. The current reference outputs are deterministic software fixtures, not live AI-generated samples or real athlete results.

Review the complete week, not an isolated exercise/set count. Sources, applicability and engineering heuristics are recorded in [Slice C](COACHING_SLICE_C.md) and the versioned `hypertrophy_evidence.json` / `hypertrophy_review_rubric.json` files. [Full-week tables](fixtures/coaching-slice-c-comparisons.md) and [exact synthetic inputs/ledgers](fixtures/coaching-slice-c-comparisons.json) preserve the reference material.

| Reference case | Relevant question | Reviewer outcome |
|---|---|---|
| intermediate_4x60 | Does the full split and direct/supporting dose suit the stated tolerance and facilities? | Pending |
| advanced_chest_4x60 | Is the reported chest baseline, priority distribution and total recoverable workload handled appropriately? | Pending |
| beginner_3x45 | Is the calibration dose, effort and exercise skill demand practical for this beginner? | Pending |
| short_2x25 | Are priorities and the ten stated shortfall exceptions defensible within the real time constraint? | Pending |
| dumbbells_only | Are the available floor/split/row choices complementary and practical with the stated equipment? | Pending |
| poor_recovery | Is the recovery dose manageable, with meaningful reassessment rather than automatic progression? | Pending |
| unknown_advanced | Does calibration preserve uncertainty without inferring tolerance or load from experience? | Pending |
| shoulder_priority | Are actual regional direct exposures appropriate without multiplying grouped shoulder targets? | Pending |

For each case, record:

1. Reviewer identity, relevant qualifications/experience, review date, source/module/policy versions and input/output reference.
2. Decision: acceptable at stated scope, revision needed, essential clarification, or unsupported scope. Explain material issues in concrete terms.
3. Goal specificity, feasible split, complementary exercise choices, technique/skill assumptions and substitution alternatives.
4. Working versus warmup dose, direct/supporting/regional exposure, reps, effort and rest. Distinguish bookkeeping estimates from actual stimulus.
5. Whole-week timing, adjacent demands, local/lumbar/systemic fatigue considerations and reported recovery. Do not assume a categorical label predicts injury.
6. Why to hold, progress, reduce or reassess; what actual measurements would be required; whether phase/horizon/milestones are meaningful and understandable.
7. Whether exceptions are specific and justified, and whether a better redistribution or alternative fits. Two sets and conventional deadlifts are neither automatically wrong nor automatically appropriate.
8. Critical issues that must block use, required corrections, outstanding uncertainty and conditions for re-review. A total score cannot waive a critical issue.

Keep original and revised judgments with their rationale; do not erase disagreements. Do not invent reviewer credentials, consensus or real-world outcomes. Agree acceptance thresholds with qualified reviewers using observed material issues and the intended population, rather than claiming an arbitrary numerical score is scientifically valid.

After explicit approval for a small capped gpt-4o-mini evaluation, apply the same review to retained **actual generated outputs**, including failures/repairs and first-pass results. Later consented real-world testing must separately assess usability, adherence, actual performance/recovery and reported concerns; synthetic progress never substitutes for these observations.
