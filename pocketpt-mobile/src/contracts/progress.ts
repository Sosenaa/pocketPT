import type { Nutrition } from "./diet";

export type WeightEntry = { date: string; weight_kg: number };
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
