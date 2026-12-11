# Retained offline baseline programmes

These are ORIGINAL OFFLINE C2/D programmes, not live pilot outputs. No programme was constructed from the rejected live strategy. Exact full returned blocks/weeks remain in matched-baselines.json.


## BALANCED

Synthetic input:
```json
{
  "body_details": {
    "age": 32,
    "weight": 90,
    "height": 174,
    "gender": "male",
    "goal": "gain_muscle",
    "activity": "medium_activity",
    "trainingEnvironment": "full_gym"
  },
  "profile": {
    "primary_goal": "hypertrophy",
    "sport": "resistance",
    "experience": "intermediate",
    "available_days": [
      "Monday",
      "Tuesday",
      "Thursday",
      "Friday"
    ],
    "session_minutes": 60,
    "weekly_minutes": 240,
    "specific_focus": "",
    "secondary_goal": "",
    "baseline": "Synthetic assumption: regular lifting on four days; no measured working loads.",
    "equipment": "",
    "limitations": "",
    "event_type": "",
    "event_date": null
  },
  "effective_from": "2026-12-08",
  "recent_results": [],
  "checkins": [],
  "feedback": "",
  "previous_programme": null,
  "replaces_plan_id": null
}
```

### Stage 6C.2
Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Monday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | band_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | close_grip_push_up / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | leg_extension / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Friday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | face_pull / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 43.75, "Tuesday": 33.5, "Wednesday": 0.0, "Thursday": 42.25, "Friday": 38.75, "Saturday": 0.0, "Sunday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "feasibility": "supported",
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "questions": [],
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "phases": [
    {
      "id": "evidence-review",
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance.",
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "horizon_weeks": 2,
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression."
    }
  ]
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 8,
    "supporting_sets": 4,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "back": {
    "direct_sets": 9,
    "supporting_sets": 2,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "shoulders": {
    "direct_sets": 2,
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "quads": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "hamstrings": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "glutes": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "biceps": {
    "direct_sets": 2,
    "supporting_sets": 9,
    "equivalent_sets": 6.5,
    "frequency": 1
  },
  "triceps": {
    "direct_sets": 4,
    "supporting_sets": 4,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "calves": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  },
  "core": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  }
}
```

Exceptions: []

Independent failure, if any: null

### Stage 6D
Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Monday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | band_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | close_grip_push_up / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | leg_extension / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Friday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | face_pull / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 43.75, "Tuesday": 33.5, "Wednesday": 0.0, "Thursday": 42.25, "Friday": 38.75, "Saturday": 0.0, "Sunday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "feasibility": "supported",
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "questions": [],
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "phases": [
    {
      "id": "evidence-review",
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance.",
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "horizon_weeks": 2,
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression."
    }
  ]
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 8,
    "supporting_sets": 4,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "back": {
    "direct_sets": 9,
    "supporting_sets": 2,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "shoulders": {
    "direct_sets": 2,
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "quads": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "hamstrings": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "glutes": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "biceps": {
    "direct_sets": 2,
    "supporting_sets": 9,
    "equivalent_sets": 6.5,
    "frequency": 1
  },
  "triceps": {
    "direct_sets": 4,
    "supporting_sets": 4,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "calves": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  },
  "core": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  }
}
```

Exceptions: []

Independent failure, if any: null


## LOWER

Synthetic input:
```json
{
  "body_details": {
    "age": 32,
    "weight": 90,
    "height": 174,
    "gender": "male",
    "goal": "gain_muscle",
    "activity": "medium_activity",
    "trainingEnvironment": "full_gym"
  },
  "profile": {
    "primary_goal": "hypertrophy",
    "sport": "resistance",
    "experience": "intermediate",
    "available_days": [
      "Monday",
      "Tuesday",
      "Thursday",
      "Friday"
    ],
    "session_minutes": 60,
    "weekly_minutes": 240,
    "specific_focus": "Legs",
    "secondary_goal": "",
    "baseline": "Synthetic assumption: regular lifting on four days; no measured working loads.",
    "equipment": "",
    "limitations": "",
    "event_type": "",
    "event_date": null
  },
  "effective_from": "2026-12-08",
  "recent_results": [],
  "checkins": [],
  "feedback": "",
  "previous_programme": null,
  "replaces_plan_id": null
}
```

