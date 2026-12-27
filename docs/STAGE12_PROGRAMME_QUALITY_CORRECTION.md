# Stage 12 programme quality correction — 20 December 2026

**Overall: PARTIAL PASS.** The bounded deterministic fixture correction passes the focused workflow and validation checks below. Individual programme quality remains **FAIL / awaiting qualified review**; these synthetic prescriptions are not cleared for real-world use.

## Sealed baseline checked

Read all 90 prescriptions from the sealed Stage 12 export, rather than relying on the review summary. The ZIP SHA-256 remains `48e3901bb25ff150438999fb381c5da6a6c7a57fc9bc44377945a2ee6918743e`. For each same-day adjacent-block comparison, comparing sets of canonical exercise keys yields **28/30 athletes and 212/224 changed day pairs**. The supplied review says 198 changed comparisons; that number is not reproduced by this explicitly stated method and needs reconciliation with the reviewer's counting rule. The other reported findings reproduce: **36/336** templates above preferred time, limited to A05/A06/A27/A28; A19/A20 bench only in block 3; A07/A08 block-1 direct chest/quads/calves **3/3/0**; A11/A12 direct core/calves **16/2**; A13/A14 direct glutes **16**. All 79 progress proposals remain unapplied.

## Fixture decisions and reasons

- The local builder no longer rotates exercise identity merely because a new four-week block starts. It first retains a feasible previous main lift in the same day and pattern. Thus a block boundary alone produces a **hold of exercise identity and working dose**. A genuine equipment, limitation, preference, technique, recovery or validation conflict still requires an individual reason and review before substitution. No such individual substitution was justified in the focused rerun.
- A19/A20's named barbell bench performance benchmark is placed on Monday from block 1 and retained through blocks 2–3, when it is available and passes the existing ceilings. Other pressing remains supporting work.
- Accessory selection fits preferred duration where possible and uses the unchanged hard ceiling if required exposures cannot fit. It avoids a second core accessory in one session and repeated glute accessory allocation after substantial direct glute work. These are fixture choices, not new universal clinical set targets. A05/A06 and A27/A28 now have no preferred-time overrun in the focused outputs.
- A07/A08 still have 3 direct chest sets, 3 quad sets and no direct calf sets in block 1 under strict 30-minute sessions. Adding work without removing another exposure or changing time requires individual review; no arbitrary minimum was imposed. A11/A12's direct core is 10 and calves 2 in the corrected first block. A13/A14's direct glutes are 14. These distributions remain qualitative review items, not validated optimal doses.
- Weekly `progress` notes remain proposals only. A concrete next-block recommendation should compare the *same exercise* across sufficiently complete sessions: achieved working sets and reps at the prescribed range, actual load and unit, RIR/effort, technique, recovery and reported constraints. Repetitions can rise within a range before a small load increment when repeated comparable exposures support it. Missing or partial evidence, uncertain technique, poor recovery or a changed exercise holds progression. The current deterministic next blocks do not implement this per-exercise decision; review and explicit acceptance remain required.
- A16/A26 concern reports still require linked, account-owned explicit synthetic resolution receipts before acceptance. Their historical evidence is retained; this fixture change did not relax concern handling.

## Provider-free verification

| Check | Result |
| --- | --- |
| Focused affected athletes (A05–A08, A11–A14, A19/A20, A27/A28) | **PASS**: 36/36 programme validations had no mandatory failures; 132/132 block/day templates within preferred duration; 0/88 adjacent-block day pairs changed exercise-key sets. |
| A19/A20 bench | **PASS**: present in blocks 1, 2 and 3. |
| P01/P-F02 regressions | **PASS**: 17/17. |
| P-F03 checkpoint regressions | **PASS with limit**: 16 passed, 1 skipped because real hard-link creation is unavailable in this Windows sandbox. |
| Full 30-athlete rerun and professional dose review | **NOT DONE**. Focused synthetic results do not establish clinical quality or real athlete effectiveness. |

Outputs are separately identified under `.training-evaluation/stage12_30athlete_20261219/corrections/stage12_quality_20261220_focus` and `stage12_quality_20261220_anchor`. The first focused invocation had a Windows OneDrive checkpoint replace error after partial progress; its preserved checkpoint resumed successfully. The second run completed all six selected athletes. Both report zero provider calls. The sealed export and its source copy remain unchanged. Only the ignored working fixture scripts changed; no production code, deployment, commit or push was made.
