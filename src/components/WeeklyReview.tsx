import { useCallback, useEffect, useRef, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import { parseDate } from "../utils/dates";
import UiIcon from "./UiIcon";
import AITrainingAdjustment from "./AITrainingAdjustment";

type Answers = { hunger: string; energy: string; recovery: string; difficulty: string;
  food_logging: string; plan_following: string; technique: string; notes: string };
type Feedback = Answers & { week_end: string };
type Review = { start: string; end: string; feedback: Feedback | null; history: Feedback[]; status: string; summary: string;
  recommendations: { id: string; title: string; reason: string; next_step: string; destination: string | null }[];
  evidence: { food_logged_days: number; completed_workouts: number } };
const questions: { key: Exclude<keyof Answers, "notes">; label: string; options: [string, string][] }[] = [
  { key: "hunger", label: "How was your hunger?", options: [["low", "Low"], ["manageable", "Manageable"], ["high", "High"]] },
  { key: "energy", label: "How was your energy?", options: [["low", "Low"], ["okay", "Okay"], ["good", "Good"]] },
  { key: "recovery", label: "How well did you recover?", options: [["poor", "Poorly"], ["okay", "Okay"], ["good", "Well"]] },
  { key: "difficulty", label: "How manageable was the plan?", options: [["easy", "Easy"], ["manageable", "Manageable"], ["hard", "Hard to manage"]] },
  { key: "food_logging", label: "How complete was your food diary?", options: [["complete", "All food, every day"], ["partial", "Some food or days missing"], ["none", "I haven't logged food"]] },
  { key: "plan_following", label: "How closely did you follow your plan?", options: [["mostly", "Mostly"], ["partly", "Partly"], ["not_yet", "I haven't started yet"]] },
  { key: "technique", label: "How confident are you in your exercise technique?", options: [["confident", "Confident"], ["unsure", "I'd like help"]] },
];
const empty: Answers = { hunger: "", energy: "", recovery: "", difficulty: "", food_logging: "", plan_following: "", technique: "", notes: "" };
const labelDate = (value: string) => parseDate(value).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });

