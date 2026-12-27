# Initial generator independent review

**Review failed. The conditional GPT-6 Luna Low test stopped before dispatch.** This review used **0 live calls, 0 billed tokens and USD 0.00**. It created no spending grant or live candidate. The workout below comes from the previously recorded synthetic run and was replayed offline for this review.

## Findings that blocked the live test

1. **The mobile review screen crashes when it opens a new candidate.** The new storage record supplies a phase ID, purpose and four-week window. The existing React Native component calls `p.exit_criteria.map(...)` on that phase. Executing the screen's expression with the new shape reproduced `TypeError: Cannot read properties of undefined (reading 'map')`. The backend can deliver a candidate, but the ordinary mobile path to viewing its workout and reaching the acceptance controls breaks. [Storage record](../backend/coaching/private_alpha/generation.py#L108) · [Mobile renderer](../pocketpt-mobile/src/HypertrophyCoachScreen.tsx#L21) · [Candidate screen](../pocketpt-mobile/src/HypertrophyCoachScreen.tsx#L142)
2. **A workout can pass while the model still asks an essential readiness question.** The historical validator rejects a `programme` with a nonempty `questions` array. The new validator accepts that combination and projects an empty questions array into the review block. Adding “Does loaded knee flexion cause pain? Confirm before prescribing.” to the recorded 64-set proposal reproduced `valid_awaiting_qualitative_review` with zero mandatory failures. This is a decision-consistency safeguard, separate from the existing saved-screening and reported-concern holds. [Historical check](../backend/coaching/private_alpha/frozen.py#L80) · [Current decision handling](../backend/coaching/private_alpha/generation.py#L207) · [Workout projection](../backend/coaching/private_alpha/frozen.py#L45)
3. **A reviewed repeat loses its validation contract before acceptance.** The repeat import uses the source candidate's contract but omits it from the new bundle. Acceptance reads the new bundle and therefore selects the historical validator. In the isolated shared-account fixture, with repeat eligibility supplied to exercise that branch, the repeat reached `validated_pending_human_review` and explicit acceptance failed with HTTP 422. The source plan stayed active. The repeat made zero live calls. [Repeat generation](../backend/coaching/private_alpha/generation.py#L595) · [Import provenance](../backend/coaching/private_alpha/service.py#L203) · [Acceptance revalidation](../backend/coaching/private_alpha/service.py#L322)

The review confirmed the single weekly prescription schema, one conditional correction, advisory volume and preferred time, and mandatory eligibility and explicit day limits. The spending path still requires a fresh job-bound grant, reserves USD 0.598125 before each call under the existing USD 1.19625 two-call cap, retains unknown reservations and disables SDK retries. Generation itself still leaves acceptance to an explicit application action. **47 focused provider-free tests passed** using the backend virtual environment, including frozen parity and explicit time limits. The probes above cover paths those tests did not exercise. [Dispatch and ledger](../backend/coaching/private_alpha/generation.py#L489) · [Original correction report](INITIAL_GENERATION_CORRECTION_REPORT.md)

## Complete recorded workout replay

Same synthetic athlete as the previous experiments. The profile records age 32, intermediate experience, a full gym, a hypertrophy goal, availability on Monday, Tuesday, Thursday and Friday, and a 60-minute preference. The fixture has no ranked muscle or lift priority, exercise avoids, recorded limitations or measured starting loads. The original empty proposal reproduced `no_training`. Its recorded correction reproduced **zero mandatory failures, 64 working sets and 26 warm-up sets**. Advisories covered productive time on all four days and whole-week review. [Replay summary](../.training-evaluation/initial_rule_correction_20261221/offline-replay-summary.json) · [Full proposal](../.training-evaluation/initial_brief_20261221/correction-proposal.json) · [Full projection](../.training-evaluation/initial_brief_20261221/correction-validation.json)

Entries show **working sets × reps / rest in seconds** in exercise order. All working sets target 2 reps in reserve. `+N W` denotes warm-up sets before the working sets, each with 5 reps, 60 seconds rest and 5 reps in reserve. Wednesday, Saturday and Sunday are rest days. All loads are unspecified.

| Day | Estimated minutes | Complete exercise order and prescription |
| --- | ---: | --- |
| Monday | 52.3 | Barbell bench press **3×6–10 / 150** +2 W, chest-supported dumbbell row **3×8–12 / 120** +2 W, lat pulldown **3×8–12 / 120** +2 W, dumbbell shoulder press **2×8–12 / 120** +2 W, cable lateral raise **3×12–20 / 60**, rope triceps pushdown **2×10–15 / 60**, cable curl **2×10–15 / 60** |
| Tuesday | 41.0 | Barbell back squat **3×6–10 / 180** +2 W, barbell Romanian deadlift **3×8–10 / 150** +2 W, leg extension **2×10–15 / 75**, seated leg curl **3×10–15 / 75**, standing calf raise **3×10–15 / 60** +1 W |
| Thursday | 49.9 | Incline dumbbell press **3×8–12 / 120** +2 W, machine seated row **3×8–12 / 120** +2 W, assisted pull-up **3×8–12 / 120** +2 W, pec deck **2×10–15 / 75**, machine lateral raise **3×12–20 / 60** +1 W, EZ-bar curl **2×10–15 / 60**, dumbbell overhead triceps extension **2×10–15 / 60** |
| Friday | 40.8 | Leg press **3×8–12 / 150** +2 W, barbell hip thrust **3×8–12 / 120** +2 W, lying leg curl **3×10–15 / 75** +1 W, dumbbell split squat **2×8–12 / 90**, seated calf raise **3×10–15 / 60** +1 W |

Weekly direct/supporting working-set credits by muscle are chest **8/0**, lats **6/6**, upper back **6/6**, front delts **2/6**, side delts **6/2**, rear delts **0/0**, biceps **4/12**, triceps **4/8**, quads **10/0**, hamstrings **9/0**, glutes **14/0**, calves **6/0** and core **0/0**. Catalogue credits can count a set toward more than one muscle.

## Comparison with prior generations

| Historical run | Working sets | Estimated minutes | Calls | Input / output tokens | Usage-derived / accounted USD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original generator | 79 | 235.95 | 3 | 39,390 / 4,554 | 0.007179000 / 0.007896900 |
| First simplified generator | 56 | 172.45 | 1 | 7,661 / 2,992 | 0.002453550 / 0.002698905 |
| Improved brief, recorded correction replayed here | 64 | 184.00 | 2 | 16,750 / 3,309 | 0.003748100 / 0.004122910 |

The historical costs are calculated from recorded usage. The improved-brief totals include its empty first response and its complete correction, which the historical roadmap gate rejected. The current offline replay generated no new provider usage. [Historical three-way comparison and accounting](INITIAL_COACHING_BRIEF_THREE_WAY.md)

The recorded correction fits the athlete's gym and available days and uses an upper/lower split with the main lifts first. Against the first simplified workout, it increases direct chest work from 6 to 8 sets, quads from 8 to 10, side delts from 2 to 6 and biceps from 2 to 4. It replaces the second Romanian deadlift with hip thrusts and split squats, with 14 direct glute sets across the week. Rear-delt and core work receive zero direct catalogue credit. Each upper or lower session has at least two days before the same split recurs. Individual recovery and useful starting loads remain unknown.

All four sessions fit within the 60-minute preference. The week uses 184 of 240 preferred minutes, about 12 more than the first simplified workout. Both lower sessions leave about 19 minutes available and the recorded reasons give little athlete-specific explanation. These are coaching observations. There was no new live result to assess for personalisation or compare with the historical workouts.
