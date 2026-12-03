import type { Nutrition } from "./diet";

export type FoodSearchSource = "cofid" | "open_food_facts";
export type FoodSearchItem = {
  id: string;
  name: string;
  brand: string;
  quantity: string;
  source?: FoodSearchSource;
};
export type FoodSearchResults = {
  foods: FoodSearchItem[];
  page: number;
  total_pages: number;
  region: "GB";
};
export type SearchedFood = {
  id: string;
  name: string;
  brand: string;
  source_url: string;
  source: FoodSearchSource | "user_label";
  notes?: string[];
  barcode?: string;
  basis: { amount: number; unit: "g" | "ml" | null };
  nutrition: { [K in keyof Nutrition]: number | null };
  serving: { amount: number; unit: "g" | "ml"; label: string } | null;
  can_log: boolean;
  selection_token: string;
};
