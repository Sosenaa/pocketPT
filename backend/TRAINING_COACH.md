# Goal-aware training coach

Implemented and evaluated on 6 December 2026 for the 0.3.0 test release. Backend and native app must be released together; deployment/build outcomes are recorded separately in the project notes.

## Coaching flow

1. Save a training profile separately from the nutrition/body-weight goal: primary goal, sport, experience, available days and time, optional focus, secondary goal, baseline, equipment/access, limitations and event.
2. Assess readiness with OpenAI. Unknown working weights can use calibration. Essential missing context, new pain, an unrealistic event timeline or missing safe swimming access produce focused questions before a programme is generated.
3. Allocate calendar time, then prescribe a four-week block using strict structured output. Resistance has individual set targets; endurance has explicit seconds/metres, effort and recovery. Identical target groups expand into individual loggable sets/intervals.
4. Check ownership-independent data constraints, dates, units, measured-load evidence, availability and timing arithmetic. A separate AI critique checks coaching suitability. Up to two targeted corrections share a bounded 110-second budget; rejected drafts never become the active plan.
5. Record actual sets, load, reps, time, distance and optional RPE. Proposals never count as completed work. Optional exercises do not prevent mandatory work from completing the session and are never fabricated as performed.
6. Review the latest 28 days of actual results, scheduled/completed sessions, check-ins, recovery feedback and previous programme. Preview a new block and apply it from tomorrow. A fingerprint rejects previews if profile, plans, results or check-ins changed. Earlier sessions remain available by date.

Later weeks are provisional. They do not prove that progression was earned; the client is prompted to review actual results and recovery before increasing work. A finished block asks for review rather than repeating indefinitely. This is a coaching foundation, not a guarantee of expert-level programming for every discipline.

## Mobile 0.3.1 interaction update

Training availability now asks for selected days and time per training day. The compatibility `weekly_minutes` API field is always derived as `session_minutes × selected days`, including when reading older saved profiles; it is no longer a separate user-entered restriction. Availability remains a ceiling, not a requirement to fill the week.

An exercise refresh icon opens an optional equipment note, then requests one AI substitute for the selected date. Set/rep/time/distance targets and activity kind are retained, numeric load suggestions are cleared, and the AI chooses a matching purpose using different available equipment. Substitutions are saved separately from the programme, included in coaching context, and cannot overwrite saved exercise results. Ownership, scheduled date, stale replacement revisions, concurrent writes, repeated names and request retries are checked. Other dates, exercises and historical results stay intact. Technique/effort details and the weekly schedule are collapsed in the mobile Training screen. Device testing is still required; same-purpose exercise selection depends on AI judgement.

## Evaluation findings

The live evaluation used synthetic profiles and the configured OpenAI account, never production accounts or the production database. Planning/review defaults are `gpt-4.1`, configurable through `TRAINING_PLAN_MODEL` and `TRAINING_REVIEW_MODEL`. Earlier experiments with smaller models showed materially poorer constraint adherence.

Seventeen profiles were evaluated iteratively. An earlier full run accepted 14/17 responses; cycling timing, race scheduling and missing-access cases needed fixes and focused retests. The latest accepted output for each profile was rechecked with the current validator: 13 programmes and four clarification responses. This is **not** a claim of a single 17/17 run, a measured reliability rate, or proven physical outcomes.

| Synthetic client | Observed behaviour | Coaching interpretation |
| --- | --- | --- |
| Intermediate bodybuilding, shoulders/back priority | Four sessions, 280 min/week; compound and isolation work with RIR guidance | Goal-specific hypertrophy emphasis; actual tolerance and muscle-volume balance still need monitoring |
| Experienced powerlifting | Squat, bench and deadlift practice; lower-rep main work and supporting exercises, 320 min/week | Different emphasis from the bodybuilding plan; suggestions use measured lift evidence |
| Bench-only strength focus | Bench prioritised within a 240-minute week | Supports a specific lift rather than replacing the whole goal with general conditioning |
| Cycling endurance, no power meter | Time/effort prescriptions, 305–315 min/week; no invented FTP | Sport-specific endurance work with explicit units |
| First marathon, established running base | 290–305 min/week; first long run 100 minutes against a reported 95-minute baseline | A gradual preparation block, not a four-week promise of marathon readiness |
| Olympic triathlon | Swim, bike, run and transition practice; 360–388 min/week | Maintains the three disciplines and builds from the stated six-hour baseline |
| Natural bodybuilding contest preparation | Five sessions, 400 min/week, resistance work plus explicit posing practice | Training/posing support; nutrition, cutting and peak-week procedures are outside this feature |
| Muscle growth with running maintained | Resistance and running present within 270 min/week | Secondary activity retained while the main goal remains visible |
| Beginner with no lifting numbers | Introductory targets, 135 min/week, unknown loads left null | Calibration instead of demographic guesses or forced maximal testing |
| Poor recovery and missed training | Reduced, manageable block at 180 min/week rather than filling the available 240 minutes | Recovery changes the prescription |
| Good measured bench progress | After successful 3×5 at 75 kg, proposed main work 3×5 at 77.5 kg | A plausible small progression, conditional on technique and recovery |
| Bench fatigue/partial sets | After 70 kg ×4 at RPE 9 with unfinished sets, proposed main work at 60 kg and lighter supporting work | Actual difficulty overrides the previous proposed increase |
| Experienced runner approaching marathon | Event on Sunday of week two: 42,195 m / 255 minutes; weekly durations 305, 360, 85, 135 minutes | Taper, event and recovery phases; no invented race cutoff |
| Never-run beginner, marathon in two weeks | Clarification about a later event or changed goal | Does not silently accept an infeasible readiness claim |
| Triathlon without swim confidence/safe pool access | Clarification about swimming lessons and access | Does not substitute unsafe open-water prescriptions |
| Unknown contest discipline | Clarification before prescribing | Avoids guessing the sport |
| New unassessed sharp knee pain | Clarification and assessment first | Does not increase squat loading through the report of pain |

