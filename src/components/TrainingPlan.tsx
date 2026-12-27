import { useEffect, useRef, useState } from "react";
import { Link, useNavigate, useSearchParams } from "react-router-dom";
import { API_BASE_URL } from "../api";
import UiIcon from "./UiIcon";
import TrainingExerciseRow from "./TrainingExerciseRow";
import type { TrainingExercise } from "./TrainingExerciseRow";
import { useTrainingDiary } from "../hooks/useDailyTracking";
import { dateKey, parseDate, moveDate, validDateKey } from "../utils/dates";
import TrainingProgress from "./TrainingProgress";
import type { TrainingAdjustment } from "./AITrainingAdjustment";
import TrainingAuditSummary from './TrainingAuditSummary';
import type { TrainingAudit, TrainingStrategy } from './TrainingAuditSummary';

type Workout = {
  id: number; day_name: string; focus: string; exercise_duration: string;
  exercises: TrainingExercise[];
};
type TrainingPlanData = { plan_name: string; workouts: Workout[]; adjustment: TrainingAdjustment | null;
  coaching?: {week:number; assessment:string; profile_status?:string; audit?:TrainingAudit; strategy?:TrainingStrategy} };
type View = "day" | "week" | "plan";
const weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];

export default function TrainingPlan() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const [savedPlan, setPlan] = useState<TrainingPlanData | null>(null);
  const [loadedDate, setLoadedDate] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [view, setView] = useState<View>("day");
  const today = new Date();
  const todayName = weekdays[(today.getDay() + 6) % 7];
  const initialDate = searchParams.get("date");
  const [selectedDateKey, setSelectedDateKey] = useState(validDateKey(initialDate) ? initialDate : dateKey());
  const selectedDate = parseDate(selectedDateKey);
  const selectedDay = weekdays[(selectedDate.getDay() + 6) % 7];
  const plan = loadedDate === selectedDateKey ? savedPlan : null;
  const [generating, setGenerating] = useState(false);
  const mutation = useRef(false);
  const pending = useRef<AbortController | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    async function loadPlan() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/getTrainingPlan?date=${selectedDateKey}`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        if (response.status === 404) { if (!controller.signal.aborted) setPlan(null); return; }
        if (!response.ok) throw new Error("Could not load your training plan. Refresh the page to try again.");
        const data: TrainingPlanData = await response.json();
        if (!controller.signal.aborted) { setPlan(data); setError(""); }
      } catch (err) {
        if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not load your training plan.");
      } finally {
        if (!controller.signal.aborted) { setLoading(false); setLoadedDate(selectedDateKey); }
      }
    }
    void loadPlan();
    return () => { controller.abort(); pending.current?.abort(); };
  }, [navigate, selectedDateKey]);

  const workout = plan?.workouts.find(entry => entry.day_name === selectedDay);
  const tracking = useTrainingDiary(selectedDateKey, workout?.id);
  const busy = generating || Boolean(tracking.busy);
  const exercises = workout?.exercises ?? [];
  const isToday = selectedDateKey === dateKey();
  const complete = Boolean(workout && tracking.data?.completed_workout_ids.includes(workout.id));
  const totalSets = exercises.reduce((sum, exercise) => sum + (Number.parseInt(exercise.sets, 10) || 0), 0);
  const trainingDays = plan?.workouts.filter(entry => entry.exercises.length > 0).length ?? 0;
  const nextWorkout = Array.from({ length: 7 }, (_, index) => weekdays[(weekdays.indexOf(selectedDay) + index + 1) % 7])
    .map(name => plan?.workouts.find(entry => entry.day_name === name)).find(entry => entry && entry.exercises.length > 0);

  function selectDay(name: string) {
    if (mutation.current || busy) return;
    setSelectedDateKey(moveDate(selectedDateKey, weekdays.indexOf(name) - weekdays.indexOf(selectedDay)));
    setMessage("");
    setView("day");
  }

  function moveDay(direction: number) {
    if (!busy) { setSelectedDateKey(moveDate(selectedDateKey, direction)); setMessage(""); }
  }

  async function markComplete() {
    if (workout && !busy && await tracking.completeWorkout(workout.id)) setMessage(`Workout completed for ${selectedDateKey}.`);
  }

  async function regenerate() {
    if (mutation.current || tracking.busy) return;
    mutation.current = true;
    setGenerating(true);
    setError("");
    setMessage("");
    const controller = new AbortController();
    pending.current = controller;
    try {
      const response = await fetch(`${API_BASE_URL}/api/regenerateWorkout`, {
        method: "POST", credentials: "include", signal: controller.signal,
      });
      if (response.status === 401) { navigate("/Login"); return; }
      if (!response.ok) throw new Error("Could not generate a new training plan. Please try again.");
      const refreshed = await fetch(`${API_BASE_URL}/api/getTrainingPlan?date=${selectedDateKey}`, { credentials: "include", signal: controller.signal });
      if (refreshed.status === 401) { navigate("/Login"); return; }
      if (!refreshed.ok) throw new Error("Your new plan could not be loaded. Refresh the page to try again.");
      const data: TrainingPlanData = await refreshed.json();
      if (!controller.signal.aborted) {
        setPlan(data); setLoadedDate(selectedDateKey);
        setView("day");
        setMessage("Your new training plan is ready.");
      }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not generate your plan.");
    } finally {
      mutation.current = false;
      if (!controller.signal.aborted) setGenerating(false);
    }
  }

  return <main className="pt-training-page">
    <header className="pt-diet-header">
      <div className="pt-diet-title"><UiIcon name="dumbbell" size={35} /><div><h1>Training Plan</h1><p>Your personalised workout plan</p></div></div>
      <div className="pt-diet-date">
        {view === "day" && <button type="button" className="pt-date-control pt-date-arrow" aria-label="Previous day" disabled={busy} onClick={() => moveDay(-1)}><UiIcon name="chevron" size={17} className="pt-chevron-left" /></button>}
        {view === "day" ? <label className="pt-date-control"><UiIcon name="calendar" size={18} /><span className="visually-hidden">Training date</span><input className="pt-tracking-date" type="date" value={selectedDateKey} disabled={busy} onChange={event => { if (validDateKey(event.target.value)) setSelectedDateKey(event.target.value); }} /></label> : <span className="pt-date-control">{view === "week" ? "Your saved week" : "Your training plan"}</span>}
        {view === "day" && <button type="button" className="pt-date-control pt-date-arrow" aria-label="Next day" disabled={busy} onClick={() => moveDay(1)}><UiIcon name="chevron" size={17} /></button>}
      </div>
    </header>
    <div className="pt-diet-tabs" role="group" aria-label="Training plan views">
      <Link to="/TrainingCoach" className="pt-training-outline">Review my programme</Link>
      {(["day", "week", "plan"] as const).map(value => <button type="button" key={value} disabled={busy} aria-pressed={view === value} className={view === value ? "is-active" : ""} onClick={() => setView(value)}>{value === "day" ? isToday ? "Today" : selectedDay : value === "week" ? "Week" : "Plan"}</button>)}
    </div>
    {error && <p className="pt-training-message is-error" role="alert">{error}</p>}
    {savedPlan?.coaching?.profile_status === 'changed' && <p role="status">Your training preferences changed. <Link to="/TrainingCoach">Review your programme</Link> to match your current goal and availability.</p>}
    {savedPlan?.coaching && <details className="pt-panel" style={{marginBottom:16}}><summary>About this block · week {savedPlan.coaching.week}</summary><p>{savedPlan.coaching.assessment}</p><TrainingAuditSummary audit={savedPlan.coaching.audit} strategy={savedPlan.coaching.strategy} week={savedPlan.coaching.week} /></details>}
    {message && <p className="pt-training-message" role="status">{message}</p>}
    {loading || loadedDate !== selectedDateKey ? <section className="pt-panel pt-empty" role="status">Loading your training plan…</section> : !plan ? <section className="pt-panel pt-training-empty">
      <UiIcon name="dumbbell" size={48} /><h2>Your next chapter starts here.</h2><p>Create a training plan around your goals and available equipment.</p><Link className="pt-primary-button" to="/UserForm">Create training plan<UiIcon name="arrow" size={17} /></Link>
    </section> : <>
      {plan.adjustment && <section className="pt-panel pt-applied-adjustment"><h2>{plan.adjustment.proposal.title}</h2><p>{plan.adjustment.start_date} – {plan.adjustment.end_date}{plan.adjustment.status === "stopped" ? ` · Ended after ${plan.adjustment.stopped_on}` : selectedDateKey > plan.adjustment.end_date ? " · Period ended — review before progressing" : " · Applied to the listed sessions"}</p><p>{plan.adjustment.proposal.follow_up}</p><Link to="/Progress">Review your progress<UiIcon name="arrow" size={16} /></Link></section>}
      {view === "day" && <div className="pt-training-layout">
        <div className="pt-training-main">
          <section className="pt-panel pt-workout-hero">
            <div className="pt-workout-art" aria-hidden="true"><UiIcon name={exercises.length ? "dumbbell" : "rest"} size={82} /></div>
            <div className="pt-workout-hero-info"><p>{isToday ? "Today's workout" : `${selectedDay}'s workout`}</p><h2>{workout?.focus || "Recovery day"}</h2>
              <div className="pt-workout-facts"><span><UiIcon name="clock" size={17} />{exercises.length && workout?.exercise_duration ? "Est. " + workout.exercise_duration : "Rest & recover"}</span><span><UiIcon name="dumbbell" size={18} />{exercises.length} exercises</span></div>
            </div>
            <div className="pt-workout-hero-actions">
              {exercises.length > 0 && !exercises.some(e => e.prescription) && <button type="button" className="pt-primary-button" disabled={busy || complete || tracking.loading || !tracking.data} onClick={() => void markComplete()}><span aria-hidden="true">✓</span>{complete ? "Completed" : busy ? "Saving…" : "Mark as complete"}</button>}
              <button type="button" className="pt-training-outline" disabled={busy} onClick={() => setView("week")}><UiIcon name="calendar" size={15} />View week</button>
            </div>
          </section>
          <section className="pt-panel pt-training-exercises" aria-label={`${selectedDay} exercises`}>
            <div className="pt-panel-heading"><h2>Exercises</h2><span className="pt-count-badge">{totalSets} planned sets</span></div>
            {exercises.length ? <>
              <div className="pt-exercise-table-head" aria-hidden="true"><span>Exercise</span><span>Sets</span><span>Reps / time</span><span>Last weight</span><span>Done</span></div>
              <div>{exercises.map((exercise, index) => {
                const completed = Boolean(tracking.data?.completions.some(entry => entry.exercise_id === exercise.exercise_id && entry.is_complete !== false));
                return <TrainingExerciseRow key={`${selectedDateKey}:${exercise.exercise_id}`} exercise={exercise} index={index} latestLog={tracking.data?.latest_logs[exercise.exercise_id]} completed={completed} disabled={busy || tracking.loading || !tracking.data}
                  saved={tracking.data?.completions.find(e => e.exercise_id === exercise.exercise_id)}
                  onSave={performance => tracking.completeExercise(exercise.exercise_id, performance)} onToggle={() => void (completed ? tracking.undoExercise(exercise.exercise_id) : tracking.completeExercise(exercise.exercise_id))} />;
              })}</div>
              <p className="pt-panel-footnote">Tick Done to mark an exercise complete. Open it to record actual sets, reps and added weight for your daily volume.</p>
            </> : <div className="pt-training-empty"><UiIcon name="rest" size={42} /><h3>Make room for recovery.</h3><p>No exercises are scheduled for {selectedDay}. Explore your week to see what’s next.</p><button type="button" className="pt-training-outline" disabled={busy} onClick={() => setView("week")}>View weekly schedule<UiIcon name="arrow" size={16} /></button></div>}
          </section>
        </div>
        <aside className="pt-training-aside" aria-label="Workout overview">
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2>Workout progress</h2></div>
            <TrainingProgress diary={tracking} exerciseCount={exercises.length} />
          </section>
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2><UiIcon name="calendar" size={21} />Your week</h2></div>
            <div className="pt-training-week-strip" role="group" aria-label="Select workout day">{weekdays.map(name => <button type="button" key={name} disabled={busy} onClick={() => selectDay(name)} aria-pressed={selectedDay === name} aria-label={name} className={selectedDay === name ? "is-selected" : ""}><span>{name.slice(0, 1)}</span><UiIcon name={plan.workouts.find(entry => entry.day_name === name)?.exercises.length ? "dumbbell" : "rest"} size={17} /></button>)}</div>
            <p className="pt-panel-footnote">{trainingDays} training days · {7 - trainingDays} recovery days</p>
          </section>
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2><UiIcon name="dumbbell" size={21} />Next workout</h2></div>
            {nextWorkout ? <button type="button" className="pt-next-workout" disabled={busy} onClick={() => moveDay((weekdays.indexOf(nextWorkout.day_name) - weekdays.indexOf(selectedDay) + 7) % 7 || 7)}><span className="pt-next-workout-icon"><UiIcon name="dumbbell" size={30} /></span><span><strong>{nextWorkout.focus}</strong><small>{nextWorkout.day_name} · Est. {nextWorkout.exercise_duration}</small></span><UiIcon name="chevron" size={18} /></button> : <p className="pt-panel-footnote">No upcoming workout in this plan.</p>}
          </section>
        </aside>
      </div>}
      {view === "week" && <section className="pt-panel pt-training-week"><div className="pt-panel-heading"><h2>Your weekly schedule</h2><span className="pt-panel-caption">{trainingDays} training days</span></div><div className="pt-training-week-grid">{weekdays.map(name => {
        const entry = plan.workouts.find(item => item.day_name === name);
        const active = Boolean(entry?.exercises.length);
        return <button type="button" key={name} className={`pt-training-day-card${name === todayName ? " is-today" : ""}`} onClick={() => selectDay(name)}><span className="pt-training-day-name">{name}{name === todayName && <small>Today</small>}</span><UiIcon name={active ? "dumbbell" : "rest"} size={28} /><strong>{entry?.focus || "Recovery day"}</strong><span>{active ? `Est. ${entry?.exercise_duration} · ${entry?.exercises.length} exercises` : "Rest & recover"}</span><span className="pt-training-view-day">View day<UiIcon name="arrow" size={16} /></span></button>;
      })}</div></section>}
      {view === "plan" && <section className="pt-panel pt-training-plan-settings"><p className="pt-eyebrow">YOUR SAVED PLAN</p><h2>{plan.plan_name}</h2><p>A weekly structure with {trainingDays} training days. Your exercises, sets and rep ranges are saved with this plan.</p><div className="pt-training-plan-summary"><span><UiIcon name="calendar" />7 days</span><span><UiIcon name="dumbbell" />{plan.workouts.reduce((sum, entry) => sum + entry.exercises.length, 0)} exercise slots</span></div><Link to="/UserForm" className="pt-panel-link">Update goals or training preferences<UiIcon name="arrow" size={17} /></Link><div className="pt-training-generate"><h3>Ready for a new routine?</h3><p>Generate a new plan using your saved details. It becomes your active training plan.</p><button type="button" className="pt-primary-button" disabled={busy} onClick={() => void regenerate()}><UiIcon name="refresh" size={17} />{busy ? "Building your plan…" : "Generate new plan"}</button></div></section>}
    </>}
  </main>;
}
