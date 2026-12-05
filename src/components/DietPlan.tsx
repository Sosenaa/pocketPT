import { useEffect, useRef, useState } from "react";
import { Link, useNavigate, useSearchParams } from "react-router-dom";
import { API_BASE_URL } from "../api";
import { useWeeklyDiet } from "../hooks/useWeeklyDiet";
import type { AutomaticNutritionTargets, Nutrition, WeeklyDiet } from "../types/diet";
import NutritionSummary from "./NutritionSummary";
import NutritionTargetFields from "./NutritionTargetFields";
import MealCountField from "./MealCountField";
import UiIcon from "./UiIcon";
import PlanNutrition from "./PlanNutrition";
import MealThumbnail from "./MealThumbnail";
import { useFoodDiary } from "../hooks/useDailyTracking";
import FoodIntakeSummary from "./FoodIntakeSummary";
import FoodDiaryPanel from "./FoodDiaryPanel";
import MealEatenButton from "./MealEatenButton";
import NutritionTargetReview from "./NutritionTargetReview";
import { dateKey, parseDate, validDateKey, weekdayDate, moveDate } from "../utils/dates";

export default function DietPlan() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const initialDate = searchParams.get("date");
  const [selectedDateKey, setSelectedDateKey] = useState(validDateKey(initialDate) ? initialDate : dateKey());
  const { diet, acceptSavedPlan, planId, planSettings, scheduled, loading, error, setError } = useWeeklyDiet(selectedDateKey);
  const [targetOverride, setTargets] = useState<Nutrition | null>(null);
  const [manualOverride, setUseManualTargets] = useState<boolean | null>(null);
  const useManualTargets = manualOverride ?? planSettings?.target_calculation.mode === "manual";
  const targets = targetOverride ?? (planSettings?.target_calculation.mode === "manual" ? planSettings.targets : { energy_kcal: 0, protein_g: 0, carbohydrates_g: 0, fat_g: 0 });
  const [calculation, setCalculation] = useState<AutomaticNutritionTargets | null>(null);
  const [targetError, setTargetError] = useState("");
  const [targetsLoading, setTargetsLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [refreshing, setRefreshing] = useState<string | null>(null);
  const [reviewingTargets, setReviewingTargets] = useState(false);
  const [mealMessage, setMealMessage] = useState("");
  const mutationInFlight = useRef(false);
  const todayName = new Intl.DateTimeFormat("en-GB", { weekday: "long" }).format(new Date());
  const selectedDate = parseDate(selectedDateKey);
  const selectedDay = new Intl.DateTimeFormat("en-GB", { weekday: "long" }).format(selectedDate);
  const [view, setView] = useState<"day" | "week" | "settings" | "log">(searchParams.get("view") === "log" ? "log" : searchParams.get("view") === "settings" ? "settings" : "day");
  const diary = useFoodDiary(selectedDateKey, planId);
  const busy = loading || generating || refreshing !== null || reviewingTargets || Boolean(diary.busy);
  const [mealCountOverride, setMealCountOverride] = useState<number | null>(null);
  const mealsPerDay = mealCountOverride ?? planSettings?.meals_per_day ?? 3;
  const isPast = selectedDateKey < dateKey();
  const canRefreshMeals = !isPast && planId !== null && planId === planSettings?.plan_id;
  const generation = useRef<AbortController | null>(null);
  useEffect(() => () => generation.current?.abort(), []);

  useEffect(() => {
    const controller = new AbortController();
    async function loadTargets() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/nutritionTargets`, {
          credentials: "include", signal: controller.signal,
        });
        if (response.status === 401) { navigate("/Login"); return; }
        const data = await response.json();
        if (!response.ok) throw new Error(data.error || "Could not calculate nutrition targets");
        if (!controller.signal.aborted) setCalculation(data);
      } catch (err) {
        if (!controller.signal.aborted) setTargetError(err instanceof Error ? err.message : "Could not calculate targets");
      } finally {
        if (!controller.signal.aborted) setTargetsLoading(false);
      }
    }
    void loadTargets();
    return () => controller.abort();
  }, [navigate]);

  async function generate(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (mutationInFlight.current || busy) return;
    mutationInFlight.current = true;
    const controller = new AbortController();
    generation.current = controller;
    setGenerating(true);
    setError("");
    setMealMessage("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/weeklyDietPlan`, {
        method: "POST", credentials: "include", signal: controller.signal,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          meals_per_day: mealsPerDay,
          ...(useManualTargets
            ? { target_mode: "manual", targets }
            : { target_mode: "automatic" }),
        }),
      });
      if (response.status === 401) { navigate("/Login"); return; }
      const data: { id: number; plan: WeeklyDiet; error?: string } = await response.json();
      if (!response.ok) throw new Error(data.error || "Could not create your meal plan");
      if (!controller.signal.aborted) {
        acceptSavedPlan(data, dateKey());
        setTargets(null); setUseManualTargets(null); setMealCountOverride(null);
        setSelectedDateKey(dateKey());
        setView("day");
      }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not create your plan");
    } finally {
      mutationInFlight.current = false;
      if (!controller.signal.aborted) setGenerating(false);
    }
  }

  const day = diet?.days.find((entry) => entry.day_name === selectedDay) ?? diet?.days[0];

  async function refreshMeal(slotId: string) {
    if (mutationInFlight.current || busy || !canRefreshMeals || !day || planId === null) return;
    mutationInFlight.current = true;
    const controller = new AbortController();
    generation.current = controller;
    setRefreshing(slotId);
    setError("");
    setMealMessage("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/weeklyDietPlan/refreshMeal`, {
        method: "POST", credentials: "include", signal: controller.signal,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ plan_id: planId, date: selectedDateKey, day_name: day.day_name, slot_id: slotId }),
      });
      if (response.status === 401) { navigate("/Login"); return; }
      const data: { id: number; plan: WeeklyDiet; error?: string } = await response.json();
      if (!response.ok) throw new Error(data.error || "Could not refresh this meal");
      if (!controller.signal.aborted) {
        acceptSavedPlan(data);
        setMealMessage(`Refreshed ${slotId.replaceAll("_", " ")} on ${day.day_name}.`);
      }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not refresh this meal");
    } finally {
      mutationInFlight.current = false;
      if (!controller.signal.aborted) setRefreshing(null);
    }
  }

  const activeView = diet || view === "log" ? view : "settings";
  const format = (value: number) => new Intl.NumberFormat("en-GB", { maximumFractionDigits: 0 }).format(value);
  const isToday = selectedDateKey === dateKey();
  const menuCount = diet ? new Set(diet.days.map(entry => entry.meals.map(meal => `${meal.meal_type}:${meal.catalogue_id}`).sort().join("|"))).size : 0;
  const targetFields: [keyof Nutrition, string, string][] = [["energy_kcal", "Calories", "kcal"], ["protein_g", "Protein", "g"], ["carbohydrates_g", "Carbs", "g"], ["fat_g", "Fat", "g"]];

  function moveDay(direction: number) {
    if (busy) return;
    setSelectedDateKey(moveDate(selectedDateKey, direction));
  }

  return <main className="pt-diet-page">
    <header className="pt-diet-header">
      <div className="pt-diet-title"><UiIcon name="utensils" size={34} /><div><h1>Diet Plan</h1><p>Your personalised nutrition plan</p></div></div>
      <div className="pt-diet-date">
        {(activeView === "day" || activeView === "log") && <button type="button" className="pt-date-control pt-date-arrow" disabled={busy} aria-label="Previous day" onClick={() => moveDay(-1)}><UiIcon name="chevron" size={17} className="pt-chevron-left" /></button>}
        {activeView === "day" || activeView === "log" ? <label className="pt-date-control"><UiIcon name="calendar" size={18} /><span className="visually-hidden">Food log date</span><input className="pt-tracking-date" type="date" value={selectedDateKey} disabled={busy} onChange={event => { if (validDateKey(event.target.value)) setSelectedDateKey(event.target.value); }} /></label> : <span className="pt-date-control">{activeView === "week" ? "Your saved week" : "Plan preferences"}</span>}
        {(activeView === "day" || activeView === "log") && <button type="button" className="pt-date-control pt-date-arrow" disabled={busy} aria-label="Next day" onClick={() => moveDay(1)}><UiIcon name="chevron" size={17} /></button>}
      </div>
    </header>

    <div className="pt-diet-tabs" role="group" aria-label="Diet plan views">
      {(["day", "week", "log", "settings"] as const).map(value => <button type="button" key={value} disabled={busy || (!diet && value !== "settings" && value !== "log")}
        aria-pressed={activeView === value} className={activeView === value ? "is-active" : ""}
        onClick={() => setView(value)}>{value === "day" ? "Day" : value === "week" ? "Week" : value === "log" ? "Food log" : "Plan settings"}</button>)}
    </div>

    {error && <p role="alert" className="pt-diet-message is-error">{error}</p>}
    {mealMessage && <p role="status" className="pt-diet-message is-success">{mealMessage}</p>}
    {scheduled && <div className="pt-diet-message is-success" role="status">Updated targets and portions start on {scheduled.effective_from}. This date keeps its saved plan. <button type="button" className="pt-settings-secondary" disabled={busy} onClick={() => setSelectedDateKey(scheduled.effective_from)}>View upcoming meals</button></div>}
    {loading ? <p role="status" className="pt-empty">Loading your meal plan…</p> : <>
      {diet && day && activeView === "day" && <div className="pt-diet-layout">
        <section className="pt-panel pt-diet-meals" aria-label={`${day.day_name} meals`}>
          <div className="pt-panel-heading"><div className="pt-diet-meal-heading"><h2>{isToday ? "Today's meals" : `${day.day_name}'s meals`}</h2><span>{day.meals.length} meals</span></div>
            <button type="button" className="pt-primary-button" disabled={busy} onClick={() => setView("settings")}><UiIcon name="edit" size={15} />Edit plan</button>
          </div>
          {isPast && <p className="pt-panel-footnote">Past meal plans are shown for reference. You can still update your food log.</p>}
          {!day.within_target_tolerance && <p className="pt-diet-warning">Some planned totals are more than 10% from your daily targets. Check the nutrition summary before using this day.</p>}
          {day.variety_notice && <p className="pt-diet-warning">{day.variety_notice}</p>}
          <div className="pt-meal-cards">
            {day.meals.map((meal, index) => <article className="pt-diet-meal-card" key={meal.slot_id ?? meal.meal_type}>
              <div className="pt-diet-meal-row">
                <MealThumbnail catalogueId={meal.catalogue_id} />
                <div className="pt-diet-meal-description">
                  <p className="pt-diet-slot">Meal {index + 1} · {(meal.slot_id ?? meal.meal_type).replaceAll("_", " ")}</p>
                  <h3>{meal.meal_name}</h3>
                  <div className="pt-meal-macros" aria-label="Meal nutrition">
                    <span><strong>{format(meal.totals.energy_kcal)}</strong> kcal</span>
                    <span>P <strong>{format(meal.totals.protein_g)}</strong> g</span>
                    <span>C <strong>{format(meal.totals.carbohydrates_g)}</strong> g</span>
                    <span>F <strong>{format(meal.totals.fat_g)}</strong> g</span>
                  </div>
                </div>
                <div className="pt-meal-tracking-actions"><MealEatenButton meal={meal} individual={diary.data?.ingredient_slots?.includes(meal.slot_id ?? meal.meal_type)} entry={diary.data?.entries.find(entry => entry.slot_id === (meal.slot_id ?? meal.meal_type))} disabled={busy || diary.loading || !diary.data || planId === null}
                  onLog={() => { if (planId !== null) void diary.logMeal(planId, day.day_name, meal.slot_id ?? meal.meal_type); }} onUndo={() => { const entry = diary.data?.entries.find(item => item.slot_id === (meal.slot_id ?? meal.meal_type)); if (entry) void diary.remove(entry.id); }} />
                {canRefreshMeals && <button type="button" className="pt-meal-refresh" disabled={busy}
                  aria-label={`Refresh ${(meal.slot_id ?? meal.meal_type).replaceAll("_", " ")}`}
                  title="Choose a different meal not already on this day"
                  onClick={() => void refreshMeal(meal.slot_id ?? meal.meal_type)}>
                  <UiIcon name="refresh" size={16} /><span>{refreshing === (meal.slot_id ?? meal.meal_type) ? "Refreshing…" : "Refresh"}</span>
                </button>}
                </div>
              </div>
              <details className="pt-meal-ingredients">
                <summary>Ingredients and quantities</summary>
                <ul>{meal.ingredients.map(ingredient => <li key={ingredient.food_key}>
                  <span>{ingredient.name}<small>{ingredient.measurement_state.replaceAll("_", " ")}</small></span>
                  <strong>{ingredient.portion.portion_grams.toFixed(0)} g</strong>
                </li>)}</ul>
              </details>
            </article>)}
          </div>
          <p className="pt-panel-footnote">Photos are placeholders. Use the saved ingredients and quantities for your meals.</p>
        </section>

        <aside className="pt-diet-aside" aria-label="Nutrition and plan tools">
          <section className="pt-panel"><div className="pt-panel-heading"><h2>{isToday ? "Today's intake" : "Daily intake"}</h2></div><FoodIntakeSummary diary={diary} /><button type="button" className="pt-panel-link" disabled={busy} onClick={() => setView("log")}>View food log<UiIcon name="arrow" size={16} /></button></section>
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2>Planned nutrition</h2><span className="pt-calorie-total"><strong>{format(day.totals.energy_kcal)}</strong> / {format(diet.targets.energy_kcal)} kcal</span></div>
            <PlanNutrition totals={day.totals} targets={diet.targets} />
            <p className="pt-panel-footnote">Your full meal plan. Mark meals as eaten to add them to daily intake.</p>
          </section>
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2>Your plan tools</h2></div>
            <Link to="/ShoppingList" className="pt-diet-action"><UiIcon name="bag" /><span>Shopping list<small>{diet.shopping_list.length} ingredients for the week</small></span><UiIcon name="chevron" /></Link>
            <button type="button" className="pt-diet-action" disabled={busy} onClick={() => setView("settings")}><UiIcon name="settings" /><span>Meal count &amp; targets<small>Adjust your next generated week</small></span><UiIcon name="chevron" /></button>
            <button type="button" className="pt-diet-action" disabled={busy} onClick={() => setView("week")}><UiIcon name="calendar" /><span>View the full week</span><UiIcon name="chevron" /></button>
            <Link to="/UserForm" className="pt-diet-action"><UiIcon name="user" /><span>Body details &amp; goal</span><UiIcon name="chevron" /></Link>
          </section>
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2>Plan overview</h2></div>
            <dl className="pt-diet-overview">
              <div><dt>Meals per day</dt><dd>{diet.meals_per_day ?? day.meals.length}<small>including snacks</small></dd></div>
              <div><dt>Daily menus</dt><dd>{menuCount}<small>across {diet.days.length} days</small></dd></div>
            </dl>
            <p className="pt-panel-footnote">Targets: {diet.target_calculation?.mode === "automatic" ? "calculated from your saved body details" : "manually supplied for this plan"}.</p>
            <details className="pt-diet-plan-note"><summary>Weekly nutrition totals</summary><div className="pt-weekly-totals"><NutritionSummary totals={diet.totals} /></div></details>
          </section>
        </aside>
      </div>}

      {diet && activeView === "week" && <section className="pt-panel">
        <div className="pt-panel-heading"><h2>Your week</h2><span className="pt-count-badge">{menuCount} daily menus · {diet.meals_per_day ?? diet.days[0]?.meals.length ?? 3} meals per day</span></div>
        <div className="pt-diet-week-grid">{diet.days.map(entry => <button type="button" className="pt-diet-day-card" key={entry.day_name} disabled={busy}
          aria-label={`View ${entry.day_name} meals`} onClick={() => { setSelectedDateKey(weekdayDate(entry.day_name)); setView("day"); }}>
          <header><h3>{entry.day_name}{entry.day_name === todayName ? " · Today" : ""}</h3><UiIcon name="chevron" size={18} /></header>
          <ul>{entry.meals.map(meal => <li key={meal.slot_id ?? meal.meal_type}>{meal.meal_name}</li>)}</ul>
          <footer><span><strong>{format(entry.totals.energy_kcal)}</strong> kcal</span><span><strong>{format(entry.totals.protein_g)}</strong> g protein</span><span>{entry.within_target_tolerance ? "Within target range" : "Review target fit"}</span></footer>
        </button>)}</div>
      </section>}

      {activeView === "log" && <><section className="pt-panel pt-food-log-summary"><div className="pt-panel-heading"><h2>Daily nutrition · {selectedDateKey}</h2></div><FoodIntakeSummary diary={diary} /></section><FoodDiaryPanel key={selectedDateKey} diary={diary} /></>}

      {activeView === "settings" && <form onSubmit={generate} className="pt-panel pt-diet-settings">
        <div className="pt-panel-heading"><h2>{diet ? "Plan settings" : "Create your meal plan"}</h2><UiIcon name="settings" size={22} /></div>
        <p className="pt-settings-help">Choose how many meals and snacks you want each day. Changes apply when you generate a new week.</p>
        {planSettings && <p className="pt-settings-help">Settings use your latest saved plan{planSettings.effective_from ? `, starting ${planSettings.effective_from}` : ""}. Viewing an earlier day keeps these preferences unchanged.</p>}
        <MealCountField value={mealsPerDay} onChange={setMealCountOverride} disabled={busy} />
        <h3>Your daily nutrition targets</h3>
        {!useManualTargets && <>
          {targetsLoading ? <p role="status" className="pt-settings-help">Calculating from your saved body details…</p> : calculation ? <>
            <div className="pt-settings-targets">{targetFields.map(([key, label, unit]) => <div key={key}><span>{label} ({unit})</span><strong>{format(calculation.targets[key])}</strong></div>)}</div>
            <p className="pt-settings-calculation">Based on your saved goal: {calculation.profile.goal.replaceAll("_", " ")}. Estimated maintenance: {format(calculation.maintenance_kcal)} kcal/day.</p>
            <details className="pt-diet-plan-note"><summary>How these targets were calculated</summary><p>Age {calculation.profile.age}, weight {calculation.profile.weight} kg, height {calculation.profile.height} cm, activity {calculation.profile.activity.replaceAll("_", " ")}. Goal adjustment {calculation.goal_adjustment_percent > 0 ? "+" : ""}{calculation.goal_adjustment_percent}%. {calculation.notice}</p></details>
          </> : <p role="alert" className="pt-diet-warning">{targetError}</p>}
          <Link to="/UserForm" className="pt-panel-link">Update body details or goal<UiIcon name="arrow" size={16} /></Link>
        </>}
        <label className="pt-settings-check"><input type="checkbox" checked={useManualTargets} disabled={busy}
          onChange={event => { setUseManualTargets(event.target.checked); if (event.target.checked && targetOverride === null) setTargets({ ...(planSettings?.target_calculation.mode === "manual" ? planSettings.targets : calculation?.targets ?? targets) }); }} />Override with my own targets</label>
        {useManualTargets && <NutritionTargetFields values={targets} onChange={setTargets} disabled={busy} />}
        {planSettings && <NutritionTargetReview key={planSettings.plan_id} sourcePlanId={planSettings.plan_id} manual={useManualTargets} targets={targets}
          blocked={generating || refreshing !== null || Boolean(diary.busy) || (!useManualTargets && (targetsLoading || !calculation))}
          onBusy={setReviewingTargets} onApplied={saved => {
            acceptSavedPlan(saved, saved.plan.effective_from!); setSelectedDateKey(saved.plan.effective_from!);
            setTargets(null); setUseManualTargets(null); setMealCountOverride(null);
            setMealMessage(`Updated targets and portions start on ${saved.plan.effective_from}. Today’s plan and earlier food logs stay saved.`);
            setView("day");
          }} />}
        <div className="pt-settings-buttons">
          <button type="submit" className="pt-primary-button" disabled={busy || (!useManualTargets && (targetsLoading || !calculation))}><UiIcon name="refresh" size={16} />{generating ? "Building your week…" : diet ? "Generate new week" : "Generate weekly plan"}</button>
          {planSettings && <button type="button" disabled={busy} className="pt-settings-secondary" onClick={() => { setTargets({ ...planSettings.targets }); setUseManualTargets(true); }}>Use saved plan targets</button>}
        </div>
        {generating && <p role="status" className="pt-settings-calculation">Comparing meal combinations, adjusting portions and combining your shopping list…</p>}
        <p className="pt-panel-footnote">Preview plans do not yet support dietary restrictions or allergen exclusions.</p>
      </form>}

      {diet && <details className="pt-diet-plan-note"><summary>About this saved plan</summary><p>{diet.notice}</p></details>}
    </>}
  </main>;
}
