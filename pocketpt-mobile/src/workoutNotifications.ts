import { Platform } from 'react-native';
import * as Notifications from 'expo-notifications';
import * as TaskManager from 'expo-task-manager';
import * as SecureStore from 'expo-secure-store';
import { randomUUID } from 'expo-crypto';
import { api, restoreToken } from './api';
import type { Exercise, LoggedSet, TrainingDiary } from './types';

const TASK = 'pocketpt-workout-actions';
const KEY = 'pocketpt.active-workout';
const ACTIVE = 'pocketpt-workout';
const REST = 'pocketpt-rest';
const CATEGORY = 'pocketpt-workout-controls';
type Prepared = {exerciseId: number; name: string; revision: number; replacementRevision: number;
  rows: (LoggedSet & {id: string})[]; rests: number[]};
type Active = {owner: number; date: string; expires: number; nonce: string; exercises: Prepared[]; restUntil?: number};
let serial: Promise<unknown> = Promise.resolve();
function exclusive<T>(work: () => Promise<T>): Promise<T> {
  const result = serial.then(work, work); serial = result.catch(() => {}); return result;
}
export function preparedRowsValid(exercise: Exercise, rows: LoggedSet[]) {
  const remaining = rows.filter(r => !r.completed);
  const kind = exercise.prescription?.kind || (/seconds|minutes/i.test(exercise.reps) ? 'timed' : 'resistance');
  return remaining.length > 0 && remaining.every(r => kind === 'resistance'
    ? r.weight != null && Number.isFinite(r.weight) && r.weight >= 0 && r.reps != null && Number.isInteger(r.reps) && r.reps > 0
    : (r.seconds != null && Number.isFinite(r.seconds) && r.seconds > 0) || (r.distance_m != null && Number.isFinite(r.distance_m) && r.distance_m > 0));
}
async function read(): Promise<Active | null> {
  const value = await SecureStore.getItemAsync(KEY); return value ? JSON.parse(value) : null;
}
async function write(value: Active) { await SecureStore.setItemAsync(KEY, JSON.stringify(value)); }
export async function notificationPermission() {
  if (Platform.OS === 'web') throw new Error('Workout notifications are available in the installed app.');
  await Notifications.setNotificationChannelAsync('workout', {name: 'Active workout controls', importance: Notifications.AndroidImportance.LOW,
    lockscreenVisibility: Notifications.AndroidNotificationVisibility.PUBLIC, sound: null, enableVibrate: false});
  await Notifications.setNotificationChannelAsync('reminders', {name: 'Your reminders', importance: Notifications.AndroidImportance.DEFAULT,
    lockscreenVisibility: Notifications.AndroidNotificationVisibility.PRIVATE});
  const current = await Notifications.getPermissionsAsync();
  const permission = current.granted ? current : await Notifications.requestPermissionsAsync();
  if (!permission.granted) throw new Error('Allow notifications in your phone settings to use reminders and workout controls.');
  await Notifications.setNotificationCategoryAsync(CATEGORY, [
    {identifier: 'complete', buttonTitle: '✓ Complete set', options: {opensAppToForeground: false}},
    {identifier: 'next', buttonTitle: 'Next exercise', options: {opensAppToForeground: false}},
    {identifier: 'stop', buttonTitle: 'End controls', options: {opensAppToForeground: false}},
  ]);
  if (Platform.OS === 'android') await Notifications.registerTaskAsync(TASK);
}
async function clearWorkoutControls() {
  if (Platform.OS === 'web') return;
  await SecureStore.deleteItemAsync(KEY);
  await Notifications.cancelScheduledNotificationAsync(REST);
  await Notifications.dismissNotificationAsync(REST);
  await Notifications.dismissNotificationAsync(ACTIVE);
}
export async function stopWorkoutControls() { await exclusive(clearWorkoutControls); }
async function show(state: Active, message?: string) {
  const exercise = state.exercises[0];
  if (!exercise) { await clearWorkoutControls(); return; }
  const index = exercise.rows.findIndex(r => !r.completed);
  if (index < 0) { state.exercises.shift(); await write(state); await show(state); return; }
  const row = exercise.rows[index];
  const target = row.reps != null ? `${row.weight} kg × ${row.reps} reps` : row.seconds ? `${row.seconds}s` : `${row.distance_m}m`;
  await Notifications.scheduleNotificationAsync({identifier: ACTIVE,
    content: {title: exercise.name, body: message || `${state.restUntil && state.restUntil > Date.now() ? `Rest until ${new Date(state.restUntil).toLocaleTimeString([], {hour: '2-digit', minute: '2-digit'})} · ` : ''}Set ${index+1}/${exercise.rows.length} · ${target}`,
      categoryIdentifier: CATEGORY, sticky: true, autoDismiss: false, sound: false,
      data: {kind: 'workout', nonce: state.nonce, setId: row.id}},
    trigger: {channelId: 'workout'}});
}
export async function prepareWorkoutControls(owner: number, date: string, exercise: Exercise, rows: (LoggedSet & {id: string})[], revision: number) {
  if (!preparedRowsValid(exercise, rows)) throw new Error('Enter the load and reps (or time/distance) for every remaining set before enabling controls. The tick confirms you actually performed those values.');
  await notificationPermission();
  return exclusive(async () => {
    const account = await api<{user: {id: number}}>('mobile/me');
    if (account.user.id !== owner) throw new Error('Your account changed. Reopen your workout.');
    let state = await read();
    if (!state || state.owner !== owner || state.date !== date || state.expires < Date.now())
      state = {owner, date, expires: Date.now()+8*3600000, nonce: randomUUID(), exercises: []};
    const prepared = {exerciseId: exercise.exercise_id, name: exercise.name, revision, replacementRevision: exercise.replacement_revision || 0,
      rows, rests: exercise.prescription?.targets.flatMap(t => Array(t.repeat).fill(t.rest_seconds)) || rows.map(() => 90)};
    state.exercises = [...state.exercises.filter(e => e.exerciseId !== exercise.exercise_id), prepared];
    await write(state); await show(state);
  });
}
export async function discardPreparedExercise(exerciseId: number) {
  if (Platform.OS === 'web') return;
  await exclusive(async () => {
    const state = await read();
    if (!state || !state.exercises.some(e => e.exerciseId === exerciseId)) return;
    state.exercises = state.exercises.filter(e => e.exerciseId !== exerciseId);
    state.nonce = randomUUID();
    await write(state); await show(state);
  });
}
export async function handleWorkoutAction(response: Notifications.NotificationResponse) {
  if (!['complete', 'next', 'stop'].includes(response.actionIdentifier)) return;
  await exclusive(async () => {
    const state = await read();
    if (!state || state.expires < Date.now() || response.notification.request.content.data.nonce !== state.nonce) return;
    if (response.actionIdentifier === 'stop') { await clearWorkoutControls(); return; }
    const exercise = state.exercises[0];
    const index = exercise?.rows.findIndex(r => !r.completed);
    if (!exercise || index < 0 || response.notification.request.content.data.setId !== exercise.rows[index].id) return;
    try {
      if (!(await restoreToken())) throw new Error('Sign in to continue.');
      const account = await api<{user: {id: number}}>('mobile/me', {timeout: 15000});
      if (account.user.id !== state.owner) { await clearWorkoutControls(); return; }
      if (response.actionIdentifier === 'next') {
        state.exercises.shift(); state.restUntil = undefined; state.nonce = randomUUID();
        await Notifications.cancelScheduledNotificationAsync(REST);
        await write(state); await show(state); return;
      }
      const rows = exercise.rows.map((r, i) => i === index ? {...r, completed: true} : r);
      const result = await api<TrainingDiary>(`trainingDiary/exercises/${exercise.exerciseId}`, {method: 'PUT', timeout: 20000,
        body: {date: state.date, sets: rows, expected_revision: exercise.revision, replacement_revision: exercise.replacementRevision}});
      const saved = result.completions.find(e => e.exercise_id === exercise.exerciseId);
      if (!saved?.sets) throw new Error('Could not confirm saved results. Open PocketPT.');
      exercise.rows = rows; exercise.revision = saved.revision || exercise.revision;
      state.nonce = randomUUID(); state.restUntil = Date.now() + (exercise.rests[index] || 0)*1000;
      await write(state);
      await Notifications.cancelScheduledNotificationAsync(REST);
      if (exercise.rests[index] > 0 && rows.some(r => !r.completed)) await Notifications.scheduleNotificationAsync({identifier: REST,
        content: {title: 'Rest complete', body: `${exercise.name} · your next set is ready.`, sound: 'default'},
        trigger: {type: Notifications.SchedulableTriggerInputTypes.TIME_INTERVAL, seconds: exercise.rests[index], channelId: 'reminders'}});
      await show(state);
    } catch (error) {
      await show(state, error instanceof Error && /changed|Reload|out of date|replaced/i.test(error.message)
        ? 'Your workout changed. Open PocketPT and reload before continuing.' : 'Set not confirmed saved. Tap Complete set to retry, or open PocketPT.');
    }
  });
}
if (Platform.OS !== 'web') {
  Notifications.setNotificationHandler({handleNotification: async () => ({shouldShowBanner: false, shouldShowList: true, shouldPlaySound: false, shouldSetBadge: false})});
  TaskManager.defineTask<Notifications.NotificationTaskPayload>(TASK, async ({data, error}) => {
    if (!error && data && 'actionIdentifier' in data) await handleWorkoutAction(data);
  });
}
