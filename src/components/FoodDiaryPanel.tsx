import { useRef, useState } from "react";
import type { Nutrition } from "../types/diet";
import type { FoodDiaryController } from "../hooks/useDailyTracking";
import UiIcon from "./UiIcon";
import FoodSearch from "./FoodSearch";
import FoodSourceCredit from "./FoodSourceCredit";
import BarcodeFoodEntry from "./BarcodeFoodEntry";

const fields = [["energy_kcal", "Calories (kcal)"], ["protein_g", "Protein (g)"], ["carbohydrates_g", "Carbs (g)"], ["fat_g", "Fat (g)"]] as const;
export default function FoodDiaryPanel({ diary }: { diary: FoodDiaryController }) {
  const [mode, setMode] = useState<"search" | "barcode" | "manual">("search");
  const [name, setName] = useState("");
  const [quantity, setQuantity] = useState("");
  const [values, setValues] = useState<Record<keyof Nutrition, string>>({ energy_kcal: "", protein_g: "", carbohydrates_g: "", fat_g: "" });
  const requestId = useRef(crypto.randomUUID());
  const disabled = diary.loading || Boolean(diary.busy) || !diary.data;
  async function add(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const totals = Object.fromEntries(fields.map(([key]) => [key, Number(values[key])])) as Nutrition;
    if (await diary.logManual(name.trim(), quantity.trim(), totals, requestId.current)) {
      setName(""); setQuantity(""); setValues({ energy_kcal: "", protein_g: "", carbohydrates_g: "", fat_g: "" });
      requestId.current = crypto.randomUUID();
    }
  }
  return <div className="pt-food-log-layout"><section className="pt-panel"><div className="pt-panel-heading"><h2>Food eaten</h2><span className="pt-count-badge">{diary.data?.entries.length ?? 0} entries</span></div>
    {diary.loading ? <p className="pt-empty" role="status">Loading your food log…</p> : diary.data?.entries.length ? <ul className="pt-food-entries">{diary.data.entries.map(entry => <li key={entry.id}><div><strong>{entry.name}</strong><small>{entry.brand ? `${entry.brand} · ` : ""}{entry.quantity || "Your entered portion"}{entry.source === "user_label" ? " · your saved label" : ""}{entry.slot_id ? ` · ${entry.slot_id.replaceAll("_", " ")}` : ""}</small><span>{entry.totals.energy_kcal.toFixed(0)} kcal · P {entry.totals.protein_g.toFixed(0)} g · C {entry.totals.carbohydrates_g.toFixed(0)} g · F {entry.totals.fat_g.toFixed(0)} g</span>{(entry.source === "open_food_facts" || entry.source === "cofid") && <FoodSourceCredit source={entry.source} foodId={entry.source_food_id} />}{entry.source_notes && <details className="pt-food-reference-notes"><summary>Reference notes</summary>{entry.source_notes.map(note => <p key={note}>{note}</p>)}</details>}</div><button type="button" className="pt-small-action" disabled={disabled} onClick={() => void diary.remove(entry.id)} aria-label={`Remove ${entry.name} from food log`}><UiIcon name="trash" size={18} /></button></li>)}</ul> : <p className="pt-empty">No food logged for this date. Mark a planned meal as eaten, search for a food, or enter one manually.</p>}
    {diary.error && <p className="pt-diet-warning" role="alert">{diary.error}</p>}
  </section><section className="pt-panel"><div className="pt-panel-heading"><h2>Add food eaten</h2><span className="pt-count-badge">UK</span></div>
    <div className="pt-food-search-tabs" aria-label="Food entry method"><button type="button" aria-pressed={mode === "search"} disabled={Boolean(diary.busy)} onClick={() => setMode("search")}>Search foods</button><button type="button" aria-pressed={mode === "barcode"} disabled={Boolean(diary.busy)} onClick={() => setMode("barcode")}>Scan barcode</button><button type="button" aria-pressed={mode === "manual"} disabled={Boolean(diary.busy)} onClick={() => setMode("manual")}>Enter manually</button></div>
    {mode === "barcode" ? <BarcodeFoodEntry diary={diary} /> : mode === "search" ? <FoodSearch diary={diary} /> : <><p className="pt-panel-footnote">Enter nutrition for the amount you actually ate, using the food label or your recipe totals.</p><form className="pt-manual-food-form" onSubmit={event => void add(event)}><label>Food name<input required maxLength={120} value={name} disabled={disabled} onChange={event => setName(event.target.value)} placeholder="e.g. My lunch" /></label><label>Amount eaten (optional)<input maxLength={60} value={quantity} disabled={disabled} onChange={event => setQuantity(event.target.value)} placeholder="e.g. 1 bowl or 150 g" /></label><div className="pt-food-nutrient-fields">{fields.map(([key, label]) => <label key={key}>{label}<input type="number" min="0" step="any" required inputMode="decimal" value={values[key]} disabled={disabled} onChange={event => setValues(previous => ({ ...previous, [key]: event.target.value }))} /></label>)}</div><button type="submit" className="pt-primary-button" disabled={disabled || !name.trim()}><UiIcon name="plus" size={16} />{diary.busy === "manual" ? "Saving…" : "Add to food log"}</button></form></>}
  </section></div>;
}
