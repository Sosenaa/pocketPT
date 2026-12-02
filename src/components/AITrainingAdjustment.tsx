import { useEffect, useRef, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import { dateKey, parseDate } from "../utils/dates";
import UiIcon from "./UiIcon";

export type TrainingAdjustment = { id: number; plan_id: number; review_end: string; start_date: string; end_date: string;
  status: "proposed" | "applied" | "stopped"; stopped_on: string | null; created_at: string;
  proposal: { decision: "adjust" | "keep" | "needs_information"; title: string; reason: string; follow_up: string; questions: string[];
    changes: { exercise_id: number; workout_id: number; date: string; name: string; reason: string;
      before: { sets: string; reps: string; weight_kg: number | null }; after: { sets: string; reps: string; weight_kg: number | null } }[] } };
const dayLabel = (day: string) => parseDate(day).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });

export default function AITrainingAdjustment({ end, refreshKey, hasFeedback, blocked, onBusyChange }: {
  end: string; refreshKey: string; hasFeedback: boolean; blocked: boolean; onBusyChange: (value: boolean) => void;
}) {
  const navigate = useNavigate();
  const [revision, setRevision] = useState(0);
  const key = `${end}:${refreshKey}:${revision}`;
  const [state, setState] = useState<{ key: string; items: TrainingAdjustment[]; error: string }>({ key: "", items: [], error: "" });
  const [action, setAction] = useState("");
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [clarification, setClarification] = useState("");
  const [staleId, setStaleId] = useState<number | null>(null);
  const pending = useRef<AbortController | null>(null);
  const items = state.key === key ? state.items : [];
  const latest = items.find(item => item.status === "applied" && item.end_date >= dateKey()) ?? items[0];
  const loading = state.key !== key;
  const busy = Boolean(action) || blocked;
  useEffect(() => {
    const controller = new AbortController();
    async function load() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/trainingAdjustments?end=${end}`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        if (!response.headers.get("content-type")?.includes("application/json")) throw new Error("Workout adjustments are unavailable right now. Please try again.");
        const data = await response.json();
        if (!response.ok) throw new Error(data.error || "Could not load workout adjustments.");
        if (!controller.signal.aborted) setState({ key, items: data.proposals, error: "" });
      } catch (err) {
        if (!controller.signal.aborted) setState({ key, items: [], error: err instanceof Error ? err.message : "Could not load workout adjustments." });
      }
    }
    void load();
    return () => controller.abort();
  }, [end, key, navigate]);
  useEffect(() => () => { pending.current?.abort(); onBusyChange(false); }, [onBusyChange]);

  async function change(kind: "generate" | "apply" | "stop") {
    if (pending.current || blocked) return;
    const controller = new AbortController(); pending.current = controller;
    setAction(kind); onBusyChange(true); setError(""); setNotice("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/trainingAdjustments${kind === "generate" ? "" : `/${latest.id}/${kind}`}`, {
        method: "POST", credentials: "include", signal: controller.signal,
        headers: { "Content-Type": "application/json" }, body: JSON.stringify(kind === "generate" ? { review_end: end, clarification, clarification_for: latest?.proposal.decision === "needs_information" ? latest.id : null } : {}),
      });
      if (response.status === 401) { navigate("/Login"); return; }
      if (!response.headers.get("content-type")?.includes("application/json")) throw new Error("Workout adjustments are unavailable right now. Your plan has not changed.");
      const data: TrainingAdjustment & { error?: string } = await response.json();
      if (!response.ok) { if (kind === "apply" && response.status === 409) setStaleId(latest.id); throw new Error(data.error || "Could not save the workout adjustment."); }
      if (!controller.signal.aborted) {
        setState(previous => ({ key, error: "", items: [data, ...previous.items.filter(item => item.id !== data.id)] }));
        setNotice(kind === "apply" ? "Adjustment applied to the listed upcoming sessions. Completed records are unchanged." : kind === "stop" ? "Adjustment ended after today. Future sessions use your base plan." : "Your proposal is ready to review. Your plan has not changed.");
      }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not save the workout adjustment.");
    } finally {
      if (pending.current === controller) pending.current = null;
      if (!controller.signal.aborted) { setAction(""); onBusyChange(false); }
    }
  }

  return <section className="pt-ai-adjustment" aria-label="AI workout adjustment">
    <div className="pt-panel-heading"><h3>A workout adjustment you can apply</h3><UiIcon name="dumbbell" /></div>
    <p className="pt-progress-note">Request an AI proposal using your saved plan, training records, body details and check-in answers. Relevant information is sent to OpenAI. You review the exact edits before applying them.</p>
    {!hasFeedback && <p className="pt-progress-note">Save the weekly check-in first.</p>}
    {loading && <p role="status">Loading previous proposals…</p>}
    {state.key === key && state.error && <p className="pt-progress-error" role="alert">{state.error} <button disabled={busy} onClick={() => setRevision(value => value + 1)}>Try again</button></p>}
    {error && <p className="pt-progress-error" role="alert">{error}</p>}
    {notice && <p className="pt-progress-success" role="status">{notice}</p>}
    {action === "generate" && <p role="status">Preparing your proposal…</p>}
    {latest && <article className="pt-ai-proposal"><div className="pt-panel-heading"><h4>{latest.proposal.title}</h4><span className="pt-ai-status">{latest.status === "applied" ? latest.end_date < dateKey() ? "Review due" : "Applied" : latest.status === "stopped" ? "Ended" : "Proposal"}</span></div>
      <p>{latest.proposal.reason}</p><p className="pt-progress-note">{dayLabel(latest.start_date)} – {dayLabel(latest.end_date)}</p>
      {latest.proposal.questions.length > 0 && <ol className="pt-ai-questions">{latest.proposal.questions.map(question => <li key={question}>{question}</li>)}</ol>}
      {latest.proposal.changes.length > 0 && <div className="pt-progress-table-wrap"><table><thead><tr><th scope="col">Upcoming exercise</th><th scope="col">Current prescription</th><th scope="col">Proposed prescription</th></tr></thead><tbody>{latest.proposal.changes.map(change => <tr key={change.exercise_id}><th scope="row">{change.name}<small>{dayLabel(change.date)}</small></th><td>{change.before.sets} sets · {change.before.reps} reps<small>{change.before.weight_kg == null ? "No recorded added weight" : `Last recorded: ${change.before.weight_kg} kg`}</small></td><td>{change.after.sets} sets · {change.after.reps} reps<small>{change.after.weight_kg == null ? "No new load target" : `Added-weight target: ${change.after.weight_kg} kg`}</small><small>{change.reason}</small></td></tr>)}</tbody></table></div>}
      <p className="pt-ai-followup"><strong>Follow-up:</strong> {latest.proposal.follow_up}</p>
      {latest.status === "proposed" && latest.proposal.decision === "adjust" && <button type="button" className="pt-primary-button" disabled={busy || staleId === latest.id || latest.start_date <= dateKey()} onClick={() => void change("apply")}><UiIcon name="check" size={17} />{action === "apply" ? "Applying…" : "Apply adjustment"}</button>}
      {latest.status === "proposed" && latest.start_date <= dateKey() && <p className="pt-progress-note">This proposal's start date has passed. Request a fresh proposal.</p>}
      {latest.status === "applied" && <div className="pt-ai-actions"><Link className="pt-primary-button" to={`/Plan?date=${latest.proposal.changes[0]?.date ?? latest.start_date}`}>View adjusted workout<UiIcon name="arrow" size={17} /></Link>{latest.end_date >= dateKey() && <button type="button" disabled={busy} onClick={() => void change("stop")}>{action === "stop" ? "Ending…" : "End adjustment after today"}</button>}</div>}
    </article>}
    {(latest?.status !== "applied" || latest.end_date < dateKey()) && <><label className="pt-ai-clarification" htmlFor="adjustment-answers">{latest?.proposal.decision === "needs_information" ? "Your answers" : "Additional context (optional)"}<textarea id="adjustment-answers" maxLength={600} rows={3} value={clarification} disabled={busy} onChange={event => setClarification(event.target.value)} /></label>
      <button type="button" className="pt-primary-button" disabled={busy || loading || Boolean(state.error) || !hasFeedback || (latest?.proposal.decision === "needs_information" && !clarification.trim())} onClick={() => void change("generate")}><UiIcon name="refresh" size={17} />{action === "generate" ? "Preparing proposal…" : latest ? "Request a fresh AI proposal" : "Create AI workout proposal"}</button></>}
    {items.length > 1 && <details className="pt-weekly-history"><summary>Saved adjustment history</summary><ul>{items.map(item => <li key={item.id}><div><strong>{item.proposal.title}</strong><span>{dayLabel(item.start_date)} – {dayLabel(item.end_date)} · {item.status}</span><p>{item.proposal.reason}</p></div></li>)}</ul></details>}
  </section>;
}
