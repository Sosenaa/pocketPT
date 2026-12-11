# Stage 6D complete synthetic hybrid programmes

Manually authored mock strategies/critiques. Unaccepted, unpublished; qualified review pending. Exact complete inputs and every returned week/target remain in the companion evidence archive.


## BALANCED

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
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


### Construction 1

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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "cf090951484632df5d8836286717c51bef3fb5bbe8ba64e1bd78621cb71f5bf4",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "lower",
      "Tuesday": "upper",
      "Thursday": "lower",
      "Friday": "upper"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "band_curl",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_fly",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "face_pull",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## LOWER

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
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


### Construction 1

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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "f7a903b71dd0b37c872d862003437e460cce9ea820f77fb65fc4f8f5d656e018",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "Legs",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "lower",
      "Tuesday": "full",
      "Thursday": "lower",
      "Friday": "upper"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "deadlift",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "dead_bug",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Monday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "barbell_overhead_press",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "cable_fly",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "hanging_leg_raise",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Thursday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## REGIONAL

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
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


### Construction 1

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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "aacdd99f5fe6527b07983872649f0e3d1ae1d01324308179e979480ed885b48e",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "Side delts",
    "saved_regions": [
      "side_delts"
    ],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "push",
      "Tuesday": "regional",
      "Thursday": "lower",
      "Friday": "regional"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull",
        "regional"
      ],
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull",
        "regional"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull",
        "regional"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull",
        "regional"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_fly",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Monday",
      "exercise_key": "dead_bug",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "cable_lateral_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "deadlift",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_lateral_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## POSTERIOR

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
```json
{
  "body_details": {
    "age": 41,
    "weight": 90,
    "height": 174,
    "gender": "female",
    "goal": "gain_muscle",
    "activity": "medium_activity",
    "trainingEnvironment": "full_gym"
  },
  "profile": {
    "primary_goal": "hypertrophy",
    "sport": "resistance",
    "experience": "intermediate",
    "available_days": [
      "Tuesday",
      "Thursday",
      "Sunday"
    ],
    "session_minutes": 50,
    "weekly_minutes": 150,
    "specific_focus": "Posterior deltoids",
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


### Construction 1

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | Rest | — | — | — | — | — |
| Tuesday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | deadlift / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Tuesday | dumbbell_rdl / secondary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_crunch / accessory | working | 6 × 10–15 | 2 | 75 | unknown |
| Tuesday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | seated_calf_raise / accessory | working | 6 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | hack_squat / primary_compound | working | 5 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_fly / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_fly / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | close_grip_push_up / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | close_grip_push_up / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | face_pull / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | lying_leg_curl / isolation | working | 5 × 10–15 | 2 | 75 | unknown |
| Thursday | pec_deck / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Friday | Rest | — | — | — | — | — |
| Saturday | Rest | — | — | — | — | — |
| Sunday | barbell_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Sunday | barbell_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Sunday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Sunday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Sunday | machine_chest_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Sunday | machine_chest_press / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Sunday | band_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Sunday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Sunday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Sunday | face_pull / isolation | working | 2 × 10–15 | 2 | 75 | unknown |

Calculated minutes: {"Monday": 0.0, "Tuesday": 48.75, "Wednesday": 0.0, "Thursday": 49.75, "Friday": 0.0, "Saturday": 0.0, "Sunday": 48.5}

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
    "direct_sets": 7,
    "supporting_sets": 5,
    "equivalent_sets": 9.5,
    "frequency": 2
  },
  "back": {
    "direct_sets": 8,
    "supporting_sets": 4,
    "equivalent_sets": 10.0,
    "frequency": 1
  },
  "shoulders": {
    "direct_sets": 4,
    "supporting_sets": 8,
    "equivalent_sets": 8.0,
    "frequency": 2
  },
  "quads": {
    "direct_sets": 8,
    "supporting_sets": 3,
    "equivalent_sets": 9.5,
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
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "triceps": {
    "direct_sets": 5,
    "supporting_sets": 3,
    "equivalent_sets": 6.5,
    "frequency": 2
  },
  "calves": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 1
  },
  "core": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 1
  }
}
```

Exceptions: []

Independent failure, if any: null

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "94ba2c23f2c65fa0b9be1b0cf95f274ef438a6d875c151b9ebf7f382f7badef1",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "Posterior deltoids",
    "saved_regions": [
      "rear_delts"
    ],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Tuesday": "lower",
      "Thursday": "regional",
      "Sunday": "regional"
    },
    "direct_strategy_constraints": {
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull",
        "regional"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull",
        "regional"
      ],
      "Sunday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull",
        "regional"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Tuesday",
      "exercise_key": "deadlift",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "hack_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "cable_fly",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Thursday",
      "exercise_key": "face_pull",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "pec_deck",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Sunday",
      "exercise_key": "barbell_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Sunday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Sunday",
      "exercise_key": "machine_chest_press",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Sunday",
      "exercise_key": "band_curl",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Sunday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Sunday",
      "exercise_key": "face_pull",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## BEGINNER

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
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


