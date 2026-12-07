import * as Notifications from 'expo-notifications';
import {api} from '../src/api';
import {refreshReminders, defaultReminders, clearDeviceNotifications} from '../src/reminders';

jest.mock('../src/api',()=>({api:jest.fn()}));
jest.mock('../src/workoutNotifications',()=>({notificationPermission:jest.fn(async()=>{}),stopWorkoutControls:jest.fn(async()=>{})}));
jest.mock('expo-secure-store',()=>({getItemAsync:jest.fn(async()=>null),setItemAsync:jest.fn(async()=>{})}));
jest.mock('expo-notifications',()=>({
  getPermissionsAsync:jest.fn(async()=>({granted:true})),getAllScheduledNotificationsAsync:jest.fn(async()=>[]),
  scheduleNotificationAsync:jest.fn(async()=> 'notification'),cancelScheduledNotificationAsync:jest.fn(async()=>{}),
  cancelAllScheduledNotificationsAsync:jest.fn(async()=>{}),dismissAllNotificationsAsync:jest.fn(async()=>{}),
  SchedulableTriggerInputTypes:{DATE:'date'},
}));
beforeEach(()=>{jest.clearAllMocks();jest.useFakeTimers().setSystemTime(new Date('2026-12-09T10:00:00Z'));});
afterEach(()=>jest.useRealTimers());
test('workout reminders cross calendar week boundaries without losing Monday sessions',async()=>{
  jest.mocked(api).mockImplementation(async(path)=>{
    const date=new Date(path.split('date=')[1]+'T12:00:00');
    date.setDate(date.getDate()-(date.getDay()+6)%7);
    return {workouts:Array.from({length:7},(_,i)=>{const day=new Date(date);day.setDate(day.getDate()+i);return {date:day.toISOString().slice(0,10),exercises:[0,2,4].includes(i)?[{}]:[],optional:false};})} as never;
  });
  await refreshReminders(1,{...defaultReminders,workouts:true});
  const scheduled=jest.mocked(Notifications.scheduleNotificationAsync).mock.calls.map(([r])=>r.identifier);
  expect(scheduled).toHaveLength(12);
  expect(scheduled).toContain('pocketpt-reminder-1-2026-12-14');
  expect(scheduled).toContain('pocketpt-reminder-1-2027-01-04');
});
test('monthly weigh-in reminders follow the chosen day rather than appearing daily',async()=>{
  jest.mocked(api).mockResolvedValue({weigh_in:{frequency:'monthly',month_day:31,weekday:0,starts_on:null}} as never);
  await refreshReminders(1,{...defaultReminders,weighins:true});
  expect(Notifications.scheduleNotificationAsync).toHaveBeenCalledTimes(1);
  expect(Notifications.scheduleNotificationAsync).toHaveBeenCalledWith(expect.objectContaining({identifier:'pocketpt-reminder-1-2026-12-31'}));
});
test('logout invalidates a reminder refresh that is still waiting for the server',async()=>{
  let resolve!: (value:never)=>void;
  jest.mocked(api).mockImplementation(()=>new Promise(r=>{resolve=r;}));
  const running=refreshReminders(1,{...defaultReminders,weighins:true});
  for(let i=0;i<10 && !resolve;i++) await Promise.resolve();
  await clearDeviceNotifications();
  resolve({weigh_in:{frequency:'weekly',weekday:0,month_day:1,starts_on:null}} as never);
  await running;
  expect(Notifications.scheduleNotificationAsync).not.toHaveBeenCalled();
});
