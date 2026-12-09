# Stage 5 synthetic longitudinal evidence

**Scripted software evaluation only. No physiological predictions, real athlete outcomes, live AI or qualified-coach approval.**

12 isolated athletes × 26 weeks; 312 review points; zero failures in this final matrix.

| Scenario | Reviews | Decisions | Measured anchor revisions | Old dated history |
|---|---:|---|---:|---|
| successful_progression | 26 | progress: 26 | 0 | True |
| performance_plateau | 26 | progress: 4, maintain: 4, assess_plateau: 18 | 1 | True |
| poor_recovery | 26 | progress: 20, reduce: 1, maintain: 4, transition: 1 | 1 | True |
| insufficient_stimulus | 26 | progress: 25, maintain: 1 | 0 | True |
| missed_sessions | 26 | maintain: 4, transition: 1, progress: 21 | 0 | True |
| reduced_availability | 26 | progress: 25, revise_roadmap: 1 | 1 | True |
| equipment_change | 26 | progress: 25, substitute: 1 | 0 | True |
| muscle_priority | 26 | progress: 24, revise_roadmap: 2 | 0 | True |
| extended_interruption | 26 | progress: 20, maintain: 4, recalibrate: 1, transition: 1 | 1 | True |
| conflicting_evidence | 26 | progress: 22, assess_conflict: 3, maintain: 1 | 0 | True |
| incomplete_logs | 26 | progress: 22, maintain: 4 | 0 | True |
| phase_transitions | 26 | maintain: 1, transition: 3, progress: 22 | 0 | True |

Every review used real APIs, validators, owned storage, set logging and explicit future acceptance. Initial proposals used mock providers; adaptive reviews made zero provider tasks. Historical equality excludes only the compatibility API’s computed current-profile-status label, retaining every dated prescription and actual-set field.

## Decisions and complete programme examples

Below: initial full weeks for every athlete, plus the first accepted programme for each demonstrated action. Complete review histories, before/after targets, references, workload ledgers, roadmap phases and failures are in `longitudinal-complete.json.gz` and the retained attempt archives. No unsuccessful attempts were removed.

## successful_progression

Synthetic intermediate; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority balanced. Reported baseline: Synthetic reported regular resistance training with good recovery, no known limitations.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.

### initial — initial proposal

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## performance_plateau

Synthetic advanced; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority Chest. Reported baseline: Synthetic: 12 chest sets per week, regular lifting and good recovery.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 4, maintain: Current performance supports maintaining useful training; no justified dose change is identified.
- Week 5, assess_plateau: Comparable performance plateau needs assessment; more work is not assumed to solve it.

### initial — initial proposal

