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
  replacement_revision?: number;
  adjustment?: { reason: string };
  prescription?: { kind: string; instructions: string; optional?: boolean; targets: TrainingTarget[];alpha_policy?:string;measurement_unit?:string;exercise_key?:string };
};
export type TrainingTarget = {
  rir?: number;
  set_type?: 'working' | 'warmup';
  repeat: number; reps_min: number | null; reps_max: number | null; load_kg: number | null;
  seconds: number | null; distance_m: number | null; rest_seconds: number; effort: string;
};
export type BodyCompositionGoal = 'lose_fat' | 'maintain_weight' | 'gain_muscle_mass' | 'body_recomposition';
export type CoachingProfile = {
  training_objective?: 'build_muscle';
  body_composition_goal?: BodyCompositionGoal;
  primary_goal: string; sport: string; experience: string; available_days: string[];
  session_minutes?: number; weekly_minutes?: number; specific_focus: string; secondary_goal: string;
  baseline: string; equipment: string; limitations: string; event_type: string; event_date: string | null;
  primary_priority_kind?: '' | 'exercise_performance' | 'muscle_development'; primary_priority?: string;
  secondary_priority_kind?: '' | 'exercise_performance' | 'muscle_development'; secondary_priority?: string;
};
export type CoachingProgramme = {
  strategy?: TrainingStrategy;
  coaching_metadata?: { audit?: TrainingAudit };
  decision: "programme" | "needs_information" | "keep"; assessment: string; questions: string[]; plan_name: string;
  weeks: { week: number; intent: string; workouts: {
    day_name: string; focus: string; duration_minutes: number;
    exercises: {name: string; kind: string; instructions: string; optional?: boolean; targets: TrainingTarget[]}[];
  }[] }[];
};
export type Workout = {
  date?: string;
  optional?: boolean;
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
  coaching?: { assessment: string; week: number; effective_from: string; review_due: boolean; repeating?: boolean;
    profile_status?: 'current' | 'changed' | 'unknown'; strategy?: TrainingStrategy; audit?: TrainingAudit;
    roadmap: {week: number; intent: string}[] };
};
export type TrainingStrategy = {
  phase: string; rationale: string; progression: {increase: string; hold: string; reduce: string};
  muscle_targets: {muscle: string; min_sets: number; max_sets: number; rationale: string}[];
  workload_budget?: {counting: string};
};
export type TrainingAudit = {
  sources?: {id: string; title: string; url: string}[];
  policy_version: string; counting_note: string; time_note: string; continuity_preserved: boolean;
  issues: string[]; weeks: {week: number; warnings: string[];
    muscles: Record<string, {direct_sets: number; supporting_sets: number; equivalent_sets: number; frequency: number}>;
    groups?: Record<string, {direct_sets: number; supporting_sets: number; equivalent_sets: number; frequency: number}> | null;
    sessions: {day_name: string; estimated_minutes: number; planned_minutes: number}[];
  }[];
};
export type ShoppingItem = {
  needs_recheck?:boolean;
  id: string;
  source: "plan" | "custom";
  name: string;
  grams?: number;
  quantity: string;
  in_basket: boolean;
  measurement_state: string;
};
export type Shopping = {
  date?: string;
  through?: string;
  revision?: string;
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
