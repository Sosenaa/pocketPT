import type { CSSProperties } from "react";
import type { useTrainingDiary } from "../hooks/useDailyTracking";
import UiIcon from "./UiIcon";

export default function TrainingProgress({ diary, exerciseCount }: { diary: ReturnType<typeof useTrainingDiary>; exerciseCount: number }) {
  if (diary.loading) return <p className="pt-empty" role="status">Loading daily progress…</p>;
  if (!diary.data) return <div className="pt-empty"><p role="alert">{diary.error || "Progress unavailable."}</p><button className="pt-small-action" type="button" onClick={diary.refresh}>Try again</button></div>;
  const totals = diary.data.workout_totals;
  const percent = exerciseCount ? Math.round(totals.completed_exercises / exerciseCount * 100) : 0;
  return <>
    <div className="pt-training-progress">
      {exerciseCount > 0 && <div className="pt-energy-ring" style={{ "--pt-ring-progress": `${Math.min(100, percent) * 3.6}deg` } as CSSProperties} role="img" aria-label={`${totals.completed_exercises} of ${exerciseCount} exercises completed for ${diary.data.date}`}>
        <div><strong>{percent}<span>%</span></strong><span>{totals.completed_exercises} / {exerciseCount} complete</span></div>
      </div>}
      <dl className="pt-session-stats">
        <div><dt><UiIcon name="check" size={18} />Completed</dt><dd>{totals.completed_exercises} exercises</dd></div>
        <div><dt><UiIcon name="dumbbell" size={18} />Sets logged</dt><dd>{totals.completed_sets}</dd></div>
        {!!totals.logged_seconds && <div><dt>Timed work</dt><dd>{Math.round(totals.logged_seconds / 60)} min</dd></div>}
        {!!totals.logged_distance_m && <div><dt>Distance logged</dt><dd>{(totals.logged_distance_m / 1000).toLocaleString('en-GB', {maximumFractionDigits: 2})} km</dd></div>}
        <div><dt><UiIcon name="chart" size={18} />Logged volume</dt><dd>{totals.completed_exercises === totals.unmeasured_exercises && totals.unmeasured_exercises > 0 ? "—" : `${totals.logged_volume_kg.toLocaleString("en-GB", { maximumFractionDigits: 0 })} kg`}</dd></div>
      </dl>
    </div>
    <p className="pt-panel-footnote">Saved for {diary.data.date}. Volume = added weight × reps × completed sets.{totals.unmeasured_exercises > 0 ? ` ${totals.unmeasured_exercises} completed exercises have no load/rep details yet.` : ""}</p>
    {diary.error && <p role="alert" className="pt-training-message is-error">{diary.error}</p>}
  </>;
}
