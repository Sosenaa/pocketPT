import type { Nutrition } from "./diet";

export type FoodEntry = {
  reference?: string;
  eaten?: boolean;
  revision?: number;
  occasion: MealOccasion | null;
  id: number;
  kind: "planned_meal" | "planned_ingredient" | "manual" | "searched_food";
  name: string;
  quantity: string;
  amount?: number;
  unit?: 'g' | 'ml' | 'serving';
  brand?: string;
  source?: string;
  source_food_id?: string;
  source_url?: string;
  licence?: string;
  source_notes?: string[];
  slot_id: string | null;
  catalogue_id?: string;
  source_plan_id?: number;
  totals: Nutrition;
};
export type FoodDiary = {
  rows?: FoodEntry[];
  logging_complete: boolean;
  date: string;
  entries: FoodEntry[];
  totals: Nutrition;
  targets: Nutrition | null;
  remaining: Nutrition | null;
};
export type ExercisePerformance = {
  weight: number;
  reps: number;
  sets_completed: number;
};
export type ExerciseCompletion = {
  sets?: (LoggedSet & { id: string })[];
  revision?: number;
  is_complete?: boolean;
  planned_sets?: string;
  planned_reps?: string;
  exercise_id: number;
  workout_id: number;
  name: string;
  weight: number | null;
  reps: number | null;
  sets_completed: number | null;
};
export type LatestExerciseLog = {
  weight: number;
  reps: number;
  sets_completed: number | null;
  logged_on: string;
  created_at: string;
};
export type TrainingTotals = {
  logged_seconds?: number;
  logged_distance_m?: number;
  completed_exercises: number;
  completed_sets: number;
  logged_volume_kg: number;
  unmeasured_exercises: number;
};
export type ComparableSets = {date:string;unit:string;sets:LoggedSet[]};
export type WorkoutRecommendation = {
  status: 'improved' | 'steady' | 'declining' | 'higher_load_in_range' | 'insufficient' | 'recovery_hold';
  message: string;
  suggested_load_kg: number | null;
  previous: ComparableSets | null;
};
export type TrainingDiary = {
  comparable_sets?: Record<number, ComparableSets>;
  recommendations?: Record<number, WorkoutRecommendation>;
  previous_sets: Record<number, LoggedSet[]>;
  date: string;
  workout_id: number | null;
  completions: ExerciseCompletion[];
  workout_totals: TrainingTotals;
  day_totals: TrainingTotals;
  completed_workout_ids: number[];
  latest_logs: Record<number, LatestExerciseLog>;
};

export type MealOccasion = "breakfast" | "lunch" | "dinner" | "snacks";
export type LoggedSet = {
  rir?: number | null;
  setup_note?: string;
  set_type?: 'working'|'warmup';
  distance_m?: number | null;
  rpe?: number | null;
  id?: string;
  weight: number | null;
  reps: number | null;
  seconds: number | null;
  completed: boolean;
};
