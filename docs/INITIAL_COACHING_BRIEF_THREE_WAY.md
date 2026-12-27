# Initial coaching brief: three-way actual-output review

**Technical outcome: FAIL for a third persisted programme.** The improved brief was tested once with the same synthetic intermediate athlete, 63-exercise eligible catalogue, `gpt-6-luna` Low, independent validation and two-request ceiling. The initial AI response declared a supported roadmap but left all four sessions empty. Python correctly reported four `missing_committed_day` failures, so the one permitted correction was sent. The correction produced a complete workout that **passes offline numerical validation**, but rewrote the roadmap's assessment, assumptions and phases. The existing exact-roadmap guard rejected the job. There is **no candidate or persisted third plan**; synthetic acceptance was therefore neither possible nor attempted. No further request was made.

The prompt in the existing [generator](../backend/coaching/private_alpha/generation.py) now restores the original brief's guidance on experience, priorities, individual whole-week volume, direct/supporting coverage, complementary exercises, fatigue/recovery, flexible three-to-four-set guidance and productive preferred time. It explicitly calls for an athlete-specific explanation of materially short sessions. Only the instructions and their focused test assertions changed; the structured request, catalogue, Python validator, model, accounting cap and progression logic are unchanged. The prepared request was identical to the prior simplified request except for the instructions.

## Complete weekly exercise selections

Entries are **working sets**. Each original and simplified workout is persisted for six weeks; the improved-brief column is the **complete corrected AI proposal, unpersisted**. Full sets/reps/rest/RIR for the first two are readable in the [original programme report](../PocketPT_Initial_Generation_Report.md) and [simplified programme report](INITIAL_PRESCRIPTION2_ACTUAL_COMPARISON.md). Their [original persisted plan](../.training-evaluation/back_to_basics_20261220/accepted-plan.json), [simplified persisted plan](../.training-evaluation/initial_simplified_20261221/accepted-plan.json), and the [improved-brief corrected proposal](../.training-evaluation/initial_brief_20261221/correction-proposal.json) with its [Python projection](../.training-evaluation/initial_brief_20261221/correction-validation.json) retain all details.

| Day | Original generator | Simplified generator | Improved brief: corrected, unpersisted |
| --- | --- | --- | --- |
| Mon | Bench 4; chest-supported row 4; assisted pull-up 3; incline barbell press 3; cable lateral raise 3; barbell curl 3; triceps pushdown 3 | Bench 3; lat pulldown 3; chest-supported row 3; dumbbell shoulder press 2; cable lateral raise 2; triceps pushdown 2 | Bench 3; chest-supported row 3; lat pulldown 3; dumbbell shoulder press 2; cable lateral raise 3; triceps pushdown 2; cable curl 2 |
| Tue | Back squat 4; leg press 3; seated leg curl 4; seated calf raise 3; cable crunch 2 | Hack squat 3; barbell RDL 3; seated leg curl 3; leg extension 2; seated calf raise 3 | Back squat 3; barbell RDL 3; leg extension 2; seated leg curl 3; standing calf raise 3 |
| Thu | Machine chest press 4; cable row 4; dumbbell shoulder press 3; cable fly 2; machine lateral raise 3; dumbbell triceps extension 3; band curl 3 | Incline dumbbell press 3; machine row 3; assisted pull-up 2; face pull 2; cable curl 2; dumbbell triceps extension 2 | Incline dumbbell press 3; machine row 3; assisted pull-up 3; pec deck 2; machine lateral raise 3; EZ curl 2; dumbbell triceps extension 2 |
| Fri | Hack squat 4; barbell RDL 3; lying leg curl 3; leg extension 3; standing calf raise 3; dead bug 2 | Leg press 3; dumbbell RDL 3; lying leg curl 2; hip thrust 2; standing calf raise 3 | Leg press 3; hip thrust 3; lying leg curl 3; dumbbell split squat 2; seated calf raise 3 |

RDL means Romanian deadlift. No measured load was available for any programme; the persisted plans retain null load targets. Wednesday, Saturday and Sunday are rest days.

The corrected proposal's complete working prescription is below: **sets×reps / rest seconds / RIR**, in exercise order. It also projects 26 warm-up sets across the week.

| Day | Corrected working prescription, unpersisted |
| --- | --- |
| Mon | Bench **3×6–10 / 150 / 2**; chest-supported row **3×8–12 / 120 / 2**; lat pulldown **3×8–12 / 120 / 2**; dumbbell shoulder press **2×8–12 / 120 / 2**; cable lateral raise **3×12–20 / 60 / 2**; triceps pushdown **2×10–15 / 60 / 2**; cable curl **2×10–15 / 60 / 2**. |
| Tue | Back squat **3×6–10 / 180 / 2**; barbell RDL **3×8–10 / 150 / 2**; leg extension **2×10–15 / 75 / 2**; seated leg curl **3×10–15 / 75 / 2**; standing calf raise **3×10–15 / 60 / 2**. |
| Thu | Incline dumbbell press **3×8–12 / 120 / 2**; machine row **3×8–12 / 120 / 2**; assisted pull-up **3×8–12 / 120 / 2**; pec deck **2×10–15 / 75 / 2**; machine lateral raise **3×12–20 / 60 / 2**; EZ curl **2×10–15 / 60 / 2**; dumbbell triceps extension **2×10–15 / 60 / 2**. |
| Fri | Leg press **3×8–12 / 150 / 2**; hip thrust **3×8–12 / 120 / 2**; lying leg curl **3×10–15 / 75 / 2**; dumbbell split squat **2×8–12 / 90 / 2**; seated calf raise **3×10–15 / 60 / 2**. |

