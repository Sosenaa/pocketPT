# Coaching audit and baseline — 8 December 2026

Status: source audit and offline diagnostic baseline complete; corrective runtime changes and the proposed architecture are **not implemented** in this increment. The [master specification](POCKETPT_MASTER_SPECIFICATION.txt) remains the owner's reference. This is an engineering assessment, not independent professional coaching validation.

## Scope and provenance

Audited checkout: `5076419` (main). Runtime code is unchanged from `09249b8`; the intervening commit saved the master specification and guidance. Source hashes for the measured functions are in [the retained baseline](baselines/coaching-2026-12-08.json).

On 8 December the public Render health endpoint returned HTTP 200 and advertised `training_workload_audit`, `stable_target_reviews` and `plan_generation_progress`. This endpoint does not identify its commit: it confirms capabilities, not exact source equality. The exact backend commit last verified through Render on 7 December was `09249b8`; its continued identity was not independently reverified in this audit.

Expo build `8ce42103-df83-4728-8a98-2ef3c5ef53cf` was checked on 8 December: FINISHED, INTERNAL Android distribution, version 0.4.0/code 8, source `09249b872722c669f5f3b83cd4417edd1af14b88`. This does not prove what version is installed on a particular phone or which backend generated a historical plan. Honor notification/background behaviour remains a physical-device check.

No production account records were opened. No paid provider requests were made. No deployed configuration, user records, prescriptions or application behaviour were changed.

## Original report: evidence boundary

The master specification reports a lower session with squat 3, conventional deadlift 4, extension 2, lying curl 2, standing calf 2 and cable crunch 2: 15 working sets. It also reports a male intermediate hypertrophy client, 32, 90 kg, 174 cm, moderately active.

The exact saved coaching profile, complete week, phase, baseline, equipment, requested minutes, actual performance, plan ID, generator version and installed/deployed versions for that request are unavailable to this audit. Therefore the reported generation is **not reproduced**. No claim that its dose is inappropriate can follow from the screenshot alone. Reps and rests are unknown, so its duration is not calculated.

The baseline preserves the reported keys/counts separately from synthetic full-week inputs. Using current catalogue accounting, that one session contributes quads 5 direct + 4 supporting = 7 equivalent sets; hamstrings 6 direct; glutes 7 direct. These are software credits, not measured physiological stimulus or a weekly recommendation.

If the owner later provides an authorised export, recover only the relevant plan/profile and dated results, redact identifiers, establish source/build provenance and add an exact replay fixture. Do not search arbitrary real users to approximate the missing example.

## Current data flow

```mermaid
flowchart TD
  A[Mobile setup / web coaching form] --> B[Authenticated Flask endpoints]
  B --> C[Profile normalisation and saved state snapshot]
  C --> D{Existing plan and incomplete results only?}
  D -->|Yes| E[Keep; no AI; no replacement plan]
  D -->|No| F[Goal/sport branch and essential questions]
  F --> G[Resistance budget and fixed slots / endurance adapter]
  G --> H[AI choices / prescription proposal]
  H --> I[Canonicalisation, units, workload, time, continuity]
  I --> J[Qualitative review and bounded repairs]
  J --> K[Stale-state check and transactional persistence]
  K --> L[Dated API projection and set/interval UI]
  L --> M[Actual snapshots and weekly check-in]
  M --> C
```

| Step | Current implementation and boundary |
|---|---|
| Assessment | Mobile `SetupScreen.tsx` saves body details, `trainingCoach/profile` and nutrition preference before `mobile/setup/complete`; web `TrainingCoach.tsx` saves the coaching profile before review. |
| Normalisation | `training_coach.validate_profile` has one sport, one primary goal, text focus/secondary goal/baseline, one daily-minute ceiling and an event. Weekly availability is derived, not another user input. |
| Context | `training_coach.build_context` uses a read snapshot, recent actuals/check-ins, substitutions, schedule and previous programme, with a state fingerprint. |
| Route selection | `generate_validated` explicitly branches between bounded resistance, compact endurance and generic fallback; registry/discipline interfaces do not yet exist. |
| Resistance structure | `resistance_policy.make_budget` -> `resistance_structure.blueprint` -> AI canonical choices -> `construct` allocates dose and expands four stable weeks. |
| Validation/review | `validate_programme`, `training_audit.audit_programme`, then `review_quality`; targeted repairs use the same bounded selector for new resistance plans. Recovery reviews have a separate bounded code preset. |
| Persistence | `save_programme` inserts `training_plans`, `workouts`, `exercises`; expanded individual targets go into `prescription_json`, alongside legacy sets/reps. Review apply checks ownership and stale state inside a transaction. |
| Projection | `app.getTrainingPlan` -> `training_adjustments.project_plan` -> dated adjustments/replacements. Stable eligible resistance plans repeat their unchanged final template after four weeks. |
| Actuals | `training_diary.set_exercise_sets` validates schedule, measurement types, ownership and revision, preserves prescription snapshots and updates completion. Completion alone does not establish measured performance. |

## Confirmed causes and limits

