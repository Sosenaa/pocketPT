import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import type { FoodDiaryController } from "../hooks/useDailyTracking";
import type { FoodSearchResults, SearchedFood, FoodSearchSource } from "../types/foodSearch";
import FoodSourceCredit from "./FoodSourceCredit";
import UiIcon from "./UiIcon";
import { useFoodSuggestions } from "../hooks/useFoodSuggestions";

const nutrients = [["energy_kcal", "Calories", "kcal"], ["protein_g", "Protein", "g"], ["carbohydrates_g", "Carbs", "g"], ["fat_g", "Fat", "g"]] as const;

export default function FoodSearch({ diary }: { diary: FoodDiaryController }) {
  const navigate = useNavigate();
  const [query, setQuery] = useState("");
  const [source, setSource] = useState<FoodSearchSource>("cofid");
  const [searchedQuery, setSearchedQuery] = useState("");
  const [results, setResults] = useState<FoodSearchResults | null>(null);
  const [food, setFood] = useState<SearchedFood | null>(null);
  const [amount, setAmount] = useState("100");
  const [unit, setUnit] = useState("g");
  const [pending, setPending] = useState("");
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [suggestionsOpen, setSuggestionsOpen] = useState(false);
  const [activeSuggestion, setActiveSuggestion] = useState(-1);
  const [composing, setComposing] = useState(false);
  const suggestions = useFoodSuggestions(query, suggestionsOpen && !composing && !diary.busy, source);
  const showSuggestions = suggestionsOpen && !composing && query.trim().length >= 3 && !diary.busy;
  const suggestionList = useRef<HTMLUListElement | null>(null);
  useEffect(() => {
    if (showSuggestions && activeSuggestion >= 0) suggestionList.current?.querySelector<HTMLElement>('[aria-selected="true"]')?.scrollIntoView({ block: "nearest" });
  }, [showSuggestions, activeSuggestion]);
  const controller = useRef<AbortController | null>(null);
  const requestId = useRef(crypto.randomUUID());
  const busy = Boolean(diary.busy) || Boolean(pending);
  useEffect(() => () => controller.current?.abort(), []);

  async function load<T,>(path: string, label: string, apply: (data: T) => void) {
    controller.current?.abort();
    const current = new AbortController();
    controller.current = current;
    setPending(label); setError(""); setMessage("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/${path}`, { credentials: "include", signal: current.signal });
      if (response.status === 401) { navigate("/Login"); return; }
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Could not load food. Please try again.");
      if (!current.signal.aborted) apply(data as T);
    } catch (err) {
      if (!current.signal.aborted) setError(err instanceof Error ? err.message : "Could not load food. Please try again.");
    } finally {
      if (!current.signal.aborted) setPending("");
    }
  }

  function search(term: string, page = 1) {
    setSuggestionsOpen(false); setActiveSuggestion(-1);
    setFood(null); setResults(null); setSearchedQuery(term);
    void load<FoodSearchResults>(`foodSearch?query=${encodeURIComponent(term)}&page=${page}&source=${source}`, "search", setResults);
  }
  function select(id: string) {
    setSuggestionsOpen(false); setActiveSuggestion(-1);
    setFood(null);
    void load<SearchedFood>(`foodSearch/${encodeURIComponent(id)}?source=${source}`, id, data => {
      setFood(data); setAmount("100"); setUnit(data.basis.unit || "g"); requestId.current = crypto.randomUUID();
    });
  }
  const numericAmount = Number(amount);
  const validAmount = Number.isFinite(numericAmount) && numericAmount >= .001 && numericAmount <= 1000000;
  const multiplier = validAmount ? numericAmount * (unit === "serving" ? food?.serving?.amount ?? 0 : 1) / 100 : null;
  async function add(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!food?.can_log || !validAmount || busy) return;
    if (await diary.logFood(food.selection_token, numericAmount, unit, requestId.current)) {
      setMessage(`${food.name} added to this date’s food log.`);
      setFood(null); requestId.current = crypto.randomUUID();
    }
  }
  return <div className="pt-food-search">
    <div className="pt-food-source-tabs" aria-label="Food database">{([["cofid", "Everyday foods"], ["open_food_facts", "Branded foods"]] as const).map(([value, label]) => <button key={value} type="button" aria-pressed={source === value} disabled={Boolean(diary.busy)} onClick={() => {
      controller.current?.abort(); setPending(""); setSource(value); setFood(null); setResults(null); setSuggestionsOpen(false); setActiveSuggestion(-1); setError(""); setMessage("");
    }}>{label}</button>)}</div>
    <p className="pt-panel-footnote">{source === "cofid" ? "UK reference foods with nutrition ready to log. Include raw, cooked or boiled to match how you weighed your food." : "UK-listed branded products from Open Food Facts. Include the brand or supermarket; nutrition may be incomplete."}</p>
    <form className="pt-food-search-form" onSubmit={event => { event.preventDefault(); search(query.trim()); }}>
      <label htmlFor="food-search-query">{source === "cofid" ? "Food name" : "Food or brand"}</label>
      <div className="pt-food-search-input-row"><input id="food-search-query" type="search" role="combobox" aria-autocomplete="list" aria-expanded={showSuggestions} aria-controls="food-suggestions" aria-activedescendant={showSuggestions && suggestions.foods[activeSuggestion] ? `food-suggestion-${activeSuggestion}` : undefined}
        autoComplete="off" minLength={2} maxLength={200} required value={query} disabled={Boolean(diary.busy)} placeholder={source === "cofid" ? "e.g. chicken breast, eggs, brown rice" : "e.g. Tesco porridge oats"}
        onFocus={() => setSuggestionsOpen(true)} onBlur={() => { setSuggestionsOpen(false); setActiveSuggestion(-1); }}
        onCompositionStart={() => setComposing(true)} onCompositionEnd={() => setComposing(false)}
        onChange={event => { controller.current?.abort(); setPending(""); setQuery(event.target.value); setSuggestionsOpen(true); setActiveSuggestion(-1); setFood(null); setResults(null); setError(""); setMessage(""); }}
        onKeyDown={event => {
          if (event.nativeEvent.isComposing) return;
          if (event.key === "Escape") { event.preventDefault(); setSuggestionsOpen(false); setActiveSuggestion(-1); }
          if (event.key === "ArrowDown" || event.key === "ArrowUp") {
            event.preventDefault(); setSuggestionsOpen(true);
            if (suggestions.foods.length) setActiveSuggestion(previous => event.key === "ArrowDown" ? (previous + 1) % suggestions.foods.length : (previous <= 0 ? suggestions.foods.length - 1 : previous - 1));
          }
          if (event.key === "Enter" && showSuggestions && suggestions.foods[activeSuggestion]) { event.preventDefault(); select(suggestions.foods[activeSuggestion].id); }
        }} />
        <button type="submit" className="pt-primary-button" disabled={busy || query.trim().length < 2}>Search</button></div>
      {showSuggestions && <div className="pt-food-suggestions-popover">
        <ul ref={suggestionList} id="food-suggestions" role="listbox" aria-label="UK food suggestions" className="pt-food-search-results pt-food-suggestions">
          {suggestions.foods.map((item, index) => <li key={item.id} role="presentation"><button type="button" role="option" id={`food-suggestion-${index}`} aria-selected={index === activeSuggestion} tabIndex={-1}
            onMouseDown={event => event.preventDefault()} onMouseEnter={() => setActiveSuggestion(index)} onClick={() => select(item.id)}>
            <div><strong>{item.name}</strong><small>{[item.brand, item.quantity].filter(Boolean).join(" · ") || "UK-listed product"}</small></div><UiIcon name="chevron" size={16} />
          </button></li>)}
        </ul>
        <p className="pt-food-suggestion-status" role="status">{suggestions.loading ? "Looking for UK foods…" : suggestions.error || (suggestions.foods.length ? "Choose a food · ↑ ↓ to browse · Enter to select" : "No matching suggestions. Try the full food name or brand.")}</p>
      </div>}
    </form>
    {pending && <p className="pt-empty" role="status">{pending === "search" ? "Searching UK foods…" : "Loading nutrition…"}</p>}
    {error && <p className="pt-diet-warning" role="alert">{error}</p>}
    {message && <p className="pt-food-search-success" role="status">{message}</p>}
    {food ? <form className="pt-manual-food-form pt-food-portion" onSubmit={event => void add(event)}>
      <button type="button" className="pt-small-action" disabled={busy} onClick={() => setFood(null)}>Back to results</button>
      <div><h3>{food.name}</h3><p>{food.brand}</p><a href={food.source_url} target="_blank" rel="noreferrer">{source === "cofid" ? "View UK reference source" : "View product and label"}</a></div>
      <p className="pt-panel-footnote">{source === "cofid" ? "Preparation as named" : "As sold"} · nutrition per 100 {food.basis.unit || "(unit unavailable)"}. {source === "cofid" ? "Weigh the food in that state." : "Check against your pack."}</p>
      {food.notes && <details className="pt-food-reference-notes"><summary>About these reference values</summary>{food.notes.map(note => <p key={note}>{note}</p>)}</details>}
      <div className="pt-food-nutrition-grid">{nutrients.map(([key, label, suffix]) => <div key={key}><small>{label}</small><strong>{food.nutrition[key] === null ? "Unknown" : `${food.nutrition[key].toFixed(1)} ${suffix}`}</strong></div>)}</div>
      {food.can_log ? <>
        <div className="pt-food-nutrient-fields"><label>Amount eaten<input type="number" required min="0.001" max="1000000" step="any" inputMode="decimal" disabled={busy} value={amount} onChange={event => { setAmount(event.target.value); requestId.current = crypto.randomUUID(); }} /></label>
          <label>Unit<select value={unit} disabled={busy} onChange={event => { setUnit(event.target.value); setAmount(event.target.value === "serving" ? "1" : "100"); requestId.current = crypto.randomUUID(); }}><option value={food.basis.unit!}>{food.basis.unit === "ml" ? "Millilitres (ml)" : "Grams (g)"}</option>{food.serving?.unit === food.basis.unit && <option value="serving">Serving ({food.serving.label})</option>}</select></label></div>
        <div className="pt-food-portion-preview" aria-live="polite"><strong>Your portion</strong><span>{nutrients.map(([key, label, suffix]) => `${label} ${multiplier === null ? "—" : ((food.nutrition[key] ?? 0) * multiplier).toFixed(1)} ${suffix}`).join(" · ")}</span></div>
        <button type="submit" className="pt-primary-button" disabled={busy || diary.loading || !diary.data || !validAmount}><UiIcon name="plus" size={16} />{diary.busy === "searched" ? "Adding…" : "Add to food log"}</button>
      </> : <p className="pt-diet-warning">This product is missing nutrition or its measurement unit. Use “Enter manually” with the values on your pack.</p>}
    </form> : results && <>
      <p className="pt-panel-footnote" role="status">{results.foods.length ? `UK results · page ${results.page} of ${results.total_pages}` : "No matching UK-listed products on this page. Try another name, include the brand, or enter the food manually."}</p>
      <ul className="pt-food-search-results">{results.foods.map(item => <li key={item.id}><button type="button" disabled={busy} onClick={() => select(item.id)}><div><strong>{item.name}</strong><small>{[item.brand, item.quantity].filter(Boolean).join(" · ") || "UK-listed product"}</small></div><UiIcon name="chevron" size={17} /></button></li>)}</ul>
      {(results.page > 1 || results.page < results.total_pages) && <div className="pt-food-search-pages"><button type="button" className="pt-small-action" disabled={busy || results.page <= 1} onClick={() => search(searchedQuery, results.page - 1)}>Previous</button><button type="button" className="pt-small-action" disabled={busy || results.page >= results.total_pages} onClick={() => search(searchedQuery, results.page + 1)}>Next</button></div>}
    </>}
    <div className="pt-food-source"><FoodSourceCredit source={source} />{source === "cofid" ? <p>Contains public sector information licensed under the Open Government Licence v3.0. Adapted for food search and portion tracking.</p> : <p>Community data; some foods and nutrition values may be missing.</p>}</div>
  </div>;
}
