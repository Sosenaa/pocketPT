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
  Train: { date?: string } | undefined;
  Progress: undefined;
  More: undefined;
};
export type RootStack = {
  Login: undefined;
  Register: undefined;
  Main: NavigatorScreenParams<Tabs> | undefined;
  Setup: { editing?: boolean } | undefined;
  AddFood: { date: string; occasion?: MealOccasion };
  EditFood: { date: string; entry: FoodEntry };
  WeighInSettings: undefined;
  Search: { date: string; occasion?: MealOccasion };
  Scan: { date: string; occasion?: MealOccasion };
  FoodDetail: {
    occasion?: MealOccasion;
    date: string;
    barcode?: string;
    foodId?: string;
    source?: "cofid" | "open_food_facts";
  };
  ManualFood: { date: string; occasion?: MealOccasion };
  MealPlan: { date: string };
  Shopping: undefined;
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
  Adjustments: { end: string };
  About: undefined;
  LogWeight: undefined;
};
export type ScreenProps<T extends keyof RootStack> = NativeStackScreenProps<
  RootStack,
  T
>;
export const useNav = () =>
  useNavigation<NativeStackNavigationProp<RootStack>>();
