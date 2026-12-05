export * from "./contracts/diet";
export * from "./contracts/tracking";
export * from "./contracts/progress";
export * from "./contracts/foodSearch";
import type { Nutrition, AutomaticNutritionTargets } from "./contracts/diet";

export type Profile = {
  age: string;
  weight: string;
  height: string;
  gender: string;
  goal: string;
  activity: string;
  trainingEnvironment: string;
};
export type Member = { id: number; username: string; name: string };
export type Preferences = {
  id: number | null;
  mode: "macros" | "meal_plan";
  targets: Nutrition | null;
  target_calculation: Omit<Partial<AutomaticNutritionTargets>, "mode"> & {
    mode: "manual" | "automatic";
  };
  meals_per_day: number;
  effective_from: string | null;
};
export type TrackingPreferences = {
  weigh_in: {
    frequency: "off" | "weekly" | "monthly";
    weekday: number;
    month_day: number;
    starts_on: string | null;
  };
  next_weigh_in: string | null;
  weigh_in_due: boolean;
};
export type Exercise = {
  exercise_id: number;
  name: string;
  sets: string;
  reps: string;
  target_weight_kg?: number | null;
  adjustment?: { reason: string };
};
export type Workout = {
  id: number;
  day_name: string;
  focus: string;
  exercise_duration: string;
  exercises: Exercise[];
};
export type TrainingPlan = {
  plan_id: number;
  plan_name: string;
  workouts: Workout[];
  adjustment?: { title: string; reason: string; end_date: string };
};
export type ShoppingItem = {
  id: string;
  source: "plan" | "custom";
  name: string;
  grams?: number;
  quantity: string;
  in_basket: boolean;
  measurement_state: string;
};
export type Shopping = {
  plan_id: number | null;
  plan_name: string | null;
  items: ShoppingItem[];
};
export type CheckinAnswers = {
  hunger: string;
  energy: string;
  recovery: string;
  difficulty: string;
  food_logging: string;
  plan_following: string;
  technique: string;
  notes: string;
};
export type Review = {
  start: string;
  end: string;
  feedback: (CheckinAnswers & { week_end: string }) | null;
  summary: string;
  recommendations: {
    id: string;
    title: string;
    reason: string;
    next_step: string;
    destination: string | null;
  }[];
  evidence: { food_logged_days: number; completed_workouts: number };
};
export type Adjustment = {
  id: number;
  status: string;
  start_date: string;
  end_date: string;
  proposal: {
    decision: "adjust" | "keep" | "needs_information";
    title: string;
    reason: string;
    follow_up: string;
    questions: string[];
    changes: {
      exercise_id: number;
      name: string;
      date: string;
      reason: string;
      before: { sets: string; reps: string; weight_kg: number | null };
      after: { sets: string; reps: string; weight_kg: number | null };
    }[];
  };
};
