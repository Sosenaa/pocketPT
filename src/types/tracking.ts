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
export type ExercisePerformance = { weight: number; reps: number; sets_completed: number };
export type ExerciseCompletion = {
  is_complete?: boolean;
  exercise_id: number; workout_id: number; name: string;
  weight: number | null; reps: number | null; sets_completed: number | null;
};
export type LatestExerciseLog = { weight: number; reps: number; sets_completed: number | null; logged_on: string; created_at: string };
export type TrainingTotals = {
  completed_exercises: number; completed_sets: number; logged_volume_kg: number; unmeasured_exercises: number;
};
export type TrainingDiary = {
  date: string; workout_id: number | null; completions: ExerciseCompletion[];
  workout_totals: TrainingTotals; day_totals: TrainingTotals;
  completed_workout_ids: number[]; latest_logs: Record<number, LatestExerciseLog>;
};
