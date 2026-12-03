import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import type { Nutrition, WeeklyDiet } from "../types/diet";

type Review = { review_token: string; effective_from: string; before: Nutrition; after: Nutrition; plan: WeeklyDiet };
const fields: [keyof Nutrition, string][] = [["energy_kcal", "Calories (kcal)"], ["protein_g", "Protein (g)"], ["carbohydrates_g", "Carbs (g)"], ["fat_g", "Fat (g)"]];
const format = (value: number) => new Intl.NumberFormat("en-GB", { maximumFractionDigits: 1 }).format(value);

export default function NutritionTargetReview({ sourcePlanId, manual, targets, blocked, onBusy, onApplied }: {
  sourcePlanId: number; manual: boolean; targets: Nutrition; blocked: boolean;
  onBusy: (busy: boolean) => void; onApplied: (saved: { id: number; plan: WeeklyDiet }) => void;
}) {
  const navigate = useNavigate();
  const [review, setReview] = useState<{ data: Review; settings: string } | null>(null);
  const [error, setError] = useState("");
  const [working, setWorking] = useState(false);
  const inFlight = useRef<AbortController | null>(null);
  const settings = JSON.stringify({ plan_id: sourcePlanId, ...(manual ? { target_mode: "manual", targets } : { target_mode: "automatic" }) });
  const active = review?.settings === settings ? review.data : null;
  useEffect(() => () => inFlight.current?.abort(), []);

  async function request(apply: boolean) {
    if (blocked || inFlight.current || (apply && !active)) return;
    const controller = new AbortController();
    inFlight.current = controller; setWorking(true); onBusy(true); setError("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/nutritionTargets/${apply ? "apply" : "review"}`, {
        method: "POST", credentials: "include", signal: controller.signal,
        headers: { "Content-Type": "application/json" },
        body: apply ? JSON.stringify({ review_token: active!.review_token }) : settings,
      });
      if (response.status === 401) { navigate("/Login"); return; }
      const data = await response.json();
      if (!response.ok) { if (apply) setReview(null); throw new Error(data.error || "Could not update nutrition targets."); }
      if (!controller.signal.aborted) {
        if (apply) { setReview(null); onApplied(data); }
        else setReview({ data, settings });
      }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not review targets.");
    } finally {
      inFlight.current = null;
      if (!controller.signal.aborted) { setWorking(false); onBusy(false); }
    }
  }

  return <section className="pt-nutrition-review" aria-label="Review nutrition changes">
    <h3>Update targets for future meals</h3>
    <p className="pt-settings-help">Review your saved targets against your selected targets above. Keep your recipes and adjust their portions from tomorrow. Today’s meals, past targets and food logs stay saved. Meal count changes use “Generate new week”.</p>
    <button type="button" className="pt-settings-secondary" disabled={blocked || working} onClick={() => void request(false)}>{working ? "Working…" : "Preview target changes"}</button>
    {error && <p role="alert" className="pt-diet-warning">{error}</p>}
    {active && <>
      <p><strong>Starts {active.effective_from}</strong> · {manual ? "Your own targets" : "Calculated from your latest saved details"}</p>
      <div className="pt-nutrition-review-table"><table><thead><tr><th>Daily target</th><th>Saved</th><th>Proposed</th></tr></thead><tbody>{fields.map(([key, label]) => <tr key={key}><th scope="row">{label}</th><td>{format(active.before[key])}</td><td>{format(active.after[key])}</td></tr>)}</tbody></table></div>
      {active.plan.days.some(day => !day.within_target_tolerance) && <p className="pt-diet-warning">Some days remain more than 10% from at least one target within the available portion limits. Review the planned totals before applying.</p>}
      <details className="pt-diet-plan-note"><summary>Review proposed portions and daily totals</summary>{active.plan.days.map(day => <div key={day.day_name}><h4>{day.day_name} · {format(day.totals.energy_kcal)} kcal</h4><p>{format(day.totals.protein_g)} g protein · {format(day.totals.carbohydrates_g)} g carbs · {format(day.totals.fat_g)} g fat</p>{day.meals.map(meal => <p key={meal.slot_id ?? meal.meal_type}><strong>{meal.meal_name}</strong><br />{meal.ingredients.map(ingredient => `${ingredient.name}: ${format(ingredient.portion.portion_grams)} g`).join(" · ")}</p>)}</div>)}</details>
      <div className="pt-settings-buttons"><button type="button" className="pt-primary-button" disabled={blocked || working} onClick={() => void request(true)}>Apply reviewed targets from tomorrow</button><button type="button" className="pt-settings-secondary" disabled={blocked || working} onClick={() => setReview(null)}>Cancel review</button></div>
    </>}
  </section>;
}