### Construction 1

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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "027284191f1cb65889044d2def4ce7d2de9ada381cfc85bf65a7ab75ef7cff3a",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "calibration",
    "declared_objective": "establish_baseline",
    "horizon_weeks": 1,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "full",
      "Wednesday": "full",
      "Friday": "full"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Wednesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "chest_supported_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "hack_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "machine_chest_press",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "band_curl",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Monday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Wednesday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Wednesday",
      "exercise_key": "barbell_overhead_press",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Wednesday",
      "exercise_key": "dumbbell_floor_press",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Wednesday",
      "exercise_key": "hack_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Wednesday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Wednesday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "dumbbell_floor_press",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "hack_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## ADVANCED

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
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
  "replaces_plan_id": null,
  "exercise_preferences": {
    "avoid": [
      "back_squat",
      "deadlift"
    ],
    "prefer": [
      "hack_squat",
      "chest_supported_row"
    ]
  },
  "review_report": {
    "schema_version": 1,
    "observed_on": "2026-12-07",
    "source": "user_report",
    "recovery": "unknown",
    "technique": "unknown",
    "difficulty": "unknown",
    "energy": "unknown",
    "sleep": "unknown",
    "interruption_days": 0,
    "phase_review_requested": false,
    "limitations": {
      "status": "none",
      "avoid_exercises": []
    },
    "preferences": {
      "avoid": [
        "back_squat",
        "deadlift"
      ],
      "prefer": [
        "hack_squat",
        "chest_supported_row"
      ]
    },
    "exercise_feedback": [],
    "notes": ""
  }
}
```


### Construction 1

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | hack_squat / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | chest_supported_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | chest_supported_row / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | close_grip_push_up / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | chest_supported_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | chest_supported_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | hack_squat / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | face_pull / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | leg_extension / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | pec_deck / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Friday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | hack_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Friday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 38.75, "Tuesday": 37.5, "Wednesday": 0.0, "Thursday": 45.0, "Friday": 38.5, "Saturday": 0.0, "Sunday": 0.0}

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
    "frequency": 3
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
    "frequency": 3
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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "b1f5138ef15c00cd5f2e64d0b84102df044e94d19afcf47f6ed1405ddd3a0982",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "lower",
      "Tuesday": "upper",
      "Thursday": "full",
      "Friday": "lower"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "hack_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "chest_supported_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "barbell_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Thursday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "chest_supported_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "hack_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "face_pull",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "pec_deck",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "hack_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## HOME

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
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
    "specific_focus": "Chest and shoulders",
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


### Construction 1

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | face_pull / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Monday | band_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Monday | dumbbell_triceps_extension / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | leg_extension / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Tuesday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | cable_lateral_raise / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_lateral_raise / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | sliding_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 50.25, "Tuesday": 42.25, "Wednesday": 0.0, "Thursday": 34.75, "Friday": 43.75, "Saturday": 0.0, "Sunday": 0.0}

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
    "direct_sets": 12,
    "supporting_sets": 0,
    "equivalent_sets": 12,
    "frequency": 2
  },
  "back": {
    "direct_sets": 8,
    "supporting_sets": 4,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "shoulders": {
    "direct_sets": 6,
    "supporting_sets": 4,
    "equivalent_sets": 8.0,
    "frequency": 2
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
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "da56021af337d942b0948318c2b053d569877847e9e0edc1632ba22368c2e705",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "Chest and shoulders",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "upper",
      "Tuesday": "lower",
      "Thursday": "upper",
      "Friday": "lower"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_fly",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "face_pull",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "band_curl",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Monday",
      "exercise_key": "dumbbell_triceps_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "cable_fly",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "cable_lateral_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "sliding_leg_curl",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## HARD_TIME

Final disposition: constraint_policy_conflict

Exact synthetic athlete:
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
      "Wednesday",
      "Friday"
    ],
    "session_minutes": 25,
    "weekly_minutes": 75,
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


### Construction 1

Outcome: constraint_policy_conflict. Accepted: false. Synthetic/offline; professional assessment pending.

No prescription produced. {}


## LATS_CONFLICT

Final disposition: constraint_policy_conflict

Exact synthetic athlete:
```json
{
  "body_details": {
    "age": 45,
    "weight": 90,
    "height": 174,
    "gender": "female",
    "goal": "gain_muscle",
    "activity": "medium_activity",
    "trainingEnvironment": "home"
  },
  "profile": {
    "primary_goal": "hypertrophy",
    "sport": "resistance",
    "experience": "intermediate",
    "available_days": [
      "Monday",
      "Wednesday",
      "Friday",
      "Sunday"
    ],
    "session_minutes": 35,
    "weekly_minutes": 140,
    "specific_focus": "Lats",
    "secondary_goal": "",
    "baseline": "Synthetic assumption: regular lifting on four days; no measured working loads.",
    "equipment": "Dumbbells and a bench only.",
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

No construction: {
  "kind": "regional_catalogue_semantics",
  "supporting_options": {
    "lats": [
      "chest_supported_row",
      "dumbbell_row"
    ]
  },
  "meaning": "No represented direct regional option; not a physiological impossibility claim."
}


## SYMPTOMS

Final disposition: essential_information_required

Exact synthetic athlete:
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
    "limitations": "New knee pain under loaded squats; not assessed.",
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

No construction: {
  "status": "needs_information",
  "assessment": "Clarify the reported symptom or movement restriction before prescribing changes in this preview. The current prescription is unchanged.",
  "questions": [
    "Has the reported concern been assessed, and what current movement or training restrictions should be followed?"
  ],
  "changes": []
}


## MISSING_ACTUALS

Final disposition: existing_programme_maintained

Exact synthetic athlete:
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
  "checkins": [
    {
      "schema_version": 1,
      "observed_on": "2026-12-07",
      "source": "user_report",
      "recovery": "good",
      "technique": "confident",
      "difficulty": "manageable",
      "energy": "good",
      "sleep": "adequate",
      "interruption_days": 0,
      "phase_review_requested": false,
      "limitations": {
        "status": "none",
        "avoid_exercises": []
      },
      "exercise_feedback": [
        {
          "exercise_key": "assisted_pull_up",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "band_curl",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "barbell_overhead_press",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "barbell_rdl",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "cable_crunch",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "chest_supported_row",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "close_grip_push_up",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "hack_squat",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "incline_dumbbell_press",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "leg_extension",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "lying_leg_curl",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "machine_lateral_raise",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "pec_deck",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "seated_calf_raise",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        }
      ],
      "notes": "",
      "week_end": "2026-12-07"
    }
  ],
  "feedback": "",
  "previous_programme": {
    "decision": "programme",
    "plan_name": "Personalised muscle development",
    "assessment": "Deterministic offline prescription fixture; no live AI judgement or measured adaptation is claimed.",
    "questions": [],
    "strategy": {
      "phase": "build",
      "rationale": "Use complementary supported and free-weight options with a manageable recoverable dose for this synthetic context.",
      "source_ids": [
        "acsm-2026",
        "iusca-2021",
        "baz-valle-2022",
        "pelland-2026"
      ],
      "workload_budget": {
        "version": "resistance-budgets-2026-12-07.1",
        "goal": "hypertrophy",
        "phase": "build",
        "groups": {
          "chest": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "back": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "shoulders": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "quads": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "hamstrings": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "glutes": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "biceps": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "triceps": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "calves": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "core": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          }
        },
        "anchor_from": "2026-12-08",
        "counting": "Each exercise counts once per muscle group: direct + 0.5 supporting, never both for the same group. Warmups/optional work excluded.",
        "source_ids": [
          "acsm-2026",
          "iusca-2021",
          "baz-valle-2022",
          "pelland-2026"
        ],
        "limitations": "Starting targets and ceilings are product guardrails informed by research, not individual biological optima. Short sessions/equipment may require a smaller starting dose; do not fill the timing tolerance with extra work.",
        "achieved_groups": {
          "chest": {
            "direct_sets": 9,
            "supporting_sets": 2,
            "equivalent_sets": 10.0,
            "frequency": 2
          },
          "back": {
            "direct_sets": 13,
            "supporting_sets": 0,
            "equivalent_sets": 13,
            "frequency": 2
          },
          "shoulders": {
            "direct_sets": 7,
            "supporting_sets": 9,
            "equivalent_sets": 11.5,
            "frequency": 2
          },
          "quads": {
            "direct_sets": 10,
            "supporting_sets": 0,
            "equivalent_sets": 10,
            "frequency": 2
          },
          "hamstrings": {
            "direct_sets": 11,
            "supporting_sets": 0,
            "equivalent_sets": 11,
            "frequency": 2
          },
          "glutes": {
            "direct_sets": 15,
            "supporting_sets": 0,
            "equivalent_sets": 15,
            "frequency": 2
          },
          "biceps": {
            "direct_sets": 2,
            "supporting_sets": 13,
            "equivalent_sets": 8.5,
            "frequency": 1
          },
          "triceps": {
            "direct_sets": 2,
            "supporting_sets": 10,
            "equivalent_sets": 7.0,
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
        },
        "anchor_groups": {
          "chest": 10.0,
          "back": 13,
          "shoulders": 11.5,
          "quads": 10,
          "hamstrings": 11,
          "glutes": 15,
          "biceps": 8.5,
          "triceps": 7.0,
          "calves": 6,
          "core": 6
        }
      },
      "progression": {
        "increase": "Consider a small supported change only after measured targets, technique and recovery justify it.",
        "hold": "Keep this prescription when actual results are incomplete; no automatic calendar progression.",
        "reduce": "Review and reduce manageable work when recovery or performance deteriorates; assess new pain first."
      },
      "sessions": [
        {
          "day_name": "Monday",
          "focus": "Upper A",
          "exercise_keys": [
            "incline_dumbbell_press",
            "assisted_pull_up",
            "barbell_overhead_press",
            "chest_supported_row",
            "machine_lateral_raise",
            "close_grip_push_up"
          ]
        },
        {
          "day_name": "Tuesday",
          "focus": "Lower A",
          "exercise_keys": [
            "hack_squat",
            "barbell_rdl",
            "leg_extension",
            "lying_leg_curl",
            "seated_calf_raise",
            "cable_crunch"
          ]
        },
        {
          "day_name": "Wednesday",
          "focus": "Rest",
          "exercise_keys": []
        },
        {
          "day_name": "Thursday",
          "focus": "Upper B",
          "exercise_keys": [
            "incline_dumbbell_press",
            "chest_supported_row",
            "pec_deck",
            "assisted_pull_up",
            "band_curl",
            "machine_lateral_raise"
          ]
        },
        {
          "day_name": "Friday",
          "focus": "Lower B",
          "exercise_keys": [
            "hack_squat",
            "barbell_rdl",
            "lying_leg_curl",
            "seated_calf_raise",
            "cable_crunch"
          ]
        },
        {
          "day_name": "Saturday",
          "focus": "Rest",
          "exercise_keys": []
        },
        {
          "day_name": "Sunday",
          "focus": "Rest",
          "exercise_keys": []
        }
      ],
      "muscle_targets": [
        {
          "muscle": "chest",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "lats",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "upper_back",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "front_delts",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "side_delts",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "rear_delts",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "biceps",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "triceps",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "quads",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "hamstrings",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "glutes",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "calves",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "core",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        }
      ],
      "quality_exceptions": [],
      "candidate_policy": "hypertrophy-candidates-2026-12-09.1",
      "target_origin": "independent_workload_envelope"
    },
    "weeks": [
      {
        "week": 1,
        "intent": "Establish manageable repeatable training and review measured performance. Keep this prescription when actual results are incomplete; no automatic calendar progression.",
        "workouts": [
          {
            "day_name": "Monday",
            "focus": "Upper A",
            "duration_minutes": 40,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_overhead_press",
                "name": "Barbell Overhead Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "close_grip_push_up",
                "name": "Close-grip Push-up",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Tuesday",
            "focus": "Lower A",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "leg_extension",
                "name": "Leg Extension",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Wednesday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Thursday",
            "focus": "Upper B",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "pec_deck",
                "name": "Pec Deck",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "band_curl",
                "name": "Resistance Band Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Friday",
            "focus": "Lower B",
            "duration_minutes": 36,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Saturday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Sunday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          }
        ]
      },
      {
        "week": 2,
        "intent": "Establish manageable repeatable training and review measured performance. Keep this prescription when actual results are incomplete; no automatic calendar progression.",
        "workouts": [
          {
            "day_name": "Monday",
            "focus": "Upper A",
            "duration_minutes": 40,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_overhead_press",
                "name": "Barbell Overhead Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "close_grip_push_up",
                "name": "Close-grip Push-up",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Tuesday",
            "focus": "Lower A",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "leg_extension",
                "name": "Leg Extension",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Wednesday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Thursday",
            "focus": "Upper B",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "pec_deck",
                "name": "Pec Deck",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "band_curl",
                "name": "Resistance Band Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Friday",
            "focus": "Lower B",
            "duration_minutes": 36,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Saturday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Sunday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          }
        ]
      }
    ],
    "coaching_metadata": {
      "engine_version": 4,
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
      "training_environment": "full_gym",
      "effective_from": "2026-11-24"
    }
  },
  "replaces_plan_id": null,
  "scheduled_history": [
    {
      "date": "2026-11-23",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        1,
        2,
        3,
        4,
        5,
        6
      ]
    },
    {
      "date": "2026-11-17",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        7,
        8,
        9,
        10,
        11,
        12
      ]
    },
    {
      "date": "2026-11-19",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        13,
        14,
        15,
        16,
        17,
        18
      ]
    },
    {
      "date": "2026-11-20",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        19,
        20,
        21,
        22,
        23
      ]
    },
    {
      "date": "2026-11-30",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        24,
        25,
        26,
        27,
        28,
        29
      ]
    },
    {
      "date": "2026-11-24",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        30,
        31,
        32,
        33,
        34,
        35
      ]
    },
    {
      "date": "2026-11-26",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        36,
        37,
        38,
        39,
        40,
        41
      ]
    },
    {
      "date": "2026-11-27",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        42,
        43,
        44,
        45,
        46
      ]
    },
    {
      "date": "2026-12-07",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        47,
        48,
        49,
        50,
        51,
        52
      ]
    },
    {
      "date": "2026-12-01",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        53,
        54,
        55,
        56,
        57,
        58
      ]
    },
    {
      "date": "2026-12-03",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        59,
        60,
        61,
        62,
        63,
        64
      ]
    },
    {
      "date": "2026-12-04",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        65,
        66,
        67,
        68,
        69
      ]
    }
  ],
  "_lifecycle_enabled": true,
  "review_report": {
    "schema_version": 1,
    "observed_on": "2026-12-07",
    "source": "user_report",
    "recovery": "good",
    "technique": "confident",
    "difficulty": "manageable",
    "energy": "good",
    "sleep": "adequate",
    "interruption_days": 0,
    "phase_review_requested": false,
    "limitations": {
      "status": "none",
      "avoid_exercises": []
    },
    "exercise_feedback": [
      {
        "exercise_key": "assisted_pull_up",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "band_curl",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "barbell_overhead_press",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "barbell_rdl",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "cable_crunch",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "chest_supported_row",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "close_grip_push_up",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "hack_squat",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "incline_dumbbell_press",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "leg_extension",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "lying_leg_curl",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "machine_lateral_raise",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "pec_deck",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "seated_calf_raise",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      }
    ],
    "notes": ""
  }
}
```

No construction: {
  "status": "adaptation_proposal",
  "action": "maintain",
  "assessment": "Maintain: missing measurements or uncertain recovery/technique do not earn progression. Continue the same prescription after explicit acceptance.",
  "questions": [],
  "changes": [],
  "evidence": {
    "source": "recorded_actuals_and_user_reports",
    "coverage_complete": false,
    "report_reference": null,
    "references": [],
    "preferences_reference": null,
    "trends": {},
    "physiological_effectiveness": "not inferred"
  },
  "policy_version": "hypertrophy-lifecycle-2.1",
  "rule_status": "configurable engineering review gates; qualified review pending",
  "proposed_block": {
    "decision": "programme",
    "plan_name": "Personalised muscle development",
    "assessment": "Deterministic offline prescription fixture; no live AI judgement or measured adaptation is claimed.",
    "questions": [],
    "strategy": {
      "phase": "build",
      "rationale": "Maintain: missing measurements or uncertain recovery/technique do not earn progression. Continue the same prescription after explicit acceptance.",
      "source_ids": [
        "acsm-2026",
        "iusca-2021",
        "baz-valle-2022",
        "pelland-2026"
      ],
      "workload_budget": {
        "version": "resistance-budgets-2026-12-07.1",
        "goal": "hypertrophy",
        "phase": "build",
        "groups": {
          "chest": {
            "target_sets": 10,
            "max_sets": 10.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "back": {
            "target_sets": 10,
            "max_sets": 13.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "shoulders": {
            "target_sets": 6,
            "max_sets": 11.5,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "quads": {
            "target_sets": 10,
            "max_sets": 10.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "hamstrings": {
            "target_sets": 10,
            "max_sets": 11.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "glutes": {
            "target_sets": 10,
            "max_sets": 15.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "biceps": {
            "target_sets": 6,
            "max_sets": 8.5,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "triceps": {
            "target_sets": 6,
            "max_sets": 7.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "calves": {
            "target_sets": 6,
            "max_sets": 6.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          },
          "core": {
            "target_sets": 6,
            "max_sets": 6.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard;accepted_prescription_hold_floor_not_an_anchor_revision"
          }
        },
        "anchor_from": "2026-12-08",
        "anchor_groups": {
          "chest": 10.0,
          "back": 13,
          "shoulders": 11.5,
          "quads": 10,
          "hamstrings": 11,
          "glutes": 15,
          "biceps": 8.5,
          "triceps": 7.0,
          "calves": 6,
          "core": 6
        },
        "counting": "Each exercise counts once per muscle group: direct + 0.5 supporting, never both for the same group. Warmups/optional work excluded.",
        "source_ids": [
          "acsm-2026",
          "iusca-2021",
          "baz-valle-2022",
          "pelland-2026"
        ],
        "limitations": "Starting targets and ceilings are product guardrails informed by research, not individual biological optima. Short sessions/equipment may require a smaller starting dose; do not fill the timing tolerance with extra work.",
        "anchor_policy": "Retained across blocks; changing dates/horizon does not renew a volume allowance.",
        "achieved_groups": {
          "chest": {
            "direct_sets": 9,
            "supporting_sets": 2,
            "equivalent_sets": 10.0,
            "frequency": 2
          },
          "back": {
            "direct_sets": 13,
            "supporting_sets": 0,
            "equivalent_sets": 13,
            "frequency": 2
          },
          "shoulders": {
            "direct_sets": 7,
            "supporting_sets": 9,
            "equivalent_sets": 11.5,
            "frequency": 2
          },
          "quads": {
            "direct_sets": 10,
            "supporting_sets": 0,
            "equivalent_sets": 10,
            "frequency": 2
          },
          "hamstrings": {
            "direct_sets": 11,
            "supporting_sets": 0,
            "equivalent_sets": 11,
            "frequency": 2
          },
          "glutes": {
            "direct_sets": 15,
            "supporting_sets": 0,
            "equivalent_sets": 15,
            "frequency": 2
          },
          "biceps": {
            "direct_sets": 2,
            "supporting_sets": 13,
            "equivalent_sets": 8.5,
            "frequency": 1
          },
          "triceps": {
            "direct_sets": 2,
            "supporting_sets": 10,
            "equivalent_sets": 7.0,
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
      },
      "progression": {
        "increase": "Consider a small supported change only after measured targets, technique and recovery justify it.",
        "hold": "Keep this prescription when actual results are incomplete; no automatic calendar progression.",
        "reduce": "Review and reduce manageable work when recovery or performance deteriorates; assess new pain first."
      },
      "sessions": [
        {
          "day_name": "Monday",
          "focus": "Upper A",
          "exercise_keys": [
            "incline_dumbbell_press",
            "assisted_pull_up",
            "barbell_overhead_press",
            "chest_supported_row",
            "machine_lateral_raise",
            "close_grip_push_up"
          ]
        },
        {
          "day_name": "Tuesday",
          "focus": "Lower A",
          "exercise_keys": [
            "hack_squat",
            "barbell_rdl",
            "leg_extension",
            "lying_leg_curl",
            "seated_calf_raise",
            "cable_crunch"
          ]
        },
        {
          "day_name": "Wednesday",
          "focus": "Rest",
          "exercise_keys": []
        },
        {
          "day_name": "Thursday",
          "focus": "Upper B",
          "exercise_keys": [
            "incline_dumbbell_press",
            "chest_supported_row",
            "pec_deck",
            "assisted_pull_up",
            "band_curl",
            "machine_lateral_raise"
          ]
        },
        {
          "day_name": "Friday",
          "focus": "Lower B",
          "exercise_keys": [
            "hack_squat",
            "barbell_rdl",
            "lying_leg_curl",
            "seated_calf_raise",
            "cable_crunch"
          ]
        },
        {
          "day_name": "Saturday",
          "focus": "Rest",
          "exercise_keys": []
        },
        {
          "day_name": "Sunday",
          "focus": "Rest",
          "exercise_keys": []
        }
      ],
      "muscle_targets": [
        {
          "muscle": "chest",
          "min_sets": 0,
          "max_sets": 10,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "lats",
          "min_sets": 0,
          "max_sets": 13,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "upper_back",
          "min_sets": 0,
          "max_sets": 13,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "front_delts",
          "min_sets": 0,
          "max_sets": 12,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "side_delts",
          "min_sets": 0,
          "max_sets": 12,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "rear_delts",
          "min_sets": 0,
          "max_sets": 12,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "biceps",
          "min_sets": 0,
          "max_sets": 9,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "triceps",
          "min_sets": 0,
          "max_sets": 7,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "quads",
          "min_sets": 0,
          "max_sets": 10,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "hamstrings",
          "min_sets": 0,
          "max_sets": 11,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "glutes",
          "min_sets": 0,
          "max_sets": 15,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "calves",
          "min_sets": 0,
          "max_sets": 6,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "core",
          "min_sets": 0,
          "max_sets": 6,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        }
      ],
      "quality_exceptions": [],
      "candidate_policy": "hypertrophy-candidates-2026-12-09.1",
      "target_origin": "independent_workload_envelope",
      "quality_report": {
        "schema_version": 1,
        "issues": [],
        "accepted_exceptions": [],
        "regional_and_group_ledger": {
          "week": 1,
          "muscles": {
            "chest": {
              "direct_sets": 9,
              "supporting_sets": 2,
              "equivalent_sets": 10.0,
              "frequency": 2
            },
            "lats": {
              "direct_sets": 6,
              "supporting_sets": 7,
              "equivalent_sets": 9.5,
              "frequency": 2
            },
            "upper_back": {
              "direct_sets": 7,
              "supporting_sets": 6,
              "equivalent_sets": 10.0,
              "frequency": 2
            },
            "front_delts": {
              "direct_sets": 3,
              "supporting_sets": 9,
              "equivalent_sets": 7.5,
              "frequency": 1
            },
            "side_delts": {
              "direct_sets": 4,
              "supporting_sets": 3,
              "equivalent_sets": 5.5,
              "frequency": 2
            },
            "rear_delts": {
              "direct_sets": 0,
              "supporting_sets": 0,
              "equivalent_sets": 0.0,
              "frequency": 0
            },
            "biceps": {
              "direct_sets": 2,
              "supporting_sets": 13,
              "equivalent_sets": 8.5,
              "frequency": 1
            },
            "triceps": {
              "direct_sets": 2,
              "supporting_sets": 10,
              "equivalent_sets": 7.0,
              "frequency": 1
            },
            "quads": {
              "direct_sets": 10,
              "supporting_sets": 0,
              "equivalent_sets": 10.0,
              "frequency": 2
            },
            "hamstrings": {
              "direct_sets": 11,
              "supporting_sets": 0,
              "equivalent_sets": 11.0,
              "frequency": 2
            },
            "glutes": {
              "direct_sets": 15,
              "supporting_sets": 0,
              "equivalent_sets": 15.0,
              "frequency": 2
            },
            "calves": {
              "direct_sets": 6,
              "supporting_sets": 0,
              "equivalent_sets": 6.0,
              "frequency": 2
            },
            "core": {
              "direct_sets": 6,
              "supporting_sets": 0,
              "equivalent_sets": 6.0,
              "frequency": 2
            }
          },
          "groups": {
            "chest": {
              "direct_sets": 9,
              "supporting_sets": 2,
              "equivalent_sets": 10.0,
              "frequency": 2
            },
            "back": {
              "direct_sets": 13,
              "supporting_sets": 0,
              "equivalent_sets": 13,
              "frequency": 2
            },
            "shoulders": {
              "direct_sets": 7,
              "supporting_sets": 9,
              "equivalent_sets": 11.5,
              "frequency": 2
            },
            "quads": {
              "direct_sets": 10,
              "supporting_sets": 0,
              "equivalent_sets": 10,
              "frequency": 2
            },
            "hamstrings": {
              "direct_sets": 11,
              "supporting_sets": 0,
              "equivalent_sets": 11,
              "frequency": 2
            },
            "glutes": {
              "direct_sets": 15,
              "supporting_sets": 0,
              "equivalent_sets": 15,
              "frequency": 2
            },
            "biceps": {
              "direct_sets": 2,
              "supporting_sets": 13,
              "equivalent_sets": 8.5,
              "frequency": 1
            },
            "triceps": {
              "direct_sets": 2,
              "supporting_sets": 10,
              "equivalent_sets": 7.0,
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
          },
          "sessions": [
            {
              "day_name": "Monday",
              "estimated_minutes": 40.0,
              "planned_minutes": 40,
              "allowed_minutes": 48.0
            },
            {
              "day_name": "Tuesday",
              "estimated_minutes": 38.0,
              "planned_minutes": 38,
              "allowed_minutes": 45.6
            },
            {
              "day_name": "Wednesday",
              "estimated_minutes": 0.0,
              "planned_minutes": 0,
              "allowed_minutes": 0.0
            },
            {
              "day_name": "Thursday",
              "estimated_minutes": 37.2,
              "planned_minutes": 38,
              "allowed_minutes": 45.6
            },
            {
              "day_name": "Friday",
              "estimated_minutes": 35.9,
              "planned_minutes": 36,
              "allowed_minutes": 43.199999999999996
            },
            {
              "day_name": "Saturday",
              "estimated_minutes": 0.0,
              "planned_minutes": 0,
              "allowed_minutes": 0.0
            },
            {
              "day_name": "Sunday",
              "estimated_minutes": 0.0,
              "planned_minutes": 0,
              "allowed_minutes": 0.0
            }
          ],
          "warnings": []
        },
        "fatigue_model": "categorical engineering heuristics; no physiological score",
        "professional_validation": "pending"
      }
    },
    "weeks": [
      {
        "week": 1,
        "intent": "Maintain: missing measurements or uncertain recovery/technique do not earn progression. Continue the same prescription after explicit acceptance.",
        "workouts": [
          {
            "day_name": "Monday",
            "focus": "Upper A",
            "duration_minutes": 40,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_overhead_press",
                "name": "Barbell Overhead Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "close_grip_push_up",
                "name": "Close-grip Push-up",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Tuesday",
            "focus": "Lower A",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "leg_extension",
                "name": "Leg Extension",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Wednesday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Thursday",
            "focus": "Upper B",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "pec_deck",
                "name": "Pec Deck",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "band_curl",
                "name": "Resistance Band Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Friday",
            "focus": "Lower B",
            "duration_minutes": 36,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Saturday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Sunday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          }
        ]
      },
      {
        "week": 2,
        "intent": "Maintain: missing measurements or uncertain recovery/technique do not earn progression. Continue the same prescription after explicit acceptance.",
        "workouts": [
          {
            "day_name": "Monday",
            "focus": "Upper A",
            "duration_minutes": 40,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_overhead_press",
                "name": "Barbell Overhead Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "close_grip_push_up",
                "name": "Close-grip Push-up",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Tuesday",
            "focus": "Lower A",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "leg_extension",
                "name": "Leg Extension",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Wednesday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Thursday",
            "focus": "Upper B",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "pec_deck",
                "name": "Pec Deck",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "band_curl",
                "name": "Resistance Band Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Friday",
            "focus": "Lower B",
            "duration_minutes": 36,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Saturday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Sunday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          }
        ]
      }
    ],
    "coaching_metadata": {
      "engine_version": 4,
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
      "training_environment": "full_gym",
      "effective_from": "2026-11-24"
    }
  },
  "proposed_roadmap": {
    "feasibility": "supported",
    "assessment": "Start from reported tolerance and review comparable performance before increasing work.",
    "questions": [],
    "assumptions": [
      "Working loads remain unknown until actual results are recorded."
    ],
    "phases": [
      {
        "id": "establish",
        "purpose": "Establish manageable repeatable training and review measured performance.",
        "entry_criteria": [
          "Confirm available days and suitable equipment."
        ],
        "exit_criteria": [
          "Review recorded results, technique and recovery before any progression."
        ],
        "milestones": [
          "Record comparable working sets and recovery across the review period."
        ],
        "horizon_weeks": 2,
        "horizon_reason": "A short measurement period allows review of the uncertain baseline."
      },
      {
        "id": "develop",
        "purpose": "Continue development using actual response and stable useful exercises.",
        "entry_criteria": [
          "Review baseline results before changing workload."
        ],
        "exit_criteria": [
          "Reassess performance and recovery before another phase."
        ],
        "milestones": [
          "Compare performance on unchanged exercise variants."
        ],
        "horizon_weeks": 3,
        "horizon_reason": "This future phase remains provisional until the initial review."
      }
    ],
    "current_phase_id": "establish",
    "lifecycle": {
      "version": "hypertrophy-lifecycle-1",
      "current_kind": "build",
      "phase_history": [],
      "milestone": {
        "kind": "repeatable_comparable_performance",
        "required_exposures": 2,
        "meaning": "Evidence review gate, not proof of hypertrophy or an automatic date transition."
      }
    }
  },
  "effective_from": "2026-12-08",
  "profile_snapshot": {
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
  "training_environment": "full_gym",
  "module_version": "2.2.0-stage6a-allocation",
  "knowledge_version": "hypertrophy-evidence-2026-12-08.1",
  "exercise_preferences": {}
}


## ADAPTATION

Final disposition: lifecycle_proposal_awaiting_review

Exact synthetic athlete:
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
  "recent_results": [
    {
      "date": "2026-11-23",
      "exercise_id": 1,
      "name": "Incline Dumbbell Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "incline_dumbbell_press",
        "name": "Incline Dumbbell Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-23",
      "exercise_id": 2,
      "name": "Assisted Pull-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "assisted_pull_up",
        "name": "Assisted Pull-up",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-23",
      "exercise_id": 3,
      "name": "Barbell Overhead Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_overhead_press",
        "name": "Barbell Overhead Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-23",
      "exercise_id": 4,
      "name": "Chest Supported Dumbbell Row",
      "is_complete": true,
      "prescription": {
        "exercise_key": "chest_supported_row",
        "name": "Chest Supported Dumbbell Row",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-23",
      "exercise_id": 5,
      "name": "Machine Lateral Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "machine_lateral_raise",
        "name": "Machine Lateral Raise",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-23",
      "exercise_id": 6,
      "name": "Close-grip Push-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "close_grip_push_up",
        "name": "Close-grip Push-up",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-17",
      "exercise_id": 7,
      "name": "Hack Squat",
      "is_complete": true,
      "prescription": {
        "exercise_key": "hack_squat",
        "name": "Hack Squat",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-17",
      "exercise_id": 8,
      "name": "Barbell Romanian Deadlift",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_rdl",
        "name": "Barbell Romanian Deadlift",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-17",
      "exercise_id": 9,
      "name": "Leg Extension",
      "is_complete": true,
      "prescription": {
        "exercise_key": "leg_extension",
        "name": "Leg Extension",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-17",
      "exercise_id": 10,
      "name": "Lying Leg Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "lying_leg_curl",
        "name": "Lying Leg Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-17",
      "exercise_id": 11,
      "name": "Seated Calf Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "seated_calf_raise",
        "name": "Seated Calf Raise",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-17",
      "exercise_id": 12,
      "name": "Cable Crunch",
      "is_complete": true,
      "prescription": {
        "exercise_key": "cable_crunch",
        "name": "Cable Crunch",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 8,
            "reps_max": 12,
            "load_kg": null,
            "rest_seconds": 60,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 8,
              "reps_max": 12,
              "load_kg": null,
              "rest_seconds": 60,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-19",
      "exercise_id": 13,
      "name": "Incline Dumbbell Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "incline_dumbbell_press",
        "name": "Incline Dumbbell Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-19",
      "exercise_id": 14,
      "name": "Chest Supported Dumbbell Row",
      "is_complete": true,
      "prescription": {
        "exercise_key": "chest_supported_row",
        "name": "Chest Supported Dumbbell Row",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-19",
      "exercise_id": 15,
      "name": "Pec Deck",
      "is_complete": true,
      "prescription": {
        "exercise_key": "pec_deck",
        "name": "Pec Deck",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-19",
      "exercise_id": 16,
      "name": "Assisted Pull-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "assisted_pull_up",
        "name": "Assisted Pull-up",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-19",
      "exercise_id": 17,
      "name": "Resistance Band Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "band_curl",
        "name": "Resistance Band Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-19",
      "exercise_id": 18,
      "name": "Machine Lateral Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "machine_lateral_raise",
        "name": "Machine Lateral Raise",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-20",
      "exercise_id": 19,
      "name": "Hack Squat",
      "is_complete": true,
      "prescription": {
        "exercise_key": "hack_squat",
        "name": "Hack Squat",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-20",
      "exercise_id": 20,
      "name": "Barbell Romanian Deadlift",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_rdl",
        "name": "Barbell Romanian Deadlift",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-20",
      "exercise_id": 21,
      "name": "Lying Leg Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "lying_leg_curl",
        "name": "Lying Leg Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-20",
      "exercise_id": 22,
      "name": "Seated Calf Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "seated_calf_raise",
        "name": "Seated Calf Raise",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-20",
      "exercise_id": 23,
      "name": "Cable Crunch",
      "is_complete": true,
      "prescription": {
        "exercise_key": "cable_crunch",
        "name": "Cable Crunch",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 8,
            "reps_max": 12,
            "load_kg": null,
            "rest_seconds": 60,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 8,
              "reps_max": 12,
              "load_kg": null,
              "rest_seconds": 60,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-30",
      "exercise_id": 24,
      "name": "Incline Dumbbell Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "incline_dumbbell_press",
        "name": "Incline Dumbbell Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-30",
      "exercise_id": 25,
      "name": "Assisted Pull-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "assisted_pull_up",
        "name": "Assisted Pull-up",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-30",
      "exercise_id": 26,
      "name": "Barbell Overhead Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_overhead_press",
        "name": "Barbell Overhead Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-30",
      "exercise_id": 27,
      "name": "Chest Supported Dumbbell Row",
      "is_complete": true,
      "prescription": {
        "exercise_key": "chest_supported_row",
        "name": "Chest Supported Dumbbell Row",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-30",
      "exercise_id": 28,
      "name": "Machine Lateral Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "machine_lateral_raise",
        "name": "Machine Lateral Raise",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-30",
      "exercise_id": 29,
      "name": "Close-grip Push-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "close_grip_push_up",
        "name": "Close-grip Push-up",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-24",
      "exercise_id": 30,
      "name": "Hack Squat",
      "is_complete": true,
      "prescription": {
        "exercise_key": "hack_squat",
        "name": "Hack Squat",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-24",
      "exercise_id": 31,
      "name": "Barbell Romanian Deadlift",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_rdl",
        "name": "Barbell Romanian Deadlift",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-24",
      "exercise_id": 32,
      "name": "Leg Extension",
      "is_complete": true,
      "prescription": {
        "exercise_key": "leg_extension",
        "name": "Leg Extension",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-24",
      "exercise_id": 33,
      "name": "Lying Leg Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "lying_leg_curl",
        "name": "Lying Leg Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-24",
      "exercise_id": 34,
      "name": "Seated Calf Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "seated_calf_raise",
        "name": "Seated Calf Raise",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-24",
      "exercise_id": 35,
      "name": "Cable Crunch",
      "is_complete": true,
      "prescription": {
        "exercise_key": "cable_crunch",
        "name": "Cable Crunch",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 8,
            "reps_max": 12,
            "load_kg": null,
            "rest_seconds": 60,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 8,
              "reps_max": 12,
              "load_kg": null,
              "rest_seconds": 60,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-26",
      "exercise_id": 36,
      "name": "Incline Dumbbell Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "incline_dumbbell_press",
        "name": "Incline Dumbbell Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-26",
      "exercise_id": 37,
      "name": "Chest Supported Dumbbell Row",
      "is_complete": true,
      "prescription": {
        "exercise_key": "chest_supported_row",
        "name": "Chest Supported Dumbbell Row",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-26",
      "exercise_id": 38,
      "name": "Pec Deck",
      "is_complete": true,
      "prescription": {
        "exercise_key": "pec_deck",
        "name": "Pec Deck",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-26",
      "exercise_id": 39,
      "name": "Assisted Pull-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "assisted_pull_up",
        "name": "Assisted Pull-up",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-26",
      "exercise_id": 40,
      "name": "Resistance Band Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "band_curl",
        "name": "Resistance Band Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-26",
      "exercise_id": 41,
      "name": "Machine Lateral Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "machine_lateral_raise",
        "name": "Machine Lateral Raise",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-27",
      "exercise_id": 42,
      "name": "Hack Squat",
      "is_complete": true,
      "prescription": {
        "exercise_key": "hack_squat",
        "name": "Hack Squat",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-27",
      "exercise_id": 43,
      "name": "Barbell Romanian Deadlift",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_rdl",
        "name": "Barbell Romanian Deadlift",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-27",
      "exercise_id": 44,
      "name": "Lying Leg Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "lying_leg_curl",
        "name": "Lying Leg Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-27",
      "exercise_id": 45,
      "name": "Seated Calf Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "seated_calf_raise",
        "name": "Seated Calf Raise",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-11-27",
      "exercise_id": 46,
      "name": "Cable Crunch",
      "is_complete": true,
      "prescription": {
        "exercise_key": "cable_crunch",
        "name": "Cable Crunch",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 8,
            "reps_max": 12,
            "load_kg": null,
            "rest_seconds": 60,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 8,
              "reps_max": 12,
              "load_kg": null,
              "rest_seconds": 60,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-07",
      "exercise_id": 47,
      "name": "Incline Dumbbell Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "incline_dumbbell_press",
        "name": "Incline Dumbbell Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-07",
      "exercise_id": 48,
      "name": "Assisted Pull-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "assisted_pull_up",
        "name": "Assisted Pull-up",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-07",
      "exercise_id": 49,
      "name": "Barbell Overhead Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_overhead_press",
        "name": "Barbell Overhead Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-07",
      "exercise_id": 50,
      "name": "Chest Supported Dumbbell Row",
      "is_complete": true,
      "prescription": {
        "exercise_key": "chest_supported_row",
        "name": "Chest Supported Dumbbell Row",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-07",
      "exercise_id": 51,
      "name": "Machine Lateral Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "machine_lateral_raise",
        "name": "Machine Lateral Raise",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-07",
      "exercise_id": 52,
      "name": "Close-grip Push-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "close_grip_push_up",
        "name": "Close-grip Push-up",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-01",
      "exercise_id": 53,
      "name": "Hack Squat",
      "is_complete": true,
      "prescription": {
        "exercise_key": "hack_squat",
        "name": "Hack Squat",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-01",
      "exercise_id": 54,
      "name": "Barbell Romanian Deadlift",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_rdl",
        "name": "Barbell Romanian Deadlift",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-01",
      "exercise_id": 55,
      "name": "Leg Extension",
      "is_complete": true,
      "prescription": {
        "exercise_key": "leg_extension",
        "name": "Leg Extension",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-01",
      "exercise_id": 56,
      "name": "Lying Leg Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "lying_leg_curl",
        "name": "Lying Leg Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-01",
      "exercise_id": 57,
      "name": "Seated Calf Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "seated_calf_raise",
        "name": "Seated Calf Raise",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-01",
      "exercise_id": 58,
      "name": "Cable Crunch",
      "is_complete": true,
      "prescription": {
        "exercise_key": "cable_crunch",
        "name": "Cable Crunch",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 8,
            "reps_max": 12,
            "load_kg": null,
            "rest_seconds": 60,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 8,
              "reps_max": 12,
              "load_kg": null,
              "rest_seconds": 60,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-03",
      "exercise_id": 59,
      "name": "Incline Dumbbell Press",
      "is_complete": true,
      "prescription": {
        "exercise_key": "incline_dumbbell_press",
        "name": "Incline Dumbbell Press",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-03",
      "exercise_id": 60,
      "name": "Chest Supported Dumbbell Row",
      "is_complete": true,
      "prescription": {
        "exercise_key": "chest_supported_row",
        "name": "Chest Supported Dumbbell Row",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-03",
      "exercise_id": 61,
      "name": "Pec Deck",
      "is_complete": true,
      "prescription": {
        "exercise_key": "pec_deck",
        "name": "Pec Deck",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-03",
      "exercise_id": 62,
      "name": "Assisted Pull-up",
      "is_complete": true,
      "prescription": {
        "exercise_key": "assisted_pull_up",
        "name": "Assisted Pull-up",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 3,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-03",
      "exercise_id": 63,
      "name": "Resistance Band Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "band_curl",
        "name": "Resistance Band Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-03",
      "exercise_id": 64,
      "name": "Machine Lateral Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "machine_lateral_raise",
        "name": "Machine Lateral Raise",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-04",
      "exercise_id": 65,
      "name": "Hack Squat",
      "is_complete": true,
      "prescription": {
        "exercise_key": "hack_squat",
        "name": "Hack Squat",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-04",
      "exercise_id": 66,
      "name": "Barbell Romanian Deadlift",
      "is_complete": true,
      "prescription": {
        "exercise_key": "barbell_rdl",
        "name": "Barbell Romanian Deadlift",
        "kind": "resistance",
        "optional": false,
        "role": "primary_compound",
        "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 6,
            "reps_max": 10,
            "load_kg": null,
            "rest_seconds": 120,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 6,
              "reps_max": 10,
              "load_kg": null,
              "rest_seconds": 120,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 10,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-04",
      "exercise_id": 67,
      "name": "Lying Leg Curl",
      "is_complete": true,
      "prescription": {
        "exercise_key": "lying_leg_curl",
        "name": "Lying Leg Curl",
        "kind": "resistance",
        "optional": false,
        "role": "isolation",
        "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-04",
      "exercise_id": 68,
      "name": "Seated Calf Raise",
      "is_complete": true,
      "prescription": {
        "exercise_key": "seated_calf_raise",
        "name": "Seated Calf Raise",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 2,
            "reps_min": 10,
            "reps_max": 15,
            "load_kg": null,
            "rest_seconds": 75,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 2,
              "reps_min": 10,
              "reps_max": 15,
              "load_kg": null,
              "rest_seconds": 75,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 15,
          "rpe": 7
        }
      ]
    },
    {
      "date": "2026-12-04",
      "exercise_id": 69,
      "name": "Cable Crunch",
      "is_complete": true,
      "prescription": {
        "exercise_key": "cable_crunch",
        "name": "Cable Crunch",
        "kind": "resistance",
        "optional": false,
        "role": "accessory",
        "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
        "load_reference": null,
        "targets": [
          {
            "repeat": 4,
            "reps_min": 8,
            "reps_max": 12,
            "load_kg": null,
            "rest_seconds": 60,
            "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
            "set_type": "working",
            "seconds": null,
            "distance_m": null
          }
        ],
        "typed_prescription": {
          "schema": "resistance.sets",
          "version": 1,
          "sets": [
            {
              "repeat": 4,
              "reps_min": 8,
              "reps_max": 12,
              "load_kg": null,
              "rest_seconds": 60,
              "effort": "Use controlled technique and a manageable effort.",
              "set_type": "working",
              "rir": 2
            }
          ]
        },
        "lifecycle_phase_id": "establish"
      },
      "sets": [
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        },
        {
          "completed": true,
          "weight": 25,
          "reps": 12,
          "rpe": 7
        }
      ]
    }
  ],
  "checkins": [
    {
      "schema_version": 1,
      "observed_on": "2026-12-07",
      "source": "user_report",
      "recovery": "good",
      "technique": "confident",
      "difficulty": "manageable",
      "energy": "good",
      "sleep": "adequate",
      "interruption_days": 0,
      "phase_review_requested": false,
      "limitations": {
        "status": "none",
        "avoid_exercises": []
      },
      "exercise_feedback": [
        {
          "exercise_key": "assisted_pull_up",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "band_curl",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "barbell_overhead_press",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "barbell_rdl",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "cable_crunch",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "chest_supported_row",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "close_grip_push_up",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "hack_squat",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "incline_dumbbell_press",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "leg_extension",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "lying_leg_curl",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "machine_lateral_raise",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "pec_deck",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        },
        {
          "exercise_key": "seated_calf_raise",
          "effort": "appropriate",
          "load_increment_kg": 2.5,
          "plateau_reviewed": false
        }
      ],
      "notes": "",
      "week_end": "2026-12-07"
    }
  ],
  "feedback": "",
  "previous_programme": {
    "decision": "programme",
    "plan_name": "Personalised muscle development",
    "assessment": "Deterministic offline prescription fixture; no live AI judgement or measured adaptation is claimed.",
    "questions": [],
    "strategy": {
      "phase": "build",
      "rationale": "Use complementary supported and free-weight options with a manageable recoverable dose for this synthetic context.",
      "source_ids": [
        "acsm-2026",
        "iusca-2021",
        "baz-valle-2022",
        "pelland-2026"
      ],
      "workload_budget": {
        "version": "resistance-budgets-2026-12-07.1",
        "goal": "hypertrophy",
        "phase": "build",
        "groups": {
          "chest": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "back": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "shoulders": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "quads": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "hamstrings": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "glutes": {
            "target_sets": 10,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "biceps": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "triceps": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "calves": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          },
          "core": {
            "target_sets": 6,
            "max_sets": 20,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default"
          }
        },
        "anchor_from": "2026-12-08",
        "counting": "Each exercise counts once per muscle group: direct + 0.5 supporting, never both for the same group. Warmups/optional work excluded.",
        "source_ids": [
          "acsm-2026",
          "iusca-2021",
          "baz-valle-2022",
          "pelland-2026"
        ],
        "limitations": "Starting targets and ceilings are product guardrails informed by research, not individual biological optima. Short sessions/equipment may require a smaller starting dose; do not fill the timing tolerance with extra work.",
        "achieved_groups": {
          "chest": {
            "direct_sets": 9,
            "supporting_sets": 2,
            "equivalent_sets": 10.0,
            "frequency": 2
          },
          "back": {
            "direct_sets": 13,
            "supporting_sets": 0,
            "equivalent_sets": 13,
            "frequency": 2
          },
          "shoulders": {
            "direct_sets": 7,
            "supporting_sets": 9,
            "equivalent_sets": 11.5,
            "frequency": 2
          },
          "quads": {
            "direct_sets": 10,
            "supporting_sets": 0,
            "equivalent_sets": 10,
            "frequency": 2
          },
          "hamstrings": {
            "direct_sets": 11,
            "supporting_sets": 0,
            "equivalent_sets": 11,
            "frequency": 2
          },
          "glutes": {
            "direct_sets": 15,
            "supporting_sets": 0,
            "equivalent_sets": 15,
            "frequency": 2
          },
          "biceps": {
            "direct_sets": 2,
            "supporting_sets": 13,
            "equivalent_sets": 8.5,
            "frequency": 1
          },
          "triceps": {
            "direct_sets": 2,
            "supporting_sets": 10,
            "equivalent_sets": 7.0,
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
        },
        "anchor_groups": {
          "chest": 10.0,
          "back": 13,
          "shoulders": 11.5,
          "quads": 10,
          "hamstrings": 11,
          "glutes": 15,
          "biceps": 8.5,
          "triceps": 7.0,
          "calves": 6,
          "core": 6
        }
      },
      "progression": {
        "increase": "Consider a small supported change only after measured targets, technique and recovery justify it.",
        "hold": "Keep this prescription when actual results are incomplete; no automatic calendar progression.",
        "reduce": "Review and reduce manageable work when recovery or performance deteriorates; assess new pain first."
      },
      "sessions": [
        {
          "day_name": "Monday",
          "focus": "Upper A",
          "exercise_keys": [
            "incline_dumbbell_press",
            "assisted_pull_up",
            "barbell_overhead_press",
            "chest_supported_row",
            "machine_lateral_raise",
            "close_grip_push_up"
          ]
        },
        {
          "day_name": "Tuesday",
          "focus": "Lower A",
          "exercise_keys": [
            "hack_squat",
            "barbell_rdl",
            "leg_extension",
            "lying_leg_curl",
            "seated_calf_raise",
            "cable_crunch"
          ]
        },
        {
          "day_name": "Wednesday",
          "focus": "Rest",
          "exercise_keys": []
        },
        {
          "day_name": "Thursday",
          "focus": "Upper B",
          "exercise_keys": [
            "incline_dumbbell_press",
            "chest_supported_row",
            "pec_deck",
            "assisted_pull_up",
            "band_curl",
            "machine_lateral_raise"
          ]
        },
        {
          "day_name": "Friday",
          "focus": "Lower B",
          "exercise_keys": [
            "hack_squat",
            "barbell_rdl",
            "lying_leg_curl",
            "seated_calf_raise",
            "cable_crunch"
          ]
        },
        {
          "day_name": "Saturday",
          "focus": "Rest",
          "exercise_keys": []
        },
        {
          "day_name": "Sunday",
          "focus": "Rest",
          "exercise_keys": []
        }
      ],
      "muscle_targets": [
        {
          "muscle": "chest",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "lats",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "upper_back",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "front_delts",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "side_delts",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "rear_delts",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "biceps",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "triceps",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "quads",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "hamstrings",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "glutes",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "calves",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "core",
          "min_sets": 0,
          "max_sets": 20,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        }
      ],
      "quality_exceptions": [],
      "candidate_policy": "hypertrophy-candidates-2026-12-09.1",
      "target_origin": "independent_workload_envelope"
    },
    "weeks": [
      {
        "week": 1,
        "intent": "Establish manageable repeatable training and review measured performance. Keep this prescription when actual results are incomplete; no automatic calendar progression.",
        "workouts": [
          {
            "day_name": "Monday",
            "focus": "Upper A",
            "duration_minutes": 40,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_overhead_press",
                "name": "Barbell Overhead Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "close_grip_push_up",
                "name": "Close-grip Push-up",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Tuesday",
            "focus": "Lower A",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "leg_extension",
                "name": "Leg Extension",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Wednesday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Thursday",
            "focus": "Upper B",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "pec_deck",
                "name": "Pec Deck",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "band_curl",
                "name": "Resistance Band Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Friday",
            "focus": "Lower B",
            "duration_minutes": 36,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Saturday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Sunday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          }
        ]
      },
      {
        "week": 2,
        "intent": "Establish manageable repeatable training and review measured performance. Keep this prescription when actual results are incomplete; no automatic calendar progression.",
        "workouts": [
          {
            "day_name": "Monday",
            "focus": "Upper A",
            "duration_minutes": 40,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_overhead_press",
                "name": "Barbell Overhead Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "close_grip_push_up",
                "name": "Close-grip Push-up",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Tuesday",
            "focus": "Lower A",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "leg_extension",
                "name": "Leg Extension",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Wednesday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Thursday",
            "focus": "Upper B",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "pec_deck",
                "name": "Pec Deck",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "band_curl",
                "name": "Resistance Band Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Friday",
            "focus": "Lower B",
            "duration_minutes": 36,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                }
              }
            ]
          },
          {
            "day_name": "Saturday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Sunday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          }
        ]
      }
    ],
    "coaching_metadata": {
      "engine_version": 4,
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
      "training_environment": "full_gym",
      "effective_from": "2026-11-24"
    }
  },
  "replaces_plan_id": null,
  "scheduled_history": [
    {
      "date": "2026-11-23",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        1,
        2,
        3,
        4,
        5,
        6
      ]
    },
    {
      "date": "2026-11-17",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        7,
        8,
        9,
        10,
        11,
        12
      ]
    },
    {
      "date": "2026-11-19",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        13,
        14,
        15,
        16,
        17,
        18
      ]
    },
    {
      "date": "2026-11-20",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        19,
        20,
        21,
        22,
        23
      ]
    },
    {
      "date": "2026-11-30",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        24,
        25,
        26,
        27,
        28,
        29
      ]
    },
    {
      "date": "2026-11-24",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        30,
        31,
        32,
        33,
        34,
        35
      ]
    },
    {
      "date": "2026-11-26",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        36,
        37,
        38,
        39,
        40,
        41
      ]
    },
    {
      "date": "2026-11-27",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        42,
        43,
        44,
        45,
        46
      ]
    },
    {
      "date": "2026-12-07",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        47,
        48,
        49,
        50,
        51,
        52
      ]
    },
    {
      "date": "2026-12-01",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        53,
        54,
        55,
        56,
        57,
        58
      ]
    },
    {
      "date": "2026-12-03",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        59,
        60,
        61,
        62,
        63,
        64
      ]
    },
    {
      "date": "2026-12-04",
      "completed": true,
      "optional": false,
      "required_exercise_ids": [
        65,
        66,
        67,
        68,
        69
      ]
    }
  ],
  "_lifecycle_enabled": true,
  "review_report": {
    "schema_version": 1,
    "observed_on": "2026-12-07",
    "source": "user_report",
    "recovery": "good",
    "technique": "confident",
    "difficulty": "manageable",
    "energy": "good",
    "sleep": "adequate",
    "interruption_days": 0,
    "phase_review_requested": false,
    "limitations": {
      "status": "none",
      "avoid_exercises": []
    },
    "exercise_feedback": [
      {
        "exercise_key": "assisted_pull_up",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "band_curl",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "barbell_overhead_press",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "barbell_rdl",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "cable_crunch",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "chest_supported_row",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "close_grip_push_up",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "hack_squat",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "incline_dumbbell_press",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "leg_extension",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "lying_leg_curl",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "machine_lateral_raise",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "pec_deck",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      },
      {
        "exercise_key": "seated_calf_raise",
        "effort": "appropriate",
        "load_increment_kg": 2.5,
        "plateau_reviewed": false
      }
    ],
    "notes": ""
  }
}
```

