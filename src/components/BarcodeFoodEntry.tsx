import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import type { FoodDiaryController } from "../hooks/useDailyTracking";
import type { SearchedFood } from "../types/foodSearch";
import type { Nutrition } from "../types/diet";
import { validProductBarcode } from "../utils/barcodes";
import BarcodeScanner from "./BarcodeScanner";
import FoodSourceCredit from "./FoodSourceCredit";

const fields = [["energy_kcal", "Calories (kcal)"], ["protein_g", "Protein (g)"], ["carbohydrates_g", "Carbs (g)"], ["fat_g", "Fat (g)"]] as const;
const emptyValues = { energy_kcal: "", protein_g: "", carbohydrates_g: "", fat_g: "" };
const format = (value: number) => new Intl.NumberFormat("en-GB", { maximumFractionDigits: 1 }).format(value);

export default function BarcodeFoodEntry({ diary }: { diary: FoodDiaryController }) {
  const navigate = useNavigate();
  const [code, setCode] = useState("");
  const [selectedCode, setSelectedCode] = useState("");
  const [scanning, setScanning] = useState(false);
  const [food, setFood] = useState<SearchedFood | null>(null);
  const [editing, setEditing] = useState(false);
  const [pending, setPending] = useState("");
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [name, setName] = useState("");
  const [brand, setBrand] = useState("");
  const [labelUnit, setLabelUnit] = useState("g");
  const [serving, setServing] = useState("");
  const [values, setValues] = useState<Record<keyof Nutrition, string>>(emptyValues);
  const [amount, setAmount] = useState("100");
  const [unit, setUnit] = useState("g");
  const controller = useRef<AbortController | null>(null);
  const requestId = useRef(crypto.randomUUID());
  const busy = scanning || Boolean(pending || diary.busy) || diary.loading || !diary.data;
  useEffect(() => () => controller.current?.abort(), []);

  function labelFields(value: SearchedFood | null) {
    setName(value?.name ?? ""); setBrand(value?.brand ?? "");
    setLabelUnit(value?.basis.unit ?? "g"); setServing(value?.serving ? String(value.serving.amount) : "");
    setValues(value?.source === "user_label" ? Object.fromEntries(fields.map(([key]) => [key, String(value.nutrition[key])])) as Record<keyof Nutrition, string> : { ...emptyValues });
  }

  async function lookup(value: string) {
    setScanning(false); setCode(value); setError(""); setMessage("");
    if (!validProductBarcode(value)) { setError("Check the digits under the barcode, including its final check digit. Use 8, 12, 13 or 14 digits."); return; }
    controller.current?.abort();
    const current = new AbortController(); controller.current = current;
    setSelectedCode(value); setFood(null); setEditing(false); labelFields(null); setPending("lookup");
    try {
      const response = await fetch(`${API_BASE_URL}/api/foodBarcode/${value}`, { credentials: "include", signal: current.signal });
      if (response.status === 401) { navigate("/Login"); return; }
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Could not find nutrition for this barcode.");
      if (current.signal.aborted) return;
      setFood(data); setUnit(data.basis.unit ?? "g"); setAmount("100"); requestId.current = crypto.randomUUID();
      if (!data.can_log) { labelFields(data); setEditing(true); }
    } catch (err) {
      if (!current.signal.aborted) {
        setError(err instanceof Error && !(err instanceof SyntaxError) ? err.message : "Product lookup is unavailable. Try again or enter the label below.");
        setEditing(true);
      }
    } finally { if (!current.signal.aborted) setPending(""); }
  }

  async function save(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy || !selectedCode || fields.some(([key]) => values[key].trim() === "")) return;
    const current = new AbortController(); controller.current = current;
    setPending("save"); setError(""); setMessage("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/foodBarcode/${selectedCode}`, {
        credentials: "include", method: "PUT", signal: current.signal, headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: name.trim(), brand: brand.trim(), unit: labelUnit,
          nutrition: Object.fromEntries(fields.map(([key]) => [key, Number(values[key])])),
          serving_amount: serving.trim() ? Number(serving) : null }),
      });
      if (response.status === 401) { navigate("/Login"); return; }
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Could not save the label.");
      if (!current.signal.aborted) {
        setFood(data); setEditing(false); setAmount("100"); setUnit(data.basis.unit);
        requestId.current = crypto.randomUUID(); setMessage("Label saved to your account. Choose how much you ate below.");
      }
    } catch (err) {
      if (!current.signal.aborted) setError(err instanceof Error && !(err instanceof SyntaxError) ? err.message : "Could not save the label. Please try again.");
    } finally { if (!current.signal.aborted) setPending(""); }
  }

  const numericAmount = Number(amount);
  const validAmount = amount.trim() !== "" && Number.isFinite(numericAmount) && numericAmount >= .001 && numericAmount <= 1000000;
  const multiplier = numericAmount * (unit === "serving" ? food?.serving?.amount ?? 0 : 1) / 100;
  async function log(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (busy || !food?.can_log || !validAmount) return;
    if (await diary.logFood(food.selection_token, numericAmount, unit, requestId.current)) {
      setMessage(`${food.name} added to this date’s food log.`);
      setFood(null); setCode(""); setSelectedCode(""); setEditing(false); requestId.current = crypto.randomUUID();
    }
  }

  return <div className="pt-food-search pt-barcode-entry">
    <p className="pt-panel-footnote">Scan a new product to look up its nutrition. Your saved labels are used first.</p>
    {!scanning && <button type="button" className="pt-primary-button pt-barcode-start" disabled={busy} onClick={() => { setScanning(true); setError(""); setMessage(""); }}>Scan with camera</button>}
    {scanning && <BarcodeScanner onDetected={value => void lookup(value)} onClose={() => setScanning(false)} onError={text => { setScanning(false); setError(text); }} />}
    <form className="pt-food-search-form" onSubmit={event => { event.preventDefault(); void lookup(code.trim()); }}>
      <label htmlFor="food-barcode">Barcode number</label>
      <div className="pt-food-search-input-row"><input id="food-barcode" type="text" inputMode="numeric" autoComplete="off" maxLength={14} required value={code} disabled={busy || scanning}
        placeholder="Digits printed under the barcode" onChange={event => { setCode(event.target.value); setSelectedCode(""); setFood(null); setEditing(false); setError(""); setMessage(""); }} />
        <button type="submit" className="pt-primary-button" disabled={busy || scanning || !code.trim()}>Look up</button></div>
    </form>
    {pending && <p role="status" className="pt-panel-footnote">{pending === "save" ? "Saving your label…" : "Looking up this barcode…"}</p>}
    {error && <p role="alert" className="pt-diet-warning">{error}</p>}
    {message && <p role="status" className="pt-food-search-success">{message}</p>}
    {food?.can_log && !editing && <section aria-label="Barcode product"><h3>{food.name}</h3><p className="pt-panel-footnote">{food.brand} · {food.source === "user_label" ? "Your saved label" : "Open Food Facts · check against your pack"}</p>
      {food.source === "open_food_facts" && <FoodSourceCredit source="open_food_facts" foodId={food.id} />}
      <p className="pt-panel-footnote">Nutrition per 100 {food.basis.unit}: {fields.map(([key, title]) => `${title}: ${format(food.nutrition[key] ?? 0)}`).join(" · ")}</p>
      <button type="button" className="pt-small-action" disabled={busy} onClick={() => { labelFields(food); setEditing(true); setMessage(""); }}>{food.source === "user_label" ? "Edit saved label" : "Use nutrition from my label"}</button>
      <form className="pt-manual-food-form" onSubmit={event => void log(event)}>
        <div className="pt-food-nutrient-fields"><label>Amount eaten<input type="number" inputMode="decimal" min="0.001" max="1000000" step="any" required value={amount} disabled={busy} onChange={event => { setAmount(event.target.value); requestId.current = crypto.randomUUID(); }} /></label>
          <label>Unit<select value={unit} disabled={busy} onChange={event => { setUnit(event.target.value); setAmount(event.target.value === "serving" ? "1" : "100"); requestId.current = crypto.randomUUID(); }}><option value={food.basis.unit!}>{food.basis.unit === "ml" ? "Millilitres (ml)" : "Grams (g)"}</option>{food.serving && <option value="serving">Serving ({food.serving.label})</option>}</select></label></div>
        {validAmount && <div className="pt-food-portion-preview" aria-live="polite"><strong>Your portion</strong><span>{fields.map(([key, title]) => `${title}: ${format((food.nutrition[key] ?? 0) * multiplier)}`).join(" · ")}</span></div>}
        <button type="submit" className="pt-primary-button" disabled={busy || !validAmount}>{diary.busy === "searched" ? "Adding…" : "Add to food log"}</button>
      </form>
    </section>}
    {editing && selectedCode && <form className="pt-manual-food-form" onSubmit={event => void save(event)} aria-label="Save barcode label">
      <h3>{food?.name ?? "Add this product’s label"}</h3>
      <p className="pt-panel-footnote">{food && !food.can_log ? "The product was found, but its nutrition or units are incomplete. " : ""}Enter all four values from your pack per 100 g or 100 ml. Saving remembers this barcode privately in your account; it doesn’t log food yet.</p>
      <label>Food name<input required maxLength={120} value={name} disabled={busy} onChange={event => setName(event.target.value)} /></label>
      <label>Brand (optional)<input maxLength={120} value={brand} disabled={busy} onChange={event => setBrand(event.target.value)} /></label>
      <label>Label values per<select value={labelUnit} disabled={busy} onChange={event => setLabelUnit(event.target.value)}><option value="g">100 g</option><option value="ml">100 ml</option></select></label>
      <div className="pt-food-nutrient-fields">{fields.map(([key, title]) => <label key={key}>{title}<input type="number" inputMode="decimal" min="0" max={key === "energy_kcal" ? 10000 : 1000} step="any" required value={values[key]} disabled={busy} onChange={event => setValues(previous => ({ ...previous, [key]: event.target.value }))} /></label>)}</div>
      <label>Serving size in {labelUnit} (optional)<input type="number" inputMode="decimal" min="0.001" max="1000000" step="any" value={serving} disabled={busy} onChange={event => setServing(event.target.value)} placeholder="e.g. 30" /></label>
      <button type="submit" className="pt-primary-button" disabled={busy || !name.trim()}>{pending === "save" ? "Saving…" : "Save label & choose amount"}</button>
      {food?.can_log && <button type="button" className="pt-small-action" disabled={busy} onClick={() => setEditing(false)}>Cancel label edit</button>}
    </form>}
  </div>;
}