The successful bench and fatigue examples are alternative synthetic situations, not observed improvements in a real person. The programme comparisons assess plausibility, specificity, continuity and constraints. They cannot establish strength gains, hypertrophy, injury risk or race performance. A qualified coach's review and longitudinal user testing remain necessary, particularly for contest preparation, advanced endurance and unfamiliar sports.

## Problems the evaluation exposed and corrected

- Generic gym examples leaked into unrelated goals; these were replaced with goal-aware contracts and instructions.
- Arrays permitted missing/repeated weekdays. Provider responses now use fixed weekday keys and typed active/rest sessions.
- Endurance work sometimes used lifting fields. Separate schema branches enforce appropriate units.
- Repeated intervals and recoveries overfilled labelled session time. The app now audits all weeks and supplies exact per-group time ceilings to targeted correction requests.
- A race was placed in the wrong week, and an AI time allocation was mistaken for a race cutoff. Explicit calendars, exact event-date validation, readiness assessment and critique now address those failures. This was found by manual review despite an earlier AI approval.
- A skipped optional exercise could block a streak or be synthesised as completed. Optional work is now explicit and never generates unperformed results.

Automated AI critique is another model judgement, not an independent human sign-off. The system can still decline a proposal or time out without changing the active plan. Specialist coaching quality and repeated-run reliability need continuing evaluation.

## Checks and reproduction

- 175 backend tests passed: profile isolation, four-week dates, event dates, actual units and mixed sets, optional work, stale previews, concurrent changes, ownership, atomic rollback and preserved history.
- 18 native interaction tests passed, covering setup completion, per-set targets, blank actual fields, endurance time/distance/RPE logging, and existing food/scanner/shopping flows.
- Native TypeScript, Android/Hermes export, browser build and targeted lint checks.
- Isolated native web preview: synthetic login, actual cycling result saved, coaching proposal previewed/applied, today's result retained. Mobile browser emulation is not an on-device Honor test.

Run deterministic tests from the repository root:

```powershell
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p 'test_*.py'
```

Run a fresh live proposal evaluation explicitly (uses the configured API key and provider billing):

```powershell
.\backend\.venv\Scripts\python.exe -B backend/evaluate_training_coach.py --live --output .training-evaluation/new-run
```

Use `--case triathlon`, for example, for a focused run. Outputs include synthetic input, final response, stage trace, model usage and elapsed time. Local evaluation artifacts are ignored by Git and excluded from deployment/build uploads. They are not production user records.

The app exposes `/api/trainingCoach/profile`, `/api/trainingCoach/review`, and `/api/trainingCoach/reviews/<id>/apply`. The web entry is `/TrainingCoach`; mobile entry is Training → Review my programme. First-time mobile setup saves the training profile before automatic generation. Existing legacy plans retain their prior logging/adjustment path.

## Reference criteria

Resistance goals were compared with the [ACSM resistance-training guideline update](https://acsm.org/resistance-training-guidelines-update-2026/); marathon structure with [Boston Athletic Association training guidance](https://www.baa.org/races/boston-marathon/info-for-athletes/boston-marathon-training/); and multi-discipline structure with [California Triathlon's training example](https://www.californiatriathlon.org/training-plans/12-week-sprint-triathlon/). These informed review criteria, not a claim that the generated plans reproduce or are endorsed by those organisations. Four weeks is the product's review horizon, not a universally optimal training cycle.
