import TrainingExerciseRow from "./TrainingExerciseRow";
import type { TrainingExercise } from "./TrainingExerciseRow";
import { useTrainingDiary } from "../hooks/useDailyTracking";
import TrainingProgress from "./TrainingProgress";
import UiIcon from "./UiIcon";
import { dateKey } from "../utils/dates";

type Workout = { id: number; focus: string; exercise_duration: string; exercises: TrainingExercise[] };
export default function TodayWorkout({ workout, onNextWorkout, dayLabel = "Today's workout", date = dateKey(), onChanged }: {
  workout: Workout | undefined; onNextWorkout: () => void; dayLabel?: string; date?: string; onChanged?: () => void;
}) {
  const diary = useTrainingDiary(date, workout?.id);
  const disabled = diary.loading || Boolean(diary.busy) || !diary.data;
  const complete = Boolean(workout && diary.data?.completed_workout_ids.includes(workout.id));
  async function changed(action: Promise<boolean>) { const saved = await action; if (saved) onChanged?.(); return saved; }
  return <div className="pt-workout-content pt-daily-workout">
    <div className="pt-workout-sheet-header"><div><h2>{dayLabel}</h2><p>{workout?.focus}{workout?.exercise_duration && ' · Est. ' + workout.exercise_duration} · {date}</p></div><button type="button" disabled={Boolean(diary.busy)} className="pt-small-action" onClick={onNextWorkout}>Next day<UiIcon name="chevron" size={16} /></button></div>
    <TrainingProgress diary={diary} exerciseCount={workout?.exercises.length ?? 0} />
    <div className="pt-exercise-table-head" aria-hidden="true"><span>Exercise</span><span>Sets</span><span>Reps / time</span><span>Last weight</span><span>Done</span></div>
    {workout?.exercises.map((exercise, index) => {
      const completed = Boolean(diary.data?.completions.some(entry => entry.exercise_id === exercise.exercise_id && entry.is_complete !== false));
      return <TrainingExerciseRow key={`${date}:${exercise.exercise_id}`} exercise={exercise} index={index} latestLog={diary.data?.latest_logs[exercise.exercise_id]} completed={completed} disabled={disabled}
        saved={diary.data?.completions.find(e => e.exercise_id === exercise.exercise_id)}
        onSave={performance => changed(diary.completeExercise(exercise.exercise_id, performance))} onToggle={() => void changed(completed ? diary.undoExercise(exercise.exercise_id) : diary.completeExercise(exercise.exercise_id))} />;
    })}
    {workout && !workout.exercises.some(e => e.prescription) && <button type="button" className="pt-primary-button" disabled={disabled || complete} onClick={() => void changed(diary.completeWorkout(workout.id))}><UiIcon name="check" size={16} />{complete ? "Workout completed" : "Mark workout complete"}</button>}
  </div>;
}
