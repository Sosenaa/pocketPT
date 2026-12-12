import type { Nutrition } from "./diet";

export type FoodEntry = {
  id: number; kind: "planned_meal" | "planned_ingredient" | "manual" | "searched_food"; name: string; quantity: string;
  brand?: string; source?: string; source_food_id?: string; source_url?: string; licence?: string;
  source_notes?: string[];
  slot_id: string | null; catalogue_id?: string; source_plan_id?: number; totals: Nutrition;
};
export type FoodDiary = {
  ingredient_slots?: string[];
  date: string; entries: FoodEntry[]; totals: Nutrition; targets: Nutrition | null; remaining: Nutrition | null;
};
export type LoggedSet = { id: string; weight: number | null; reps: number | null; seconds: number | null; distance_m?: number | null; rpe?: number | null; rir?: number | null; setup_note?: string; set_type?: string; completed: boolean };
export type ExercisePerformance = { weight: number; reps: number; sets_completed: number } | { sets: LoggedSet[]; expected_revision: number };
export type ExerciseCompletion = {
  sets?: LoggedSet[]; revision?: number;
  is_complete?: boolean;
  exercise_id: number; workout_id: number; name: string;
  weight: number | null; reps: number | null; sets_completed: number | null;
};
export type LatestExerciseLog = { weight: number; reps: number; sets_completed: number | null; logged_on: string; created_at: string };
export type TrainingTotals = {
  logged_seconds?: number; logged_distance_m?: number;
  completed_exercises: number; completed_sets: number; logged_volume_kg: number; unmeasured_exercises: number;
};
export type TrainingDiary = {
  date: string; workout_id: number | null; completions: ExerciseCompletion[];
  workout_totals: TrainingTotals; day_totals: TrainingTotals;
  completed_workout_ids: number[]; latest_logs: Record<number, LatestExerciseLog>;
};
