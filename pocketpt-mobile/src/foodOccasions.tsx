import { Pressable, View } from "react-native";
import type { MealOccasion, Nutrition } from "./types";
import { Txt, c, fmt } from "./ui";

export const occasions: [MealOccasion, string][] = [
  ["breakfast", "Breakfast"],
  ["lunch", "Lunch"],
  ["dinner", "Dinner"],
  ["snacks", "Snacks"],
];
export function occasionForSlot(slot: string): MealOccasion | null {
  if (slot.startsWith("snack")) return "snacks";
  return occasions.find(([key]) => key === slot)?.[0] || null;
}
export function OccasionPicker({
  value,
  onChange,
  disabled = false,
}: {
  value?: MealOccasion | null;
  onChange: (value: MealOccasion) => void;
  disabled?: boolean;
}) {
  return (
    <View style={{ gap: 8 }}>
      <Txt bold size={14}>
        Meal occasion
      </Txt>
      <View
        accessibilityRole="radiogroup"
        style={{ flexDirection: "row", flexWrap: "wrap", gap: 8 }}
      >
        {occasions.map(([key, label]) => (
          <Pressable
            key={key}
            disabled={disabled}
            accessibilityRole="radio"
            accessibilityLabel={label}
            accessibilityState={{ checked: value === key, disabled }}
            onPress={() => onChange(key)}
            style={{
              minWidth: "45%",
              flexGrow: 1,
              minHeight: 46,
              alignItems: "center",
              justifyContent: "center",
              borderRadius: 10,
              backgroundColor: value === key ? c.lime : c.card,
              borderWidth: 1,
              borderColor: value === key ? c.lime : c.line,
            }}
          >
            <Txt
              bold={value === key}
              size={13}
              style={{ color: value === key ? c.bg : c.text }}
            >
              {label}
            </Txt>
          </Pressable>
        ))}
      </View>
    </View>
  );
}
export function OccasionTotals({
  totals,
  planned = false,
}: {
  totals: Nutrition;
  planned?: boolean;
}) {
  return (
    <Txt muted size={12}>
      {fmt(totals.energy_kcal)} kcal{planned ? " planned" : " eaten"} · P{" "}
      {fmt(totals.protein_g, 1)} g · C {fmt(totals.carbohydrates_g, 1)} g · F{" "}
      {fmt(totals.fat_g, 1)} g
    </Txt>
  );
}
