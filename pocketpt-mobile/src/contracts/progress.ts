import type { Nutrition } from "./diet";

export type WeightEntry = { date: string; weight_kg: number };
export type ExerciseComparison = {
  exercise_key:string;label:string;variant:string;unit:string;setup:string;
  metric:'load'|'assistance'|'reps'|'reps_at_load';reps:number|null;fixed_load:number|null;
  first:{date:string;value:number};latest:{date:string;value:number};delta:number;
  direction:string;record:boolean;
};
export type ProgressDay = {
  date: string;
  food_entries: number;
  calories: number | null;
  protein_g: number | null;
  calorie_target: number | null;
  completed_workouts: number;
  completed_exercises: number;
  volume_kg: number;
  unmeasured_exercises: number;
};
type Performance = {
  date: string;
  weight_kg: number;
  reps: number;
  sets: number;
};
export type ProgressData = {
  tracking: import("../types").TrackingPreferences;
  insights: {
    macro_tolerance: number;
    macro_days: {
      date: string;
      logged: boolean;
      confirmed: boolean;
      on_target: boolean;
    }[];
    macro_on_target_days: number;
    macro_streak: number;
    food_logging_streak: number;
    exercise_comparisons?:ExerciseComparison[];
    workout_streak: {
      current: number;
      available?:boolean;
      unit: string;
      tracked_from: string | null;
    };
    strength: {
      name: string;
      reps: number;
      first: { date: string; weight_kg: number; reps: number };
      latest: { date: string; weight_kg: number; reps: number };
      change_kg: number;
    }[];
  };
  start: string;
  end: string;
  days: number;
  daily: ProgressDay[];
  weight: {
    entries: WeightEntry[];
    first: WeightEntry | null;
    latest: WeightEntry | null;
    change_kg: number | null;
    recent_week: { average_kg: number | null; checkins: number };
    previous_week: { average_kg: number | null; checkins: number };
  };
  nutrition: {
    logged_days: number;
    average_calories: number | null;
    average_protein_g: number | null;
    target_days: number;
    average_calories_with_target: number | null;
    average_calorie_target: number | null;
  };
  training: {
    logged_seconds?: number;
    logged_distance_m?: number;
    completed_workouts: number;
    completed_exercises: number;
    volume_kg: number;
    exercises: {
      exercise_id: number;
      name: string;
      first: Performance;
      latest: Performance;
      sessions: number;
    }[];
  };
  targets: {
    mode: string;
    saved: Nutrition | null;
    suggested: Nutrition | null;
    error: string | null;
  };
  profile_weight_kg: number | null;
};