### Stage 6C.2
Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | dead_bug / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | dead_bug / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_overhead_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_overhead_press / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_fly / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_rdl / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | leg_extension / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | leg_extension / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | hanging_leg_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | hanging_leg_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 38.0, "Tuesday": 52.25, "Wednesday": 0.0, "Thursday": 42.25, "Friday": 37.25, "Saturday": 0.0, "Sunday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "feasibility": "supported",
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "questions": [],
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "phases": [
    {
      "id": "evidence-review",
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance.",
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "horizon_weeks": 2,
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression."
    }
  ]
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 9,
    "supporting_sets": 2,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "back": {
    "direct_sets": 12,
    "supporting_sets": 0,
    "equivalent_sets": 12,
    "frequency": 2
  },
  "shoulders": {
    "direct_sets": 2,
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "quads": {
    "direct_sets": 11,
    "supporting_sets": 2,
    "equivalent_sets": 12.0,
    "frequency": 3
  },
  "hamstrings": {
    "direct_sets": 12,
    "supporting_sets": 0,
    "equivalent_sets": 12,
    "frequency": 2
  },
  "glutes": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 3
  },
  "biceps": {
    "direct_sets": 0,
    "supporting_sets": 12,
    "equivalent_sets": 6.0,
    "frequency": 0
  },
  "triceps": {
    "direct_sets": 2,
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "calves": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  },
  "core": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  }
}
```

Exceptions: []

Independent failure, if any: null

### Stage 6D
Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | dead_bug / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | dead_bug / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_overhead_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_overhead_press / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_fly / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_rdl / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | leg_extension / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | leg_extension / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | hanging_leg_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | hanging_leg_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 38.0, "Tuesday": 52.25, "Wednesday": 0.0, "Thursday": 42.25, "Friday": 37.25, "Saturday": 0.0, "Sunday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "feasibility": "supported",
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "questions": [],
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "phases": [
    {
      "id": "evidence-review",
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance.",
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "horizon_weeks": 2,
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression."
    }
  ]
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 9,
    "supporting_sets": 2,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "back": {
    "direct_sets": 12,
    "supporting_sets": 0,
    "equivalent_sets": 12,
    "frequency": 2
  },
  "shoulders": {
    "direct_sets": 2,
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "quads": {
    "direct_sets": 11,
    "supporting_sets": 2,
    "equivalent_sets": 12.0,
    "frequency": 3
  },
  "hamstrings": {
    "direct_sets": 12,
    "supporting_sets": 0,
    "equivalent_sets": 12,
    "frequency": 2
  },
  "glutes": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 3
  },
  "biceps": {
    "direct_sets": 0,
    "supporting_sets": 12,
    "equivalent_sets": 6.0,
    "frequency": 0
  },
  "triceps": {
    "direct_sets": 2,
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "calves": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  },
  "core": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  }
}
```

Exceptions: []

Independent failure, if any: null


## REGIONAL

Synthetic input:
```json
{
  "body_details": {
    "age": 32,
    "weight": 90,
    "height": 174,
    "gender": "male",
    "goal": "gain_muscle",
    "activity": "medium_activity",
    "trainingEnvironment": "full_gym"
  },
  "profile": {
    "primary_goal": "hypertrophy",
    "sport": "resistance",
    "experience": "intermediate",
    "available_days": [
      "Monday",
      "Tuesday",
      "Thursday",
      "Friday"
    ],
    "session_minutes": 60,
    "weekly_minutes": 240,
    "specific_focus": "Side delts",
    "secondary_goal": "",
    "baseline": "Synthetic assumption: regular lifting on four days; no measured working loads.",
    "equipment": "",
    "limitations": "",
    "event_type": "",
    "event_date": null
  },
  "effective_from": "2026-12-08",
  "recent_results": [],
  "checkins": [],
  "feedback": "",
  "previous_programme": null,
  "replaces_plan_id": null
}
```

