# Initial prescription 2: actual one-run comparison

**Technical PASS; coaching improvement unproven.** The owner-approved isolated `gpt-6-luna` Low job `de6caed28e0845d68d95cfff92626590` made **one** completed, accounted provider request. The independent Python validator returned `valid_awaiting_qualitative_review` with zero mandatory failures; no correction request was needed. A clearly labelled synthetic review and acceptance persisted plan 1 in the disposable SQLite database for verification only. This is not qualified human review for real-world use.

The athlete facts match the [previous persisted comparison plan](../.training-evaluation/back_to_basics_20261220/accepted-plan.json) (32-year-old intermediate, full gym, four days, 60 preferred minutes, no specific priority or measured loads). Only the synthetic start date changed, from 21 to 22 December 2026. Both plans repeat the initial week for six weeks, without automatic progression.

## Actual new weekly workout

Each entry shows **working sets × reps / rest / RIR**. The stored plan also includes 27 warm-up sets per week; all load targets are unknown. Wednesday, Saturday and Sunday are rest placeholders. [Full persisted workout](../.training-evaluation/initial_simplified_20261221/accepted-plan.json).

| Day / estimated duration | Exercises in order |
| --- | --- |
| **Mon / 47.30 min** | Barbell bench press **3×6–10 / 150 s / RIR 2**; lat pulldown **3×8–12 / 120 s / 2**; chest-supported dumbbell row **3×8–12 / 120 s / 2**; dumbbell shoulder press **2×8–12 / 120 s / 2**; cable lateral raise **2×12–20 / 75 s / 2**; triceps pushdown **2×10–15 / 75 s / 2**. |
| **Tue / 41.55 min** | Hack squat **3×8–12 / 150 s / 2**; barbell Romanian deadlift **3×8–10 / 150 s / 3**; seated leg curl **3×10–15 / 90 s / 2**; leg extension **2×10–15 / 90 s / 2**; seated calf raise **3×10–15 / 75 s / 2**. |
| **Thu / 42.30 min** | Incline dumbbell press **3×8–12 / 120 s / 2**; machine row **3×8–12 / 120 s / 2**; assisted pull-up **2×8–12 / 120 s / 2**; face pull **2×12–20 / 75 s / 2**; cable curl **2×10–15 / 75 s / 2**; dumbbell triceps extension **2×10–15 / 75 s / 2**. |
| **Fri / 41.30 min** | Leg press **3×8–12 / 150 s / 2**; dumbbell Romanian deadlift **3×8–12 / 120 s / 3**; lying leg curl **2×10–15 / 90 s / 2**; hip thrust **2×8–12 / 120 s / 2**; standing calf raise **3×10–15 / 75 s / 2**. |

## Measured comparison

| Measure | Previous generator | Simplified generator |
| --- | ---: | ---: |
| Provider requests | 3 | **1** |
| Input / output / total tokens | 39,390 / 4,554 / 43,944 | **7,661 / 2,992 / 10,653** |
| Usage-derived cost, USD | 0.007179000 | **0.002453550** |
| Conservative accounted cost, USD | 0.007896900 | **0.002698905** |
| Recorded provider time, seconds | 36.428 summed | **20.771** |
| Weekly working / warm-up sets | 79 / 24 | **56 / 27** |
| Weekly exercise slots | 25 | **22** |
| Mon / Tue / Thu / Fri, minutes | 69.75 / 48.25 / 64.60 / 53.35 | **47.30 / 41.55 / 42.30 / 41.30** |
| Total estimated training minutes / 240 preferred | 235.95 | **172.45** |

Costs are local usage-rate calculations, **not invoices**. The USD **1.19625** approval is complete and provides no permission for another request. The new run used 75.8% fewer tokens, 65.8% less conservative accounted cost and 43.0% less recorded provider time. These are one-run comparisons, not model performance estimates. [Exact comparison metrics](../.training-evaluation/initial_simplified_20261221/comparison-metrics.json).

| Direct weekly muscle sets (catalogue accounting) | Previous | New |
| --- | ---: | ---: |
| Chest / lats / upper back | 13 / 3 / 8 | **6 / 5 / 6** |
| Front / side / rear delts | 3 / 6 / 0 | **2 / 2 / 2** |
| Biceps / triceps | 6 / 6 | **2 / 4** |
| Quads / hamstrings / glutes | 14 / 10 / 14 | **8 / 11 / 14** |
| Calves / core | 6 / 4 | **6 / 0** |

## Quality findings

- **Exercise selection:** The new plan retains barbell bench and major pulls, now includes previously pruned lat pulldown and incline dumbbell press, and adds face pulls credited to rear delts. It also uses Romanian deadlifts twice weekly plus leg curls and a hip thrust, with no stated posterior-chain priority. A coach should assess whether that allocation displaces more useful chest, quad, side-delt or core work for this individual.
- **Volume and coverage:** The prior plan concentrated 79 working sets and exceeded preferred time on two days. The new 56-set plan avoids that concentration, but direct chest sets fell **13→6**, quads **14→8**, side delts **6→2**, biceps **6→2**, and core **4→0**. Rear delts improved **0→2**. Supporting credits and real exercise stimulus are approximate; no universal minimum can settle suitability. Reps, rests and RIR are coherent as a starting proposal, while loads and actual recovery remain unknown.
- **Preferred duration: FAIL to demonstrate improved use of time.** Every new session is below the 60-minute preference, but by **12.7–18.7 minutes**. Only 172.45 of 240 preferred weekly minutes are programmed. The prompt change prevented overrun in this case but did not achieve a reasonably full session. The unchanged validator treats preferred duration as a contextual observation and checks the hard ceiling; it did not reject these short sessions. Do not call this a quality win without individual review.

## Evidence and verification

[Exact recorded AI input](../.training-evaluation/initial_simplified_20261221/actual-initial-request.json), [raw response](../.training-evaluation/initial_simplified_20261221/actual-initial-response.json), [usage](../.training-evaluation/initial_simplified_20261221/actual-initial-usage.json), [candidate](../.training-evaluation/initial_simplified_20261221/candidate.json), [validation](../.training-evaluation/initial_simplified_20261221/validation.json), and [run/acceptance record](../.training-evaluation/initial_simplified_20261221/actual-run-summary.json) are retained separately from the earlier run. A provider-blocked offline replay matched the persisted validation exactly. Exercise identities, working sets and calculated durations in **all six persisted weeks** matched validation. The isolated store contains one accepted synthetic plan, 42 dated workout rows, 132 exercise rows, one accounted provider request, and no correction request. Existing application tests were already provider-free verified before this run; no source or production change followed it.

**Remaining limitation:** This single synthetic comparison does not establish physiological effectiveness or individual suitability. Qualified human review is required before using either programme with a real athlete. No additional generation, deployment, push or production modification occurred.
