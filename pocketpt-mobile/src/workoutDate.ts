import type {CoachingPlan} from './coachingTypes';

export type WorkoutIntent = {date?:string; workoutId?:number; intentId?:string};

export function resolveWorkoutDate(plan:CoachingPlan, today:string, intent?:WorkoutIntent) {
  const scheduled = plan.workouts.filter(workout => workout.exercises.length).sort((a,b) => a.date.localeCompare(b.date));
  const date = intent?.date ?? today;
  const start = plan.effective_from ?? scheduled[0]?.date;
  const end = plan.effective_until ?? scheduled.at(-1)?.date;
  const sessions = scheduled.filter(workout => workout.date === date);
  const workout = intent?.workoutId == null
    ? sessions[0]
    : sessions.find(session => session.id === intent.workoutId);
  return {date, workout, start, end, next:scheduled.find(item=>item.date>date),
    state: workout ? 'workout' : sessions.length ? 'changed' : start && date < start ? 'upcoming' : end && date > end ? 'ended' : 'rest'};
}