### Stage 6C.2
Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | back_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | back_squat / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Monday | barbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | barbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | dead_bug / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | dead_bug / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | cable_lateral_raise / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_lateral_raise / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_row / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | machine_chest_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | machine_chest_press / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | cable_lateral_raise / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_lateral_raise / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | assisted_pull_up / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | cable_fly / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | close_grip_push_up / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | close_grip_push_up / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Friday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_split_squat / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | sliding_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 45.0, "Tuesday": 38.5, "Wednesday": 0.0, "Thursday": 52.0, "Friday": 32.25, "Saturday": 0.0, "Sunday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "feasibility": "supported",
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "questions": [],
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "phases": [
    {
      "id": "evidence-review",
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance.",
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "horizon_weeks": 2,
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression."
    }
  ]
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 8,
    "supporting_sets": 4,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "back": {
    "direct_sets": 12,
    "supporting_sets": 0,
    "equivalent_sets": 12,
    "frequency": 2
  },
  "shoulders": {
    "direct_sets": 4,
    "supporting_sets": 8,
    "equivalent_sets": 8.0,
    "frequency": 2
  },
  "quads": {
    "direct_sets": 9,
    "supporting_sets": 2,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "hamstrings": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "glutes": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "biceps": {
    "direct_sets": 0,
    "supporting_sets": 12,
    "equivalent_sets": 6.0,
    "frequency": 0
  },
  "triceps": {
    "direct_sets": 4,
    "supporting_sets": 4,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "calves": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  },
  "core": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  }
}
```

Exceptions: []

Independent failure, if any: null

### Stage 6D
Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Monday | dead_bug / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | dead_bug / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | cable_lateral_raise / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_lateral_raise / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Tuesday | lying_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Thursday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | cable_lateral_raise / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | cable_lateral_raise / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 29.0, "Tuesday": 48.75, "Wednesday": 0.0, "Thursday": 38.0, "Friday": 49.25, "Saturday": 0.0, "Sunday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "feasibility": "supported",
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "questions": [],
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "phases": [
    {
      "id": "evidence-review",
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance.",
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "horizon_weeks": 2,
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression."
    }
  ]
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 8,
    "supporting_sets": 4,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "back": {
    "direct_sets": 12,
    "supporting_sets": 0,
    "equivalent_sets": 12,
    "frequency": 2
  },
  "shoulders": {
    "direct_sets": 4,
    "supporting_sets": 8,
    "equivalent_sets": 8.0,
    "frequency": 2
  },
  "quads": {
    "direct_sets": 9,
    "supporting_sets": 2,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "hamstrings": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "glutes": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 2
  },
  "biceps": {
    "direct_sets": 0,
    "supporting_sets": 12,
    "equivalent_sets": 6.0,
    "frequency": 0
  },
  "triceps": {
    "direct_sets": 4,
    "supporting_sets": 4,
    "equivalent_sets": 6.0,
    "frequency": 2
  },
  "calves": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  },
  "core": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 2
  }
}
```

Exceptions: []

Independent failure, if any: null


## BEGINNER

Synthetic input:
```json
{
  "body_details": {
    "age": 32,
    "weight": 90,
    "height": 174,
    "gender": "male",
    "goal": "gain_muscle",
    "activity": "medium_activity",
    "trainingEnvironment": "full_gym"
  },
  "profile": {
    "primary_goal": "hypertrophy",
    "sport": "resistance",
    "experience": "beginner",
    "available_days": [
      "Monday",
      "Wednesday",
      "Friday"
    ],
    "session_minutes": 45,
    "weekly_minutes": 135,
    "specific_focus": "",
    "secondary_goal": "",
    "baseline": "No reliable recent resistance baseline; calibration requested.",
    "equipment": "",
    "limitations": "",
    "event_type": "",
    "event_date": null
  },
  "effective_from": "2026-12-08",
  "recent_results": [],
  "checkins": [],
  "feedback": "",
  "previous_programme": null,
  "replaces_plan_id": null
}
```

