import type { Exercise, TrainingDiary, TrainingTarget } from "./types";
import type { LoggedSet } from "./contracts/tracking";

export type IssueContext = {
  date?: string;
  days?: number;
  programme_id?: number;
  candidate_id?: number;
  meal_plan_id?: number;
  exercise_id?: number;
  workouts?: IssueWorkout[];
  recommendations?: (string | undefined)[];
  errors?: (string | false | undefined)[];
};

type IssueWorkout = {
  workout_id?: number;
  date?: string;
  focus?: string;
  exercises?: IssueExercise[];
  planned_sets?: number;
  logged_sets?: number;
  completed?: boolean;
};

type IssueExercise = {
  exercise_id?: number;
  exercise_key?: string;
  name: string;
  sets?: string;
  reps?: string;
  load_kg?: number | null;
  measurement_unit?: string;
  targets?: Partial<TrainingTarget>[];
  actuals?: Partial<LoggedSet>[];
  logged_summary?: { weight: number | null; reps: number | null; sets_completed: number | null; completed?: boolean };
  suggested_load_kg?: number | null;
  recommendations?: (string | undefined)[];
};

const sensitiveText = /\b(?:bearer\s+\S+|(?:password|passwd|api[_ -]?key|(?:access|refresh|auth)[_ -]?token|secret)\s*[:=]|[\w.+-]+@[\w.-]+\.[a-z]{2,}|https?:\/\/|(?:sk|ghp|gho|github_pat)[_-][a-z0-9_-]{12,}|eyJ[\w-]+\.[\w-]+\.[\w-]+)/i;

function safeText(value?: string) {
  return value && !sensitiveText.test(value) ? value.slice(0, 3000) : undefined;
}

function safeTextList(values?: (string | undefined)[]) {
  return values?.map(safeText).filter(Boolean);
}

export function captureIssueDiagnostics(screen: string, appVersion: string, context: IssueContext) {
  const { date, days, programme_id, candidate_id, meal_plan_id, exercise_id, workouts, recommendations, errors } = context;
  return {
    screen, captured_at: new Date().toISOString(), app_version: appVersion,
    date, days, programme_id, candidate_id, meal_plan_id, exercise_id,
    errors: errors?.filter(Boolean),
    recommendations: safeTextList(recommendations),
    workouts: workouts?.map(({ workout_id, focus, date, exercises, planned_sets, logged_sets, completed }) => ({
      workout_id, focus: safeText(focus), date, planned_sets, logged_sets, completed,
      exercises: exercises?.map(({ exercise_id, exercise_key, name, sets, reps, load_kg, measurement_unit, targets,
        actuals, logged_summary, suggested_load_kg, recommendations }) => ({
        exercise_id, exercise_key, name: safeText(name) ?? "Exercise", sets: safeText(sets), reps: safeText(reps), load_kg, measurement_unit,
        suggested_load_kg,
        logged_summary: logged_summary && {
          weight: logged_summary.weight, reps: logged_summary.reps,
          sets_completed: logged_summary.sets_completed, completed: logged_summary.completed,
        },
        recommendations: safeTextList(recommendations),
        targets: targets?.map(({ set_type, repeat, reps_min, reps_max, load_kg, seconds, distance_m, rest_seconds, rir, effort }) =>
          ({ set_type, repeat, reps_min, reps_max, load_kg, seconds, distance_m, rest_seconds, rir, effort: safeText(effort) })),
        actuals: actuals?.map(({ set_type, weight, reps, seconds, distance_m, rir, rpe, completed }) =>
          ({ set_type, weight, reps, seconds, distance_m, rir, rpe, completed })),
      })),
    })),
  };
}

export function workoutIssueContext(
  workout: { id: number; focus?: string; exercises: Exercise[] },
  date: string,
  diary?: TrainingDiary | null,
  showRecommendations = false,
): IssueWorkout {
  const visible = diary?.date === date && diary.workout_id === workout.id ? diary : undefined;
  return {
    workout_id: workout.id, date, focus: workout.focus,
    completed: visible?.completed_workout_ids.includes(workout.id),
    logged_sets: visible?.workout_totals.completed_sets,
    exercises: workout.exercises.map(exercise => {
      const saved = visible?.completions.find(row => row.exercise_id === exercise.exercise_id);
      const recommendation = showRecommendations ? visible?.recommendations?.[exercise.exercise_id] : undefined;
      return {
        exercise_id: exercise.exercise_id, exercise_key: exercise.prescription?.exercise_key,
        name: exercise.name, sets: exercise.sets, reps: exercise.reps,
        load_kg: exercise.target_weight_kg, measurement_unit: exercise.prescription?.measurement_unit,
        targets: exercise.prescription?.targets, actuals: saved?.sets,
        logged_summary: saved && !saved.sets?.length ? {
          weight: saved.weight, reps: saved.reps, sets_completed: saved.sets_completed, completed: saved.is_complete,
        } : undefined,
        suggested_load_kg: recommendation?.suggested_load_kg,
        recommendations: [exercise.adjustment?.reason, recommendation?.message],
      };
    }),
  };
}
