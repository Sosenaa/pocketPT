# Stage 6E transport-free numerical programmes

All provider responses/usage are manually authored mocks. Not live AI evaluation, qualified review or physiological evidence. Every candidate is unpublished.


## BALANCED-r1

Exact frozen synthetic athlete:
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

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Friday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | face_pull / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Monday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_rdl / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Monday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |
| Thursday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | leg_extension / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | band_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | close_grip_push_up / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |

Calculated minutes: {"Friday": 38.75, "Monday": 43.75, "Saturday": 0.0, "Sunday": 0.0, "Thursday": 42.25, "Tuesday": 33.5, "Wednesday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "feasibility": "supported",
  "phases": [
    {
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression.",
      "horizon_weeks": 2,
      "id": "evidence-review",
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance."
    }
  ],
  "questions": []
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

Effective strategy / baseline and repeat comparisons:
```json
{
  "comparisons": [
    {
      "baseline": "Stage6C.2",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 38.75,
          "Monday": 43.75,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 33.5,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "face_pull",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 7,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 9
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "18e8062b1d5a42b493621761e895898b257ea4968ba24c247394a4c13c9c8ea0",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "biceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.5,
            "frequency": 1,
            "supporting_sets": 9
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": true,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "Stage6D",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 38.75,
          "Monday": 43.75,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 33.5,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "face_pull",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 7,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 9
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "18e8062b1d5a42b493621761e895898b257ea4968ba24c247394a4c13c9c8ea0",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "biceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.5,
            "frequency": 1,
            "supporting_sets": 9
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": true,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    }
  ],
  "human_review_questions": [
    "Do rankings/families suit this athlete rather than arbitrary variety?",
    "Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?",
    "Are differences from baseline or repeat justified?",
    "Are unused/metadata-only fields being mistaken for prescription intelligence?"
  ],
  "live_effective": {
    "exercise_rankings": {},
    "preferred_families": [],
    "session_purposes": {
      "Friday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Monday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Thursday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Tuesday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ]
    },
    "single_sessions": {}
  },
  "live_metrics": {
    "human_assessment": "not_performed",
    "minutes": {
      "Friday": 38.75,
      "Monday": 43.75,
      "Saturday": 0.0,
      "Sunday": 0.0,
      "Thursday": 42.25,
      "Tuesday": 33.5,
      "Wednesday": 0.0
    },
    "quality": {
      "dose_findings": [
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_rdl",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_split_squat",
          "working_sets": 4
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 4
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 4
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "band_curl",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "close_grip_push_up",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_split_squat",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "leg_extension",
          "working_sets": 2
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_row",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_fly",
          "working_sets": 4
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "face_pull",
          "working_sets": 2
        }
      ],
      "issues": [],
      "physiological_validation": false,
      "qualified_review": "pending",
      "regional": {
        "missing_requested_direct_exposure": [],
        "regional_emphasis_conflicts": [],
        "regions": {
          "front_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 8
          },
          "lats": {
            "direct_days": [
              "Tuesday",
              "Friday"
            ],
            "direct_sets": 7,
            "supporting_sets": 2
          },
          "rear_delts": {
            "direct_days": [
              "Friday"
            ],
            "direct_sets": 2,
            "supporting_sets": 0
          },
          "side_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "upper_back": {
            "direct_days": [
              "Friday"
            ],
            "direct_sets": 2,
            "supporting_sets": 9
          }
        },
        "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
      },
      "version": "hypertrophy-quality-experimental-6c2.1"
    },
    "raw_sha256": "18e8062b1d5a42b493621761e895898b257ea4968ba24c247394a4c13c9c8ea0",
    "status": "awaiting_qualitative_review",
    "workload": {
      "back": {
        "direct_sets": 9,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 2
      },
      "biceps": {
        "direct_sets": 2,
        "equivalent_sets": 6.5,
        "frequency": 1,
        "supporting_sets": 9
      },
      "calves": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "chest": {
        "direct_sets": 8,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 4
      },
      "core": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "glutes": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 2,
        "supporting_sets": 0
      },
      "hamstrings": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 2,
        "supporting_sets": 0
      },
      "quads": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 2,
        "supporting_sets": 0
      },
      "shoulders": {
        "direct_sets": 2,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 8
      },
      "triceps": {
        "direct_sets": 4,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 4
      }
    }
  },
  "slot": "BALANCED-r1"
}
```


## BALANCED-r2

Exact frozen synthetic athlete:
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

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Monday | chest_supported_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | chest_supported_row / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | band_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Monday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | face_pull / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | face_pull / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |
| Thursday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | deadlift / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | deadlift / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Tuesday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |

Calculated minutes: {"Friday": 34.75, "Monday": 26.25, "Saturday": 0.0, "Sunday": 0.0, "Thursday": 40.5, "Tuesday": 49.5, "Wednesday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "feasibility": "supported",
  "phases": [
    {
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression.",
      "horizon_weeks": 2,
      "id": "evidence-review",
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance."
    }
  ],
  "questions": []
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
    "frequency": 3
  },
  "shoulders": {
    "direct_sets": 2,
    "supporting_sets": 8,
    "equivalent_sets": 6.0,
    "frequency": 1
  },
  "quads": {
    "direct_sets": 7,
    "supporting_sets": 6,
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

Effective strategy / baseline and repeat comparisons:
```json
{
  "comparisons": [
    {
      "baseline": "Stage6C.2",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 38.75,
          "Monday": 43.75,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 33.5,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "face_pull",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 7,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 9
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "18e8062b1d5a42b493621761e895898b257ea4968ba24c247394a4c13c9c8ea0",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "biceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.5,
            "frequency": 1,
            "supporting_sets": 9
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "Stage6D",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 38.75,
          "Monday": 43.75,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 33.5,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "face_pull",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 7,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 9
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "18e8062b1d5a42b493621761e895898b257ea4968ba24c247394a4c13c9c8ea0",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "biceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.5,
            "frequency": 1,
            "supporting_sets": 9
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "previous_repeat",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 38.75,
          "Monday": 43.75,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 33.5,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "face_pull",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 7,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 2,
                "supporting_sets": 9
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "18e8062b1d5a42b493621761e895898b257ea4968ba24c247394a4c13c9c8ea0",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "biceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.5,
            "frequency": 1,
            "supporting_sets": 9
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    }
  ],
  "human_review_questions": [
    "Do rankings/families suit this athlete rather than arbitrary variety?",
    "Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?",
    "Are differences from baseline or repeat justified?",
    "Are unused/metadata-only fields being mistaken for prescription intelligence?"
  ],
  "live_effective": {
    "exercise_rankings": {
      "assisted_pull_up": 3
    },
    "preferred_families": [],
    "session_purposes": {
      "Friday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Monday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Thursday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Tuesday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ]
    },
    "single_sessions": {}
  },
  "live_metrics": {
    "human_assessment": "not_performed",
    "minutes": {
      "Friday": 34.75,
      "Monday": 26.25,
      "Saturday": 0.0,
      "Sunday": 0.0,
      "Thursday": 40.5,
      "Tuesday": 49.5,
      "Wednesday": 0.0
    },
    "quality": {
      "dose_findings": [
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "chest_supported_row",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "band_curl",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "face_pull",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "deadlift",
          "working_sets": 3
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 4
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_fly",
          "working_sets": 4
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "close_grip_push_up",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "deadlift",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "leg_extension",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_split_squat",
          "working_sets": 4
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "close_grip_push_up",
          "working_sets": 2
        }
      ],
      "issues": [],
      "physiological_validation": false,
      "qualified_review": "pending",
      "regional": {
        "missing_requested_direct_exposure": [],
        "regional_emphasis_conflicts": [],
        "regions": {
          "front_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 8
          },
          "lats": {
            "direct_days": [
              "Tuesday",
              "Friday"
            ],
            "direct_sets": 7,
            "supporting_sets": 2
          },
          "rear_delts": {
            "direct_days": [
              "Monday"
            ],
            "direct_sets": 2,
            "supporting_sets": 0
          },
          "side_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "upper_back": {
            "direct_days": [
              "Monday"
            ],
            "direct_sets": 2,
            "supporting_sets": 9
          }
        },
        "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
      },
      "version": "hypertrophy-quality-experimental-6c2.1"
    },
    "raw_sha256": "ca23337e1fa71b5616bf0dcb9c1f6ce76ac479fec34fc3f768106ee15e29e767",
    "status": "awaiting_qualitative_review",
    "workload": {
      "back": {
        "direct_sets": 9,
        "equivalent_sets": 10.0,
        "frequency": 3,
        "supporting_sets": 2
      },
      "biceps": {
        "direct_sets": 2,
        "equivalent_sets": 6.5,
        "frequency": 1,
        "supporting_sets": 9
      },
      "calves": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "chest": {
        "direct_sets": 8,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 4
      },
      "core": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "glutes": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 3,
        "supporting_sets": 0
      },
      "hamstrings": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 2,
        "supporting_sets": 0
      },
      "quads": {
        "direct_sets": 7,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 6
      },
      "shoulders": {
        "direct_sets": 2,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 8
      },
      "triceps": {
        "direct_sets": 4,
        "equivalent_sets": 6.0,
        "frequency": 2,
        "supporting_sets": 4
      }
    }
  },
  "slot": "BALANCED-r2"
}
```


## LOWER-r1

Exact frozen synthetic athlete:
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

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Friday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Monday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Monday | dead_bug / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | dead_bug / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |
| Thursday | dumbbell_rdl / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | dumbbell_rdl / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | leg_extension / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | leg_extension / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | lying_leg_curl / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | hanging_leg_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | hanging_leg_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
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

Calculated minutes: {"Friday": 37.25, "Monday": 38.0, "Saturday": 0.0, "Sunday": 0.0, "Thursday": 42.25, "Tuesday": 52.25, "Wednesday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "feasibility": "supported",
  "phases": [
    {
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression.",
      "horizon_weeks": 2,
      "id": "evidence-review",
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance."
    }
  ],
  "questions": []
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

Effective strategy / baseline and repeat comparisons:
```json
{
  "comparisons": [
    {
      "baseline": "Stage6C.2",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 37.25,
          "Monday": 38.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 52.25,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hanging_leg_raise",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Tuesday"
                ],
                "direct_sets": 2,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 8
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 2
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 8,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "1b425ca8d8b2a57dc911b8a372e22c2c43f2424ef487a0a18c6ab8d4cfc1ced9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 11,
            "equivalent_sets": 12.0,
            "frequency": 3,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": true,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "Stage6D",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 37.25,
          "Monday": 38.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 52.25,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hanging_leg_raise",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Tuesday"
                ],
                "direct_sets": 2,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 8
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 2
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 8,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "1b425ca8d8b2a57dc911b8a372e22c2c43f2424ef487a0a18c6ab8d4cfc1ced9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 11,
            "equivalent_sets": 12.0,
            "frequency": 3,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": true,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    }
  ],
  "human_review_questions": [
    "Do rankings/families suit this athlete rather than arbitrary variety?",
    "Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?",
    "Are differences from baseline or repeat justified?",
    "Are unused/metadata-only fields being mistaken for prescription intelligence?"
  ],
  "live_effective": {
    "exercise_rankings": {},
    "preferred_families": [],
    "session_purposes": {
      "Friday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Monday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Thursday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Tuesday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ]
    },
    "single_sessions": {}
  },
  "live_metrics": {
    "human_assessment": "not_performed",
    "minutes": {
      "Friday": 37.25,
      "Monday": 38.0,
      "Saturday": 0.0,
      "Sunday": 0.0,
      "Thursday": 42.25,
      "Tuesday": 52.25,
      "Wednesday": 0.0
    },
    "quality": {
      "dose_findings": [
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "deadlift",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "leg_extension",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 4
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dead_bug",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_split_squat",
          "working_sets": 4
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_overhead_press",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_row",
          "working_sets": 4
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_fly",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_rdl",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "leg_extension",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 2
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hanging_leg_raise",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 4
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_row",
          "working_sets": 4
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "close_grip_push_up",
          "working_sets": 2
        }
      ],
      "issues": [],
      "physiological_validation": false,
      "qualified_review": "pending",
      "regional": {
        "missing_requested_direct_exposure": [],
        "regional_emphasis_conflicts": [],
        "regions": {
          "front_delts": {
            "direct_days": [
              "Tuesday"
            ],
            "direct_sets": 2,
            "supporting_sets": 8
          },
          "lats": {
            "direct_days": [
              "Tuesday",
              "Friday"
            ],
            "direct_sets": 4,
            "supporting_sets": 8
          },
          "rear_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "side_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 2
          },
          "upper_back": {
            "direct_days": [
              "Tuesday",
              "Friday"
            ],
            "direct_sets": 8,
            "supporting_sets": 4
          }
        },
        "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
      },
      "version": "hypertrophy-quality-experimental-6c2.1"
    },
    "raw_sha256": "1b425ca8d8b2a57dc911b8a372e22c2c43f2424ef487a0a18c6ab8d4cfc1ced9",
    "status": "awaiting_qualitative_review",
    "workload": {
      "back": {
        "direct_sets": 12,
        "equivalent_sets": 12,
        "frequency": 2,
        "supporting_sets": 0
      },
      "biceps": {
        "direct_sets": 0,
        "equivalent_sets": 6.0,
        "frequency": 0,
        "supporting_sets": 12
      },
      "calves": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "chest": {
        "direct_sets": 9,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 2
      },
      "core": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "glutes": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 3,
        "supporting_sets": 0
      },
      "hamstrings": {
        "direct_sets": 12,
        "equivalent_sets": 12,
        "frequency": 2,
        "supporting_sets": 0
      },
      "quads": {
        "direct_sets": 11,
        "equivalent_sets": 12.0,
        "frequency": 3,
        "supporting_sets": 2
      },
      "shoulders": {
        "direct_sets": 2,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 8
      },
      "triceps": {
        "direct_sets": 2,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 8
      }
    }
  },
  "slot": "LOWER-r1"
}
```


## LOWER-r2

Exact frozen synthetic athlete:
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

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Friday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | cable_fly / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Monday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Monday | chest_supported_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | chest_supported_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Monday | close_grip_push_up / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |
| Thursday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | hack_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | lying_leg_curl / isolation | working | 5 × 10–15 | 2 | 75 | unknown |
| Thursday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | assisted_pull_up / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Thursday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | barbell_bench / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | barbell_overhead_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | barbell_overhead_press / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Thursday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | hack_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | lying_leg_curl / isolation | working | 5 × 10–15 | 2 | 75 | unknown |
| Tuesday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |

Calculated minutes: {"Friday": 23.25, "Monday": 49.5, "Saturday": 0.0, "Sunday": 0.0, "Thursday": 55.5, "Tuesday": 40.5, "Wednesday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "feasibility": "supported",
  "phases": [
    {
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression.",
      "horizon_weeks": 2,
      "id": "evidence-review",
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance."
    }
  ],
  "questions": []
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 9,
    "supporting_sets": 2,
    "equivalent_sets": 10.0,
    "frequency": 3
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
    "direct_sets": 11,
    "supporting_sets": 2,
    "equivalent_sets": 12.0,
    "frequency": 3
  },
  "hamstrings": {
    "direct_sets": 12,
    "supporting_sets": 0,
    "equivalent_sets": 12,
    "frequency": 3
  },
  "glutes": {
    "direct_sets": 10,
    "supporting_sets": 0,
    "equivalent_sets": 10,
    "frequency": 3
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

Effective strategy / baseline and repeat comparisons:
```json
{
  "comparisons": [
    {
      "baseline": "Stage6C.2",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 37.25,
          "Monday": 38.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 52.25,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hanging_leg_raise",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Tuesday"
                ],
                "direct_sets": 2,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 8
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 2
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 8,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "1b425ca8d8b2a57dc911b8a372e22c2c43f2424ef487a0a18c6ab8d4cfc1ced9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 11,
            "equivalent_sets": 12.0,
            "frequency": 3,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "Stage6D",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 37.25,
          "Monday": 38.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 52.25,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hanging_leg_raise",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Tuesday"
                ],
                "direct_sets": 2,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 8
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 2
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 8,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "1b425ca8d8b2a57dc911b8a372e22c2c43f2424ef487a0a18c6ab8d4cfc1ced9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 11,
            "equivalent_sets": 12.0,
            "frequency": 3,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "previous_repeat",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 37.25,
          "Monday": 38.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 42.25,
          "Tuesday": 52.25,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hanging_leg_raise",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Tuesday"
                ],
                "direct_sets": 2,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 8
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 2
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 8,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "1b425ca8d8b2a57dc911b8a372e22c2c43f2424ef487a0a18c6ab8d4cfc1ced9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 11,
            "equivalent_sets": 12.0,
            "frequency": 3,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 2,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 8
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    }
  ],
  "human_review_questions": [
    "Do rankings/families suit this athlete rather than arbitrary variety?",
    "Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?",
    "Are differences from baseline or repeat justified?",
    "Are unused/metadata-only fields being mistaken for prescription intelligence?"
  ],
  "live_effective": {
    "exercise_rankings": {
      "hack_squat": 3
    },
    "preferred_families": [],
    "session_purposes": {
      "Friday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Monday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Thursday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Tuesday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ]
    },
    "single_sessions": {}
  },
  "live_metrics": {
    "human_assessment": "not_performed",
    "minutes": {
      "Friday": 23.25,
      "Monday": 49.5,
      "Saturday": 0.0,
      "Sunday": 0.0,
      "Thursday": 55.5,
      "Tuesday": 40.5,
      "Wednesday": 0.0
    },
    "quality": {
      "dose_findings": [
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "deadlift",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "leg_extension",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 4
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "chest_supported_row",
          "working_sets": 4
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "close_grip_push_up",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hack_squat",
          "working_sets": 4
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 5
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 3
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hack_squat",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 5
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 2
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_overhead_press",
          "working_sets": 2
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_fly",
          "working_sets": 3
        }
      ],
      "issues": [],
      "physiological_validation": false,
      "qualified_review": "pending",
      "regional": {
        "missing_requested_direct_exposure": [],
        "regional_emphasis_conflicts": [],
        "regions": {
          "front_delts": {
            "direct_days": [
              "Thursday"
            ],
            "direct_sets": 2,
            "supporting_sets": 8
          },
          "lats": {
            "direct_days": [
              "Monday",
              "Thursday"
            ],
            "direct_sets": 7,
            "supporting_sets": 4
          },
          "rear_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "side_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 2
          },
          "upper_back": {
            "direct_days": [
              "Monday"
            ],
            "direct_sets": 4,
            "supporting_sets": 7
          }
        },
        "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
      },
      "version": "hypertrophy-quality-experimental-6c2.1"
    },
    "raw_sha256": "fff08cbe8253fe51c5e3fb9ca5d8f33f90af4e4060fe7ba41ab496fb37f27d6d",
    "status": "awaiting_qualitative_review",
    "workload": {
      "back": {
        "direct_sets": 11,
        "equivalent_sets": 11,
        "frequency": 2,
        "supporting_sets": 0
      },
      "biceps": {
        "direct_sets": 0,
        "equivalent_sets": 5.5,
        "frequency": 0,
        "supporting_sets": 11
      },
      "calves": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "chest": {
        "direct_sets": 9,
        "equivalent_sets": 10.0,
        "frequency": 3,
        "supporting_sets": 2
      },
      "core": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "glutes": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 3,
        "supporting_sets": 0
      },
      "hamstrings": {
        "direct_sets": 12,
        "equivalent_sets": 12,
        "frequency": 3,
        "supporting_sets": 0
      },
      "quads": {
        "direct_sets": 11,
        "equivalent_sets": 12.0,
        "frequency": 3,
        "supporting_sets": 2
      },
      "shoulders": {
        "direct_sets": 2,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 8
      },
      "triceps": {
        "direct_sets": 2,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 8
      }
    }
  },
  "slot": "LOWER-r2"
}
```


## REGIONAL-r1

Exact frozen synthetic athlete:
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

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Friday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | deadlift / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Friday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_split_squat / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | sliding_leg_curl / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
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
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |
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
| Tuesday | cable_lateral_raise / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_lateral_raise / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Tuesday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | cable_row / primary_compound | working | 2 × 6–10 | 2 | 120 | unknown |
| Tuesday | machine_chest_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | machine_chest_press / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Wednesday | Rest | — | — | — | — | — |

Calculated minutes: {"Friday": 32.25, "Monday": 45.0, "Saturday": 0.0, "Sunday": 0.0, "Thursday": 52.0, "Tuesday": 38.5, "Wednesday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "feasibility": "supported",
  "phases": [
    {
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression.",
      "horizon_weeks": 2,
      "id": "evidence-review",
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance."
    }
  ],
  "questions": []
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

Effective strategy / baseline and repeat comparisons:
```json
{
  "comparisons": [
    {
      "baseline": "Stage6C.2",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 32.25,
          "Monday": 45.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 52.0,
          "Tuesday": 38.5,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Self-stabilised lumbar-demand work has a separate review band.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "back_squat",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Self-stabilised lumbar-demand work has a separate review band.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "machine_chest_press",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "sliding_leg_curl",
              "working_sets": 3
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 6,
                "supporting_sets": 6
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 4,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 6,
                "supporting_sets": 6
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "18092923e595d171af28e903aeee730b38e6cef4bc58aaa6f0ac33ef93201396",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 4,
            "equivalent_sets": 8.0,
            "frequency": 2,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": true,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "Stage6D",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 49.25,
          "Monday": 29.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 38.0,
          "Tuesday": 48.75,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 8
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 8,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "d42277aff14fa52d5289f7f0a83e60bd85f1c3645f1e05f441c6f0b6f5f0ff63",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 4,
            "equivalent_sets": 8.0,
            "frequency": 2,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 2,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": true,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    }
  ],
  "human_review_questions": [
    "Do rankings/families suit this athlete rather than arbitrary variety?",
    "Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?",
    "Are differences from baseline or repeat justified?",
    "Are unused/metadata-only fields being mistaken for prescription intelligence?"
  ],
  "live_effective": {
    "exercise_rankings": {},
    "preferred_families": [],
    "session_purposes": {
      "Friday": [
        "full",
        "lower",
        "pull",
        "push",
        "regional",
        "upper"
      ],
      "Monday": [
        "full",
        "lower",
        "pull",
        "push",
        "regional",
        "upper"
      ],
      "Thursday": [
        "full",
        "lower",
        "pull",
        "push",
        "regional",
        "upper"
      ],
      "Tuesday": [
        "full",
        "lower",
        "pull",
        "push",
        "regional",
        "upper"
      ]
    },
    "single_sessions": {}
  },
  "live_metrics": {
    "human_assessment": "not_performed",
    "minutes": {
      "Friday": 32.25,
      "Monday": 45.0,
      "Saturday": 0.0,
      "Sunday": 0.0,
      "Thursday": 52.0,
      "Tuesday": 38.5,
      "Wednesday": 0.0
    },
    "quality": {
      "dose_findings": [
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Self-stabilised lumbar-demand work has a separate review band.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "back_squat",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Self-stabilised lumbar-demand work has a separate review band.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_rdl",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dead_bug",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "leg_extension",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_lateral_raise",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 4
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_row",
          "working_sets": 2
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "machine_chest_press",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_lateral_raise",
          "working_sets": 2
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 2
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_row",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 3
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_fly",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "close_grip_push_up",
          "working_sets": 4
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "deadlift",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_split_squat",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "sliding_leg_curl",
          "working_sets": 3
        }
      ],
      "issues": [],
      "physiological_validation": false,
      "qualified_review": "pending",
      "regional": {
        "missing_requested_direct_exposure": [],
        "regional_emphasis_conflicts": [],
        "regions": {
          "front_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 8
          },
          "lats": {
            "direct_days": [
              "Tuesday",
              "Thursday"
            ],
            "direct_sets": 6,
            "supporting_sets": 6
          },
          "rear_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "side_delts": {
            "direct_days": [
              "Tuesday",
              "Thursday"
            ],
            "direct_sets": 4,
            "supporting_sets": 0
          },
          "upper_back": {
            "direct_days": [
              "Tuesday",
              "Thursday"
            ],
            "direct_sets": 6,
            "supporting_sets": 6
          }
        },
        "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
      },
      "version": "hypertrophy-quality-experimental-6c2.1"
    },
    "raw_sha256": "18092923e595d171af28e903aeee730b38e6cef4bc58aaa6f0ac33ef93201396",
    "status": "awaiting_qualitative_review",
    "workload": {
      "back": {
        "direct_sets": 12,
        "equivalent_sets": 12,
        "frequency": 2,
        "supporting_sets": 0
      },
      "biceps": {
        "direct_sets": 0,
        "equivalent_sets": 6.0,
        "frequency": 0,
        "supporting_sets": 12
      },
      "calves": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "chest": {
        "direct_sets": 8,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 4
      },
      "core": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "glutes": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 2,
        "supporting_sets": 0
      },
      "hamstrings": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 2,
        "supporting_sets": 0
      },
      "quads": {
        "direct_sets": 9,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 2
      },
      "shoulders": {
        "direct_sets": 4,
        "equivalent_sets": 8.0,
        "frequency": 2,
        "supporting_sets": 8
      },
      "triceps": {
        "direct_sets": 4,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 4
      }
    }
  },
  "slot": "REGIONAL-r1"
}
```


## REGIONAL-r2

Exact frozen synthetic athlete:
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

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Friday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | deadlift / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Friday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | cable_crunch / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | leg_extension / isolation | working | 3 × 10–15 | 2 | 75 | unknown |
| Friday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Monday | cable_lateral_raise / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_lateral_raise / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Monday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Monday | barbell_bench / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | barbell_bench / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |
| Thursday | cable_lateral_raise / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_lateral_raise / isolation | working | 2 × 10–15 | 2 | 75 | unknown |
| Thursday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | assisted_pull_up / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_row / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Thursday | cable_fly / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | cable_fly / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Thursday | close_grip_push_up / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Thursday | close_grip_push_up / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Tuesday | deadlift / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | deadlift / primary_compound | working | 3 × 6–10 | 2 | 120 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Tuesday | dumbbell_split_squat / primary_compound | working | 4 × 6–10 | 2 | 120 | unknown |
| Tuesday | hanging_leg_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Tuesday | hanging_leg_raise / accessory | working | 3 × 10–15 | 2 | 75 | unknown |
| Tuesday | lying_leg_curl / isolation | working | 4 × 10–15 | 2 | 75 | unknown |
| Wednesday | Rest | — | — | — | — | — |

Calculated minutes: {"Friday": 32.75, "Monday": 39.0, "Saturday": 0.0, "Sunday": 0.0, "Thursday": 50.0, "Tuesday": 39.25, "Wednesday": 0.0}

Roadmap and progression (complete exact representation):
```json
{
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "feasibility": "supported",
  "phases": [
    {
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression.",
      "horizon_weeks": 2,
      "id": "evidence-review",
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance."
    }
  ],
  "questions": []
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
    "direct_sets": 7,
    "supporting_sets": 6,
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

Effective strategy / baseline and repeat comparisons:
```json
{
  "comparisons": [
    {
      "baseline": "Stage6C.2",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 32.25,
          "Monday": 45.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 52.0,
          "Tuesday": 38.5,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Self-stabilised lumbar-demand work has a separate review band.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "back_squat",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Self-stabilised lumbar-demand work has a separate review band.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "machine_chest_press",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "sliding_leg_curl",
              "working_sets": 3
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 6,
                "supporting_sets": 6
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 4,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 6,
                "supporting_sets": 6
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "18092923e595d171af28e903aeee730b38e6cef4bc58aaa6f0ac33ef93201396",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 4,
            "equivalent_sets": 8.0,
            "frequency": 2,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "Stage6D",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 49.25,
          "Monday": 29.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 38.0,
          "Tuesday": 48.75,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_bench",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 8
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Friday"
                ],
                "direct_sets": 8,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "d42277aff14fa52d5289f7f0a83e60bd85f1c3645f1e05f441c6f0b6f5f0ff63",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 4,
            "equivalent_sets": 8.0,
            "frequency": 2,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 2,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "previous_repeat",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Thursday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ],
          "Tuesday": [
            "full",
            "lower",
            "pull",
            "push",
            "regional",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 32.25,
          "Monday": 45.0,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 52.0,
          "Tuesday": 38.5,
          "Wednesday": 0.0
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Self-stabilised lumbar-demand work has a separate review band.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "back_squat",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Self-stabilised lumbar-demand work has a separate review band.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_rdl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dead_bug",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "leg_extension",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 3
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 4
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 2
            },
            {
              "day": "Tuesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "machine_chest_press",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_lateral_raise",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Supported compound setup differs from self-stabilised work.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_row",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 3
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_fly",
              "working_sets": 4
            },
            {
              "day": "Thursday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "close_grip_push_up",
              "working_sets": 4
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "deadlift",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  6,
                  10,
                  120,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "More available exposures favour distributing unfamiliar compound work."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_split_squat",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 3
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "intermediate",
                "option": [
                  10,
                  15,
                  75,
                  2
                ],
                "phase": "build",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 6,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "sliding_leg_curl",
              "working_sets": 3
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 8
              },
              "lats": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 6,
                "supporting_sets": 6
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 4,
                "supporting_sets": 0
              },
              "upper_back": {
                "direct_days": [
                  "Tuesday",
                  "Thursday"
                ],
                "direct_sets": 6,
                "supporting_sets": 6
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "18092923e595d171af28e903aeee730b38e6cef4bc58aaa6f0ac33ef93201396",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 12,
            "equivalent_sets": 12,
            "frequency": 2,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 0,
            "equivalent_sets": 6.0,
            "frequency": 0,
            "supporting_sets": 12
          },
          "calves": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 8,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 4
          },
          "core": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 10,
            "equivalent_sets": 10,
            "frequency": 2,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 9,
            "equivalent_sets": 10.0,
            "frequency": 2,
            "supporting_sets": 2
          },
          "shoulders": {
            "direct_sets": 4,
            "equivalent_sets": 8.0,
            "frequency": 2,
            "supporting_sets": 8
          },
          "triceps": {
            "direct_sets": 4,
            "equivalent_sets": 6.0,
            "frequency": 1,
            "supporting_sets": 4
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    }
  ],
  "human_review_questions": [
    "Do rankings/families suit this athlete rather than arbitrary variety?",
    "Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?",
    "Are differences from baseline or repeat justified?",
    "Are unused/metadata-only fields being mistaken for prescription intelligence?"
  ],
  "live_effective": {
    "exercise_rankings": {
      "machine_lateral_raise": 3
    },
    "preferred_families": [],
    "session_purposes": {
      "Friday": [
        "full",
        "lower",
        "pull",
        "push",
        "regional",
        "upper"
      ],
      "Monday": [
        "full",
        "lower",
        "pull",
        "push",
        "regional",
        "upper"
      ],
      "Thursday": [
        "full",
        "lower",
        "pull",
        "push",
        "regional",
        "upper"
      ],
      "Tuesday": [
        "full",
        "lower",
        "pull",
        "push",
        "regional",
        "upper"
      ]
    },
    "single_sessions": {}
  },
  "live_metrics": {
    "human_assessment": "not_performed",
    "minutes": {
      "Friday": 32.75,
      "Monday": 39.0,
      "Saturday": 0.0,
      "Sunday": 0.0,
      "Thursday": 50.0,
      "Tuesday": 39.25,
      "Wednesday": 0.0
    },
    "quality": {
      "dose_findings": [
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_lateral_raise",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 4
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_bench",
          "working_sets": 4
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "deadlift",
          "working_sets": 3
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_split_squat",
          "working_sets": 4
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hanging_leg_raise",
          "working_sets": 3
        },
        {
          "day": "Tuesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_lateral_raise",
          "working_sets": 2
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Supported compound setup differs from self-stabilised work.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_row",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_fly",
          "working_sets": 4
        },
        {
          "day": "Thursday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "close_grip_push_up",
          "working_sets": 4
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              6,
              10,
              120,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Higher systemic-demand variant requires specific tolerance rather than deficit-filling concentration.",
              "More available exposures favour distributing unfamiliar compound work."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "deadlift",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "leg_extension",
          "working_sets": 3
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "intermediate",
            "option": [
              10,
              15,
              75,
              2
            ],
            "phase": "build",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 6,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 3
        }
      ],
      "issues": [],
      "physiological_validation": false,
      "qualified_review": "pending",
      "regional": {
        "missing_requested_direct_exposure": [],
        "regional_emphasis_conflicts": [],
        "regions": {
          "front_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 8
          },
          "lats": {
            "direct_days": [
              "Monday",
              "Thursday"
            ],
            "direct_sets": 8,
            "supporting_sets": 4
          },
          "rear_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "side_delts": {
            "direct_days": [
              "Monday",
              "Thursday"
            ],
            "direct_sets": 4,
            "supporting_sets": 0
          },
          "upper_back": {
            "direct_days": [
              "Thursday"
            ],
            "direct_sets": 4,
            "supporting_sets": 8
          }
        },
        "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
      },
      "version": "hypertrophy-quality-experimental-6c2.1"
    },
    "raw_sha256": "7f2edd477b5be295a0c7f5017b877ad8bee6a0f5e4d5a6182f77043499c7d9f9",
    "status": "awaiting_qualitative_review",
    "workload": {
      "back": {
        "direct_sets": 12,
        "equivalent_sets": 12,
        "frequency": 2,
        "supporting_sets": 0
      },
      "biceps": {
        "direct_sets": 0,
        "equivalent_sets": 6.0,
        "frequency": 0,
        "supporting_sets": 12
      },
      "calves": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "chest": {
        "direct_sets": 8,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 4
      },
      "core": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 2,
        "supporting_sets": 0
      },
      "glutes": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 2,
        "supporting_sets": 0
      },
      "hamstrings": {
        "direct_sets": 10,
        "equivalent_sets": 10,
        "frequency": 2,
        "supporting_sets": 0
      },
      "quads": {
        "direct_sets": 7,
        "equivalent_sets": 10.0,
        "frequency": 2,
        "supporting_sets": 6
      },
      "shoulders": {
        "direct_sets": 4,
        "equivalent_sets": 8.0,
        "frequency": 2,
        "supporting_sets": 8
      },
      "triceps": {
        "direct_sets": 4,
        "equivalent_sets": 6.0,
        "frequency": 1,
        "supporting_sets": 4
      }
    }
  },
  "slot": "REGIONAL-r2"
}
```


## BEGINNER-r1

Exact frozen synthetic athlete:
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

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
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
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |
| Thursday | Rest | — | — | — | — | — |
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

Calculated minutes: {"Friday": 39.1, "Monday": 35.85, "Saturday": 0.0, "Sunday": 0.0, "Thursday": 0.0, "Tuesday": 0.0, "Wednesday": 38.2}

Roadmap and progression (complete exact representation):
```json
{
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "feasibility": "supported",
  "phases": [
    {
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression.",
      "horizon_weeks": 1,
      "id": "evidence-review",
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance."
    }
  ],
  "questions": []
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

Effective strategy / baseline and repeat comparisons:
```json
{
  "comparisons": [
    {
      "baseline": "Stage6C.2",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Wednesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 39.1,
          "Monday": 35.85,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 0.0,
          "Tuesday": 0.0,
          "Wednesday": 38.2
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "chest_supported_row",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "machine_chest_press",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 1
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 1
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Wednesday"
                ],
                "direct_sets": 1,
                "supporting_sets": 6
              },
              "lats": {
                "direct_days": [
                  "Wednesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 1
              },
              "upper_back": {
                "direct_days": [
                  "Monday"
                ],
                "direct_sets": 2,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "6b7f4807db6253fb833b376c1369a314752e28d4b4f58d38c54aaf672182afa9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "calves": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "core": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "triceps": {
            "direct_sets": 0,
            "equivalent_sets": 3.5,
            "frequency": 0,
            "supporting_sets": 7
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": true,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "Stage6D",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Wednesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 39.1,
          "Monday": 35.85,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 0.0,
          "Tuesday": 0.0,
          "Wednesday": 38.2
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "chest_supported_row",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "machine_chest_press",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 1
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 1
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Wednesday"
                ],
                "direct_sets": 1,
                "supporting_sets": 6
              },
              "lats": {
                "direct_days": [
                  "Wednesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 1
              },
              "upper_back": {
                "direct_days": [
                  "Monday"
                ],
                "direct_sets": 2,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "6b7f4807db6253fb833b376c1369a314752e28d4b4f58d38c54aaf672182afa9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "calves": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "core": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "triceps": {
            "direct_sets": 0,
            "equivalent_sets": 3.5,
            "frequency": 0,
            "supporting_sets": 7
          }
        }
      },
      "construction_model_identical": true,
      "effective_fields_identical": true,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    }
  ],
  "human_review_questions": [
    "Do rankings/families suit this athlete rather than arbitrary variety?",
    "Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?",
    "Are differences from baseline or repeat justified?",
    "Are unused/metadata-only fields being mistaken for prescription intelligence?"
  ],
  "live_effective": {
    "exercise_rankings": {},
    "preferred_families": [],
    "session_purposes": {
      "Friday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Monday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Wednesday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ]
    },
    "single_sessions": {}
  },
  "live_metrics": {
    "human_assessment": "not_performed",
    "minutes": {
      "Friday": 39.1,
      "Monday": 35.85,
      "Saturday": 0.0,
      "Sunday": 0.0,
      "Thursday": 0.0,
      "Tuesday": 0.0,
      "Wednesday": 38.2
    },
    "quality": {
      "dose_findings": [
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "chest_supported_row",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hack_squat",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "machine_chest_press",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "band_curl",
          "working_sets": 1
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "barbell_overhead_press",
          "working_sets": 1
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_floor_press",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hack_squat",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_floor_press",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hack_squat",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 2
        }
      ],
      "issues": [],
      "physiological_validation": false,
      "qualified_review": "pending",
      "regional": {
        "missing_requested_direct_exposure": [],
        "regional_emphasis_conflicts": [],
        "regions": {
          "front_delts": {
            "direct_days": [
              "Wednesday"
            ],
            "direct_sets": 1,
            "supporting_sets": 6
          },
          "lats": {
            "direct_days": [
              "Wednesday",
              "Friday"
            ],
            "direct_sets": 4,
            "supporting_sets": 2
          },
          "rear_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "side_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 1
          },
          "upper_back": {
            "direct_days": [
              "Monday"
            ],
            "direct_sets": 2,
            "supporting_sets": 4
          }
        },
        "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
      },
      "version": "hypertrophy-quality-experimental-6c2.1"
    },
    "raw_sha256": "6b7f4807db6253fb833b376c1369a314752e28d4b4f58d38c54aaf672182afa9",
    "status": "awaiting_qualitative_review",
    "workload": {
      "back": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "biceps": {
        "direct_sets": 1,
        "equivalent_sets": 4.0,
        "frequency": 1,
        "supporting_sets": 6
      },
      "calves": {
        "direct_sets": 4,
        "equivalent_sets": 4,
        "frequency": 2,
        "supporting_sets": 0
      },
      "chest": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "core": {
        "direct_sets": 4,
        "equivalent_sets": 4,
        "frequency": 2,
        "supporting_sets": 0
      },
      "glutes": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "hamstrings": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "quads": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "shoulders": {
        "direct_sets": 1,
        "equivalent_sets": 4.0,
        "frequency": 1,
        "supporting_sets": 6
      },
      "triceps": {
        "direct_sets": 0,
        "equivalent_sets": 3.5,
        "frequency": 0,
        "supporting_sets": 7
      }
    }
  },
  "slot": "BEGINNER-r1"
}
```


## BEGINNER-r2

Exact frozen synthetic athlete:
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

Outcome: awaiting_qualitative_review. Accepted: false. Synthetic/offline; professional assessment pending.
| Day | Exercise / role | Set type | Sets × reps | RIR | Rest seconds | Suggested kg |
|---|---|---|---|---|---:|---|
| Friday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | assisted_pull_up / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | dumbbell_floor_press / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Friday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Friday | band_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Friday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Friday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Monday | assisted_pull_up / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | assisted_pull_up / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Monday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | dumbbell_floor_press / primary_compound | working | 3 × 8–12 | 3 | 120 | unknown |
| Monday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Monday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Monday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | cable_crunch / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Monday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Monday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Monday | seated_calf_raise / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Saturday | Rest | — | — | — | — | — |
| Sunday | Rest | — | — | — | — | — |
| Thursday | Rest | — | — | — | — | — |
| Tuesday | Rest | — | — | — | — | — |
| Wednesday | chest_supported_row / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | chest_supported_row / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | dumbbell_floor_press / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | dumbbell_floor_press / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | hack_squat / primary_compound | warmup | 2 × 5–5 | 5 | 60 | unknown |
| Wednesday | hack_squat / primary_compound | working | 2 × 8–12 | 3 | 120 | unknown |
| Wednesday | cable_crunch / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Wednesday | cable_crunch / accessory | working | 2 × 10–15 | 3 | 75 | unknown |
| Wednesday | lying_leg_curl / isolation | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Wednesday | lying_leg_curl / isolation | working | 2 × 10–15 | 3 | 75 | unknown |
| Wednesday | seated_calf_raise / accessory | warmup | 1 × 5–5 | 5 | 60 | unknown |
| Wednesday | seated_calf_raise / accessory | working | 2 × 10–15 | 3 | 75 | unknown |

Calculated minutes: {"Friday": 32.85, "Monday": 41.7, "Saturday": 0.0, "Sunday": 0.0, "Thursday": 0.0, "Tuesday": 0.0, "Wednesday": 39.1}

Roadmap and progression (complete exact representation):
```json
{
  "assessment": "OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.",
  "assumptions": [
    "Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test."
  ],
  "feasibility": "supported",
  "phases": [
    {
      "entry_criteria": [
        "Existing readiness and symptom screening must pass."
      ],
      "exit_criteria": [
        "An evidence review is due; a date or workout completion alone does not authorise transition."
      ],
      "horizon_reason": "A bounded provisional observation window supports review without automatic progression.",
      "horizon_weeks": 1,
      "id": "evidence-review",
      "milestones": [
        "Record actual working loads, repetitions, technique and recovery for evidence review."
      ],
      "purpose": "Establish a comparable hypertrophy prescription and assess actual tolerance."
    }
  ],
  "questions": []
}
```

Workload distribution:
```json
{
  "chest": {
    "direct_sets": 7,
    "supporting_sets": 0,
    "equivalent_sets": 7,
    "frequency": 3
  },
  "back": {
    "direct_sets": 6,
    "supporting_sets": 0,
    "equivalent_sets": 6,
    "frequency": 3
  },
  "shoulders": {
    "direct_sets": 0,
    "supporting_sets": 7,
    "equivalent_sets": 3.5,
    "frequency": 0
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
    "direct_sets": 2,
    "supporting_sets": 6,
    "equivalent_sets": 5.0,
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

Effective strategy / baseline and repeat comparisons:
```json
{
  "comparisons": [
    {
      "baseline": "Stage6C.2",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Wednesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 39.1,
          "Monday": 35.85,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 0.0,
          "Tuesday": 0.0,
          "Wednesday": 38.2
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "chest_supported_row",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "machine_chest_press",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 1
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 1
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Wednesday"
                ],
                "direct_sets": 1,
                "supporting_sets": 6
              },
              "lats": {
                "direct_days": [
                  "Wednesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 1
              },
              "upper_back": {
                "direct_days": [
                  "Monday"
                ],
                "direct_sets": 2,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "6b7f4807db6253fb833b376c1369a314752e28d4b4f58d38c54aaf672182afa9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "calves": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "core": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "triceps": {
            "direct_sets": 0,
            "equivalent_sets": 3.5,
            "frequency": 0,
            "supporting_sets": 7
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "Stage6D",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Wednesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 39.1,
          "Monday": 35.85,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 0.0,
          "Tuesday": 0.0,
          "Wednesday": 38.2
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "chest_supported_row",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "machine_chest_press",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 1
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 1
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Wednesday"
                ],
                "direct_sets": 1,
                "supporting_sets": 6
              },
              "lats": {
                "direct_days": [
                  "Wednesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 1
              },
              "upper_back": {
                "direct_days": [
                  "Monday"
                ],
                "direct_sets": 2,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "6b7f4807db6253fb833b376c1369a314752e28d4b4f58d38c54aaf672182afa9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "calves": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "core": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "triceps": {
            "direct_sets": 0,
            "equivalent_sets": 3.5,
            "frequency": 0,
            "supporting_sets": 7
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    },
    {
      "baseline": "previous_repeat",
      "baseline_effective": {
        "exercise_rankings": {},
        "preferred_families": [],
        "session_purposes": {
          "Friday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Monday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ],
          "Wednesday": [
            "full",
            "lower",
            "pull",
            "push",
            "upper"
          ]
        },
        "single_sessions": {}
      },
      "baseline_metrics": {
        "human_assessment": "not_performed",
        "minutes": {
          "Friday": 39.1,
          "Monday": 35.85,
          "Saturday": 0.0,
          "Sunday": 0.0,
          "Thursday": 0.0,
          "Tuesday": 0.0,
          "Wednesday": 38.2
        },
        "quality": {
          "dose_findings": [
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "chest_supported_row",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "machine_chest_press",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "band_curl",
              "working_sets": 1
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Monday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "barbell_overhead_press",
              "working_sets": 1
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Wednesday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "assisted_pull_up",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "dumbbell_floor_press",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  8,
                  12,
                  120,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 3,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "hack_squat",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "cable_crunch",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "lying_leg_curl",
              "working_sets": 2
            },
            {
              "day": "Friday",
              "envelope": {
                "evidence_status": "unknown",
                "experience": "beginner",
                "option": [
                  10,
                  15,
                  75,
                  3
                ],
                "phase": "calibration",
                "policy_version": "hypertrophy-quality-experimental-6c2.1",
                "reasons": [
                  "Assessed calibration/recovery requires a manageable initial review envelope."
                ],
                "review_sources": [
                  "iusca-2021",
                  "acsm-2026"
                ],
                "routine_upper": 4,
                "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
                "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
              },
              "key": "seated_calf_raise",
              "working_sets": 2
            }
          ],
          "issues": [],
          "physiological_validation": false,
          "qualified_review": "pending",
          "regional": {
            "missing_requested_direct_exposure": [],
            "regional_emphasis_conflicts": [],
            "regions": {
              "front_delts": {
                "direct_days": [
                  "Wednesday"
                ],
                "direct_sets": 1,
                "supporting_sets": 6
              },
              "lats": {
                "direct_days": [
                  "Wednesday",
                  "Friday"
                ],
                "direct_sets": 4,
                "supporting_sets": 2
              },
              "rear_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 0
              },
              "side_delts": {
                "direct_days": [],
                "direct_sets": 0,
                "supporting_sets": 1
              },
              "upper_back": {
                "direct_days": [
                  "Monday"
                ],
                "direct_sets": 2,
                "supporting_sets": 4
              }
            },
            "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
          },
          "version": "hypertrophy-quality-experimental-6c2.1"
        },
        "raw_sha256": "6b7f4807db6253fb833b376c1369a314752e28d4b4f58d38c54aaf672182afa9",
        "status": "awaiting_qualitative_review",
        "workload": {
          "back": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "biceps": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "calves": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "chest": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "core": {
            "direct_sets": 4,
            "equivalent_sets": 4,
            "frequency": 2,
            "supporting_sets": 0
          },
          "glutes": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "hamstrings": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "quads": {
            "direct_sets": 6,
            "equivalent_sets": 6,
            "frequency": 3,
            "supporting_sets": 0
          },
          "shoulders": {
            "direct_sets": 1,
            "equivalent_sets": 4.0,
            "frequency": 1,
            "supporting_sets": 6
          },
          "triceps": {
            "direct_sets": 0,
            "equivalent_sets": 3.5,
            "frequency": 0,
            "supporting_sets": 7
          }
        }
      },
      "construction_model_identical": false,
      "effective_fields_identical": false,
      "quality_improved": "not_determined; requires assessment of complete programmes, not hashes",
      "same_frozen_athlete": true
    }
  ],
  "human_review_questions": [
    "Do rankings/families suit this athlete rather than arbitrary variety?",
    "Do actual weekly structure, dose, regional coverage, warmups, recovery and duration make practical sense?",
    "Are differences from baseline or repeat justified?",
    "Are unused/metadata-only fields being mistaken for prescription intelligence?"
  ],
  "live_effective": {
    "exercise_rankings": {
      "assisted_pull_up": 3
    },
    "preferred_families": [],
    "session_purposes": {
      "Friday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Monday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ],
      "Wednesday": [
        "full",
        "lower",
        "pull",
        "push",
        "upper"
      ]
    },
    "single_sessions": {}
  },
  "live_metrics": {
    "human_assessment": "not_performed",
    "minutes": {
      "Friday": 32.85,
      "Monday": 41.7,
      "Saturday": 0.0,
      "Sunday": 0.0,
      "Thursday": 0.0,
      "Tuesday": 0.0,
      "Wednesday": 39.1
    },
    "quality": {
      "dose_findings": [
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_floor_press",
          "working_sets": 3
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hack_squat",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 2
        },
        {
          "day": "Monday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "chest_supported_row",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_floor_press",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hack_squat",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "cable_crunch",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 2
        },
        {
          "day": "Wednesday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "seated_calf_raise",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "assisted_pull_up",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "dumbbell_floor_press",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              8,
              12,
              120,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 3,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "hack_squat",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "band_curl",
          "working_sets": 2
        },
        {
          "day": "Friday",
          "envelope": {
            "evidence_status": "unknown",
            "experience": "beginner",
            "option": [
              10,
              15,
              75,
              3
            ],
            "phase": "calibration",
            "policy_version": "hypertrophy-quality-experimental-6c2.1",
            "reasons": [
              "Assessed calibration/recovery requires a manageable initial review envelope."
            ],
            "review_sources": [
              "iusca-2021",
              "acsm-2026"
            ],
            "routine_upper": 4,
            "status": "engineering revision boundary; NOT a safe/optimal biological maximum",
            "uncertainty": "Exact bands are not derived trial thresholds; qualified review required."
          },
          "key": "lying_leg_curl",
          "working_sets": 2
        }
      ],
      "issues": [],
      "physiological_validation": false,
      "qualified_review": "pending",
      "regional": {
        "missing_requested_direct_exposure": [],
        "regional_emphasis_conflicts": [],
        "regions": {
          "front_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 7
          },
          "lats": {
            "direct_days": [
              "Monday",
              "Friday"
            ],
            "direct_sets": 4,
            "supporting_sets": 2
          },
          "rear_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "side_delts": {
            "direct_days": [],
            "direct_sets": 0,
            "supporting_sets": 0
          },
          "upper_back": {
            "direct_days": [
              "Wednesday"
            ],
            "direct_sets": 2,
            "supporting_sets": 4
          }
        },
        "scope": "Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed."
      },
      "version": "hypertrophy-quality-experimental-6c2.1"
    },
    "raw_sha256": "e86b59e6ae38dde2b0e63ab576c378b3c0ba8cc42f499e25a13d59a754f09713",
    "status": "awaiting_qualitative_review",
    "workload": {
      "back": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "biceps": {
        "direct_sets": 2,
        "equivalent_sets": 5.0,
        "frequency": 1,
        "supporting_sets": 6
      },
      "calves": {
        "direct_sets": 4,
        "equivalent_sets": 4,
        "frequency": 2,
        "supporting_sets": 0
      },
      "chest": {
        "direct_sets": 7,
        "equivalent_sets": 7,
        "frequency": 3,
        "supporting_sets": 0
      },
      "core": {
        "direct_sets": 4,
        "equivalent_sets": 4,
        "frequency": 2,
        "supporting_sets": 0
      },
      "glutes": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "hamstrings": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "quads": {
        "direct_sets": 6,
        "equivalent_sets": 6,
        "frequency": 3,
        "supporting_sets": 0
      },
      "shoulders": {
        "direct_sets": 0,
        "equivalent_sets": 3.5,
        "frequency": 0,
        "supporting_sets": 7
      },
      "triceps": {
        "direct_sets": 0,
        "equivalent_sets": 3.5,
        "frequency": 0,
        "supporting_sets": 7
      }
    }
  },
  "slot": "BEGINNER-r2"
}
```
