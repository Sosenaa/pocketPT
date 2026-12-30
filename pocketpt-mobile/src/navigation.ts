import type { NavigatorScreenParams } from "@react-navigation/native";
import type {
  NativeStackScreenProps,
  NativeStackNavigationProp,
} from "@react-navigation/native-stack";
import { useNavigation } from "@react-navigation/native";
import type { FoodEntry, MealOccasion } from "./types";
export type Tabs = {
  Home: undefined;
  Food: { date?: string } | undefined;
  Train: { date?: string; workoutId?: number; intentId?: string; savedWorkout?: boolean; programme?: boolean } | undefined;
  Progress: undefined;
  More: undefined;
};
export type RootStack = {
  AccountPrivacy: undefined;
  Login: undefined;
  Register: undefined;
  Main: NavigatorScreenParams<Tabs> | undefined;
  TrainingPreferences: undefined;
  Setup: { editing?: boolean } | undefined;
  AddFood: { date: string; occasion?: MealOccasion; replacement?: FoodReplacement };
  EditFood: { date: string; entry: FoodEntry };
  WeighInSettings: undefined;
  Search: { date: string; occasion?: MealOccasion; replacement?: FoodReplacement };
  Scan: { date: string; occasion?: MealOccasion; replacement?: FoodReplacement };
  FoodDetail: {
    replacement?: FoodReplacement;
    occasion?: MealOccasion;
    date: string;
    barcode?: string;
    foodId?: string;
    source?: "cofid" | "open_food_facts";
  };
  ManualFood: { date: string; occasion?: MealOccasion; replacement?: FoodReplacement };
  MealPlan: { date: string };
  Shopping: { date?: string; through?: string } | undefined;
  LogExercise: {
    date: string;
    workoutId: number;
    exerciseId: number;
    name: string;
    sets: string;
    reps: string;
    weight?: number | null;
  };
  Checkin: { end?: string } | undefined;
  ReplaceExercise: { date: string; exerciseId: number; name: string; revision: number };
  About: undefined;
  Notifications: undefined;
  LogWeight: undefined;
};
export type FoodReplacement = { reference: string; expected_revision: number; name: string };
export type ScreenProps<T extends keyof RootStack> = NativeStackScreenProps<
  RootStack,
  T
>;
export const useNav = () =>
  useNavigation<NativeStackNavigationProp<RootStack>>();
