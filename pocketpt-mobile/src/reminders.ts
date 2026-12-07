import { Platform } from 'react-native';
import * as SecureStore from 'expo-secure-store';
import * as Notifications from 'expo-notifications';
import { api } from './api';
import type { TrackingPreferences, TrainingPlan } from './types';
import { notificationPermission, stopWorkoutControls } from './workoutNotifications';

export type ReminderSettings = {workouts: boolean; checkins: boolean; weighins: boolean; hour: number; minute: number};
export const defaultReminders: ReminderSettings = {workouts: false, checkins: false, weighins: false, hour: 18, minute: 0};
let reminderRevision = 0;
export async function getReminders(owner: number): Promise<ReminderSettings> {
  if (Platform.OS === 'web') return defaultReminders;
  const value = await SecureStore.getItemAsync(`pocketpt.reminders.${owner}`);
  return value ? {...defaultReminders, ...JSON.parse(value)} : defaultReminders;
}
function localDate(d: Date) { return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`; }
export async function refreshReminders(owner: number, settings?: ReminderSettings) {
  if (Platform.OS === 'web') return;
  const revision = ++reminderRevision;
  const prefs = settings || await getReminders(owner);
  const enabled = prefs.workouts || prefs.checkins || prefs.weighins;
  if (enabled && settings) await notificationPermission();
  if (enabled && !(await Notifications.getPermissionsAsync()).granted) return;
  const pending = await Notifications.getAllScheduledNotificationsAsync();
  for (const item of pending) {
    if (revision !== reminderRevision) return;
    if (item.identifier.startsWith('pocketpt-reminder-')) await Notifications.cancelScheduledNotificationAsync(item.identifier);
  }
  if (!enabled) return;
  const now = new Date();
  const weigh = prefs.weighins ? await api<TrackingPreferences>('trackingPreferences') : null;
  const plans = new Map<string, TrainingPlan>();
  // Refresh the next four weeks whenever the app is opened or settings are saved.
  for (let offset = 0; offset < 28; offset++) {
    if (revision !== reminderRevision) return;
    const day = new Date(now.getFullYear(), now.getMonth(), now.getDate()+offset, prefs.hour, prefs.minute);
    if (day <= now) continue;
    const date = localDate(day), kinds: string[] = [];
    if (prefs.workouts) {
      const monday = new Date(day); monday.setDate(day.getDate()-(day.getDay()+6)%7);
      const key = localDate(monday);
      if (!plans.has(key)) {
        try { plans.set(key, await api<TrainingPlan>(`getTrainingPlan?date=${date}`)); }
        catch { plans.set(key, {plan_id: 0, plan_name: '', workouts: []}); }
      }
      if (plans.get(key)?.workouts.some(w => w.date === date && w.exercises.length && !w.optional)) kinds.push('Your workout is ready');
    }
    if (prefs.checkins && day.getDay() === 0) kinds.push('Time for your weekly check-in');
    if (weigh?.weigh_in.frequency !== 'off' && weigh && (!weigh.weigh_in.starts_on || date >= weigh.weigh_in.starts_on) &&
      (weigh.weigh_in.frequency === 'weekly' ? (day.getDay()+6)%7 === weigh.weigh_in.weekday : day.getDate() === Math.min(weigh.weigh_in.month_day, new Date(day.getFullYear(), day.getMonth()+1,0).getDate()))) kinds.push('Your scheduled weigh-in');
    if (revision !== reminderRevision) return;
    if (kinds.length) await Notifications.scheduleNotificationAsync({identifier: `pocketpt-reminder-${owner}-${date}`,
      content: {title: 'PocketPT', body: kinds.join(' · '), sound: 'default'},
      trigger: {type: Notifications.SchedulableTriggerInputTypes.DATE, date: day, channelId: 'reminders'}});
  }
}
export async function saveReminders(owner: number, prefs: ReminderSettings) {
  if (!Number.isInteger(prefs.hour) || prefs.hour < 0 || prefs.hour > 23 || !Number.isInteger(prefs.minute) || prefs.minute < 0 || prefs.minute > 59)
    throw new Error('Enter a time from 00:00 to 23:59.');
  await refreshReminders(owner, prefs);
  await SecureStore.setItemAsync(`pocketpt.reminders.${owner}`, JSON.stringify(prefs));
}
export async function clearDeviceNotifications() {
  if (Platform.OS === 'web') return;
  reminderRevision++;
  await stopWorkoutControls();
  await Notifications.cancelAllScheduledNotificationsAsync();
  await Notifications.dismissAllNotificationsAsync();
}
