import { useEffect, useRef, useState } from "react";
import type { CSSProperties } from "react";
import { Link, useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import UiIcon from "./UiIcon";
import TrainingExerciseRow from "./TrainingExerciseRow";
import type { ExerciseLog, TrainingExercise } from "./TrainingExerciseRow";

type Workout = {
  id: number; day_name: string; focus: string; exercise_duration: string;
  exercises: TrainingExercise[];
};
type TrainingPlanData = { plan_name: string; workouts: Workout[] };
type View = "day" | "week" | "plan";
const weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];

export default function TrainingPlan() {
  const navigate = useNavigate();
  const [plan, setPlan] = useState<TrainingPlanData | null>(null);
  const [latestLogs, setLatestLogs] = useState<Record<number, ExerciseLog>>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [logsError, setLogsError] = useState("");
  const [message, setMessage] = useState("");
  const [view, setView] = useState<View>("day");
  const today = new Date();
  const todayName = weekdays[(today.getDay() + 6) % 7];
  const [selectedDay, setSelectedDay] = useState(todayName);
  const [loggedIds, setLoggedIds] = useState<Set<number>>(new Set());
  const [completedIds, setCompletedIds] = useState<Set<number>>(new Set());
  const [busy, setBusy] = useState(false);
  const mutation = useRef(false);
  const pending = useRef<AbortController | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    async function loadPlan() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/getTrainingPlan`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        if (response.status === 404) return;
        if (!response.ok) throw new Error("Could not load your training plan. Refresh the page to try again.");
        const data: TrainingPlanData = await response.json();
        if (!controller.signal.aborted) setPlan(data);
      } catch (err) {
        if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not load your training plan.");
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }
    async function loadLogs() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/getLatestLogs`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        if (!response.ok) throw new Error("Could not load your previous exercise logs.");
        const data: Record<number, ExerciseLog> = await response.json();
        if (!controller.signal.aborted) setLatestLogs(previous => ({ ...data, ...previous }));
      } catch (err) {
        if (!controller.signal.aborted) setLogsError(err instanceof Error ? err.message : "Could not load your exercise logs.");
      }
    }
    void loadPlan();
    void loadLogs();
    return () => { controller.abort(); pending.current?.abort(); };
  }, [navigate]);

  const workout = plan?.workouts.find(entry => entry.day_name === selectedDay);
  const exercises = workout?.exercises ?? [];
  const isToday = selectedDay === todayName;
  const count = exercises.filter(exercise => loggedIds.has(exercise.exercise_id)).length;
  const percent = exercises.length ? Math.round(count / exercises.length * 100) : 0;
  const complete = Boolean(workout && completedIds.has(workout.id));
  const totalSets = exercises.reduce((sum, exercise) => sum + (Number.parseInt(exercise.sets, 10) || 0), 0);
  const trainingDays = plan?.workouts.filter(entry => entry.exercises.length > 0).length ?? 0;
  const nextWorkout = Array.from({ length: 7 }, (_, index) => weekdays[(weekdays.indexOf(selectedDay) + index + 1) % 7])
    .map(name => plan?.workouts.find(entry => entry.day_name === name)).find(entry => entry && entry.exercises.length > 0);
  const selectedDate = new Date(today);
  selectedDate.setDate(today.getDate() - ((today.getDay() + 6) % 7) + weekdays.indexOf(selectedDay));

  function selectDay(name: string) {
    if (mutation.current) return;
    setSelectedDay(name);
    setMessage("");
    setView("day");
  }

  function moveDay(direction: number) {
    selectDay(weekdays[(weekdays.indexOf(selectedDay) + direction + 7) % 7]);
  }

  function onSaved(exerciseId: number, log: ExerciseLog) {
    setLatestLogs(previous => ({ ...previous, [exerciseId]: log }));
    setLoggedIds(previous => new Set(previous).add(exerciseId));
  }

  async function markComplete() {
    if (!workout || mutation.current) return;
    mutation.current = true;
    setBusy(true);
    setError("");
    setMessage("");
    const controller = new AbortController();
    pending.current = controller;
    try {
      const response = await fetch(`${API_BASE_URL}/api/workoutComplete`, {
        method: "POST", credentials: "include", signal: controller.signal,
        headers: { "Content-Type": "application/json" }, body: JSON.stringify({ workout_id: workout.id }),
      });
      if (response.status === 401) { navigate("/Login"); return; }
      const data = await response.json();
      if (!response.ok && response.status !== 409) throw new Error(data.message || "Could not complete your workout.");
      if (!controller.signal.aborted) {
        setCompletedIds(previous => new Set(previous).add(workout.id));
        setMessage(response.status === 409 ? "This workout has already been marked complete today." : "Workout marked complete. Great work!");
      }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not complete your workout.");
    } finally {
      mutation.current = false;
      if (!controller.signal.aborted) setBusy(false);
    }
  }

  async function regenerate() {
    if (mutation.current) return;
    mutation.current = true;
    setBusy(true);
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
      const refreshed = await fetch(`${API_BASE_URL}/api/getTrainingPlan`, { credentials: "include", signal: controller.signal });
      if (refreshed.status === 401) { navigate("/Login"); return; }
      if (!refreshed.ok) throw new Error("Your new plan could not be loaded. Refresh the page to try again.");
      const data: TrainingPlanData = await refreshed.json();
      if (!controller.signal.aborted) {
        setPlan(data);
        setLoggedIds(new Set());
        setCompletedIds(new Set());
        setView("day");
        setMessage("Your new training plan is ready.");
      }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not generate your plan.");
    } finally {
      mutation.current = false;
      if (!controller.signal.aborted) setBusy(false);
    }
  }

  return <main className="pt-training-page">
    <header className="pt-diet-header">
      <div className="pt-diet-title"><UiIcon name="dumbbell" size={35} /><div><h1>Training Plan</h1><p>Your personalised workout plan</p></div></div>
      <div className="pt-diet-date">
        {view === "day" && <button type="button" className="pt-date-control pt-date-arrow" aria-label="Previous day" disabled={busy} onClick={() => moveDay(-1)}><UiIcon name="chevron" size={17} className="pt-chevron-left" /></button>}
        <span className="pt-date-control"><UiIcon name="calendar" size={18} />{view === "day" ? `${isToday ? "Today, " : ""}${new Intl.DateTimeFormat("en-GB", { weekday: "short", day: "numeric", month: "short" }).format(selectedDate)}` : view === "week" ? "Your saved week" : "Your training plan"}</span>
        {view === "day" && <button type="button" className="pt-date-control pt-date-arrow" aria-label="Next day" disabled={busy} onClick={() => moveDay(1)}><UiIcon name="chevron" size={17} /></button>}
      </div>
    </header>
    <div className="pt-diet-tabs" role="group" aria-label="Training plan views">
      {(["day", "week", "plan"] as const).map(value => <button type="button" key={value} disabled={busy} aria-pressed={view === value} className={view === value ? "is-active" : ""} onClick={() => setView(value)}>{value === "day" ? isToday ? "Today" : selectedDay : value === "week" ? "Week" : "Plan"}</button>)}
    </div>
    {error && <p className="pt-training-message is-error" role="alert">{error}</p>}
    {message && <p className="pt-training-message" role="status">{message}</p>}
    {loading ? <section className="pt-panel pt-empty" role="status">Loading your training plan…</section> : !plan ? <section className="pt-panel pt-training-empty">
      <UiIcon name="dumbbell" size={48} /><h2>Your next chapter starts here.</h2><p>Create a training plan around your goals and available equipment.</p><Link className="pt-primary-button" to="/UserForm">Create training plan<UiIcon name="arrow" size={17} /></Link>
    </section> : <>
      {view === "day" && <div className="pt-training-layout">
        <div className="pt-training-main">
          <section className="pt-panel pt-workout-hero">
            <div className="pt-workout-art" aria-hidden="true"><UiIcon name={exercises.length ? "dumbbell" : "rest"} size={82} /></div>
            <div className="pt-workout-hero-info"><p>{isToday ? "Today's workout" : `${selectedDay}'s workout`}</p><h2>{workout?.focus || "Recovery day"}</h2>
              <div className="pt-workout-facts"><span><UiIcon name="clock" size={17} />{workout?.exercise_duration || "Rest & recover"}</span><span><UiIcon name="dumbbell" size={18} />{exercises.length} exercises</span></div>
            </div>
            <div className="pt-workout-hero-actions">
              {exercises.length > 0 && <button type="button" className="pt-primary-button" disabled={busy || complete} onClick={() => void markComplete()}><span aria-hidden="true">✓</span>{complete ? "Completed today" : busy ? "Saving…" : "Mark as complete"}</button>}
              <button type="button" className="pt-training-outline" disabled={busy} onClick={() => setView("week")}><UiIcon name="calendar" size={15} />View week</button>
            </div>
          </section>
          <section className="pt-panel pt-training-exercises" aria-label={`${selectedDay} exercises`}>
            <div className="pt-panel-heading"><h2>Exercises</h2><span className="pt-count-badge">{totalSets} planned sets</span></div>
            {logsError && <p className="pt-training-message is-error" role="alert">{logsError}</p>}
            {exercises.length ? <>
              <div className="pt-exercise-table-head" aria-hidden="true"><span>Exercise</span><span>Sets</span><span>Reps / time</span><span>Last weight</span><span>Log</span></div>
              <div>{exercises.map((exercise, index) => <TrainingExerciseRow key={exercise.exercise_id} exercise={exercise} index={index} latestLog={latestLogs[exercise.exercise_id]} logged={loggedIds.has(exercise.exercise_id)} disabled={busy}
                onBusy={value => { mutation.current = value; setBusy(value); }} onSaved={onSaved} />)}</div>
              <p className="pt-panel-footnote">Sets and reps are your saved prescription. Open an exercise to save a weight and rep entry or view a demo.</p>
            </> : <div className="pt-training-empty"><UiIcon name="rest" size={42} /><h3>Make room for recovery.</h3><p>No exercises are scheduled for {selectedDay}. Explore your week to see what’s next.</p><button type="button" className="pt-training-outline" disabled={busy} onClick={() => setView("week")}>View weekly schedule<UiIcon name="arrow" size={16} /></button></div>}
          </section>
        </div>
        <aside className="pt-training-aside" aria-label="Workout overview">
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2>Workout progress</h2></div>
            <div className="pt-training-progress">
              <div className="pt-energy-ring" style={{ "--pt-ring-progress": `${percent * 3.6}deg` } as CSSProperties} role="img" aria-label={`${count} of ${exercises.length} exercises logged during this visit`}><div><strong>{percent}<span>%</span></strong><span>{count} / {exercises.length} logged</span></div></div>
              <dl className="pt-session-stats"><div><dt><UiIcon name="clock" size={18} />Planned time</dt><dd>{workout?.exercise_duration || "Rest day"}</dd></div><div><dt><UiIcon name="dumbbell" size={18} />Planned sets</dt><dd>{totalSets}</dd></div><div><dt><UiIcon name="edit" size={18} />Exercises logged</dt><dd>{count}</dd></div></dl>
            </div>
            <p className="pt-panel-footnote">Progress counts exercises you log during this visit. Previous entries remain available in each exercise.</p>
          </section>
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2><UiIcon name="calendar" size={21} />Your week</h2></div>
            <div className="pt-training-week-strip" role="group" aria-label="Select workout day">{weekdays.map(name => <button type="button" key={name} disabled={busy} onClick={() => selectDay(name)} aria-pressed={selectedDay === name} aria-label={name} className={selectedDay === name ? "is-selected" : ""}><span>{name.slice(0, 1)}</span><UiIcon name={plan.workouts.find(entry => entry.day_name === name)?.exercises.length ? "dumbbell" : "rest"} size={17} /></button>)}</div>
            <p className="pt-panel-footnote">{trainingDays} training days · {7 - trainingDays} recovery days</p>
          </section>
          <section className="pt-panel">
            <div className="pt-panel-heading"><h2><UiIcon name="dumbbell" size={21} />Next workout</h2></div>
            {nextWorkout ? <button type="button" className="pt-next-workout" disabled={busy} onClick={() => selectDay(nextWorkout.day_name)}><span className="pt-next-workout-icon"><UiIcon name="dumbbell" size={30} /></span><span><strong>{nextWorkout.focus}</strong><small>{nextWorkout.day_name} · {nextWorkout.exercise_duration}</small></span><UiIcon name="chevron" size={18} /></button> : <p className="pt-panel-footnote">No upcoming workout in this plan.</p>}
          </section>
        </aside>
      </div>}
      {view === "week" && <section className="pt-panel pt-training-week"><div className="pt-panel-heading"><h2>Your weekly schedule</h2><span className="pt-panel-caption">{trainingDays} training days</span></div><div className="pt-training-week-grid">{weekdays.map(name => {
        const entry = plan.workouts.find(item => item.day_name === name);
        const active = Boolean(entry?.exercises.length);
        return <button type="button" key={name} className={`pt-training-day-card${name === todayName ? " is-today" : ""}`} onClick={() => selectDay(name)}><span className="pt-training-day-name">{name}{name === todayName && <small>Today</small>}</span><UiIcon name={active ? "dumbbell" : "rest"} size={28} /><strong>{entry?.focus || "Recovery day"}</strong><span>{active ? `${entry?.exercise_duration} · ${entry?.exercises.length} exercises` : "Rest & recover"}</span><span className="pt-training-view-day">View day<UiIcon name="arrow" size={16} /></span></button>;
      })}</div></section>}
      {view === "plan" && <section className="pt-panel pt-training-plan-settings"><p className="pt-eyebrow">YOUR SAVED PLAN</p><h2>{plan.plan_name}</h2><p>A weekly structure with {trainingDays} training days. Your exercises, sets and rep ranges are saved with this plan.</p><div className="pt-training-plan-summary"><span><UiIcon name="calendar" />7 days</span><span><UiIcon name="dumbbell" />{plan.workouts.reduce((sum, entry) => sum + entry.exercises.length, 0)} exercise slots</span></div><Link to="/UserForm" className="pt-panel-link">Update goals or training preferences<UiIcon name="arrow" size={17} /></Link><div className="pt-training-generate"><h3>Ready for a new routine?</h3><p>Generate a new plan using your saved details. It becomes your active training plan.</p><button type="button" className="pt-primary-button" disabled={busy} onClick={() => void regenerate()}><UiIcon name="refresh" size={17} />{busy ? "Building your plan…" : "Generate new plan"}</button></div></section>}
    </>}
  </main>;
}
