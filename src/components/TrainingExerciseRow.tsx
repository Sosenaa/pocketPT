import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import UiIcon from "./UiIcon";

export type TrainingExercise = { exercise_id: number; name: string; sets: string; reps: string };
export type ExerciseLog = { weight: number; reps: number; created_at: string };
type Props = {
  exercise: TrainingExercise; index: number; latestLog?: ExerciseLog; logged: boolean; disabled: boolean;
  onBusy: (value: boolean) => void; onSaved: (exerciseId: number, log: ExerciseLog) => void;
};

export default function TrainingExerciseRow({ exercise, index, latestLog, logged, disabled, onBusy, onSaved }: Props) {
  const navigate = useNavigate();
  const [open, setOpen] = useState(false);
  const [weight, setWeight] = useState("");
  const [reps, setReps] = useState("");
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [video, setVideo] = useState("");
  const [videoLoading, setVideoLoading] = useState(false);
  const [videoError, setVideoError] = useState("");
  const request = useRef<AbortController | null>(null);
  const videoRequest = useRef<AbortController | null>(null);
  const savingRef = useRef(false);
  const videoLoadingRef = useRef(false);
  const regionId = `pt-exercise-${exercise.exercise_id}`;
  useEffect(() => () => { request.current?.abort(); videoRequest.current?.abort(); }, []);

  async function saveLog(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (savingRef.current || disabled) return;
    savingRef.current = true;
    setSaving(true);
    onBusy(true);
    setError("");
    setMessage("");
    const controller = new AbortController();
    request.current = controller;
    try {
      const response = await fetch(`${API_BASE_URL}/api/createLog`, {
        method: "POST", credentials: "include", signal: controller.signal,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ exerciseId: exercise.exercise_id, weight, reps }),
      });
      if (response.status === 401) { navigate("/Login"); return; }
      const data = await response.json();
      if (!response.ok) throw new Error(data.message || "Could not save your exercise log.");
      if (!controller.signal.aborted) {
        onSaved(exercise.exercise_id, { weight: Number(weight), reps: Number(reps), created_at: new Date().toISOString() });
        setMessage("Log saved.");
        setWeight("");
        setReps("");
      }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not save your exercise log.");
    } finally {
      savingRef.current = false;
      if (!controller.signal.aborted) { setSaving(false); onBusy(false); }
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

  return <article className={`pt-exercise-row${open ? " is-open" : ""}${logged ? " is-logged" : ""}`}>
    <button type="button" className="pt-exercise-summary" disabled={disabled} aria-expanded={open} aria-controls={regionId} onClick={() => setOpen(value => !value)}>
      <span className="pt-exercise-identity"><span className="pt-exercise-thumbnail" aria-hidden="true"><UiIcon name="dumbbell" size={26} /><small>{String(index + 1).padStart(2, "0")}</small></span><span><strong>{exercise.name}</strong><small>{open ? "Close exercise details" : "View details & log exercise"}</small></span></span>
      <span className="pt-exercise-prescription"><small>Sets</small>{exercise.sets}</span><span className="pt-exercise-prescription"><small>Reps / time</small>{exercise.reps}</span>
      <span className="pt-exercise-weight"><small>Last weight</small>{latestLog ? `${latestLog.weight} kg` : "—"}</span>
      <span className="pt-exercise-log-status"><span className={`pt-log-indicator${logged ? " is-saved" : ""}`} aria-hidden="true">{logged ? "✓" : "+"}</span><span className="visually-hidden">{logged ? "Logged during this visit" : "Open exercise log"}</span></span>
    </button>
    {open && <div className="pt-exercise-detail" id={regionId}>
      <div className="pt-exercise-history"><span>Latest saved entry</span><strong>{latestLog ? `${latestLog.weight} kg · ${latestLog.reps} reps` : "No previous entry"}</strong><p>Log the weight and reps for this exercise. Saving an entry keeps your planned sets unchanged.</p></div>
      <form className="pt-exercise-log-form" onSubmit={event => void saveLog(event)}>
        <label htmlFor={`${regionId}-weight`}>Weight (kg)<input id={`${regionId}-weight`} type="number" inputMode="decimal" min="0" step="any" required value={weight} disabled={disabled} placeholder="0" onChange={event => setWeight(event.target.value)} /></label>
        <label htmlFor={`${regionId}-reps`}>Reps<input id={`${regionId}-reps`} type="number" inputMode="numeric" min="1" step="1" required value={reps} disabled={disabled} placeholder="0" onChange={event => setReps(event.target.value)} /></label>
        <button type="submit" className="pt-primary-button" disabled={disabled}>{saving ? "Saving…" : "Save log"}<UiIcon name="edit" size={15} /></button>
      </form>
      {error && <p className="pt-training-message is-error" role="alert">{error}</p>}
      {message && <p className="pt-training-message" role="status">{message}</p>}
      <div className="pt-exercise-demo"><button type="button" className="pt-training-outline" disabled={videoLoading} onClick={() => void loadVideo()}><UiIcon name="play" size={15} />{videoLoading ? "Loading demo…" : video ? "Exercise demo" : "Watch exercise demo"}</button>
        {videoError && <p className="pt-panel-footnote" role="status">{videoError}</p>}
        {video && <iframe src={video} title={`${exercise.name} exercise demo`} allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture" allowFullScreen loading="lazy" />}
      </div>
    </div>}
  </article>;
}
