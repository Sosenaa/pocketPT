import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import TodayWorkout from "./TodayWorkout";
import UiIcon from "./UiIcon";
import FoodIntakeSummary from "./FoodIntakeSummary";
import MealEatenButton from "./MealEatenButton";
import { useFoodDiary, useTrainingDiary } from "../hooks/useDailyTracking";
import { weekdayDate } from "../utils/dates";
import { useDashboardData } from "../hooks/useDashboardData";
import { useWeeklyDiet } from "../hooks/useWeeklyDiet";

const weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
const goals: Record<string, string> = {
  lose_weight: "Lose weight", maintain_weight: "Maintain weight", gain_muscle: "Build muscle",
  increase_strength: "Build strength", improve_endurance: "Improve endurance",
};
const number = (value: number) => new Intl.NumberFormat("en-GB", { maximumFractionDigits: 0 }).format(value);

export default function Dashboard() {
  const data = useDashboardData();
  const { diet, planId, loading: dietLoading, error: dietError } = useWeeklyDiet();
  const today = new Date();
  const todayName = new Intl.DateTimeFormat("en-GB", { weekday: "long" }).format(today);
  const [selectedDay, setSelectedDay] = useState(todayName);
  const selectedDateKey = weekdayDate(selectedDay);
  const diary = useFoodDiary(selectedDateKey);
  const activity = useTrainingDiary(selectedDateKey);
  const [workoutOpen, setWorkoutOpen] = useState(false);
  const workoutSection = useRef<HTMLElement>(null);
  useEffect(() => {
    if (workoutOpen) workoutSection.current?.scrollIntoView({
      behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start",
    });
  }, [workoutOpen]);
  const workout = data.training?.workouts.find(entry => entry.day_name === selectedDay);
  const day = diet?.days.find(entry => entry.day_name === selectedDay);
  const hasExercises = Boolean(workout?.exercises.length);
  const isToday = selectedDay === todayName;
  const monday = new Date(today);
  monday.setDate(today.getDate() - ((today.getDay() + 6) % 7));
  const goalLabel = data.profile?.goal ? goals[data.profile.goal] ?? data.profile.goal.replaceAll("_", " ") : null;

  function selectDay(value: string) {
    setSelectedDay(value);
    setWorkoutOpen(false);
  }

  return <main className="pt-dashboard">
    <header className="pt-dashboard-heading">
      <div>
        <p className="pt-eyebrow">YOUR DAILY OVERVIEW</p>
        <h1>Welcome back{data.profile?.name ? <>, <span>{data.profile.name}</span></> : ""}.</h1>
        <p className="pt-subtitle">Stay consistent. Reach your goal.</p>
      </div>
      <div className="pt-heading-meta">
        <span className="pt-date"><UiIcon name="calendar" size={19} /><time dateTime={`${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, "0")}-${String(today.getDate()).padStart(2, "0")}`}>
          {new Intl.DateTimeFormat("en-GB", { weekday: "short", day: "numeric", month: "short" }).format(today)}
        </time></span>
        <Link to="/UserForm" className="pt-goal"><UiIcon name="target" size={21} />{goalLabel ? `Goal: ${goalLabel}` : "Set your goal"}</Link>
      </div>
    </header>

    {data.errors.length > 0 && <p className="pt-dashboard-notice" role="alert">Could not load your {data.errors.join(", ")}. Refresh the page to try again.</p>}

    <section className="pt-stat-grid" aria-label="Your overview" aria-busy={data.loading}>
      <article className="pt-stat-card">
        <UiIcon name="scale" size={26} />
        <div><h2>Current weight</h2>
          <p className="pt-stat-value">{data.profile?.weight != null ? <>{data.profile.weight.toFixed(1)}<span>kg</span></> : "—"}</p>
          <Link to="/UserForm" className="pt-stat-note">{data.loading ? "Loading details…" : data.profile?.weight != null ? "From your saved body details" : "Add your body details"}</Link>
        </div>
      </article>
      <article className="pt-stat-card">
        <UiIcon name="dumbbell" size={27} />
        <div><h2>Workouts completed</h2><p className="pt-stat-value">{data.workoutsCompleted != null ? number(data.workoutsCompleted) : "—"}<span>sessions</span></p>
          <p className="pt-stat-note">{data.loading ? "Loading training…" : "This month"}</p>
        </div>
      </article>
      <article className="pt-stat-card">
        <UiIcon name="chart" size={26} />
        <div><h2>{isToday ? "Today's logged volume" : "Daily logged volume"}</h2><p className="pt-stat-value">{activity.data && !(activity.data.day_totals.completed_exercises > 0 && activity.data.day_totals.completed_exercises === activity.data.day_totals.unmeasured_exercises) ? number(activity.data.day_totals.logged_volume_kg) : "—"}<span>kg</span></p>
          <p className="pt-stat-note">{activity.data ? `${activity.data.day_totals.completed_exercises} exercises completed · ${activity.data.day_totals.completed_sets} sets logged` : activity.error ? "Activity unavailable" : "Loading activity…"}</p>
        </div>
      </article>
    </section>

    <div className="pt-dashboard-grid">
      <section className="pt-panel pt-today-panel">
        <div className="pt-panel-heading"><h2>{isToday ? "Today's plan" : `${selectedDay}'s plan`}</h2><span className="pt-panel-caption">A little progress, every day.</span></div>
        {data.loading ? <p className="pt-empty" role="status">Loading your workout…</p> : data.training ?
          <button type="button" className="pt-plan-action" disabled={!hasExercises} onClick={() => setWorkoutOpen(open => !open)}
            aria-expanded={workoutOpen} aria-controls="pt-dashboard-workout">
            <span className="pt-action-icon"><UiIcon name={hasExercises ? "dumbbell" : "rest"} size={30} /></span>
            <span className="pt-plan-description"><strong>{hasExercises ? "Workout" : "Rest day"}</strong>
              <span>{hasExercises ? `${workout?.focus} · ${workout?.exercise_duration}` : "No exercises scheduled."}</span></span>
            {hasExercises && <span className="pt-play"><UiIcon name={workoutOpen ? "close" : "play"} size={17} /></span>}
          </button>
          : <Link to="/UserForm" className="pt-plan-action"><span className="pt-action-icon"><UiIcon name="dumbbell" size={30} /></span>
            <span className="pt-plan-description"><strong>Create a training plan</strong><span>Build a week around your goal.</span></span><UiIcon name="chevron" size={19} /></Link>}
        <Link to="/DietPlan" className="pt-plan-action">
          <span className="pt-action-icon"><UiIcon name="utensils" size={28} /></span>
          <span className="pt-plan-description"><strong>{day ? "Diet" : "Create a meal plan"}</strong>
            <span>{day ? `${number(day.totals.energy_kcal)} kcal · ${number(day.totals.protein_g)} g protein · ${day.meals.length} meals` : dietLoading ? "Loading your meals…" : "Plan meals around your daily targets."}</span></span>
          <UiIcon name="chevron" size={19} />
        </Link>
        <Link to="/Plan" className="pt-panel-link">View training plan<UiIcon name="arrow" size={17} /></Link>
      </section>

      <section className="pt-panel pt-nutrition-panel" aria-label="Daily nutrition">
        <div className="pt-panel-heading"><h2>{isToday ? "Today's nutrition" : `${selectedDay}'s nutrition`}</h2></div>
        <FoodIntakeSummary diary={diary} />
        <Link className="pt-panel-link" to={`/DietPlan?view=log&date=${selectedDateKey}`}>Log food eaten<UiIcon name="arrow" size={17} /></Link>
      </section>

      <section className="pt-panel pt-week-panel">
        <div className="pt-panel-heading"><h2>This week</h2><span className="pt-panel-caption">Training schedule</span></div>
        <div className="pt-week-days" role="group" aria-label="Choose a day to view">
          {weekdays.map((name, index) => {
            const date = new Date(monday);
            date.setDate(monday.getDate() + index);
            const planned = data.training?.workouts.find(entry => entry.day_name === name);
            return <button key={name} type="button" className={`pt-week-day${selectedDay === name ? " is-selected" : ""}`}
              aria-label={`${name}, ${date.getDate()} ${new Intl.DateTimeFormat("en-GB", { month: "long" }).format(date)}${name === todayName ? ", today" : ""}`}
              aria-pressed={selectedDay === name} disabled={Boolean(diary.busy)} onClick={() => selectDay(name)}>
              <span>{name.slice(0, 3)}</span><strong>{date.getDate()}</strong>
              <UiIcon name={!data.training ? "calendar" : planned?.exercises.length ? "dumbbell" : "rest"} size={19} />
              <span className={`pt-today-dot${name === todayName ? " is-today" : ""}`} />
            </button>;
          })}
        </div>
        <div className="pt-week-summary"><span><UiIcon name={hasExercises ? "dumbbell" : "calendar"} size={17} />{selectedDay}</span>
          <strong>{data.loading ? "Loading…" : hasExercises ? workout?.focus : data.training ? "Rest day" : "No training plan yet"}</strong>
        </div>
        <p className="pt-panel-footnote">Select a day to see its workout and planned meals.</p>
      </section>

      <section className="pt-panel pt-meals-panel">
        <div className="pt-panel-heading"><h2>{isToday ? "Today's meals" : `${selectedDay}'s meals`}</h2>
          {day && <span className="pt-count-badge">{day.meals.length} meals</span>}
        </div>
        {dietLoading ? <p className="pt-empty" role="status">Loading your meals…</p> : day ? <>
          <ul className="pt-meal-list">{day.meals.map(meal => <li key={meal.slot_id ?? meal.meal_type}>
            <span className="pt-meal-dot" /><div><span className="pt-meal-category">{(meal.slot_id ?? meal.meal_type).replaceAll("_", " ")}</span><strong>{meal.meal_name}</strong></div>
            <span className="pt-meal-calories">{number(meal.totals.energy_kcal)}<small>kcal</small></span>
            <MealEatenButton meal={meal} entry={diary.data?.entries.find(entry => entry.slot_id === (meal.slot_id ?? meal.meal_type))} disabled={Boolean(diary.busy) || diary.loading || !diary.data || dietLoading}
              onLog={() => { if (planId !== null) void diary.logMeal(planId, selectedDay, meal.slot_id ?? meal.meal_type); }} onUndo={() => { const entry = diary.data?.entries.find(item => item.slot_id === (meal.slot_id ?? meal.meal_type)); if (entry) void diary.remove(entry.id); }} />
          </li>)}</ul>
          <Link to="/DietPlan" className="pt-panel-link">View meals and ingredients<UiIcon name="arrow" size={17} /></Link>
        </> : <div className="pt-empty"><p>{dietError ? "Your meals couldn't be loaded." : "No meals planned for this day yet."}</p><Link to="/DietPlan" className="pt-panel-link">Open meal planner<UiIcon name="arrow" size={17} /></Link></div>}
      </section>
    </div>

    <section id="pt-dashboard-workout" ref={workoutSection} hidden={!workoutOpen || !hasExercises} className="pt-panel pt-workout-detail" aria-label={`${selectedDay} workout logging`}>
      {workoutOpen && hasExercises && <>
      <div className="pt-panel-heading"><span className="pt-eyebrow">{selectedDay.toUpperCase()} · WORKOUT LOG</span><button type="button" className="pt-small-action" onClick={() => setWorkoutOpen(false)}>Close<UiIcon name="close" size={16} /></button></div>
      <TodayWorkout key={`${selectedDateKey}:${workout?.id}`} workout={workout} date={selectedDateKey} onChanged={() => { activity.refresh(); data.refresh(); }} onNextWorkout={() => { setSelectedDay(weekdays[(weekdays.indexOf(selectedDay) + 1) % 7]); }} dayLabel={`${selectedDay}'s workout`} />
      </>}
    </section>
    <footer className="pt-dashboard-footer"><span>Small steps. Stronger every day.</span><Link to="/UserForm">Update your plan<UiIcon name="arrow" size={15} /></Link></footer>
  </main>;
}
