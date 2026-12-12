# Stage 8.2 versus Stage 8.4 — complete comparisons

Exact frozen athlete inputs, policy, credits, timing, catalogue and validators; only initial instructions changed. One paired generation per profile per stage, not a repeated controlled efficacy study. All proposals remain unaccepted.

## BALANCED


| Stage / phase | Mandatory status | Weekly performed working sets | Exercise instances | Sets/exercise distribution (sets: instances) |
|---|---|---|---|---|
| 8.2 draft | valid_awaiting_qualitative_review | 50 | 21 | {"2": 13, "3": 8} |
| 8.2 final | valid_awaiting_qualitative_review | 50 | 21 | {"2": 13, "3": 8} |
| 8.4 draft | valid_awaiting_qualitative_review | 71 | 26 | {"2": 7, "3": 19} |
| 8.4 final | valid_awaiting_qualitative_review | 71 | 26 | {"2": 7, "3": 19} |


Muscle counts overlap; do not sum them as performed sets. Supporting/indirect is the raw count; equivalent = direct +0.5supporting under the retained engineering convention, not measured biology.


| Muscle | 8.2 final direct / indirect / equivalent | 8.4 draft direct / indirect / equivalent | 8.4 final direct / indirect / equivalent |
|---|---|---|---|
| chest | 6 / 0 / 6.0 | 11 / 0 / 11.0 | 11 / 0 / 11.0 |
| lats | 5 / 6 / 8.0 | 6 / 6 / 9.0 | 6 / 6 / 9.0 |
| upper_back | 6 / 7 / 9.5 | 6 / 6 / 9.0 | 6 / 6 / 9.0 |
| front_delts | 0 / 6 / 3.0 | 2 / 9 / 6.5 | 2 / 9 / 6.5 |
| side_delts | 4 / 0 / 4.0 | 6 / 2 / 7.0 | 6 / 2 / 7.0 |
| rear_delts | 2 / 0 / 2.0 | 0 / 0 / 0.0 | 0 / 0 / 0.0 |
| biceps | 2 / 11 / 7.5 | 4 / 12 / 10.0 | 4 / 12 / 10.0 |
| triceps | 2 / 6 / 5.0 | 4 / 11 / 9.5 | 4 / 11 / 9.5 |
| quads | 8 / 0 / 8.0 | 12 / 0 / 12.0 | 12 / 0 / 12.0 |
| hamstrings | 7 / 0 / 7.0 | 9 / 0 / 9.0 | 9 / 0 / 9.0 |
| glutes | 13 / 0 / 13.0 | 15 / 0 / 15.0 | 15 / 0 / 15.0 |
| calves | 4 / 0 / 4.0 | 6 / 0 / 6.0 | 6 / 0 / 6.0 |
| core | 2 / 0 / 2.0 | 2 / 0 / 2.0 | 2 / 0 / 2.0 |



| Day | 8.2 final minutes | 8.4 draft minutes | 8.4 final minutes | Preference / max minutes |
|---|---|---|---|---|
| Monday | 41.85 | 58.65 | 58.65 | 60 / 72 |
| Tuesday | 38.05 | 47.5 | 47.5 | 60 / 72 |
| Thursday | 44.6 | 60.35 | 60.65 | 60 / 72 |
| Friday | 35.45 | 49.8 | 49.8 | 60 / 72 |


### Exact changes following the Stage8.4 diagnostic