Block horizon: 6 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (43 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Assisted Pull-up / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Hack Squat / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Seated Calf Raise / accessory | 5 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Cable Crunch / accessory | 3 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 5 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 6 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 6 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (43 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Assisted Pull-up / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Hack Squat / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Seated Calf Raise / accessory | 5 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Cable Crunch / accessory | 3 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 5 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 6 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-9 — maintain

Block horizon: 6 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (45 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Assisted Pull-up / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Close-grip Push-up / isolation | 1 × 11–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Close-grip Push-up / isolation | 1 × 11–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Hack Squat / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Seated Calf Raise / accessory | 5 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Cable Crunch / accessory | 3 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Pec Deck / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Pec Deck / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Resistance Band Curl / isolation | 1 × 11–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Resistance Band Curl / isolation | 1 × 11–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 6 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## poor_recovery

Synthetic intermediate; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority balanced. Reported baseline: Synthetic reported regular resistance training with good recovery, no known limitations.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 5, reduce: A reported recovery concern warrants a bounded reduction, not extra volume to solve a plateau.
- Week 6, maintain: Remain at the manageable recovery prescription and clarify persistent concerns. Continue the same prescription after explicit acceptance.
- Week 10, transition: The phase evidence-review milestone is met; retain current useful exercises and workload during the strategic transition.

### initial — initial proposal

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-5 — reduce

Block horizon: 1 weeks. Current phase: `recovery-6`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (33 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Close-grip Push-up / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Close-grip Push-up / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Leg Extension / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Pec Deck / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Resistance Band Curl / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Resistance Band Curl / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.
- `recovery-6`: Recovery based on actual response and reported constraints. Horizon 1 weeks — Use an early evidence review because tolerance or recovery changed. Milestones: Establish repeated manageable performance before changing demand.

### week-6 — maintain

Block horizon: 1 weeks. Current phase: `recovery-6`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (33 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Close-grip Push-up / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Close-grip Push-up / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Leg Extension / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Pec Deck / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Resistance Band Curl / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Resistance Band Curl / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.
- `recovery-6`: Recovery based on actual response and reported constraints. Horizon 1 weeks — Use an early evidence review because tolerance or recovery changed. Milestones: Establish repeated manageable performance before changing demand.

### week-10 — transition

Block horizon: 3 weeks. Current phase: `develop`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (33 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Close-grip Push-up / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (33 min) | Close-grip Push-up / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Leg Extension / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Pec Deck / isolation | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Resistance Band Curl / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Resistance Band Curl / isolation | 1 × 12–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (31 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 27.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 27.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (30 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 27.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.
- `recovery-6`: Recovery based on actual response and reported constraints. Horizon 1 weeks — Use an early evidence review because tolerance or recovery changed. Milestones: Establish repeated manageable performance before changing demand.

## insufficient_stimulus

Synthetic intermediate; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority balanced. Reported baseline: Synthetic reported regular resistance training with good recovery, no known limitations.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 4, maintain: Current performance supports maintaining useful training; no justified dose change is identified.

### initial — initial proposal

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## missed_sessions

Synthetic beginner; Monday, Wednesday, Friday; 45 minutes/day; priority balanced. Reported baseline: not sure

- Week 1, maintain: Retain the manageable current prescription until repeated current-phase evidence supports transition. Continue the same prescription after explicit acceptance.
- Week 2, transition: The phase evidence-review milestone is met; retain current useful exercises and workload during the strategic transition.
- Week 3, progress: Specific comparable results support these targeted edits; completion alone is insufficient.

### initial — initial proposal

Block horizon: 1 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (32 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Assisted Pull-up / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 1 weeks — Review the uncertain baseline early. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — maintain

Block horizon: 1 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (32 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Assisted Pull-up / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 1 weeks — Review the uncertain baseline early. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-2 — transition

Block horizon: 3 weeks. Current phase: `develop`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (32 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Assisted Pull-up / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 1 weeks — Review the uncertain baseline early. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-3 — progress

Block horizon: 3 weeks. Current phase: `develop`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (32 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Assisted Pull-up / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 1 weeks — Review the uncertain baseline early. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## reduced_availability

Synthetic intermediate; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority balanced. Reported baseline: Synthetic reported regular resistance training with good recovery, no known limitations.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 7, revise_roadmap: Changed facilities or availability require a feasible future prescription; no missed work is added as catch-up.

### initial — initial proposal

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-7 — revise_roadmap

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (45 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Leg Extension / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Pec Deck / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Resistance Band Curl / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 37.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (45 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 30 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday | Rest | — | — | — | — |
| Thursday (45 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 37.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 37.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 37.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 37.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (45 min) | Pec Deck / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Use manageable controlled technique; calibrate the new activity. |
| Friday | Rest | — | — | — | — |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## equipment_change

Synthetic intermediate; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority balanced. Reported baseline: Synthetic reported regular resistance training with good recovery, no known limitations.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 8, substitute: Changed facilities or availability require a feasible future prescription; no missed work is added as catch-up.

### initial — initial proposal

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-8 — substitute

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (38 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Dumbbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 40 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 40 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 40 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 40 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 40 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 40 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Leg Extension / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Leg Extension / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Resistance Band Curl / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Resistance Band Curl / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Dumbbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Dumbbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Dumbbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (39 min) | Dumbbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (36 min) | Dumbbell Shoulder Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Dumbbell Shoulder Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Dumbbell Shoulder Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 40 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 40 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Pec Deck / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Pec Deck / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (36 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 40 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 40 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 40 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 40 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 40 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 40 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 40 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 40 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (40 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## muscle_priority

Synthetic advanced; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority Chest. Reported baseline: Synthetic: 12 chest sets per week, regular lifting and good recovery.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 7, revise_roadmap: The muscle priority changed; revise the strategic emphasis before increasing workload.

### initial — initial proposal

Block horizon: 6 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (43 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Assisted Pull-up / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Hack Squat / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Seated Calf Raise / accessory | 5 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Cable Crunch / accessory | 3 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 5 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 6 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 6 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (43 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Assisted Pull-up / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Hack Squat / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Seated Calf Raise / accessory | 5 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Cable Crunch / accessory | 3 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 5 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 6 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-7 — revise_roadmap

Block horizon: 6 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (43 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Assisted Pull-up / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (43 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Hack Squat / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Leg Extension / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Seated Calf Raise / accessory | 5 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (47 min) | Cable Crunch / accessory | 3 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Pec Deck / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Pec Deck / isolation | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 1 × 9–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 1 × 9–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Assisted Pull-up / primary_compound | 1 × 9–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Resistance Band Curl / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Resistance Band Curl / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (43 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 30 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 37.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 30 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 30 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 30 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 30 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 30 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (42 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 30 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Develop the reported Balanced muscle priority within demonstrated tolerance. Horizon 6 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## extended_interruption

Synthetic intermediate; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority balanced. Reported baseline: Synthetic reported regular resistance training with good recovery, no known limitations.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 8, maintain: Maintain: missing measurements or uncertain recovery/technique do not earn progression.
- Week 10, recalibrate: A reported interruption requires calibration; absence of logs alone would not imply a break.
- Week 13, transition: The phase evidence-review milestone is met; retain current useful exercises and workload during the strategic transition.

### initial — initial proposal

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-10 — recalibrate

Block horizon: 1 weeks. Current phase: `calibration-9`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (26 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Leg Extension / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (24 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Pec Deck / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Resistance Band Curl / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.
- `calibration-9`: Calibration based on actual response and reported constraints. Horizon 1 weeks — Use an early evidence review because tolerance or recovery changed. Milestones: Establish repeated manageable performance before changing demand.

### week-11 — maintain

Block horizon: 1 weeks. Current phase: `calibration-9`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (26 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Leg Extension / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (24 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Pec Deck / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Resistance Band Curl / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.
- `calibration-9`: Calibration based on actual response and reported constraints. Horizon 1 weeks — Use an early evidence review because tolerance or recovery changed. Milestones: Establish repeated manageable performance before changing demand.

### week-13 — transition

Block horizon: 3 weeks. Current phase: `develop`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (26 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (26 min) | Close-grip Push-up / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Leg Extension / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Seated Calf Raise / accessory | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (24 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Pec Deck / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Resistance Band Curl / isolation | 1 × 13–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (24 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (26 min) | Cable Crunch / accessory | 1 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.
- `calibration-9`: Calibration based on actual response and reported constraints. Horizon 1 weeks — Use an early evidence review because tolerance or recovery changed. Milestones: Establish repeated manageable performance before changing demand.

## conflicting_evidence

Synthetic intermediate; Monday, Wednesday, Friday; 60 minutes/day; priority balanced. Reported baseline: Synthetic reported regular resistance training with good recovery, no known limitations.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 9, assess_conflict: High recorded effort conflicts with the reassuring report; hold targets until the report is clarified.
- Week 12, maintain: Maintain: missing measurements or uncertain recovery/technique do not earn progression. Continue the same prescription after explicit acceptance.

### initial — initial proposal

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (52 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Seated Calf Raise / accessory | 5 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Standing Calf Raise / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Cable Crunch / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (50 min) | Barbell Romanian Deadlift / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Hack Squat / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Cable Crunch / accessory | 5 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (45 min) | Incline Dumbbell Press / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Lying Leg Curl / isolation | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (52 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Seated Calf Raise / accessory | 5 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Standing Calf Raise / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Cable Crunch / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (50 min) | Barbell Romanian Deadlift / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Hack Squat / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Cable Crunch / accessory | 5 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (45 min) | Incline Dumbbell Press / primary_compound | 5 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Lying Leg Curl / isolation | 3 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-12 — maintain

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (52 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Standing Calf Raise / accessory | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (52 min) | Cable Crunch / accessory | 1 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (50 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Hack Squat / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (50 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (45 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Resistance Band Curl / isolation | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Resistance Band Curl / isolation | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Close-grip Push-up / isolation | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (45 min) | Close-grip Push-up / isolation | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## incomplete_logs

Synthetic intermediate; Monday, Tuesday, Thursday, Friday; 60 minutes/day; priority balanced. Reported baseline: Synthetic reported regular resistance training with good recovery, no known limitations.

- Week 1, progress: Specific comparable results support these targeted edits; completion alone is insufficient.
- Week 9, maintain: Maintain: missing measurements or uncertain recovery/technique do not earn progression.

### initial — initial proposal

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — progress

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 7–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 25 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-11 — maintain

Block horizon: 3 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (40 min) | Incline Dumbbell Press / primary_compound | 4 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Barbell Overhead Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Chest Supported Dumbbell Row / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 42.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 42.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (40 min) | Close-grip Push-up / isolation | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Barbell Romanian Deadlift / primary_compound | 3 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Leg Extension / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 42.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 42.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday (38 min) | Cable Crunch / accessory | 2 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday | Rest | — | — | — | — |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Pec Deck / isolation | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Assisted Pull-up / primary_compound | 1 × 10–10 (working) | Unknown / calibrate | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Resistance Band Curl / isolation | 1 × 14–15 (working) | Unknown / calibrate | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 42.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday (38 min) | Machine Lateral Raise / isolation | 1 × 10–15 (working) | 42.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 42.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 32.5 kg (scripted evidence) | 120 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 42.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Lying Leg Curl / isolation | 1 × 10–15 (working) | 42.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Seated Calf Raise / accessory | 1 × 10–15 (working) | 32.5 kg (scripted evidence) | 75 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (36 min) | Cable Crunch / accessory | 1 × 8–12 (working) | 32.5 kg (scripted evidence) | 60 s | Leave 2 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 3 weeks — Use a stable repeated exposure window based on the reported established routine, with earlier concern review. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

## phase_transitions

Synthetic beginner; Monday, Wednesday, Friday; 45 minutes/day; priority balanced. Reported baseline: not sure

- Week 1, maintain: Retain the manageable current prescription until repeated current-phase evidence supports transition. Continue the same prescription after explicit acceptance.
- Week 2, transition: The phase evidence-review milestone is met; retain current useful exercises and workload during the strategic transition.
- Week 3, progress: Specific comparable results support these targeted edits; completion alone is insufficient.

### initial — initial proposal

Block horizon: 1 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (32 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Assisted Pull-up / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 1 weeks — Review the uncertain baseline early. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-1 — maintain

Block horizon: 1 weeks. Current phase: `establish`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (32 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Assisted Pull-up / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 1 weeks — Review the uncertain baseline early. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-2 — transition

Block horizon: 3 weeks. Current phase: `develop`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (32 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Assisted Pull-up / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 1 weeks — Review the uncertain baseline early. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.

### week-3 — progress

Block horizon: 3 weeks. Current phase: `develop`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.

| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |
|---|---|---|---|---|---|
| Monday (32 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Machine Lateral Raise / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Monday (32 min) | Seated Calf Raise / accessory | 4 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Tuesday | Rest | — | — | — | — |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Romanian Deadlift / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Assisted Pull-up / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Barbell Overhead Press / primary_compound | 2 × 6–10 (working) | Unknown / calibrate | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Wednesday (31 min) | Cable Crunch / accessory | 4 × 8–12 (working) | Unknown / calibrate | 60 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Thursday | Rest | — | — | — | — |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Incline Dumbbell Press / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Chest Supported Dumbbell Row / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Hack Squat / primary_compound | 1 × 6–10 (working) | 25 kg (scripted evidence) | 120 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Lying Leg Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Resistance Band Curl / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Friday (28 min) | Close-grip Push-up / isolation | 2 × 10–15 (working) | Unknown / calibrate | 75 s | Leave 3 reps in reserve. Use controlled technique and a manageable effort. |
| Saturday | Rest | — | — | — | — |
| Sunday | Rest | — | — | — | — |

Roadmap:

- `establish`: Establish manageable repeatable training and review measured performance. Horizon 1 weeks — Review the uncertain baseline early. Milestones: Record comparable working sets and recovery across the review period.
- `develop`: Continue development using actual response and stable useful exercises. Horizon 3 weeks — This future phase remains provisional until the initial review. Milestones: Compare performance on unchanged exercise variants.