1. **Dose is not chosen by the exercise-selection model.** `resistance_generation.generate_week` permits only exercise IDs and assessment/questions. `target_for` starts every slot at two sets; `construct` removes or greedily adds sets. Changing model or general prose cannot give that response control over sets/reps/rest. A repair can reselect candidates, but cannot directly propose a role-specific dose.
2. **Coverage credit can dominate allocation.** `construct` scores remaining group deficits and time. Conventional deadlift receives quads support plus direct hamstring/glute credits; there is no systemic/lower-back fatigue cost, exercise role or joint scheduling model. This explains a plausible bias, not the exact screenshot's history. RDL and conventional deadlift are both valid choices in appropriate contexts.
3. **The selector has blind spots.** `PREFERRED` plus `matching[:4]` removes available options before the model sees them. In the unrestricted four-day baseline, incline barbell/dumbbell press, hack/front squat, dumbbell split squat and machine row are available but not offered in their corresponding slots. A stronger model cannot select an omitted candidate.
4. **Group accounting hides useful detail from review.** Back/deltoid regions share budgets. Regional/direct ledgers exist in the audit but `review_quality` removes `muscles` for bounded resistance. The grouped budget avoids dose multiplication, but cannot alone demonstrate appropriate regional emphasis or direct accessory allocation.
5. **Coverage warnings do not establish an individual exception.** Below-target group messages use a generic time/equipment/calibration rationale. The code does not require a structured, specific exception explaining each material shortfall. Conversely, generic ten-set minima would be inappropriate replacements.
6. **Availability largely chooses the split.** Day count, beginner cap and secondary-run text select fixed templates. There is no independently persisted strategic roadmap, multiple typed goals or configurable specialist module registry. The `roadmap` API field currently means four weekly intent strings, not the specification's strategic roadmap.
7. **Four weeks are structural, not an individual planning decision.** Programme schema/validator, context dates, storage expansion, review paths and UI all encode four weeks. Endurance outside a near event expands one template to four provisional weeks. Competition/event roadmaps and rolling phase gates require an additive migration, not simply changing an array length.
8. **AI/safety review is not professional validation.** Existing tests protect contracts/history. The previous retained live 20/40 results include targeted retries, not an unbiased first-pass study. There is no independently coach-reviewed reference set or longitudinal efficacy evidence.

## Offline diagnostic results

Run from repository root:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/audit_coaching_baseline.py --check docs/baselines/coaching-2026-12-08.json
```

Eight synthetic contexts, each with two controlled candidate policies, produced 16 valid deterministic constructions with zero current hard-audit issues. Policies select first allowed IDs or an available conventional-deadlift/lying-curl/cable-crunch variant. They do not simulate an AI's judgement. Network/database access is blocked during construction. The report retains profiles, candidates, sets/reps/rest, grouped and regional ledgers, timing, warnings and source hashes for later comparison.

| Synthetic context | First-allowed weekly sets | Exercises at two sets / total | Diagnostic observation |
|---|---:|---:|---|
| Intermediate, four x 60 min | 62 | 15 / 23 | Passes with zero warnings; no direct rear-delt sets in this controlled selection. This is not proof of insufficient stimulus. |
| Advanced chest focus, reported 12 chest sets/week | 73 | 11 / 23 | Chest 12 equivalent; no automatic requirement for four sets per exercise. |
| Beginner, three x 45 min | 36 | 18 / 18 | Calibration deliberately keeps two-set doses; preserve a valid conservative option. |
| Short sessions, two x 25 min | 20 | 10 / 10 | Ten group warnings; finite time constrains coverage. Specific trade-offs need explanation. |
| Dumbbells only | 62 | 5 / 17 | Different available pool changes allocation; no assumed bench or rack. |
| Advanced powerlifting focus | 49 | 20 / 23 | Main lifts receive lower rep ranges, but this is not competition periodisation. |
| Poor recovery | 46 | 23 / 23 | Conservative reduction context; do not fix by universally increasing sets. |
| Hypertrophy plus two easy runs | 58 | 8 / 18 | Runs reserve days; this text rule is not an integrated multi-sport scheduler. |

The intermediate deadlift-variant comparison yields 59 weekly sets and 14/23 two-set exercises; one lower day has deadlift four sets while another has two. All checks still pass. The exact reported 3-squat/4-deadlift session was not recreated. Changing an exercise changes credits and allocation; the current output provides no explicit fatigue comparison.

Calculated intermediate first-allowed sessions are approximately 35 minutes despite a 60-minute availability ceiling. This alone is not a defect: filling all available time is not the objective. We must review the useful dose/selection, not add work merely to reach 60 minutes.

## Validation actually performed

- Existing backend suite: **253 tests passed**, 81.025 seconds, no skips reported. Failure-path warnings were expected fixtures, not suite failures.
- Diagnostic construction: **16 variants**, zero hard issues, zero AI requests. Re-running against the retained JSON must agree exactly until intentional changes are reviewed.
- Public backend health and Expo build metadata checked as described above.
- No new live-model evaluation, qualified-coach assessment, physical adaptation measurement or phone UX test performed. Native/web source was traced read-only; their builds were not rerun because application code is unchanged.

## Corrective direction

Adopt a modular monolith incrementally, preserving existing routes/storage through compatibility adapters. Introduce versioned coaching contracts and a trusted registry, then a persisted goal/roadmap/current-phase vertical slice. Give specialist generation meaningful bounded prescription choices; independently validate role, direct/regional coverage, fatigue conflicts, time and evidence. Maintain successful routines and missing-log holds. Do not change all two-set exercises, remove all deadlifts, loosen caps to pass review or silently rewrite historical programmes.

The [architecture](COACHING_ARCHITECTURE.md), [data contracts](COACHING_DATA_CONTRACTS.md), [planning and coaching policies](COACHING_PLANNING_POLICY.md), [validation strategy](VALIDATION_STRATEGY.md) and [implementation roadmap](IMPLEMENTATION_ROADMAP.md) contain the proposed decisions and acceptance gates. These designs are reviewable proposals; production implementation is deferred to subsequent scoped increments.