export default function WeeklyReview({ end, refreshKey, blocked, onBusyChange, onSelectDate }: {
  end: string; refreshKey: number; blocked: boolean; onBusyChange: (busy: boolean) => void; onSelectDate: (date: string) => void;
}) {
  const navigate = useNavigate();
  const [revision, setRevision] = useState(0);
  const key = `${end}:${refreshKey}:${revision}`;
  const [state, setState] = useState<{ key: string; data: Review | null; error: string }>({ key: "", data: null, error: "" });
  const [drafts, setDrafts] = useState<Record<string, Answers>>({});
  const [saving, setSaving] = useState(false);
  const [adjustmentBusy, setAdjustmentBusy] = useState(false);
  const [notice, setNotice] = useState({ end: "", error: "", message: "" });
  const pending = useRef<AbortController | null>(null);
  const data = state.key === key ? state.data : null;
  const answers = drafts[end] ?? data?.feedback ?? empty;
  const disabled = saving || blocked || adjustmentBusy;
  const adjustmentBusyChanged = useCallback((value: boolean) => { setAdjustmentBusy(value); onBusyChange(value); }, [onBusyChange]);

  useEffect(() => {
    const controller = new AbortController();
    async function load() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/progress/review?end=${end}`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || "Could not load your weekly review.");
        if (!controller.signal.aborted) setState({ key, data: result, error: "" });
      } catch (error) {
        if (!controller.signal.aborted) setState({ key, data: null, error: error instanceof Error ? error.message : "Could not load your weekly review." });
      }
    }
    void load();
    return () => controller.abort();
  }, [end, key, navigate]);
  useEffect(() => () => { pending.current?.abort(); onBusyChange(false); }, [onBusyChange]);

  async function save(event: React.FormEvent) {
    event.preventDefault();
    if (pending.current || blocked || adjustmentBusy || !data) return;
    const controller = new AbortController(); pending.current = controller;
    setSaving(true); onBusyChange(true); setNotice({ end, error: "", message: "" });
    try {
      const response = await fetch(`${API_BASE_URL}/api/progress/checkin`, { method: "PUT", credentials: "include", signal: controller.signal,
        headers: { "Content-Type": "application/json" }, body: JSON.stringify({ ...answers, week_end: end }) });
      if (response.status === 401) { navigate("/Login"); return; }
      const result = await response.json();
      if (!response.ok) throw new Error(result.error || "Could not save your weekly check-in.");
      if (!controller.signal.aborted) {
        setDrafts(previous => ({ ...previous, [end]: result }));
        setNotice({ end, error: "", message: "Weekly check-in saved. Your next steps refresh below." });
        setRevision(value => value + 1);
      }
    } catch (error) {
      if (!controller.signal.aborted) setNotice({ end, error: error instanceof Error ? error.message : "Could not save your weekly check-in.", message: "" });
    } finally {
      if (pending.current === controller) pending.current = null;
      if (!controller.signal.aborted) { setSaving(false); onBusyChange(false); }
    }
  }

  return <section className="pt-panel pt-weekly-review" aria-busy={state.key !== key}>
    <div className="pt-panel-heading"><h2>Your weekly check-in</h2><UiIcon name="calendar" /></div>
    {data ? <p className="pt-progress-note">{labelDate(data.start)} – {labelDate(data.end)} · {data.evidence.food_logged_days}/7 days with food logged · {data.evidence.completed_workouts} completed workouts</p> : state.key === key && state.error ? <p role="alert" className="pt-progress-error">{state.error} <button onClick={() => setRevision(value => value + 1)}>Try again</button></p> : <p role="status">Loading your weekly review…</p>}
    {notice.end === end && notice.message && <p className="pt-progress-success" role="status">{notice.message}</p>}
    {data && <div className="pt-weekly-layout">
      <form className="pt-weekly-form" onSubmit={event => void save(event)}>
        <h3>{data.feedback ? "Review your answers" : "How did this week feel?"}</h3>
        <p className="pt-progress-note">Answer for these seven days. Saving again updates this check-in.</p>
        {questions.map(question => <label key={question.key} htmlFor={`weekly-${question.key}`}>{question.label}
          <select id={`weekly-${question.key}`} required disabled={disabled} value={answers[question.key]} onChange={event => { const value = event.target.value; setDrafts(previous => ({ ...previous, [end]: { ...answers, [question.key]: value } })); }}>
            <option value="">Choose an answer</option>{question.options.map(([value, label]) => <option key={value} value={value}>{label}</option>)}
          </select></label>)}
        <label htmlFor="weekly-notes">Anything to remember? <span>(optional)</span><textarea id="weekly-notes" maxLength={600} rows={3} disabled={disabled} value={answers.notes} onChange={event => { const notes = event.target.value; setDrafts(previous => ({ ...previous, [end]: { ...answers, notes } })); }} /></label>
        {notice.end === end && notice.error && <p role="alert" className="pt-progress-error">{notice.error}</p>}
        <button className="pt-primary-button" disabled={disabled}>{saving ? "Saving…" : data.feedback ? "Update weekly check-in" : "Save weekly check-in"}<UiIcon name="check" size={17} /></button>
      </form>
      <div className="pt-weekly-guidance"><h3>Your next steps</h3><p className="pt-progress-note">{data.summary}</p>
        <ul>{data.recommendations.map(card => <li key={card.id} className={card.id === "recovery" ? "is-recovery" : ""}><h4>{card.title}</h4><p className="pt-progress-note">{card.reason}</p><p>{card.next_step}</p>{card.destination && <Link className="pt-panel-link" to={card.destination}>Review {card.destination.startsWith("/Plan") ? "training" : card.destination.startsWith("/UserForm") ? "plan preferences" : card.destination.includes("view=log") ? "food diary" : "meal-plan targets"}<UiIcon name="arrow" size={16} /></Link>}</li>)}</ul>
        <details className="pt-weekly-method"><summary>How we choose these suggestions</summary><p>We compare your saved goal, recorded sessions, weekly weight averages and check-in answers. Missing logs are not treated as missed meals. A target review needs four weeks with weigh-ins, confirmed complete food diaries, mostly following the plan and consistent saved targets.</p><p>These are cautious app rules, not a guarantee of progress. Suggestions do not change calories, exercise loads or past records. Recheck your answers if a suggestion doesn’t fit.</p><a href="https://www.nhs.uk/live-well/exercise/how-to-improve-strength-flexibility/" target="_blank" rel="noreferrer">NHS: building strength gradually</a></details>
      </div>
    </div>}
    {data && <AITrainingAdjustment key={end} end={end} refreshKey={`${revision}:${refreshKey}`} hasFeedback={Boolean(data.feedback)} blocked={saving || blocked} onBusyChange={adjustmentBusyChanged} />}
    {data && data.history.length > 0 && <details className="pt-weekly-history"><summary>Previous check-ins</summary><ul>{data.history.map(entry => <li key={entry.week_end}><div><strong>Week ending {labelDate(entry.week_end)}</strong><span>Hunger: {entry.hunger} · Energy: {entry.energy} · Recovery: {entry.recovery}</span>{entry.notes && <p>{entry.notes}</p>}</div><button type="button" disabled={disabled || entry.week_end === end} onClick={() => onSelectDate(entry.week_end)}>{entry.week_end === end ? "Viewing" : "View & edit"}</button></li>)}</ul></details>}
  </section>;
}
