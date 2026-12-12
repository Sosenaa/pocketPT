import { useEffect, useRef, useState } from "react";
import type { ExerciseCompletion, ExercisePerformance, LatestExerciseLog } from "../types/tracking";
import CoachedExerciseRow from './CoachedExerciseRow';
import UiIcon from "./UiIcon";

export type TrainingExercise = { exercise_id: number; name: string; sets: string; reps: string; target_weight_kg?: number | null;
  prescription?: { kind: string; instructions: string; optional?: boolean; alpha_policy?: string; measurement_unit?: string; targets: { reps_min: number | null; reps_max: number | null; load_kg: number | null; seconds: number | null; distance_m: number | null; rest_seconds: number; effort: string; rir?: number | null; set_type?: string }[] };
  adjustment?: { id: number; reason: string; before: { sets: string; reps: string; weight_kg: number | null } } };
export type ExerciseLog = LatestExerciseLog;
type Props = {
  saved?: ExerciseCompletion;
  exercise: TrainingExercise; index: number; latestLog?: ExerciseLog; completed: boolean; disabled: boolean;
  onSave: (performance: ExercisePerformance) => Promise<boolean>; onToggle: () => void;
};

export default function TrainingExerciseRow(props: Props) {
  if (props.exercise.prescription) return <CoachedExerciseRow {...props} />;
  return <LegacyExerciseRow {...props} />;
}
function LegacyExerciseRow({ exercise, index, latestLog, completed, disabled, onSave, onToggle }: Props) {
  const [open, setOpen] = useState(false);
  const [weight, setWeight] = useState("");
  const [reps, setReps] = useState("");
  const [sets, setSets] = useState(String(Number.parseInt(exercise.sets, 10) || 1));
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [video, setVideo] = useState("");
  const [videoLoading, setVideoLoading] = useState(false);
  const [videoError, setVideoError] = useState("");
  const videoRequest = useRef<AbortController | null>(null);
  const savingRef = useRef(false);
  const videoLoadingRef = useRef(false);
  const regionId = `pt-exercise-${exercise.exercise_id}`;
  const timed = /\b(sec(?:ond)?s?|min(?:ute)?s?)\b|\d\s*s\b/i.test(exercise.reps);
  useEffect(() => () => { videoRequest.current?.abort(); }, []);

  async function saveLog(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (savingRef.current || disabled) return;
    savingRef.current = true;
    setSaving(true);
    setError("");
    setMessage("");
    try {
      if (await onSave({ weight: Number(weight), reps: Number(reps), sets_completed: Number(sets) })) {
        setMessage("Saved and marked complete for this date.");
        setWeight("");
        setReps("");
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not save your exercise log.");
    } finally {
      savingRef.current = false;
      setSaving(false);
    }
  }

  async function loadVideo() {
    if (video || videoLoadingRef.current) return;
    const apiKey = import.meta.env.VITE_YOUTUBE_API_KEY;
    if (!apiKey) { setVideoError("Video demos are not configured yet."); return; }
    const controller = new AbortController();
    videoRequest.current = controller;
    videoLoadingRef.current = true;
    setVideoLoading(true);
    setVideoError("");
    try {
      const response = await fetch(`https://www.googleapis.com/youtube/v3/search?part=snippet&type=video&maxResults=1&q=${encodeURIComponent(`${exercise.name} exercise form`)}&key=${apiKey}`, { signal: controller.signal });
      if (!response.ok) throw new Error("The video demo could not be loaded. Please try again later.");
      const data = await response.json();
      const id: unknown = data.items?.[0]?.id?.videoId;
      if (typeof id !== "string" || !/^[\w-]+$/.test(id)) throw new Error("No video demo found for this exercise.");
      if (!controller.signal.aborted) setVideo(`https://www.youtube.com/embed/${id}`);
    } catch (err) {
      if (!controller.signal.aborted) setVideoError(err instanceof Error ? err.message : "Could not load the video demo.");
    } finally {
      videoLoadingRef.current = false;
      if (!controller.signal.aborted) setVideoLoading(false);
    }
  }

  return <article className={`pt-exercise-row${open ? " is-open" : ""}${completed ? " is-logged" : ""}`}>
    <div className="pt-exercise-summary">
      <button type="button" className="pt-exercise-identity pt-exercise-open" disabled={disabled} aria-expanded={open} aria-controls={regionId} onClick={() => setOpen(value => !value)}><span className="pt-exercise-thumbnail" aria-hidden="true"><UiIcon name="dumbbell" size={26} /><small>{String(index + 1).padStart(2, "0")}</small></span><span><strong>{exercise.name}</strong><small>{open ? "Close exercise details" : "View details & log exercise"}</small></span></button>
      <span className="pt-exercise-prescription"><small>Sets</small>{exercise.sets}</span><span className="pt-exercise-prescription"><small>Reps / time</small>{exercise.reps}</span>
      <span className="pt-exercise-weight"><small>{exercise.target_weight_kg != null ? "Suggested load" : "Last weight"}</small>{exercise.target_weight_kg != null ? `${exercise.target_weight_kg} kg` : latestLog ? `${latestLog.weight} kg` : "—"}</span>
      <span className="pt-exercise-log-status"><button type="button" role="checkbox" aria-checked={completed} aria-label={`${completed ? "Undo completion of" : "Mark complete:"} ${exercise.name}`} disabled={disabled} className={`pt-log-indicator${completed ? " is-saved" : ""}`} onClick={onToggle}>{completed ? "✓" : <span className="visually-hidden">Not completed</span>}</button></span>
    </div>
    {exercise.adjustment && <p className="pt-exercise-adjustment">Adjusted for this session: {exercise.adjustment.before.sets} → {exercise.sets} sets · {exercise.adjustment.reason}</p>}
    {open && <div className="pt-exercise-detail" id={regionId}>
      <div className="pt-exercise-history"><span>Latest saved entry{latestLog?.logged_on ? ` · ${latestLog.logged_on}` : ""}</span><strong>{latestLog ? `${latestLog.weight} kg · ${latestLog.reps} reps${latestLog.sets_completed ? ` · ${latestLog.sets_completed} sets` : ""}` : "No previous entry"}</strong><p>Enter the sets and reps actually completed. Use 0 kg for exercises without added load.</p></div>
      {timed ? <p className="pt-panel-footnote">This is a timed exercise. Tick Done to record completion; weight/rep volume is not calculated for timed work.</p> : <form className="pt-exercise-log-form" onSubmit={event => void saveLog(event)}>
        <label htmlFor={`${regionId}-weight`}>Weight (kg)<input id={`${regionId}-weight`} type="number" inputMode="decimal" min="0" step="any" required value={weight} disabled={disabled} placeholder="0" onChange={event => setWeight(event.target.value)} /></label>
        <label htmlFor={`${regionId}-reps`}>Reps per set<input id={`${regionId}-reps`} type="number" inputMode="numeric" min="1" step="1" required value={reps} disabled={disabled} placeholder="0" onChange={event => setReps(event.target.value)} /></label>
        <label htmlFor={`${regionId}-sets`}>Sets completed<input id={`${regionId}-sets`} type="number" inputMode="numeric" min="1" step="1" required value={sets} disabled={disabled} onChange={event => setSets(event.target.value)} /></label>
        <button type="submit" className="pt-primary-button" disabled={disabled}>{saving ? "Saving…" : "Save & complete"}<UiIcon name="check" size={15} /></button>
      </form>}
      {error && <p className="pt-training-message is-error" role="alert">{error}</p>}
      {message && completed && <p className="pt-training-message" role="status">{message}</p>}
      <div className="pt-exercise-demo"><button type="button" className="pt-training-outline" disabled={videoLoading} onClick={() => void loadVideo()}><UiIcon name="play" size={15} />{videoLoading ? "Loading demo…" : video ? "Exercise demo" : "Watch exercise demo"}</button>
        {videoError && <p className="pt-panel-footnote" role="status">{videoError}</p>}
        {video && <iframe src={video} title={`${exercise.name} exercise demo`} allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture" allowFullScreen loading="lazy" />}
      </div>
    </div>}
  </article>;
}