```json
{
  "Monday": {
    "purpose_before": "upper",
    "purpose_after": "upper",
    "order_before": [
      "barbell_bench",
      "chest_supported_row",
      "incline_barbell_press",
      "assisted_pull_up",
      "machine_lateral_raise",
      "barbell_curl",
      "triceps_pushdown"
    ],
    "order_after": [
      "barbell_bench",
      "chest_supported_row",
      "incline_barbell_press",
      "assisted_pull_up",
      "machine_lateral_raise",
      "barbell_curl",
      "triceps_pushdown"
    ],
    "removed": [],
    "added": [],
    "changed_working": [],
    "changed_reasons": [
      "assisted_pull_up",
      "barbell_bench",
      "barbell_curl",
      "chest_supported_row",
      "incline_barbell_press"
    ]
  },
  "Tuesday": {
    "purpose_before": "lower",
    "purpose_after": "lower",
    "order_before": [
      "hack_squat",
      "barbell_rdl",
      "leg_press",
      "seated_leg_curl",
      "standing_calf_raise"
    ],
    "order_after": [
      "hack_squat",
      "barbell_rdl",
      "leg_press",
      "seated_leg_curl",
      "standing_calf_raise"
    ],
    "removed": [],
    "added": [],
    "changed_working": [],
    "changed_reasons": [
      "barbell_rdl",
      "leg_press"
    ]
  },
  "Thursday": {
    "purpose_before": "upper",
    "purpose_after": "upper",
    "order_before": [
      "machine_chest_press",
      "cable_row",
      "dumbbell_shoulder_press",
      "chin_up",
      "cable_fly",
      "cable_lateral_raise",
      "dumbbell_triceps_extension",
      "band_curl"
    ],
    "order_after": [
      "machine_chest_press",
      "cable_row",
      "dumbbell_shoulder_press",
      "assisted_pull_up",
      "cable_fly",
      "cable_lateral_raise",
      "dumbbell_triceps_extension",
      "band_curl"
    ],
    "removed": [
      "chin_up"
    ],
    "added": [
      "assisted_pull_up"
    ],
    "changed_working": [],
    "changed_reasons": [
      "band_curl",
      "cable_fly",
      "cable_row",
      "dumbbell_shoulder_press",
      "dumbbell_triceps_extension",
      "machine_chest_press"
    ]
  },
  "Friday": {
    "purpose_before": "lower",
    "purpose_after": "lower",
    "order_before": [
      "dumbbell_split_squat",
      "hip_thrust",
      "leg_extension",
      "lying_leg_curl",
      "seated_calf_raise",
      "dead_bug"
    ],
    "order_after": [
      "dumbbell_split_squat",
      "hip_thrust",
      "leg_extension",
      "lying_leg_curl",
      "seated_calf_raise",
      "dead_bug"
    ],
    "removed": [],
    "added": [],
    "changed_working": [],
    "changed_reasons": [
      "dead_bug",
      "hip_thrust",
      "leg_extension",
      "seated_calf_raise"
    ]
  }
}
```

## LOWER


| Stage / phase | Mandatory status | Weekly performed working sets | Exercise instances | Sets/exercise distribution (sets: instances) |
|---|---|---|---|---|
| 8.2 draft | valid_awaiting_qualitative_review | 51 | 19 | {"2": 6, "3": 13} |
| 8.2 final | valid_awaiting_qualitative_review | 51 | 19 | {"2": 6, "3": 13} |
| 8.4 draft | valid_awaiting_qualitative_review | 69 | 22 | {"2": 1, "3": 17, "4": 4} |
| 8.4 final | valid_awaiting_qualitative_review | 69 | 22 | {"2": 1, "3": 17, "4": 4} |


Muscle counts overlap; do not sum them as performed sets. Supporting/indirect is the raw count; equivalent = direct +0.5supporting under the retained engineering convention, not measured biology.


| Muscle | 8.2 final direct / indirect / equivalent | 8.4 draft direct / indirect / equivalent | 8.4 final direct / indirect / equivalent |
|---|---|---|---|
| chest | 6 / 0 / 6.0 | 10 / 0 / 10.0 | 10 / 0 / 10.0 |
| lats | 5 / 6 / 8.0 | 3 / 7 / 6.5 | 3 / 7 / 6.5 |
| upper_back | 6 / 5 / 8.5 | 7 / 6 / 10.0 | 7 / 6 / 10.0 |
| front_delts | 0 / 6 / 3.0 | 0 / 10 / 5.0 | 0 / 10 / 5.0 |
| side_delts | 4 / 0 / 4.0 | 5 / 0 / 5.0 | 5 / 0 / 5.0 |
| rear_delts | 0 / 0 / 0.0 | 3 / 0 / 3.0 | 3 / 0 / 3.0 |
| biceps | 2 / 11 / 7.5 | 6 / 10 / 11.0 | 6 / 10 / 11.0 |
| triceps | 2 / 6 / 5.0 | 6 / 10 / 11.0 | 6 / 10 / 11.0 |
| quads | 8 / 0 / 8.0 | 14 / 0 / 14.0 | 14 / 0 / 14.0 |
| hamstrings | 9 / 0 / 9.0 | 9 / 0 / 9.0 | 9 / 0 / 9.0 |
| glutes | 14 / 0 / 14.0 | 14 / 0 / 14.0 | 14 / 0 / 14.0 |
| calves | 6 / 0 / 6.0 | 6 / 0 / 6.0 | 6 / 0 / 6.0 |
| core | 0 / 0 / 0.0 | 0 / 0 / 0.0 | 0 / 0 / 0.0 |