No construction: {
  "status": "adaptation_proposal",
  "action": "progress",
  "assessment": "Specific comparable results support these targeted edits; completion alone is insufficient.",
  "questions": [],
  "changes": [
    {
      "exercise_key": "incline_dumbbell_press",
      "before_targets": [
        {
          "repeat": 4,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:24:2026-11-30:incline_dumbbell_press",
        "exercise_completion:47:2026-12-07:incline_dumbbell_press"
      ]
    },
    {
      "exercise_key": "assisted_pull_up",
      "before_targets": [
        {
          "repeat": 3,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 7,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 7,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 7,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:62:2026-12-03:assisted_pull_up",
        "exercise_completion:48:2026-12-07:assisted_pull_up"
      ]
    },
    {
      "exercise_key": "barbell_overhead_press",
      "before_targets": [
        {
          "repeat": 3,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:26:2026-11-30:barbell_overhead_press",
        "exercise_completion:49:2026-12-07:barbell_overhead_press"
      ]
    },
    {
      "exercise_key": "chest_supported_row",
      "before_targets": [
        {
          "repeat": 3,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:27:2026-11-30:chest_supported_row",
        "exercise_completion:50:2026-12-07:chest_supported_row"
      ]
    },
    {
      "exercise_key": "machine_lateral_raise",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:64:2026-12-03:machine_lateral_raise",
        "exercise_completion:51:2026-12-07:machine_lateral_raise"
      ]
    },
    {
      "exercise_key": "close_grip_push_up",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 11,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 11,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:29:2026-11-30:close_grip_push_up",
        "exercise_completion:52:2026-12-07:close_grip_push_up"
      ]
    },
    {
      "exercise_key": "hack_squat",
      "before_targets": [
        {
          "repeat": 4,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:53:2026-12-01:hack_squat",
        "exercise_completion:65:2026-12-04:hack_squat"
      ]
    },
    {
      "exercise_key": "leg_extension",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:32:2026-11-24:leg_extension",
        "exercise_completion:55:2026-12-01:leg_extension"
      ]
    },
    {
      "exercise_key": "lying_leg_curl",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:56:2026-12-01:lying_leg_curl",
        "exercise_completion:67:2026-12-04:lying_leg_curl"
      ]
    },
    {
      "exercise_key": "pec_deck",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:38:2026-11-26:pec_deck",
        "exercise_completion:61:2026-12-03:pec_deck"
      ]
    },
    {
      "exercise_key": "assisted_pull_up",
      "before_targets": [
        {
          "repeat": 3,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 7,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 7,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 7,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:62:2026-12-03:assisted_pull_up",
        "exercise_completion:48:2026-12-07:assisted_pull_up"
      ]
    },
    {
      "exercise_key": "band_curl",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 11,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 11,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:40:2026-11-26:band_curl",
        "exercise_completion:63:2026-12-03:band_curl"
      ]
    },
    {
      "exercise_key": "machine_lateral_raise",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:64:2026-12-03:machine_lateral_raise",
        "exercise_completion:51:2026-12-07:machine_lateral_raise"
      ]
    },
    {
      "exercise_key": "hack_squat",
      "before_targets": [
        {
          "repeat": 4,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:53:2026-12-01:hack_squat",
        "exercise_completion:65:2026-12-04:hack_squat"
      ]
    },
    {
      "exercise_key": "barbell_rdl",
      "before_targets": [
        {
          "repeat": 4,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": null,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 6,
          "reps_max": 10,
          "load_kg": 25,
          "rest_seconds": 120,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:43:2026-11-27:barbell_rdl",
        "exercise_completion:66:2026-12-04:barbell_rdl"
      ]
    },
    {
      "exercise_key": "lying_leg_curl",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:56:2026-12-01:lying_leg_curl",
        "exercise_completion:67:2026-12-04:lying_leg_curl"
      ]
    },
    {
      "exercise_key": "seated_calf_raise",
      "before_targets": [
        {
          "repeat": 2,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": null,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 10,
          "reps_max": 15,
          "load_kg": 25,
          "rest_seconds": 75,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:45:2026-11-27:seated_calf_raise",
        "exercise_completion:68:2026-12-04:seated_calf_raise"
      ]
    },
    {
      "exercise_key": "cable_crunch",
      "before_targets": [
        {
          "repeat": 4,
          "reps_min": 8,
          "reps_max": 12,
          "load_kg": null,
          "rest_seconds": 60,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "after_targets": [
        {
          "repeat": 1,
          "reps_min": 8,
          "reps_max": 12,
          "load_kg": 25,
          "rest_seconds": 60,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 8,
          "reps_max": 12,
          "load_kg": 25,
          "rest_seconds": 60,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 8,
          "reps_max": 12,
          "load_kg": 25,
          "rest_seconds": 60,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        },
        {
          "repeat": 1,
          "reps_min": 8,
          "reps_max": 12,
          "load_kg": 25,
          "rest_seconds": 60,
          "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
          "set_type": "working",
          "seconds": null,
          "distance_m": null
        }
      ],
      "reason": "Repeated measured upper-rep targets with manageable effort; use a declared increment only.",
      "evidence_refs": [
        "exercise_completion:46:2026-11-27:cable_crunch",
        "exercise_completion:69:2026-12-04:cable_crunch"
      ]
    }
  ],
  "evidence": {
    "source": "recorded_actuals_and_user_reports",
    "coverage_complete": true,
    "report_reference": null,
    "references": [
      "exercise_completion:10:2026-11-17:lying_leg_curl",
      "exercise_completion:11:2026-11-17:seated_calf_raise",
      "exercise_completion:12:2026-11-17:cable_crunch",
      "exercise_completion:7:2026-11-17:hack_squat",
      "exercise_completion:8:2026-11-17:barbell_rdl",
      "exercise_completion:9:2026-11-17:leg_extension",
      "exercise_completion:13:2026-11-19:incline_dumbbell_press",
      "exercise_completion:14:2026-11-19:chest_supported_row",
      "exercise_completion:15:2026-11-19:pec_deck",
      "exercise_completion:16:2026-11-19:assisted_pull_up",
      "exercise_completion:17:2026-11-19:band_curl",
      "exercise_completion:18:2026-11-19:machine_lateral_raise",
      "exercise_completion:19:2026-11-20:hack_squat",
      "exercise_completion:20:2026-11-20:barbell_rdl",
      "exercise_completion:21:2026-11-20:lying_leg_curl",
      "exercise_completion:22:2026-11-20:seated_calf_raise",
      "exercise_completion:23:2026-11-20:cable_crunch",
      "exercise_completion:1:2026-11-23:incline_dumbbell_press",
      "exercise_completion:2:2026-11-23:assisted_pull_up",
      "exercise_completion:3:2026-11-23:barbell_overhead_press",
      "exercise_completion:4:2026-11-23:chest_supported_row",
      "exercise_completion:5:2026-11-23:machine_lateral_raise",
      "exercise_completion:6:2026-11-23:close_grip_push_up",
      "exercise_completion:30:2026-11-24:hack_squat",
      "exercise_completion:31:2026-11-24:barbell_rdl",
      "exercise_completion:32:2026-11-24:leg_extension",
      "exercise_completion:33:2026-11-24:lying_leg_curl",
      "exercise_completion:34:2026-11-24:seated_calf_raise",
      "exercise_completion:35:2026-11-24:cable_crunch",
      "exercise_completion:36:2026-11-26:incline_dumbbell_press",
      "exercise_completion:37:2026-11-26:chest_supported_row",
      "exercise_completion:38:2026-11-26:pec_deck",
      "exercise_completion:39:2026-11-26:assisted_pull_up",
      "exercise_completion:40:2026-11-26:band_curl",
      "exercise_completion:41:2026-11-26:machine_lateral_raise",
      "exercise_completion:42:2026-11-27:hack_squat",
      "exercise_completion:43:2026-11-27:barbell_rdl",
      "exercise_completion:44:2026-11-27:lying_leg_curl",
      "exercise_completion:45:2026-11-27:seated_calf_raise",
      "exercise_completion:46:2026-11-27:cable_crunch",
      "exercise_completion:24:2026-11-30:incline_dumbbell_press",
      "exercise_completion:25:2026-11-30:assisted_pull_up",
      "exercise_completion:26:2026-11-30:barbell_overhead_press",
      "exercise_completion:27:2026-11-30:chest_supported_row",
      "exercise_completion:28:2026-11-30:machine_lateral_raise",
      "exercise_completion:29:2026-11-30:close_grip_push_up",
      "exercise_completion:53:2026-12-01:hack_squat",
      "exercise_completion:54:2026-12-01:barbell_rdl",
      "exercise_completion:55:2026-12-01:leg_extension",
      "exercise_completion:56:2026-12-01:lying_leg_curl",
      "exercise_completion:57:2026-12-01:seated_calf_raise",
      "exercise_completion:58:2026-12-01:cable_crunch",
      "exercise_completion:59:2026-12-03:incline_dumbbell_press",
      "exercise_completion:60:2026-12-03:chest_supported_row",
      "exercise_completion:61:2026-12-03:pec_deck",
      "exercise_completion:62:2026-12-03:assisted_pull_up",
      "exercise_completion:63:2026-12-03:band_curl",
      "exercise_completion:64:2026-12-03:machine_lateral_raise",
      "exercise_completion:65:2026-12-04:hack_squat",
      "exercise_completion:66:2026-12-04:barbell_rdl",
      "exercise_completion:67:2026-12-04:lying_leg_curl",
      "exercise_completion:68:2026-12-04:seated_calf_raise",
      "exercise_completion:69:2026-12-04:cable_crunch",
      "exercise_completion:47:2026-12-07:incline_dumbbell_press",
      "exercise_completion:48:2026-12-07:assisted_pull_up",
      "exercise_completion:49:2026-12-07:barbell_overhead_press",
      "exercise_completion:50:2026-12-07:chest_supported_row",
      "exercise_completion:51:2026-12-07:machine_lateral_raise",
      "exercise_completion:52:2026-12-07:close_grip_push_up"
    ],
    "preferences_reference": null,
    "trends": {
      "lying_leg_curl": {
        "status": "unchanged",
        "comparable_exposures": 6,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:44:2026-11-27:lying_leg_curl",
          "exercise_completion:56:2026-12-01:lying_leg_curl",
          "exercise_completion:67:2026-12-04:lying_leg_curl"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "seated_calf_raise": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:22:2026-11-20:seated_calf_raise",
          "exercise_completion:45:2026-11-27:seated_calf_raise",
          "exercise_completion:68:2026-12-04:seated_calf_raise"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "cable_crunch": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          48,
          48,
          48
        ],
        "references": [
          "exercise_completion:23:2026-11-20:cable_crunch",
          "exercise_completion:46:2026-11-27:cable_crunch",
          "exercise_completion:69:2026-12-04:cable_crunch"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "hack_squat": {
        "status": "unchanged",
        "comparable_exposures": 6,
        "rep_totals": [
          40,
          40,
          40
        ],
        "references": [
          "exercise_completion:42:2026-11-27:hack_squat",
          "exercise_completion:53:2026-12-01:hack_squat",
          "exercise_completion:65:2026-12-04:hack_squat"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "barbell_rdl": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          40,
          40,
          40
        ],
        "references": [
          "exercise_completion:20:2026-11-20:barbell_rdl",
          "exercise_completion:43:2026-11-27:barbell_rdl",
          "exercise_completion:66:2026-12-04:barbell_rdl"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "leg_extension": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:9:2026-11-17:leg_extension",
          "exercise_completion:32:2026-11-24:leg_extension",
          "exercise_completion:55:2026-12-01:leg_extension"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "incline_dumbbell_press": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          40,
          40,
          40
        ],
        "references": [
          "exercise_completion:1:2026-11-23:incline_dumbbell_press",
          "exercise_completion:24:2026-11-30:incline_dumbbell_press",
          "exercise_completion:47:2026-12-07:incline_dumbbell_press"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "chest_supported_row": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:4:2026-11-23:chest_supported_row",
          "exercise_completion:27:2026-11-30:chest_supported_row",
          "exercise_completion:50:2026-12-07:chest_supported_row"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "pec_deck": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:15:2026-11-19:pec_deck",
          "exercise_completion:38:2026-11-26:pec_deck",
          "exercise_completion:61:2026-12-03:pec_deck"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "assisted_pull_up": {
        "status": "unchanged",
        "comparable_exposures": 6,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:25:2026-11-30:assisted_pull_up",
          "exercise_completion:62:2026-12-03:assisted_pull_up",
          "exercise_completion:48:2026-12-07:assisted_pull_up"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "band_curl": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:17:2026-11-19:band_curl",
          "exercise_completion:40:2026-11-26:band_curl",
          "exercise_completion:63:2026-12-03:band_curl"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "machine_lateral_raise": {
        "status": "unchanged",
        "comparable_exposures": 6,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:28:2026-11-30:machine_lateral_raise",
          "exercise_completion:64:2026-12-03:machine_lateral_raise",
          "exercise_completion:51:2026-12-07:machine_lateral_raise"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "barbell_overhead_press": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:3:2026-11-23:barbell_overhead_press",
          "exercise_completion:26:2026-11-30:barbell_overhead_press",
          "exercise_completion:49:2026-12-07:barbell_overhead_press"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      },
      "close_grip_push_up": {
        "status": "unchanged",
        "comparable_exposures": 3,
        "rep_totals": [
          30,
          30,
          30
        ],
        "references": [
          "exercise_completion:6:2026-11-23:close_grip_push_up",
          "exercise_completion:29:2026-11-30:close_grip_push_up",
          "exercise_completion:52:2026-12-07:close_grip_push_up"
        ],
        "meaning": "descriptive same-variant performance; no physiological inference"
      }
    },
    "physiological_effectiveness": "not inferred"
  },
  "policy_version": "hypertrophy-lifecycle-2.1",
  "rule_status": "configurable engineering review gates; qualified review pending",
  "proposed_block": {
    "decision": "programme",
    "plan_name": "Personalised muscle development",
    "assessment": "Deterministic offline prescription fixture; no live AI judgement or measured adaptation is claimed.",
    "questions": [],
    "strategy": {
      "phase": "build",
      "rationale": "Specific comparable results support these targeted edits; completion alone is insufficient.",
      "source_ids": [
        "acsm-2026",
        "iusca-2021",
        "baz-valle-2022",
        "pelland-2026"
      ],
      "workload_budget": {
        "version": "resistance-budgets-2026-12-07.1",
        "goal": "hypertrophy",
        "phase": "build",
        "groups": {
          "chest": {
            "target_sets": 10,
            "max_sets": 12.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "back": {
            "target_sets": 10,
            "max_sets": 15.6,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "shoulders": {
            "target_sets": 6,
            "max_sets": 13.8,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "quads": {
            "target_sets": 10,
            "max_sets": 12.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "hamstrings": {
            "target_sets": 10,
            "max_sets": 13.2,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "glutes": {
            "target_sets": 10,
            "max_sets": 18.0,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "biceps": {
            "target_sets": 6,
            "max_sets": 10.2,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "triceps": {
            "target_sets": 6,
            "max_sets": 8.4,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "calves": {
            "target_sets": 6,
            "max_sets": 7.2,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          },
          "core": {
            "target_sets": 6,
            "max_sets": 7.2,
            "baseline_sets": null,
            "priority": false,
            "source": "product_starting_default;block_progression_guard;persistent_envelope_guard"
          }
        },
        "anchor_from": "2026-12-08",
        "anchor_groups": {
          "chest": 10.0,
          "back": 13,
          "shoulders": 11.5,
          "quads": 10,
          "hamstrings": 11,
          "glutes": 15,
          "biceps": 8.5,
          "triceps": 7.0,
          "calves": 6,
          "core": 6
        },
        "counting": "Each exercise counts once per muscle group: direct + 0.5 supporting, never both for the same group. Warmups/optional work excluded.",
        "source_ids": [
          "acsm-2026",
          "iusca-2021",
          "baz-valle-2022",
          "pelland-2026"
        ],
        "limitations": "Starting targets and ceilings are product guardrails informed by research, not individual biological optima. Short sessions/equipment may require a smaller starting dose; do not fill the timing tolerance with extra work.",
        "anchor_policy": "Retained across blocks; changing dates/horizon does not renew a volume allowance.",
        "achieved_groups": {
          "chest": {
            "direct_sets": 9,
            "supporting_sets": 2,
            "equivalent_sets": 10.0,
            "frequency": 2
          },
          "back": {
            "direct_sets": 13,
            "supporting_sets": 0,
            "equivalent_sets": 13,
            "frequency": 2
          },
          "shoulders": {
            "direct_sets": 7,
            "supporting_sets": 9,
            "equivalent_sets": 11.5,
            "frequency": 2
          },
          "quads": {
            "direct_sets": 10,
            "supporting_sets": 0,
            "equivalent_sets": 10,
            "frequency": 2
          },
          "hamstrings": {
            "direct_sets": 11,
            "supporting_sets": 0,
            "equivalent_sets": 11,
            "frequency": 2
          },
          "glutes": {
            "direct_sets": 15,
            "supporting_sets": 0,
            "equivalent_sets": 15,
            "frequency": 2
          },
          "biceps": {
            "direct_sets": 2,
            "supporting_sets": 13,
            "equivalent_sets": 8.5,
            "frequency": 1
          },
          "triceps": {
            "direct_sets": 2,
            "supporting_sets": 10,
            "equivalent_sets": 7.0,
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
      },
      "progression": {
        "increase": "Consider a small supported change only after measured targets, technique and recovery justify it.",
        "hold": "Keep this prescription when actual results are incomplete; no automatic calendar progression.",
        "reduce": "Review and reduce manageable work when recovery or performance deteriorates; assess new pain first."
      },
      "sessions": [
        {
          "day_name": "Monday",
          "focus": "Upper A",
          "exercise_keys": [
            "incline_dumbbell_press",
            "assisted_pull_up",
            "barbell_overhead_press",
            "chest_supported_row",
            "machine_lateral_raise",
            "close_grip_push_up"
          ]
        },
        {
          "day_name": "Tuesday",
          "focus": "Lower A",
          "exercise_keys": [
            "hack_squat",
            "barbell_rdl",
            "leg_extension",
            "lying_leg_curl",
            "seated_calf_raise",
            "cable_crunch"
          ]
        },
        {
          "day_name": "Wednesday",
          "focus": "Rest",
          "exercise_keys": []
        },
        {
          "day_name": "Thursday",
          "focus": "Upper B",
          "exercise_keys": [
            "incline_dumbbell_press",
            "chest_supported_row",
            "pec_deck",
            "assisted_pull_up",
            "band_curl",
            "machine_lateral_raise"
          ]
        },
        {
          "day_name": "Friday",
          "focus": "Lower B",
          "exercise_keys": [
            "hack_squat",
            "barbell_rdl",
            "lying_leg_curl",
            "seated_calf_raise",
            "cable_crunch"
          ]
        },
        {
          "day_name": "Saturday",
          "focus": "Rest",
          "exercise_keys": []
        },
        {
          "day_name": "Sunday",
          "focus": "Rest",
          "exercise_keys": []
        }
      ],
      "muscle_targets": [
        {
          "muscle": "chest",
          "min_sets": 0,
          "max_sets": 12,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "lats",
          "min_sets": 0,
          "max_sets": 16,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "upper_back",
          "min_sets": 0,
          "max_sets": 16,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "front_delts",
          "min_sets": 0,
          "max_sets": 14,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "side_delts",
          "min_sets": 0,
          "max_sets": 14,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "rear_delts",
          "min_sets": 0,
          "max_sets": 14,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "biceps",
          "min_sets": 0,
          "max_sets": 11,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "triceps",
          "min_sets": 0,
          "max_sets": 9,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "quads",
          "min_sets": 0,
          "max_sets": 12,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "hamstrings",
          "min_sets": 0,
          "max_sets": 14,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "glutes",
          "min_sets": 0,
          "max_sets": 18,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "calves",
          "min_sets": 0,
          "max_sets": 8,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        },
        {
          "muscle": "core",
          "min_sets": 0,
          "max_sets": 8,
          "rationale": "Direct and regional exposure are reviewed separately from the grouped overlap ceiling."
        }
      ],
      "quality_exceptions": [],
      "candidate_policy": "hypertrophy-candidates-2026-12-09.1",
      "target_origin": "independent_workload_envelope",
      "quality_report": {
        "schema_version": 1,
        "issues": [],
        "accepted_exceptions": [],
        "regional_and_group_ledger": {
          "week": 1,
          "muscles": {
            "chest": {
              "direct_sets": 9,
              "supporting_sets": 2,
              "equivalent_sets": 10.0,
              "frequency": 2
            },
            "lats": {
              "direct_sets": 6,
              "supporting_sets": 7,
              "equivalent_sets": 9.5,
              "frequency": 2
            },
            "upper_back": {
              "direct_sets": 7,
              "supporting_sets": 6,
              "equivalent_sets": 10.0,
              "frequency": 2
            },
            "front_delts": {
              "direct_sets": 3,
              "supporting_sets": 9,
              "equivalent_sets": 7.5,
              "frequency": 1
            },
            "side_delts": {
              "direct_sets": 4,
              "supporting_sets": 3,
              "equivalent_sets": 5.5,
              "frequency": 2
            },
            "rear_delts": {
              "direct_sets": 0,
              "supporting_sets": 0,
              "equivalent_sets": 0.0,
              "frequency": 0
            },
            "biceps": {
              "direct_sets": 2,
              "supporting_sets": 13,
              "equivalent_sets": 8.5,
              "frequency": 1
            },
            "triceps": {
              "direct_sets": 2,
              "supporting_sets": 10,
              "equivalent_sets": 7.0,
              "frequency": 1
            },
            "quads": {
              "direct_sets": 10,
              "supporting_sets": 0,
              "equivalent_sets": 10.0,
              "frequency": 2
            },
            "hamstrings": {
              "direct_sets": 11,
              "supporting_sets": 0,
              "equivalent_sets": 11.0,
              "frequency": 2
            },
            "glutes": {
              "direct_sets": 15,
              "supporting_sets": 0,
              "equivalent_sets": 15.0,
              "frequency": 2
            },
            "calves": {
              "direct_sets": 6,
              "supporting_sets": 0,
              "equivalent_sets": 6.0,
              "frequency": 2
            },
            "core": {
              "direct_sets": 6,
              "supporting_sets": 0,
              "equivalent_sets": 6.0,
              "frequency": 2
            }
          },
          "groups": {
            "chest": {
              "direct_sets": 9,
              "supporting_sets": 2,
              "equivalent_sets": 10.0,
              "frequency": 2
            },
            "back": {
              "direct_sets": 13,
              "supporting_sets": 0,
              "equivalent_sets": 13,
              "frequency": 2
            },
            "shoulders": {
              "direct_sets": 7,
              "supporting_sets": 9,
              "equivalent_sets": 11.5,
              "frequency": 2
            },
            "quads": {
              "direct_sets": 10,
              "supporting_sets": 0,
              "equivalent_sets": 10,
              "frequency": 2
            },
            "hamstrings": {
              "direct_sets": 11,
              "supporting_sets": 0,
              "equivalent_sets": 11,
              "frequency": 2
            },
            "glutes": {
              "direct_sets": 15,
              "supporting_sets": 0,
              "equivalent_sets": 15,
              "frequency": 2
            },
            "biceps": {
              "direct_sets": 2,
              "supporting_sets": 13,
              "equivalent_sets": 8.5,
              "frequency": 1
            },
            "triceps": {
              "direct_sets": 2,
              "supporting_sets": 10,
              "equivalent_sets": 7.0,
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
          },
          "sessions": [
            {
              "day_name": "Monday",
              "estimated_minutes": 40.0,
              "planned_minutes": 40,
              "allowed_minutes": 48.0
            },
            {
              "day_name": "Tuesday",
              "estimated_minutes": 38.0,
              "planned_minutes": 38,
              "allowed_minutes": 45.6
            },
            {
              "day_name": "Wednesday",
              "estimated_minutes": 0.0,
              "planned_minutes": 0,
              "allowed_minutes": 0.0
            },
            {
              "day_name": "Thursday",
              "estimated_minutes": 37.2,
              "planned_minutes": 38,
              "allowed_minutes": 45.6
            },
            {
              "day_name": "Friday",
              "estimated_minutes": 35.9,
              "planned_minutes": 36,
              "allowed_minutes": 43.199999999999996
            },
            {
              "day_name": "Saturday",
              "estimated_minutes": 0.0,
              "planned_minutes": 0,
              "allowed_minutes": 0.0
            },
            {
              "day_name": "Sunday",
              "estimated_minutes": 0.0,
              "planned_minutes": 0,
              "allowed_minutes": 0.0
            }
          ],
          "warnings": []
        },
        "fatigue_model": "categorical engineering heuristics; no physiological score",
        "professional_validation": "pending"
      }
    },
    "weeks": [
      {
        "week": 1,
        "intent": "Specific comparable results support these targeted edits; completion alone is insufficient.",
        "workouts": [
          {
            "day_name": "Monday",
            "focus": "Upper A",
            "duration_minutes": 40,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Incline Dumbbell Press",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:24:2026-11-30:incline_dumbbell_press",
                  "exercise_completion:47:2026-12-07:incline_dumbbell_press"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Assisted Pull-up",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:62:2026-12-03:assisted_pull_up",
                  "exercise_completion:48:2026-12-07:assisted_pull_up"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_overhead_press",
                "name": "Barbell Overhead Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Barbell Overhead Press",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:26:2026-11-30:barbell_overhead_press",
                  "exercise_completion:49:2026-12-07:barbell_overhead_press"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Chest Supported Dumbbell Row",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:27:2026-11-30:chest_supported_row",
                  "exercise_completion:50:2026-12-07:chest_supported_row"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Machine Lateral Raise",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:64:2026-12-03:machine_lateral_raise",
                  "exercise_completion:51:2026-12-07:machine_lateral_raise"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "close_grip_push_up",
                "name": "Close-grip Push-up",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Close-grip Push-up",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 11,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 11,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 11,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 11,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:29:2026-11-30:close_grip_push_up",
                  "exercise_completion:52:2026-12-07:close_grip_push_up"
                ],
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Tuesday",
            "focus": "Lower A",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Hack Squat",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:53:2026-12-01:hack_squat",
                  "exercise_completion:65:2026-12-04:hack_squat"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "leg_extension",
                "name": "Leg Extension",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Leg Extension",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:32:2026-11-24:leg_extension",
                  "exercise_completion:55:2026-12-01:leg_extension"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Lying Leg Curl",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:56:2026-12-01:lying_leg_curl",
                  "exercise_completion:67:2026-12-04:lying_leg_curl"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Wednesday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Thursday",
            "focus": "Upper B",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "pec_deck",
                "name": "Pec Deck",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Pec Deck",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:38:2026-11-26:pec_deck",
                  "exercise_completion:61:2026-12-03:pec_deck"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Assisted Pull-up",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:62:2026-12-03:assisted_pull_up",
                  "exercise_completion:48:2026-12-07:assisted_pull_up"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "band_curl",
                "name": "Resistance Band Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Resistance Band Curl",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 11,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 11,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 11,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 11,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:40:2026-11-26:band_curl",
                  "exercise_completion:63:2026-12-03:band_curl"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Machine Lateral Raise",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:64:2026-12-03:machine_lateral_raise",
                  "exercise_completion:51:2026-12-07:machine_lateral_raise"
                ],
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Friday",
            "focus": "Lower B",
            "duration_minutes": 36,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Hack Squat",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:53:2026-12-01:hack_squat",
                  "exercise_completion:65:2026-12-04:hack_squat"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Barbell Romanian Deadlift",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:43:2026-11-27:barbell_rdl",
                  "exercise_completion:66:2026-12-04:barbell_rdl"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Lying Leg Curl",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:56:2026-12-01:lying_leg_curl",
                  "exercise_completion:67:2026-12-04:lying_leg_curl"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Seated Calf Raise",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:45:2026-11-27:seated_calf_raise",
                  "exercise_completion:68:2026-12-04:seated_calf_raise"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Cable Crunch",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": 25,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": 25,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": 25,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": 25,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": 25,
                      "rest_seconds": 60,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": 25,
                      "rest_seconds": 60,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": 25,
                      "rest_seconds": 60,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": 25,
                      "rest_seconds": 60,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:46:2026-11-27:cable_crunch",
                  "exercise_completion:69:2026-12-04:cable_crunch"
                ],
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Saturday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Sunday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          }
        ]
      },
      {
        "week": 2,
        "intent": "Specific comparable results support these targeted edits; completion alone is insufficient.",
        "workouts": [
          {
            "day_name": "Monday",
            "focus": "Upper A",
            "duration_minutes": 40,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Incline Dumbbell Press",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:24:2026-11-30:incline_dumbbell_press",
                  "exercise_completion:47:2026-12-07:incline_dumbbell_press"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Assisted Pull-up",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:62:2026-12-03:assisted_pull_up",
                  "exercise_completion:48:2026-12-07:assisted_pull_up"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_overhead_press",
                "name": "Barbell Overhead Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Barbell Overhead Press",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:26:2026-11-30:barbell_overhead_press",
                  "exercise_completion:49:2026-12-07:barbell_overhead_press"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Chest Supported Dumbbell Row",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:27:2026-11-30:chest_supported_row",
                  "exercise_completion:50:2026-12-07:chest_supported_row"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Machine Lateral Raise",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:64:2026-12-03:machine_lateral_raise",
                  "exercise_completion:51:2026-12-07:machine_lateral_raise"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "close_grip_push_up",
                "name": "Close-grip Push-up",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Close-grip Push-up",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 11,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 11,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 11,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 11,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:29:2026-11-30:close_grip_push_up",
                  "exercise_completion:52:2026-12-07:close_grip_push_up"
                ],
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Tuesday",
            "focus": "Lower A",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Hack Squat",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:53:2026-12-01:hack_squat",
                  "exercise_completion:65:2026-12-04:hack_squat"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "leg_extension",
                "name": "Leg Extension",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_extension option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Leg Extension",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:32:2026-11-24:leg_extension",
                  "exercise_completion:55:2026-12-01:leg_extension"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Lying Leg Curl",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:56:2026-12-01:lying_leg_curl",
                  "exercise_completion:67:2026-12-04:lying_leg_curl"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 2,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": null,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 2,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": null,
                      "rest_seconds": 60,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Wednesday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Thursday",
            "focus": "Upper B",
            "duration_minutes": 38,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "incline_dumbbell_press",
                "name": "Incline Dumbbell Press",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_push option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 3,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 3,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "chest_supported_row",
                "name": "Chest Supported Dumbbell Row",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "horizontal_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": null,
                "targets": [
                  {
                    "repeat": 4,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 4,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "effort": "Use controlled technique and a manageable effort.",
                      "set_type": "working",
                      "rir": 2
                    }
                  ]
                },
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "pec_deck",
                "name": "Pec Deck",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "chest_adduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Pec Deck",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:38:2026-11-26:pec_deck",
                  "exercise_completion:61:2026-12-03:pec_deck"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "assisted_pull_up",
                "name": "Assisted Pull-up",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "vertical_pull option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Assisted Pull-up",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 7,
                    "reps_max": 10,
                    "load_kg": null,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 7,
                      "reps_max": 10,
                      "load_kg": null,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:62:2026-12-03:assisted_pull_up",
                  "exercise_completion:48:2026-12-07:assisted_pull_up"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "band_curl",
                "name": "Resistance Band Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "elbow_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Resistance Band Curl",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 11,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 11,
                    "reps_max": 15,
                    "load_kg": null,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 11,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 11,
                      "reps_max": 15,
                      "load_kg": null,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:40:2026-11-26:band_curl",
                  "exercise_completion:63:2026-12-03:band_curl"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "machine_lateral_raise",
                "name": "Machine Lateral Raise",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "shoulder_abduction option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Machine Lateral Raise",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:64:2026-12-03:machine_lateral_raise",
                  "exercise_completion:51:2026-12-07:machine_lateral_raise"
                ],
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Friday",
            "focus": "Lower B",
            "duration_minutes": 36,
            "optional": false,
            "session_type": "training",
            "exercises": [
              {
                "exercise_key": "hack_squat",
                "name": "Hack Squat",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "squat option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Hack Squat",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:53:2026-12-01:hack_squat",
                  "exercise_completion:65:2026-12-04:hack_squat"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "barbell_rdl",
                "name": "Barbell Romanian Deadlift",
                "kind": "resistance",
                "optional": false,
                "role": "primary_compound",
                "selection_reason": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "hinge option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Barbell Romanian Deadlift",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 6,
                    "reps_max": 10,
                    "load_kg": 25,
                    "rest_seconds": 120,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 6,
                      "reps_max": 10,
                      "load_kg": 25,
                      "rest_seconds": 120,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:43:2026-11-27:barbell_rdl",
                  "exercise_completion:66:2026-12-04:barbell_rdl"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "lying_leg_curl",
                "name": "Lying Leg Curl",
                "kind": "resistance",
                "optional": false,
                "role": "isolation",
                "selection_reason": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "knee_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Lying Leg Curl",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:56:2026-12-01:lying_leg_curl",
                  "exercise_completion:67:2026-12-04:lying_leg_curl"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "seated_calf_raise",
                "name": "Seated Calf Raise",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "calf_raise option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Seated Calf Raise",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 10,
                    "reps_max": 15,
                    "load_kg": 25,
                    "rest_seconds": 75,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 10,
                      "reps_max": 15,
                      "load_kg": 25,
                      "rest_seconds": 75,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:45:2026-11-27:seated_calf_raise",
                  "exercise_completion:68:2026-12-04:seated_calf_raise"
                ],
                "lifecycle_phase_id": "establish"
              },
              {
                "exercise_key": "cable_crunch",
                "name": "Cable Crunch",
                "kind": "resistance",
                "optional": false,
                "role": "accessory",
                "selection_reason": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "instructions": "core_flexion option selected to complement the goal and available facilities in this offline fixture.",
                "load_reference": "Cable Crunch",
                "targets": [
                  {
                    "repeat": 1,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": 25,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": 25,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": 25,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  },
                  {
                    "repeat": 1,
                    "reps_min": 8,
                    "reps_max": 12,
                    "load_kg": 25,
                    "rest_seconds": 60,
                    "effort": "Leave 2 reps in reserve. Use controlled technique and a manageable effort.",
                    "set_type": "working",
                    "seconds": null,
                    "distance_m": null
                  }
                ],
                "typed_prescription": {
                  "schema": "resistance.sets",
                  "version": 1,
                  "sets": [
                    {
                      "repeat": 1,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": 25,
                      "rest_seconds": 60,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": 25,
                      "rest_seconds": 60,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": 25,
                      "rest_seconds": 60,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    },
                    {
                      "repeat": 1,
                      "reps_min": 8,
                      "reps_max": 12,
                      "load_kg": 25,
                      "rest_seconds": 60,
                      "set_type": "working",
                      "rir": 2,
                      "effort": "Use controlled technique and a manageable effort."
                    }
                  ]
                },
                "progression_evidence_refs": [
                  "exercise_completion:46:2026-11-27:cable_crunch",
                  "exercise_completion:69:2026-12-04:cable_crunch"
                ],
                "lifecycle_phase_id": "establish"
              }
            ]
          },
          {
            "day_name": "Saturday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          },
          {
            "day_name": "Sunday",
            "focus": "Rest",
            "duration_minutes": 0,
            "optional": false,
            "session_type": "rest",
            "exercises": []
          }
        ]
      }
    ],
    "coaching_metadata": {
      "engine_version": 4,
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
      "training_environment": "full_gym",
      "effective_from": "2026-11-24"
    }
  },
  "proposed_roadmap": {
    "feasibility": "supported",
    "assessment": "Start from reported tolerance and review comparable performance before increasing work.",
    "questions": [],
    "assumptions": [
      "Working loads remain unknown until actual results are recorded."
    ],
    "phases": [
      {
        "id": "establish",
        "purpose": "Establish manageable repeatable training and review measured performance.",
        "entry_criteria": [
          "Confirm available days and suitable equipment."
        ],
        "exit_criteria": [
          "Review recorded results, technique and recovery before any progression."
        ],
        "milestones": [
          "Record comparable working sets and recovery across the review period."
        ],
        "horizon_weeks": 2,
        "horizon_reason": "A short measurement period allows review of the uncertain baseline."
      },
      {
        "id": "develop",
        "purpose": "Continue development using actual response and stable useful exercises.",
        "entry_criteria": [
          "Review baseline results before changing workload."
        ],
        "exit_criteria": [
          "Reassess performance and recovery before another phase."
        ],
        "milestones": [
          "Compare performance on unchanged exercise variants."
        ],
        "horizon_weeks": 3,
        "horizon_reason": "This future phase remains provisional until the initial review."
      }
    ],
    "current_phase_id": "establish",
    "lifecycle": {
      "version": "hypertrophy-lifecycle-1",
      "current_kind": "build",
      "phase_history": [],
      "milestone": {
        "kind": "repeatable_comparable_performance",
        "required_exposures": 2,
        "meaning": "Evidence review gate, not proof of hypertrophy or an automatic date transition."
      }
    }
  },
  "effective_from": "2026-12-08",
  "profile_snapshot": {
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
  "training_environment": "full_gym",
  "module_version": "2.2.0-stage6a-allocation",
  "knowledge_version": "hypertrophy-evidence-2026-12-08.1",
  "exercise_preferences": {}
}


## EXACT_LOAD

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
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
  "recent_results": [
    {
      "exercise_id": 9001,
      "date": "2026-12-06",
      "name": "Barbell Bench Press",
      "is_complete": true,
      "prescription": {
        "kind": "resistance",
        "exercise_key": "barbell_bench",
        "optional": false,
        "targets": [
          {
            "repeat": 3,
            "reps_min": 6,
            "reps_max": 10,
            "set_type": "working"
          }
        ]
      },
      "sets": [
        {
          "weight": 35,
          "reps": 8,
          "rpe": 8,
          "completed": true
        },
        {
          "weight": 35,
          "reps": 8,
          "rpe": 8,
          "completed": true
        },
        {
          "weight": 35,
          "reps": 8,
          "rpe": 8,
          "completed": true
        }
      ]
    }
  ],
  "checkins": [
    {
      "week_end": "2026-12-07",
      "recovery": "good",
      "technique": "confident",
      "energy": "normal",
      "difficulty": "manageable"
    }
  ],
  "feedback": "",
  "previous_programme": null,
  "replaces_plan_id": null
}
```


### Construction 1

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_split_squat / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_bench / primary_compound | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | 35 |
| Tuesday | band_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Tuesday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | face_pull / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | lying_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | 35 |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | close_grip_push_up / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Friday | dead_bug / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | dead_bug / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 42.5, "Tuesday": 37.25, "Wednesday": 0.0, "Thursday": 34.75, "Friday": 39.5, "Saturday": 0.0, "Sunday": 0.0}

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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "83a1ee65aedc01fa5fafcefc29a9b23669fe829504fea753f8d0754a9b5a79eb",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "lower",
      "Tuesday": "upper",
      "Thursday": "lower",
      "Friday": "upper"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "deadlift",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "dumbbell_split_squat",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_crunch",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "leg_extension",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "lying_leg_curl",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "seated_calf_raise",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "barbell_bench",
      "status": "reused_exact",
      "reference": "exercise_completion:9001:2026-12-06:barbell_bench",
      "guidance": "Repeat the supported exact-variant load without increment; stop/reassess if technique, effort or recovery differs.",
      "exposure": {
        "reference": "exercise_completion:9001:2026-12-06:barbell_bench",
        "exercise_key": "barbell_bench",
        "observed_on": "2026-12-06",
        "complete": true,
        "working_sets": 3,
        "loads_kg": [
          35,
          35,
          35
        ],
        "reps": [
          8,
          8,
          8
        ],
        "planned_min": [
          6,
          6,
          6
        ],
        "planned_max": [
          10,
          10,
          10
        ],
        "rpe": [
          8,
          8,
          8
        ],
        "quality": "recorded_working_sets",
        "phase_id": null
      },
      "age_days": 2,
      "comparable_exposures": 1,
      "suggested_kg": 35
    },
    {
      "day": "Tuesday",
      "exercise_key": "band_curl",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "cable_fly",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "face_pull",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_rdl",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_split_squat",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "lying_leg_curl",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "seated_calf_raise",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "barbell_bench",
      "status": "reused_exact",
      "reference": "exercise_completion:9001:2026-12-06:barbell_bench",
      "guidance": "Repeat the supported exact-variant load without increment; stop/reassess if technique, effort or recovery differs.",
      "exposure": {
        "reference": "exercise_completion:9001:2026-12-06:barbell_bench",
        "exercise_key": "barbell_bench",
        "observed_on": "2026-12-06",
        "complete": true,
        "working_sets": 3,
        "loads_kg": [
          35,
          35,
          35
        ],
        "reps": [
          8,
          8,
          8
        ],
        "planned_min": [
          6,
          6,
          6
        ],
        "planned_max": [
          10,
          10,
          10
        ],
        "rpe": [
          8,
          8,
          8
        ],
        "quality": "recorded_working_sets",
        "phase_id": null
      },
      "age_days": 2,
      "comparable_exposures": 1,
      "suggested_kg": 35
    },
    {
      "day": "Friday",
      "exercise_key": "cable_row",
      "status": "related_or_unmatched_only",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "dead_bug",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## NUMERIC_OVERRIDE

Final disposition: strategy_response_rejected

Exact synthetic athlete:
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

No construction: {
  "code": "invalid_response",
  "type": "SandboxError",
  "message": "Closed object mismatch at $"
}


## CONTRADICTORY_PRIORITY

Final disposition: strategy_response_rejected

Exact synthetic athlete:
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

No construction: {
  "code": "invalid_strategy",
  "type": "SandboxError",
  "message": "Strategy priority contradicts the saved athlete objective."
}


## UNSUPPORTED_REFERENCE

Final disposition: strategy_response_rejected

Exact synthetic athlete:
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

No construction: {
  "code": "invalid_strategy",
  "type": "SandboxError",
  "message": "Single-session evidence or actual short appointment is unsupported."
}


## DUPLICATE_DAY

Final disposition: strategy_response_rejected

Exact synthetic athlete:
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

No construction: {
  "code": "invalid_response",
  "type": "SandboxError",
  "message": "Duplicate strategic identity/day."
}


## PROVIDER_FAILURE

Final disposition: strategy_provider_failure

Exact synthetic athlete:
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

No construction: {
  "code": "strategy_provider_failure",
  "type": "SandboxError",
  "message": "Recorded synthetic strategy-provider failure."
}


## MALFORMED_CRITIQUE

Final disposition: critique_response_rejected

Exact synthetic athlete:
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


### Construction 1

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


## STALE_CRITIQUE

Final disposition: critique_response_rejected

Exact synthetic athlete:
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


### Construction 1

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


## CRITIQUE_REVISION

Final disposition: coaching_revision_required

Exact synthetic athlete:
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


### Construction 1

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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "cf090951484632df5d8836286717c51bef3fb5bbe8ba64e1bd78621cb71f5bf4",
  "decision": "revise",
  "assessment": "Recorded synthetic concern tests explicit bounded reconsideration; it does not establish this programme is professionally unsuitable.",
  "issues": [
    {
      "area": "session_coherence",
      "day": "",
      "exercise_key": "",
      "reason": "Please reconsider whether the complete weekly organisation is practical for this synthetic athlete."
    }
  ],
  "change_requests": [
    {
      "kind": "reconsider_strategy",
      "reason": "Evaluate a separately validated alternative day-purpose strategy without altering any numeric prescription directly."
    }
  ],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "concern",
      "rationale": "Synthetic recorded concern used to test revision routing."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "lower",
      "Tuesday": "upper",
      "Thursday": "lower",
      "Friday": "upper"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "band_curl",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_fly",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "face_pull",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## BOUNDED_REVISION

Final disposition: awaiting_qualitative_review

Exact synthetic athlete:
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


### Construction 1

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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "cf090951484632df5d8836286717c51bef3fb5bbe8ba64e1bd78621cb71f5bf4",
  "decision": "revise",
  "assessment": "Recorded synthetic concern tests explicit bounded reconsideration; it does not establish this programme is professionally unsuitable.",
  "issues": [
    {
      "area": "session_coherence",
      "day": "",
      "exercise_key": "",
      "reason": "Please reconsider whether the complete weekly organisation is practical for this synthetic athlete."
    }
  ],
  "change_requests": [
    {
      "kind": "reconsider_strategy",
      "reason": "Evaluate a separately validated alternative day-purpose strategy without altering any numeric prescription directly."
    }
  ],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "concern",
      "rationale": "Synthetic recorded concern used to test revision routing."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "lower",
      "Tuesday": "upper",
      "Thursday": "lower",
      "Friday": "upper"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Tuesday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Thursday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ],
      "Friday": [
        "full",
        "upper",
        "lower",
        "push",
        "pull"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "band_curl",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Tuesday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Friday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "cable_fly",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "face_pull",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


### Construction 2

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | assisted_pull_up / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Monday | barbell_overhead_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | barbell_overhead_press / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | cable_row / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Monday | pec_deck / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | dumbbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Tuesday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | lying_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | assisted_pull_up / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Thursday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | barbell_bench / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_row / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Thursday | dumbbell_floor_press / secondary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_split_squat / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | lying_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {"Monday": 42.5, "Tuesday": 38.0, "Wednesday": 0.0, "Thursday": 44.5, "Friday": 32.25, "Saturday": 0.0, "Sunday": 0.0}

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
    "direct_sets": 11,
    "supporting_sets": 0,
    "equivalent_sets": 11,
    "frequency": 2
  },
  "shoulders": {
    "direct_sets": 2,
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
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
    "supporting_sets": 11,
    "equivalent_sets": 5.5,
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

Mock critique (not professional assessment):
```json
{
  "version": 1,
  "prescription_fingerprint": "1035c6d8c372f99fcf05fca10ce51dad78765ec4d27f405f7bf43c3e96fe5c00",
  "decision": "approve",
  "assessment": "Recorded synthetic favourable response for orchestration testing; not a judgement by an AI or qualified coach.",
  "issues": [],
  "change_requests": [],
  "checks": [
    {
      "area": "goal_alignment",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "exercise_suitability",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "complementary_movements",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "session_coherence",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "recovery_fatigue",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "practical_execution",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "warmups",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "reps_rest_effort",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "calibration_progression",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    },
    {
      "area": "redundancy",
      "judgement": "no_material_concern",
      "rationale": "Synthetic recorded checkpoint only; no actual model or qualified coach assessed this area."
    }
  ]
}
```

Roadmap explanation:
```json
{
  "version": "stage6d-explanation-1",
  "basis": "Deterministic source-linked explanation; not live AI reasoning or qualified assessment.",
  "goal": {
    "objective": "hypertrophy",
    "saved_focus": "",
    "saved_regions": [],
    "strategy_intent": "balanced"
  },
  "phase": {
    "kind": "build",
    "declared_objective": "build_with_evidence",
    "horizon_weeks": 2,
    "entry": "Existing readiness and symptom screening must pass.",
    "exit": "An evidence review is due; a date or workout completion alone does not authorise transition."
  },
  "why_structure": {
    "actual_purposes": {
      "Monday": "upper",
      "Tuesday": "lower",
      "Thursday": "upper",
      "Friday": "lower"
    },
    "direct_strategy_constraints": {
      "Monday": [
        "upper"
      ],
      "Tuesday": [
        "lower"
      ],
      "Thursday": [
        "upper"
      ],
      "Friday": [
        "lower"
      ]
    },
    "limits": "A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine."
  },
  "record": [
    "record_load_reps_effort",
    "verify_technique",
    "record_recovery"
  ],
  "calibration": [
    {
      "day": "Monday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Monday",
      "exercise_key": "barbell_overhead_press",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Monday",
      "exercise_key": "close_grip_push_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Monday",
      "exercise_key": "pec_deck",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "dumbbell_rdl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "leg_extension",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Tuesday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "assisted_pull_up",
      "status": "unsupported_load_units",
      "reference": null,
      "guidance": "Assistance, band tension and bodyweight setup need explicit unit contracts; do not treat this record as lifted external kg."
    },
    {
      "day": "Thursday",
      "exercise_key": "barbell_bench",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "cable_row",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "dumbbell_floor_press",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Thursday",
      "exercise_key": "cable_crunch",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "deadlift",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "dumbbell_split_squat",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "lying_leg_curl",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    },
    {
      "day": "Friday",
      "exercise_key": "seated_calf_raise",
      "status": "unknown",
      "reference": null,
      "guidance": "Choose a manageable load with the prescribed RIR; record each actual set and technique. No maximal test. No numeric load transfer or automatic progression."
    }
  ],
  "progression": {
    "required_evidence": [
      "comparable actual sets, reps and effort",
      "technique confidence",
      "reported recovery and limitations"
    ],
    "hold": "Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.",
    "calendar_alone_advances": false
  },
  "reassessment": {
    "review_opportunity_days": 7,
    "required_observation_days": 7,
    "meaning": "Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention."
  },
  "limitations": [
    "Frozen roadmap still uses provisional one/two-week observation scaffolds.",
    "Contextual dose bands require qualified assessment.",
    "Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries."
  ],
  "field_effects": {
    "objective": "scope validation only",
    "weekly_intent": "context validation and explanation; no direct objective/constraint effect",
    "priority_muscles": "validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus",
    "maintenance_muscles": "validated labels/explanation only; no target reduction",
    "session_purposes": "direct hard day-purpose/composition constraints",
    "exercise_rankings": "direct bounded suitability/objective preferences",
    "preferred_families": "direct bounded rank offset, not a hard movement requirement",
    "recovery": "fixed preserve-assessed guard, not adjustable recovery intelligence",
    "calibration_requirements": "recording guidance metadata only; existing evidence rules independently control kg",
    "phase_objective": "phase-matched validation and explanation only; does not choose/advance phase",
    "exception_review_requests": "review metadata only; no automatic exception execution",
    "single_sessions": "evidence-gated hard identity and calibration-only structure constraints",
    "version": "contract validation only"
  },
  "prescription_mutated": false
}
```


## SEARCH_EXHAUSTION

Final disposition: search_exhausted

Exact synthetic athlete:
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


### Construction 1

Outcome: search_exhausted. Accepted: false. Synthetic/offline; professional assessment pending.

No prescription produced. {}


## INDEPENDENT_REJECTION

Final disposition: independently_invalid

Exact synthetic athlete:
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
    "session_minutes": 25,
    "weekly_minutes": 100,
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


### Construction 1

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | deadlift / primary_compound | working | 5 × 6–10 | 2 | 120 | unknown |
| Monday | leg_extension / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Tuesday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | dumbbell_floor_press / primary_compound | working | 6 × 6–10 | 2 | 120 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Thursday | lying_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_floor_press / primary_compound | working | 6 × 6–10 | 2 | 120 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |

Calculated minutes: {}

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
null
```

Exceptions: [{"issue_id": "coverage:back", "limitation": "time", "proposed_sets": 6, "reference_sets": 10, "evidence_refs": ["profile.session_minutes"], "reason": "back: proposed offline time review under 25-minute availability; actual candidate arithmetic and remaining useful-set feasibility require independent validation.", "alternatives_considered": ["reallocate_sets", "change_schedule"], "review_trigger": "Review actual tolerance, technique, recovery and the explicit scheduling conflict before progression."}, {"issue_id": "coverage:quads", "limitation": "time", "proposed_sets": 8.5, "reference_sets": 10, "evidence_refs": ["profile.session_minutes"], "reason": "quads: proposed offline time review under 25-minute availability; actual candidate arithmetic and remaining useful-set feasibility require independent validation.", "alternatives_considered": ["reallocate_sets", "change_schedule"], "review_trigger": "Review actual tolerance, technique, recovery and the explicit scheduling conflict before progression."}, {"issue_id": "coverage:biceps", "limitation": "time", "proposed_sets": 3.0, "reference_sets": 6, "evidence_refs": ["profile.session_minutes"], "reason": "biceps: proposed offline time review under 25-minute availability; actual candidate arithmetic and remaining useful-set feasibility require independent validation.", "alternatives_considered": ["reallocate_sets", "change_schedule"], "review_trigger": "Review actual tolerance, technique, recovery and the explicit scheduling conflict before progression."}, {"issue_id": "coverage:calves", "limitation": "time", "proposed_sets": 0, "reference_sets": 6, "evidence_refs": ["profile.session_minutes"], "reason": "calves: proposed offline time review under 25-minute availability; actual candidate arithmetic and remaining useful-set feasibility require independent validation.", "alternatives_considered": ["reallocate_sets", "change_schedule"], "review_trigger": "Review actual tolerance, technique, recovery and the explicit scheduling conflict before progression."}, {"issue_id": "coverage:core", "limitation": "time", "proposed_sets": 0, "reference_sets": 6, "evidence_refs": ["profile.session_minutes"], "reason": "core: proposed offline time review under 25-minute availability; actual candidate arithmetic and remaining useful-set feasibility require independent validation.", "alternatives_considered": ["reallocate_sets", "change_schedule"], "review_trigger": "Review actual tolerance, technique, recovery and the explicit scheduling conflict before progression."}]

Independent failure, if any: {"type": "PrescriptionIssues", "message": "back: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits.; quads: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits.; biceps: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits.; calves: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits.; core: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits.", "issues": [{"id": "coverage:back", "scope": "back", "proposed_sets": 6, "reference_sets": 10, "message": "back: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits."}, {"id": "coverage:quads", "scope": "quads", "proposed_sets": 8.5, "reference_sets": 10, "message": "quads: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits."}, {"id": "coverage:biceps", "scope": "biceps", "proposed_sets": 3.0, "reference_sets": 6, "message": "biceps: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits."}, {"id": "coverage:calves", "scope": "calves", "proposed_sets": 0, "reference_sets": 6, "message": "calves: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits."}, {"id": "coverage:core", "scope": "core", "proposed_sets": 0, "reference_sets": 6, "message": "core: material shortfall needs redistribution or a specific exception. The supplied limitation is not supported or another useful set fits."}]}


## FAVOURABLE_CANNOT_OVERRIDE

Final disposition: coaching_revision_required

Exact synthetic athlete:
```json
{
  "body_details": {
    "age": 41,
    "weight": 90,
    "height": 174,
    "gender": "female",
    "goal": "gain_muscle",
    "activity": "medium_activity",
    "trainingEnvironment": "full_gym"
  },
  "profile": {
    "primary_goal": "hypertrophy",
    "sport": "resistance",
    "experience": "intermediate",
    "available_days": [
      "Tuesday",
      "Thursday",
      "Sunday"
    ],
    "session_minutes": 50,
    "weekly_minutes": 150,
    "specific_focus": "Posterior deltoids",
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


### Construction 1

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Monday | Rest | — | — | — | — | — |
| Tuesday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | deadlift / primary_compound | working | 10 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_crunch / accessory | working | 6 × 10–15 | 2 | 75 | unknown |
| Tuesday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | face_pull / isolation | working | 1 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |
| Thursday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | barbell_bench / primary_compound | working | 11 × 6–10 | 2 | 120 | unknown |
| Thursday | barbell_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | barbell_curl / isolation | working | 1 × 10–15 | 2 | 75 | unknown |
| Thursday | leg_extension / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | leg_extension / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 2 × 10–15 | 2 | 75 | unknown |
| Friday | Rest | — | — | — | — | — |
| Saturday | Rest | — | — | — | — | — |
| Sunday | barbell_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Sunday | barbell_row / primary_compound | working | 10 × 6–10 | 2 | 120 | unknown |
| Sunday | leg_extension / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Sunday | leg_extension / isolation | working | 1 × 10–15 | 2 | 75 | unknown |
| Sunday | standing_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Sunday | standing_calf_raise / accessory | working | 4 × 10–15 | 2 | 75 | unknown |

Calculated minutes: {"Monday": 0.0, "Tuesday": 46.5, "Wednesday": 0.0, "Thursday": 50.0, "Friday": 0.0, "Saturday": 0.0, "Sunday": 42.5}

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
    "direct_sets": 11,
    "supporting_sets": 0,
    "equivalent_sets": 11,
    "frequency": 1
  },
  "back": {
    "direct_sets": 10,
    "supporting_sets": 1,
    "equivalent_sets": 10.5,
    "frequency": 1
  },
  "shoulders": {
    "direct_sets": 1,
    "supporting_sets": 11,
    "equivalent_sets": 6.5,
    "frequency": 1
  },
  "quads": {
    "direct_sets": 5,
    "supporting_sets": 10,
    "equivalent_sets": 10.0,
    "frequency": 2
  },
  "hamstrings": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 1
  },
  "glutes": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 1
  },
  "biceps": {
    "direct_sets": 1,
    "supporting_sets": 10,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "triceps": {
    "direct_sets": 0,
    "supporting_sets": 11,
    "equivalent_sets": 5.5,
    "frequency": 0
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
    "frequency": 1
  }
}
```

Exceptions: []

Independent failure, if any: null
