import * as Notifications from 'expo-notifications';
import * as SecureStore from 'expo-secure-store';
import {api} from '../src/api';
import {prepareWorkoutControls, handleWorkoutAction, discardPreparedExercise, preparedRowsValid, stopWorkoutControls} from '../src/workoutNotifications';
import type {Exercise, LoggedSet} from '../src/types';

const mockStorage = new Map<string,string>();
let mockNonce = 0;
jest.mock('../src/api', () => ({api: jest.fn(),restoreToken: jest.fn(async () => 'test-session')}));
jest.mock('expo-crypto', () => ({randomUUID: () => `nonce-${++mockNonce}`}));
jest.mock('expo-secure-store', () => ({
  getItemAsync: jest.fn(async (k:string) => mockStorage.get(k) || null),
  setItemAsync: jest.fn(async (k:string,v:string) => {mockStorage.set(k,v);}),
  deleteItemAsync: jest.fn(async (k:string) => {mockStorage.delete(k);}),
}));
jest.mock('expo-notifications', () => ({
  AndroidImportance: {LOW:1,DEFAULT:2}, AndroidNotificationVisibility: {PUBLIC:1,PRIVATE:2},
  SchedulableTriggerInputTypes: {TIME_INTERVAL:'timeInterval'},
  setNotificationHandler: jest.fn(),registerTaskAsync:jest.fn(async()=>{}),
  setNotificationChannelAsync:jest.fn(async()=>{}),setNotificationCategoryAsync:jest.fn(async()=>{}),
  getPermissionsAsync:jest.fn(async()=>({granted:true})),requestPermissionsAsync:jest.fn(async()=>({granted:true})),
  scheduleNotificationAsync:jest.fn(async()=> 'notification'),cancelScheduledNotificationAsync:jest.fn(async()=>{}),dismissNotificationAsync:jest.fn(async()=>{}),
}));
const exercise: Exercise = {exercise_id:11,name:'Bench press',sets:'2',reps:'8',prescription:{kind:'resistance',instructions:'Practice',targets:[
  {repeat:2,reps_min:8,reps_max:8,load_kg:null,seconds:null,distance_m:null,rest_seconds:90,effort:'Leave 3 reps'}]}};
const rows: (LoggedSet & {id: string})[] = [{id:'one',weight:40,reps:8,seconds:null,completed:false},{id:'two',weight:40,reps:8,seconds:null,completed:false}];
function response(action='complete'): Notifications.NotificationResponse {
  const calls = (Notifications.scheduleNotificationAsync as jest.Mock).mock.calls;
  const last = [...calls].reverse().find(([v]) => v.identifier === 'pocketpt-workout')![0];
  return {actionIdentifier:action,notification:{request:{content:last.content}}} as Notifications.NotificationResponse;
}
beforeEach(async () => {
  mockStorage.clear(); jest.clearAllMocks();
  jest.mocked(api).mockImplementation(async (path, options) => path === 'mobile/me' ? {user:{id:1}} :
    {completions:[{exercise_id:11,revision:1,sets:(options?.body as {sets:LoggedSet[]}).sets}]} as never);
});

test('preparing controls never logs results or invents missing numbers', async () => {
  expect(preparedRowsValid(exercise,[{...rows[0],weight:null}])).toBe(false);
  await expect(prepareWorkoutControls(1,'2026-12-07',exercise,[{...rows[0],weight:null}],0)).rejects.toThrow('Enter the load');
  await prepareWorkoutControls(1,'2026-12-07',exercise,rows,0);
  expect(jest.mocked(api).mock.calls.filter(([,o])=>o?.method==='PUT')).toHaveLength(0);
  expect(Notifications.setNotificationCategoryAsync).toHaveBeenCalledWith(expect.any(String),expect.arrayContaining([
    expect.objectContaining({identifier:'complete',options:{opensAppToForeground:false}})]));
});
test('tick saves one actual set and duplicate notification action cannot complete another', async () => {
  await prepareWorkoutControls(1,'2026-12-07',exercise,rows,0); const event = response();
  await handleWorkoutAction(event); await handleWorkoutAction(event);
  const writes = jest.mocked(api).mock.calls.filter(([,options])=>options?.method==='PUT');
  expect(writes).toHaveLength(1);
  expect(writes[0][1]?.body).toMatchObject({expected_revision:0,sets:[{weight:40,reps:8,completed:true},{completed:false}]});
});
test('failed save leaves the same set available for retry', async () => {
  await prepareWorkoutControls(1,'2026-12-07',exercise,rows,0); const event=response();
  jest.mocked(api).mockImplementation(async (path)=> {if(path==='mobile/me') return {user:{id:1}} as never; throw new Error('Offline');});
  await handleWorkoutAction(event);
  expect(JSON.parse(mockStorage.get('pocketpt.active-workout')!).exercises[0].rows[0].completed).toBe(false);
  expect(Notifications.scheduleNotificationAsync).toHaveBeenLastCalledWith(expect.objectContaining({content:expect.objectContaining({body:expect.stringContaining('not confirmed saved')})}));
});
test('account switch cannot log another account’s prepared results', async () => {
  await prepareWorkoutControls(1,'2026-12-07',exercise,rows,0); const event=response();
  jest.mocked(api).mockResolvedValue({user:{id:2}} as never);
  await handleWorkoutAction(event);
  expect(jest.mocked(api).mock.calls.filter(([,o])=>o?.method==='PUT')).toHaveLength(0);
  expect(await SecureStore.getItemAsync('pocketpt.active-workout')).toBeNull();
});
test('editing an exercise invalidates old controls', async () => {
  await prepareWorkoutControls(1,'2026-12-07',exercise,rows,0); const event=response();
  jest.mocked(api).mockClear();
  await discardPreparedExercise(11); await handleWorkoutAction(event);
  expect(api).not.toHaveBeenCalled();
});
test('Next exercise skips unfinished work without claiming it was completed', async () => {
  await prepareWorkoutControls(1,'2026-12-07',exercise,rows,0);
  await prepareWorkoutControls(1,'2026-12-07',{...exercise,exercise_id:12,name:'Row'},rows,0);
  await handleWorkoutAction(response('next'));
  expect(jest.mocked(api).mock.calls.filter(([,o])=>o?.method==='PUT')).toHaveLength(0);
  expect(JSON.parse(mockStorage.get('pocketpt.active-workout')!).exercises[0].exerciseId).toBe(12);
  await stopWorkoutControls(); expect(mockStorage.has('pocketpt.active-workout')).toBe(false);
});