| Day | 8.2 final minutes | 8.4 draft minutes | 8.4 final minutes | Preference / max minutes |
|---|---|---|---|---|
| Monday | 37.55 | 39.8 | 39.8 | 60 / 72 |
| Tuesday | 41.95 | 58.95 | 58.95 | 60 / 72 |
| Thursday | 42.75 | 47.9 | 47.9 | 60 / 72 |
| Friday | 39.15 | 56.6 | 56.6 | 60 / 72 |


### Exact changes following the Stage8.4 diagnostic

```json
{
  "Monday": {
    "purpose_before": "lower",
    "purpose_after": "lower",
    "order_before": [
      "hack_squat",
      "dumbbell_split_squat",
      "seated_leg_curl",
      "standing_calf_raise"
    ],
    "order_after": [
      "hack_squat",
      "dumbbell_split_squat",
      "seated_leg_curl",
      "standing_calf_raise"
    ],
    "removed": [],
    "added": [],
    "changed_working": [],
    "changed_reasons": [
      "hack_squat",
      "standing_calf_raise"
    ]
  },
  "Tuesday": {
    "purpose_before": "upper",
    "purpose_after": "upper",
    "order_before": [
      "barbell_bench",
      "chest_supported_row",
      "assisted_pull_up",
      "cable_lateral_raise",
      "barbell_curl",
      "triceps_pushdown"
    ],
    "order_after": [
      "barbell_bench",
      "chest_supported_row",
      "assisted_pull_up",
      "cable_lateral_raise",
      "barbell_curl",
      "triceps_pushdown"
    ],
    "removed": [],
    "added": [],
    "changed_working": [],
    "changed_reasons": [
      "assisted_pull_up",
      "barbell_bench",
      "barbell_curl",
      "cable_lateral_raise",
      "chest_supported_row"
    ]
  },
  "Thursday": {
    "purpose_before": "lower",
    "purpose_after": "lower",
    "order_before": [
      "leg_press",
      "barbell_rdl",
      "leg_extension",
      "lying_leg_curl",
      "seated_calf_raise"
    ],
    "order_after": [
      "leg_press",
      "barbell_rdl",
      "leg_extension",
      "lying_leg_curl",
      "seated_calf_raise"
    ],
    "removed": [],
    "added": [],
    "changed_working": [],
    "changed_reasons": [
      "barbell_rdl",
      "leg_extension",
      "leg_press",
      "lying_leg_curl"
    ]
  },
  "Friday": {
    "purpose_before": "upper",
    "purpose_after": "upper",
    "order_before": [
      "incline_barbell_press",
      "cable_row",
      "machine_chest_press",
      "face_pull",
      "dumbbell_triceps_extension",
      "band_curl",
      "machine_lateral_raise"
    ],
    "order_after": [
      "incline_barbell_press",
      "cable_row",
      "machine_chest_press",
      "face_pull",
      "dumbbell_triceps_extension",
      "band_curl",
      "machine_lateral_raise"
    ],
    "removed": [],
    "added": [],
    "changed_working": [],
    "changed_reasons": [
      "band_curl",
      "dumbbell_triceps_extension",
      "face_pull",
      "incline_barbell_press",
      "machine_chest_press",
      "machine_lateral_raise"
    ]
  }
}
```
