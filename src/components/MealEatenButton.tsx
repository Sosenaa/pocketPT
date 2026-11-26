import type { DietMeal } from "../types/diet";
import type { FoodEntry } from "../types/tracking";
import UiIcon from "./UiIcon";

export default function MealEatenButton({ meal, entry, disabled, onLog, onUndo }: {
  meal: DietMeal; entry?: FoodEntry; disabled: boolean; onLog: () => void; onUndo: () => void;
}) {
  const sameMeal = entry?.catalogue_id === meal.catalogue_id && (["energy_kcal", "protein_g", "fat_g", "carbohydrates_g"] as const).every(key => Math.abs(entry.totals[key] - meal.totals[key]) < 0.000001);
  return <button type="button" className={`pt-meal-eaten${entry ? " is-eaten" : ""}`} disabled={disabled} aria-pressed={Boolean(entry)}
    aria-label={entry ? `Undo food log: ${entry.name}` : `Log as eaten: ${meal.meal_name}`}
    title={entry ? `${entry.name} is logged for this eating occasion. Click to undo.` : "Add this serving to food eaten for the selected date"}
    onClick={entry ? onUndo : onLog}><UiIcon name={entry ? "check" : "plus"} size={15} />{entry ? sameMeal ? "Eaten" : "Earlier meal logged" : "Log as eaten"}</button>;
}