## Volume, duration and provider use

| Measure | Original | Simplified | Improved brief corrected proposal |
| --- | ---: | ---: | ---: |
| Outcome | Accepted in isolated synthetic DB | Accepted in isolated synthetic DB | **Rejected; no candidate/plan** |
| Working / warm-up sets per week | 79 / 24 | 56 / 27 | 64 / 26 projected |
| Exercise slots per week | 25 | 22 | 24 |
| Mon / Tue / Thu / Fri minutes | 69.75 / 48.25 / 64.60 / 53.35 | 47.30 / 41.55 / 42.30 / 41.30 | 52.30 / 41.00 / 49.90 / 40.80 |
| Estimated weekly minutes / 240 preferred | 235.95 | 172.45 | 184.00 |
| Provider requests | 3 | 1 | 2 |
| Input / output / total tokens | 39,390 / 4,554 / 43,944 | 7,661 / 2,992 / 10,653 | 16,750 / 3,309 / 20,059 |
| Usage-derived USD | 0.007179000 | 0.002453550 | 0.003748100 |
| Conservative accounted USD | 0.007896900 | 0.002698905 | 0.004122910 |
| Recorded provider latency, seconds | 36.428 summed | 20.771 | 24.254 summed |

Costs are usage-rate calculations, **not invoices**. The improved-brief USD 1.19625 approval is complete and confers no remaining spending authority. [Machine-readable three-way measurements](../.training-evaluation/initial_brief_20261221/three-way-metrics.json).

| Direct weekly sets by catalogue muscle | Original | Simplified | Improved brief corrected |
| --- | ---: | ---: | ---: |
| Chest / lats / upper back | 13 / 3 / 8 | 6 / 5 / 6 | 8 / 6 / 6 |
| Front / side / rear delts | 3 / 6 / 0 | 2 / 2 / 2 | 2 / 6 / 0 |
| Biceps / triceps | 6 / 6 | 2 / 4 | 4 / 4 |
| Quads / hamstrings / glutes | 14 / 10 / 14 | 8 / 11 / 14 | 10 / 9 / 14 |
| Calves / core | 6 / 4 | 6 / 0 | 6 / 0 |

## Coaching findings and limits

- The corrected proposal restores some chest, quad, side-delt and arm work relative to the simplified plan, while keeping all sessions below the hard ceiling. It retains bench and varied pulling and uses squat, hinge, leg-extension and calf work. It still credits **zero direct rear-delt and core sets** and leaves Tuesday and Friday about **19 minutes below** preference. Direct set credits are approximate; neither omission automatically proves a clinical or physiological deficiency.
- The improved brief did **not** demonstrate its requested materially-short-session explanation. Each session reason is limited by the unchanged structured schema to at most 120 characters; the corrected reasons are generic and several end mid-thought. This is an observed constraint, not a new validation rule or grounds to invent a minimum duration.
- The first response's empty committed days and the correction's roadmap drift are distinct failures. The offline corrected prescription's numerical pass does not override the generation guard or establish professional suitability. A single stochastic run cannot attribute all exercise and dose differences to the brief. Qualified individual review remains necessary before real-world use.

## Retained evidence and verification

[Prepared request/source hashes](../.training-evaluation/initial_brief_20261221/prepared-summary.json); complete [initial input](../.training-evaluation/initial_brief_20261221/initial-request.json), [raw response](../.training-evaluation/initial_brief_20261221/initial-response.json), [parsed proposal](../.training-evaluation/initial_brief_20261221/initial-proposal.json) and [Python findings](../.training-evaluation/initial_brief_20261221/initial-validation.json); complete [correction input](../.training-evaluation/initial_brief_20261221/correction-request.json), [raw response](../.training-evaluation/initial_brief_20261221/correction-response.json), [roadmap difference](../.training-evaluation/initial_brief_20261221/roadmap-diff.json), and [run/accounting record](../.training-evaluation/initial_brief_20261221/actual-run-summary.json). Both usage records are retained beside their responses. A provider-blocked offline replay reproduced the initial rejection and confirmed that the corrected prescription is numerically valid under its changed roadmap. Four focused provider-free regressions passed before dispatch, including historical frozen parity and the shared-account path. The isolated database has two accounted requests, zero candidates and zero plans. Earlier sealed evidence and persisted plans were not modified.
