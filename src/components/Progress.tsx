import { useEffect, useRef, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import { dateKey, parseDate } from "../utils/dates";
import type { ProgressData, WeightEntry } from "../types/progress";
import UiIcon from "./UiIcon";
import WeeklyReview from "./WeeklyReview";
import "../styles/progress.css";

const format = (n: number | null | undefined, decimals = 0) => n == null ? "—" : n.toLocaleString("en-GB", { maximumFractionDigits: decimals });
const dayLabel = (day: string) => parseDate(day).toLocaleDateString("en-GB", { day: "numeric", month: "short" });
const signed = (n: number | null) => n == null ? "—" : `${n > 0 ? "+" : ""}${format(n, 2)} kg`;

function WeightChart({ entries }: { entries: WeightEntry[] }) {
  if (!entries.length) return <div className="pt-progress-empty"><UiIcon name="scale" size={34} /><h3>Your story starts with a check-in.</h3><p>Log a weight to start your chart. Earlier profile weights have no measurement date, so we haven’t added them to your history.</p></div>;
  const min = Math.min(...entries.map(e => e.weight_kg)) - .5;
  const max = Math.max(...entries.map(e => e.weight_kg)) + .5;
  const first = parseDate(entries[0].date).valueOf();
  const last = parseDate(entries[entries.length - 1].date).valueOf();
  const points = entries.map(e => ({ ...e, x: entries.length === 1 ? 320 : 58 + (parseDate(e.date).valueOf() - first) / (last - first) * 552,
    y: 180 - (e.weight_kg - min) / (max - min) * 145 }));
  return <><svg className="pt-weight-chart" viewBox="0 0 640 220" role="img" aria-label={`Weight check-ins from ${entries[0].date} to ${entries[entries.length - 1].date}. Measurements also listed below.`}>
    {[0, 1, 2, 3].map(i => { const y = 35 + i * 145 / 3; return <g key={i}><line x1="58" x2="610" y1={y} y2={y} className="pt-progress-gridline" /><text x="4" y={y + 4}>{format(max - i * (max - min) / 3, 1)}</text></g>; })}
    <polyline points={points.map(p => `${p.x},${p.y}`).join(" ")} fill="none" stroke="currentColor" strokeWidth="3" />
    {points.map(p => <circle key={p.date} cx={p.x} cy={p.y} r="4" fill="currentColor"><title>{`${p.date}: ${p.weight_kg} kg`}</title></circle>)}
    <text x="58" y="209">{dayLabel(entries[0].date)}</text><text x="610" y="209" textAnchor="end">{dayLabel(entries[entries.length - 1].date)}</text>
  </svg><p className="pt-progress-note">Recorded measurements in kg. The line connects check-ins; it doesn’t estimate missing weights.</p></>;
}

export default function Progress() {
  const navigate = useNavigate();
  const [days, setDays] = useState(30);
  const [end, setEnd] = useState(dateKey());
  const [revision, setRevision] = useState(0);
  const key = `${days}:${end}:${revision}`;
  const [result, setResult] = useState<{ key: string; data: ProgressData | null; error: string }>({ key: "", data: null, error: "" });
  const [weighDate, setWeighDate] = useState(dateKey());
  const [weight, setWeight] = useState("");
  const [saving, setSaving] = useState(false);
  const [reviewSaving, setReviewSaving] = useState(false);
  const [saveError, setSaveError] = useState("");
  const [message, setMessage] = useState("");
  const pending = useRef<AbortController | null>(null);
  const data = result.key === key ? result.data : null;
  const loading = result.key !== key;

  useEffect(() => {
    const controller = new AbortController();
    async function load() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/progress?days=${days}&end=${end}`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        const value = await response.json();
        if (!response.ok) throw new Error(value.error || "Could not load your progress.");
        if (!controller.signal.aborted) setResult({ key, data: value, error: "" });
      } catch (error) {
        if (!controller.signal.aborted) setResult({ key, data: null, error: error instanceof Error ? error.message : "Could not load your progress." });
      }
    }
    void load();
    return () => controller.abort();
  }, [days, end, key, navigate]);
  useEffect(() => () => pending.current?.abort(), []);

  async function save(event: React.FormEvent) {
    event.preventDefault();
    if (pending.current || reviewSaving) return;
    const controller = new AbortController(); pending.current = controller;
    setSaving(true); setSaveError(""); setMessage("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/progress/weight`, { method: "PUT", credentials: "include", signal: controller.signal,
        headers: { "Content-Type": "application/json" }, body: JSON.stringify({ date: weighDate, weight_kg: Number(weight) }) });
      if (response.status === 401) { navigate("/Login"); return; }
      const value = await response.json();
      if (!response.ok) throw new Error(value.error || "Could not save your check-in.");
      if (!controller.signal.aborted) {
        setMessage(`Saved ${format(value.weight_kg, 2)} kg for ${dayLabel(value.date)}. Your newest dated weigh-in is used for your current weight.`);
        setWeight(""); setRevision(r => r + 1);
      }
    } catch (error) {
      if (!controller.signal.aborted) setSaveError(error instanceof Error ? error.message : "Could not save your check-in.");
    } finally {
      if (pending.current === controller) pending.current = null;
      if (!controller.signal.aborted) setSaving(false);
    }
  }

  const calorieChanged = data?.targets.saved && data.targets.suggested && Math.abs(data.targets.saved.energy_kcal - data.targets.suggested.energy_kcal) >= 1;
  const maxCalories = Math.max(1, ...(data?.daily.map(d => d.calories ?? 0) ?? []));

  return <main className="pt-progress-page">
    <header className="pt-diet-header"><div className="pt-diet-title"><UiIcon name="chart" /><div><h1>Your progress</h1><p>Check in. Look back. Take your next step.</p></div></div>
      <label className="pt-date-control">Review through<input aria-label="Review through" type="date" max={dateKey()} value={end} disabled={saving || reviewSaving} onChange={e => { if (e.target.value) setEnd(e.target.value); }} /></label>
    </header>
    <div className="pt-diet-tabs" role="group" aria-label="Progress period">{[7, 30, 90].map(n => <button key={n} type="button" aria-pressed={n === days} disabled={saving || reviewSaving} className={n === days ? "is-active" : ""} onClick={() => setDays(n)}>{n} days</button>)}</div>
    {message && <p className="pt-progress-success" role="status">{message}</p>}
    {result.key === key && result.error && <div className="pt-progress-error" role="alert">{result.error} <button onClick={() => setRevision(r => r + 1)}>Try again</button></div>}
    <div className="pt-progress-layout">
      <section className="pt-panel pt-progress-weight" aria-busy={loading}><div className="pt-panel-heading"><h2>Weight over time</h2><span className="pt-panel-caption">{data ? `${dayLabel(data.start)} – ${dayLabel(data.end)}` : "Loading…"}</span></div>
        <div className="pt-progress-weight-stats"><div><span>Latest check-in</span><strong>{format(data?.weight.latest?.weight_kg, 2)} <small>kg</small></strong><span>{data?.weight.latest ? dayLabel(data.weight.latest.date) : "No dated weigh-in yet"}</span></div>
          <div><span>Change since first check-in</span><strong>{signed(data?.weight.change_kg ?? null)}</strong><span>{data?.weight.first ? `Since ${dayLabel(data.weight.first.date)}` : "At least two check-ins needed"}</span></div>
          <div><span>Last 7 days’ average</span><strong>{format(data?.weight.recent_week.average_kg, 2)} <small>kg</small></strong><span>{data?.weight.recent_week.checkins ?? 0} check-ins · gaps aren’t filled</span></div></div>
        {loading ? <p role="status">Loading your records…</p> : data && <WeightChart entries={data.weight.entries} />}
        {data && data.weight.previous_week.average_kg != null && <p className="pt-progress-note">Previous 7 days: {format(data.weight.previous_week.average_kg, 2)} kg average from {data.weight.previous_week.checkins} check-ins. Compare alongside how consistently you measured.</p>}
      </section>
      <section className="pt-panel pt-progress-checkin"><div className="pt-panel-heading"><h2>Log your weight</h2><UiIcon name="scale" /></div><p>A quick check-in without changing your whole plan.</p>
        {data && !data.weight.latest && data.profile_weight_kg != null && <p className="pt-progress-note">Your saved profile weight is {format(data.profile_weight_kg, 2)} kg. Add a dated measurement to start tracking.</p>}
        <form onSubmit={e => void save(e)}><label htmlFor="weigh-date">Weigh-in date</label><input id="weigh-date" type="date" required max={dateKey()} value={weighDate} disabled={saving || reviewSaving} onChange={e => setWeighDate(e.target.value)} />
          <label htmlFor="weigh-weight">Weight (kg)</label><input id="weigh-weight" type="number" required min="20" max="400" step="0.01" inputMode="decimal" placeholder="e.g. 82.5" value={weight} disabled={saving || reviewSaving} onChange={e => setWeight(e.target.value)} />
          <p className="pt-progress-note">One entry per date. Saving again corrects that day’s measurement.</p>
          {saveError && <p role="alert" className="pt-progress-error">{saveError}</p>}
          <button className="pt-primary-button" disabled={saving || reviewSaving}>{saving ? "Saving…" : "Save check-in"}<UiIcon name="plus" size={17} /></button></form>
      </section>
      <section className="pt-panel"><div className="pt-panel-heading"><h2>Nutrition consistency</h2><Link to="/DietPlan?view=log">Open food log <UiIcon name="arrow" size={15} /></Link></div>
        <div className="pt-progress-metrics"><div><strong>{data ? `${data.nutrition.logged_days}/${days}` : "—"}</strong><span>Days with food logged</span></div><div><strong>{format(data?.nutrition.average_calories)}</strong><span>Avg kcal on logged days</span></div><div><strong>{format(data?.nutrition.average_protein_g)} g</strong><span>Avg protein on logged days</span></div></div>
        {data && <div className="pt-progress-food-bars" aria-label="Daily recorded calories">{data.daily.map(d => <Link key={d.date} to={`/DietPlan?view=log&date=${d.date}`} className={d.food_entries ? "has-food" : ""} style={{ height: `${d.calories == null ? 8 : Math.max(8, d.calories / maxCalories * 90)}px` }} aria-label={`${d.date}: ${d.calories == null ? "no food logged" : `${format(d.calories)} kcal recorded`}`} title={`${dayLabel(d.date)}: ${d.calories == null ? "No food logged" : `${format(d.calories)} kcal`}`} />)}</div>}
        {data && data.nutrition.target_days > 0 && <p className="pt-progress-note">Across {data.nutrition.target_days} logged days with saved targets: {format(data.nutrition.average_calories_with_target)} kcal recorded / {format(data.nutrition.average_calorie_target)} kcal target on average.</p>}
        <p className="pt-progress-note">Bars show food recorded, which may be only part of a day. Grey marks mean no food logged. Missing days don’t count as zero in averages.</p>
      </section>
      <section className="pt-panel"><div className="pt-panel-heading"><h2>Training consistency</h2><Link to="/Plan">Open training <UiIcon name="arrow" size={15} /></Link></div>
        <div className="pt-progress-metrics"><div><strong>{format(data?.training.completed_workouts)}</strong><span>Completed workouts</span></div><div><strong>{format(data?.training.completed_exercises)}</strong><span>Exercises marked done</span></div><div><strong>{format(data?.training.volume_kg)}</strong><span>Recorded volume · kg</span></div></div>
        <p className="pt-progress-note">Volume uses recorded added weight × reps × sets. Completion without measurements adds no estimated volume. More volume alone doesn’t establish progress.</p>
        {!loading && data && !data.training.completed_workouts && <p className="pt-progress-note">No completed workouts recorded in this period.</p>}
      </section>
      <WeeklyReview end={end} refreshKey={revision} blocked={saving} onBusyChange={setReviewSaving} onSelectDate={setEnd} />
      <section className="pt-panel pt-progress-review"><div className="pt-panel-heading"><h2>Nutrition target review</h2><UiIcon name="target" /></div>
        <div className="pt-progress-targets"><h3>Your next nutrition targets</h3>
          {data?.targets.mode === "manual" ? <p>You chose your own targets. Weight check-ins won’t overwrite them.</p> : data?.targets.suggested ? <><p>{calorieChanged ? "Your current profile produces a different starting estimate for your next plan." : "Your current profile estimate is ready for your next plan."}</p><p><strong>{format(data.targets.suggested.energy_kcal)} kcal</strong> · {format(data.targets.suggested.protein_g)} g protein{data.targets.saved && <span> · Saved plan: {format(data.targets.saved.energy_kcal)} kcal</span>}</p></> : <p>{data?.targets.error || "Save your body details to calculate an estimate."}</p>}
          <Link to="/DietPlan?view=settings" className="pt-panel-link">Review meal-plan targets<UiIcon name="arrow" size={17} /></Link><p className="pt-progress-note">Check-ins update your current weight. In Plan settings, preview target changes and apply them from tomorrow while keeping your recipes. Earlier food records and targets stay intact.</p></div>
      </section>
      <section className="pt-panel"><div className="pt-panel-heading"><h2>Exercise performance</h2></div>
        {data?.training.exercises.length ? <ul className="pt-progress-exercises">{data.training.exercises.map(e => <li key={e.exercise_id}><strong>{e.name}</strong><span>{e.sessions} measured sessions</span><p>{dayLabel(e.latest.date)}: {e.latest.weight_kg} kg × {e.latest.reps} reps × {e.latest.sets} sets</p>{e.sessions > 1 && <small>First in this view ({dayLabel(e.first.date)}): {e.first.weight_kg} kg × {e.first.reps} reps × {e.first.sets} sets</small>}</li>)}</ul> : <p className="pt-progress-note">Log actual weight, reps and sets in Training to compare performances. Entries are compared within the same exercise slot; different plans aren’t merged.</p>}
      </section>
      <section className="pt-panel pt-progress-history"><div className="pt-panel-heading"><h2>Weight check-in history</h2><span className="pt-panel-caption">Selected period</span></div>
        {data?.weight.entries.length ? <div className="pt-progress-table-wrap"><table><thead><tr><th scope="col">Date</th><th scope="col">Weight</th><th scope="col">Action</th></tr></thead><tbody>{[...data.weight.entries].reverse().map(e => <tr key={e.date}><td>{parseDate(e.date).toLocaleDateString("en-GB")}</td><td>{format(e.weight_kg, 2)} kg</td><td><button disabled={saving || reviewSaving} onClick={() => { setWeighDate(e.date); setWeight(String(e.weight_kg)); setMessage(""); document.getElementById("weigh-weight")?.focus(); }}>Edit <span className="visually-hidden">weight for {e.date}</span></button></td></tr>)}</tbody></table></div> : <p className="pt-progress-note">No dated weigh-ins in this period.</p>}
      </section>
    </div>
  </main>;
}