### Stage 6C.2
Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | chest_supported_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | chest_supported_row / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Monday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Monday | machine_chest_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | machine_chest_press / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Monday | band_curl / isolation | working | 1 × 10–15 | 3 | 75 | unknown |
| Monday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Tuesday | Rest | — | — | — | — | — |
| Wednesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | assisted_pull_up / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | barbell_overhead_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | barbell_overhead_press / primary_compound | working | 1 × 8–12 | 3 | 120 | unknown |
| Wednesday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | dumbbell_floor_press / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Wednesday | cable_crunch / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Wednesday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Wednesday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Thursday | Rest | — | — | — | — | — |
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_floor_press / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | cable_crunch / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Friday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Friday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | seated_calf_raise / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 35.85, "Tuesday": 0.0, "Wednesday": 38.2, "Thursday": 0.0, "Friday": 39.1, "Saturday": 0.0, "Sunday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "feasibility": "supported",
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "questions": [],
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "phases": [
    {
      "id": "evidence-review",
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance.",
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "horizon_weeks": 1,
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression."
    }
  ]
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "back": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "shoulders": {
    "direct_sets": 1,
    "supporting_sets": 6,
    "equivalent_sets": 4.0,
    "frequency": 1
  },
  "quads": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "hamstrings": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "glutes": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "biceps": {
    "direct_sets": 1,
    "supporting_sets": 6,
    "equivalent_sets": 4.0,
    "frequency": 1
  },
  "triceps": {
    "direct_sets": 0,
    "supporting_sets": 7,
    "equivalent_sets": 3.5,
    "frequency": 0
  },
  "calves": {
    "direct_sets": 4,
    "supporting_sets": 0,
    "equivalent_sets": 4,
    "frequency": 2
  },
  "core": {
    "direct_sets": 4,
    "supporting_sets": 0,
    "equivalent_sets": 4,
    "frequency": 2
  }
}
```

Exceptions: []

Independent failure, if any: null

### Stage 6D
Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | chest_supported_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | chest_supported_row / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Monday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Monday | machine_chest_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | machine_chest_press / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Monday | band_curl / isolation | working | 1 × 10–15 | 3 | 75 | unknown |
| Monday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Tuesday | Rest | — | — | — | — | — |
| Wednesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | assisted_pull_up / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | barbell_overhead_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | barbell_overhead_press / primary_compound | working | 1 × 8–12 | 3 | 120 | unknown |
| Wednesday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | dumbbell_floor_press / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Wednesday | cable_crunch / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Wednesday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Wednesday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Thursday | Rest | — | — | — | — | — |
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_floor_press / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | cable_crunch / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Friday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Friday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | seated_calf_raise / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 35.85, "Tuesday": 0.0, "Wednesday": 38.2, "Thursday": 0.0, "Friday": 39.1, "Saturday": 0.0, "Sunday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "feasibility": "supported",
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "questions": [],
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "phases": [
    {
      "id": "evidence-review",
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance.",
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "horizon_weeks": 1,
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression."
    }
  ]
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "back": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "shoulders": {
    "direct_sets": 1,
    "supporting_sets": 6,
    "equivalent_sets": 4.0,
    "frequency": 1
  },
  "quads": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "hamstrings": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "glutes": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "biceps": {
    "direct_sets": 1,
    "supporting_sets": 6,
    "equivalent_sets": 4.0,
    "frequency": 1
  },
  "triceps": {
    "direct_sets": 0,
    "supporting_sets": 7,
    "equivalent_sets": 3.5,
    "frequency": 0
  },
  "calves": {
    "direct_sets": 4,
    "supporting_sets": 0,
    "equivalent_sets": 4,
    "frequency": 2
  },
  "core": {
    "direct_sets": 4,
    "supporting_sets": 0,
    "equivalent_sets": 4,
    "frequency": 2
  }
}
```

Exceptions: []

Independent failure, if any: null
