export type ShoppingItem = {
  id: string;
  source: "plan" | "custom";
  name: string;
  quantity: string;
  grams?: number;
  measurement_state: string;
  in_basket: boolean;
};

export type ShoppingList = {
  plan_id: number | null;
  plan_name: string | null;
  items: ShoppingItem[];
};
