import { Link } from "react-router-dom";
import type { FoodDiaryController } from "../hooks/useDailyTracking";
import PlanNutrition from "./PlanNutrition";

const format = (value: number) => new Intl.NumberFormat("en-GB", { maximumFractionDigits: 0 }).format(value);
export default function FoodIntakeSummary({ diary }: { diary: FoodDiaryController }) {
  if (diary.loading) return <p className="pt-empty" role="status">Loading food eaten…</p>;
  if (!diary.data) return <div className="pt-empty"><p role="alert">{diary.error || "Food log unavailable."}</p><button type="button" className="pt-small-action" onClick={diary.refresh}>Try again</button></div>;
  const { totals, targets, remaining, entries } = diary.data;
  return <>
    <p className="pt-intake-total"><strong>{format(totals.energy_kcal)}</strong>{targets ? ` / ${format(targets.energy_kcal)} kcal` : " kcal consumed"}</p>
    {targets ? <PlanNutrition totals={totals} targets={targets} mode="consumed" /> : <><p className="pt-panel-footnote">Protein {format(totals.protein_g)} g · Carbs {format(totals.carbohydrates_g)} g · Fat {format(totals.fat_g)} g</p><Link className="pt-panel-link" to="/UserForm">Set your daily targets</Link></>}
    {remaining && <div className="pt-intake-remaining"><strong className={remaining.energy_kcal < 0 ? "is-over" : ""}>{format(Math.abs(remaining.energy_kcal))} kcal {remaining.energy_kcal < 0 ? "over target" : "remaining"}</strong><p>{([["protein_g", "Protein"], ["carbohydrates_g", "Carbs"], ["fat_g", "Fat"]] as const).map(([key, label]) => <span key={key}>{label}: {format(Math.abs(remaining[key]))} g {remaining[key] < 0 ? "over" : "left"}</span>)}</p></div>}
    <p className="pt-panel-footnote">{entries.length} food {entries.length === 1 ? "entry" : "entries"} logged. Only food marked as eaten counts here.</p>
    {diary.error && <p className="pt-diet-warning" role="alert">{diary.error}</p>}
  </>;
}
