import { useEffect, useRef, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import NutritionTargetFields from "./NutritionTargetFields";
import MealCountField from "./MealCountField";
import UiIcon from "./UiIcon";
import type { UiIconName } from "./UiIcon";
import type { Nutrition } from "../types/diet";
import "../styles/user-form.css";

const goals = [
  ["lose_weight", "Lose weight"], ["maintain_weight", "Maintain weight"],
  ["gain_muscle", "Gain muscle"], ["increase_strength", "Increase strength"],
  ["improve_endurance", "Improve endurance"],
] as const;
const activities = [
  ["low_activity", "Low activity", "Mostly sitting, little regular exercise"],
  ["medium_activity", "Moderately active", "Regular exercise and some daily movement"],
  ["high_activity", "Highly active", "Frequent training or a physically active day"],
] as const;
const environments = [
  ["full_gym", "Full gym"], ["basic_gym", "Basic gym"], ["home_gym", "Home gym"],
  ["home_bodyweight", "Home bodyweight"], ["mixed", "Mixed"],
] as const;
const planChoices: { value: string; title: string; description: string; icon: UiIconName; button: string }[] = [
  { value: "generateFullPlan", title: "Training & diet", description: "Workouts and a weekly meal plan", icon: "calendar", button: "Create my full plan" },
  { value: "generateTrainingPlan", title: "Training only", description: "Workouts for your goals and equipment", icon: "dumbbell", button: "Create training plan" },
  { value: "generatedDietPlan", title: "Diet only", description: "A week of meals with tailored portions", icon: "utensils", button: "Create diet plan" },
];

export default function UserForm() {
  const navigate = useNavigate();
  const [age, setAge] = useState("");
  const [weight, setWeight] = useState("");
  const [height, setHeight] = useState("");
  const [gender, setGender] = useState("");
  const [goal, setGoal] = useState("");
  const [activity, setActivity] = useState("");
  const [trainingEnvironment, setTrainingEnvironment] = useState("");
  const [loading, setLoading] = useState(false);
  const [initialLoading, setInitialLoading] = useState(true);
  const [hasProfile, setHasProfile] = useState(false);
  const [generateOnSave, setGenerateOnSave] = useState(true);
  const [error, setError] = useState("");
  const [action, setAction] = useState("generateFullPlan");
  const [targets, setTargets] = useState<Nutrition>({ energy_kcal: 0, protein_g: 0, carbohydrates_g: 0, fat_g: 0 });
  const [useManualTargets, setUseManualTargets] = useState(false);
  const [mealsPerDay, setMealsPerDay] = useState(3);
  const inFlight = useRef<AbortController | null>(null);
  const includesDiet = action !== "generateTrainingPlan";
  const selectedPlan = planChoices.find(choice => choice.value === action)!;

  useEffect(() => {
    const controller = new AbortController();
    async function loadProfile() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/userDetails`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        if (!response.ok) throw new Error("Could not load your saved details. Please refresh and try again.");
        const data = await response.json();
        if (controller.signal.aborted) return;
        if (data.profile) {
          const profile = data.profile;
          setAge(String(profile.age)); setWeight(String(profile.weight)); setHeight(String(profile.height));
          setGender(profile.gender); setGoal(profile.goal); setActivity(profile.activity);
          setTrainingEnvironment(profile.trainingEnvironment); setHasProfile(true); setGenerateOnSave(false);
        }
        if (data.diet_settings) {
          setMealsPerDay(data.diet_settings.meals_per_day);
          setUseManualTargets(data.diet_settings.target_mode === "manual");
          if (data.diet_settings.targets) setTargets(data.diet_settings.targets);
        }
        setInitialLoading(false);
      } catch (err) {
        if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not load your details.");
      }
    }
    void loadProfile();
    return () => { controller.abort(); inFlight.current?.abort(); };
  }, [navigate]);

  async function submitUserDetails(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (inFlight.current) return;
    const controller = new AbortController();
    inFlight.current = controller;
    setLoading(true); setError("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/userDetails`, {
        credentials: "include", method: "POST", signal: controller.signal,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ age, weight, height, gender, goal, trainingEnvironment, activity }),
      });
      if (response.status === 401) { navigate("/Login"); return; }
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || data.message || "Could not save your details.");
      if (!generateOnSave) { navigate("/Dashboard"); return; }
      if (action === "generateTrainingPlan") { navigate("/TrainingCoach"); return; }
      const actionResponse = await fetch(`${API_BASE_URL}/api/weeklyDietPlan`, {
        credentials: "include", method: "POST", signal: controller.signal,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ meals_per_day: mealsPerDay,
          ...(useManualTargets ? { target_mode: "manual", targets } : { target_mode: "automatic" }) }),
      });
      if (actionResponse.status === 401) { navigate("/Login"); return; }
      const actionData = await actionResponse.json();
      if (!actionResponse.ok) throw new Error(actionData.error || "Could not generate your plan. Please try again.");
      if (!controller.signal.aborted) navigate(action === "generatedDietPlan" ? "/DietPlan" : "/TrainingCoach");
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Something went wrong while creating your plan.");
    } finally {
      if (inFlight.current === controller) inFlight.current = null;
      if (!controller.signal.aborted) setLoading(false);
    }
  }

  return <main className="pt-user-page">
    <header className="pt-user-header">
      <div className="pt-user-title"><span className="pt-user-title-icon"><UiIcon name="settings" size={27} /></span><div>
        <p className="pt-eyebrow">YOUR PLAN, YOUR PACE</p><h1>{hasProfile ? "Your details & plans" : "Build your plan"}</h1>
        <p className="pt-user-subtitle">A few details to make your training and nutrition fit you.</p>
      </div></div>
      <span className="pt-user-header-tag"><UiIcon name="user" size={16} /> Personal details</span>
    </header>

    <form onSubmit={event => void submitUserDetails(event)} aria-busy={loading}>
      {initialLoading && <p role="status">{error || "Loading your saved details…"}</p>}
      <fieldset disabled={loading || initialLoading} className="pt-user-controls"><legend className="visually-hidden">Personal details and plan preferences</legend>
        <div className="pt-user-layout"><div className="pt-user-sections">
          <section className="pt-panel pt-user-section" aria-labelledby="body-heading">
            <header className="pt-user-section-heading"><span>01</span><div><h2 id="body-heading">Your starting point</h2><p>The basics we use to personalise your plan.</p></div><UiIcon name="scale" size={22} /></header>
            <div className="pt-user-fields">
              <label htmlFor="age">Age<div className="pt-user-unit-input"><input id="age" type="number" min="18" max="120" step="1" required value={age} onChange={event => setAge(event.target.value)} placeholder="e.g. 28" inputMode="numeric" /><span>years</span></div></label>
              <label htmlFor="gender">Sex for calorie calculation<select id="gender" required value={gender} onChange={event => setGender(event.target.value)}><option value="">Select an option</option><option value="male">Male</option><option value="female">Female</option></select></label>
              <label htmlFor="weight">Current weight<div className="pt-user-unit-input"><input id="weight" type="number" min="20" max="400" step="any" required value={weight} onChange={event => setWeight(event.target.value)} placeholder="e.g. 80" inputMode="decimal" /><span>kg</span></div></label>
              <label htmlFor="height">Height<div className="pt-user-unit-input"><input id="height" type="number" min="100" max="250" step="any" required value={height} onChange={event => setHeight(event.target.value)} placeholder="e.g. 178" inputMode="decimal" /><span>cm</span></div></label>
            </div>
          </section>

          <section className="pt-panel pt-user-section" aria-labelledby="goals-heading">
            <header className="pt-user-section-heading"><span>02</span><div><h2 id="goals-heading">Goals & lifestyle</h2><p>Tell us what you’re working towards.</p></div><UiIcon name="target" size={23} /></header>
            <div className="pt-user-fields">
              <label htmlFor="goal">Nutrition goal<select id="goal" required value={goal} onChange={event => setGoal(event.target.value)}><option value="">Choose your goal</option>{goals.map(([value, label]) => <option key={value} value={value}>{label}</option>)}</select></label>
              <label htmlFor="activity">Activity level<select id="activity" required value={activity} aria-describedby="activity-help" onChange={event => setActivity(event.target.value)}><option value="">Choose your activity level</option>{activities.map(([value, label]) => <option key={value} value={value}>{label}</option>)}</select></label>
            </div>
            {hasProfile && <Link to="/TrainingCoach">Edit your training goal</Link>}
            <p id="activity-help" className="pt-user-help">{activities.find(([value]) => value === activity)?.[2] || "Consider your usual movement and exercise across the week."}</p>
            <div className="pt-user-training-field"><label htmlFor="training-environment"><UiIcon name="dumbbell" size={17} /> Where do you train?<select id="training-environment" required value={trainingEnvironment} onChange={event => setTrainingEnvironment(event.target.value)}><option value="">Choose your training environment</option>{environments.map(([value, label]) => <option key={value} value={value}>{label}</option>)}</select></label></div>
          </section>

          <section className={`pt-panel pt-user-section${includesDiet ? "" : " is-muted"}`} aria-labelledby="nutrition-heading">
            <header className="pt-user-section-heading"><span>03</span><div><h2 id="nutrition-heading">Nutrition preferences</h2><p>{includesDiet ? "A daily rhythm that works for you." : "Included when you choose a plan with diet."}</p></div><UiIcon name="utensils" size={22} /></header>
            {!generateOnSave ? <p className="pt-user-help">Nutrition preferences are saved with a new plan. To update your existing targets and portions, use <a href="/DietPlan?view=settings">Diet → Plan settings</a>.</p> : includesDiet ? <>
              <div className="pt-user-meal-count"><MealCountField value={mealsPerDay} onChange={setMealsPerDay} disabled={loading} /></div>
              <label className="pt-user-target-toggle"><input type="checkbox" checked={useManualTargets} onChange={event => setUseManualTargets(event.target.checked)} /><span><strong>Use my own calorie & macro targets</strong><small>{useManualTargets ? "Enter your daily targets below." : "Otherwise, we’ll estimate them from your details and goal."}</small></span></label>
              {useManualTargets && <div className="pt-user-manual-targets"><NutritionTargetFields values={targets} onChange={setTargets} disabled={loading} /></div>}
              <details className="pt-user-notes"><summary>About your nutrition plan</summary><p>Calculated targets are starting estimates for adults, not medical prescriptions. They are not intended for pregnancy or breastfeeding.</p><p>Your preview week includes your chosen meals and snacks. Meals vary where suitable choices are available; some repetition is expected. Dietary restrictions and allergens are not supported yet.</p></details>
            </> : <p className="pt-user-help">Your training plan will use the body details, goal and equipment selected above.</p>}
          </section>
        </div>

        <aside className="pt-user-aside" aria-label="Plan selection and summary">
          <section className="pt-panel pt-user-plan-panel">
            {hasProfile && <label className="pt-user-target-toggle"><input type="checkbox" checked={generateOnSave} onChange={event => setGenerateOnSave(event.target.checked)} /><span><strong>Create a new plan when saving</strong><small>Leave this off to update your details. Review nutrition changes in Diet → Plan settings.</small></span></label>}
            <p className="pt-eyebrow">LET’S MAKE IT YOURS</p><h2>What’s your plan?</h2><p className="pt-user-help">{generateOnSave ? "Choose what you’d like to create." : "Your current plans and nutrition preferences stay saved."}</p>
            <fieldset disabled={!generateOnSave} className="pt-user-plan-choices"><legend className="visually-hidden">Choose a plan type</legend>{planChoices.map(choice => <label key={choice.value} className={`pt-user-plan-choice${action === choice.value ? " is-selected" : ""}`}>
              <input type="radio" name="plan-type" value={choice.value} checked={action === choice.value} onChange={() => setAction(choice.value)} />
              <span className="pt-user-plan-icon"><UiIcon name={choice.icon} size={22} /></span><span className="pt-user-choice-copy"><strong>{choice.title}</strong><small>{choice.description}</small></span><span className="pt-user-radio" aria-hidden="true">{action === choice.value && <UiIcon name="check" size={12} />}</span>
            </label>)}</fieldset>
            <div className="pt-user-plan-summary"><h3>Your preferences</h3><dl>
              <div><dt>Goal</dt><dd>{goals.find(([value]) => value === goal)?.[1] || "Not selected"}</dd></div>
              <div><dt>Training</dt><dd>{environments.find(([value]) => value === trainingEnvironment)?.[1] || "Not selected"}</dd></div>
              {includesDiet && <><div><dt>Meals & snacks</dt><dd>{mealsPerDay} per day</dd></div><div><dt>Nutrition targets</dt><dd>{useManualTargets ? "Your own targets" : "Calculated for you"}</dd></div></>}
            </dl></div>
            {error && <div className="pt-user-error" role="alert"><strong>Something needs attention.</strong><p>{error}</p></div>}
            <button type="submit" className="pt-user-create-button" disabled={loading}>{loading ? <><span className="pt-user-spinner" aria-hidden="true" />{generateOnSave ? "Creating your plan…" : "Saving details…"}</> : <>{generateOnSave ? selectedPlan.button : "Save my details"}<UiIcon name="arrow" size={18} /></>}</button>
            <p className="pt-user-submit-help" role="status">{loading ? "Keep this page open while we save your changes." : generateOnSave ? "Your details are saved before your plan is created." : "New weight and activity details update your estimate. Apply target changes after reviewing them in Diet."}</p>
          </section>
          <div className="pt-user-aside-note"><UiIcon name="target" size={18} /><p>A starting point for your next step.<span>Build consistency, then adjust as you go.</span></p></div>
        </aside></div>
      </fieldset>
    </form>
  </main>;
}
