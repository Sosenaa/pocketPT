import { useEffect, useState } from 'react';
import { Platform, Switch } from 'react-native';
import { useSession } from '../session';
import { useAction } from '../hooks';
import { defaultReminders, getReminders, saveReminders } from '../reminders';
import { stopWorkoutControls } from '../workoutNotifications';
import { Button, Card, Input, Notice, Row, Screen, Txt, c } from '../ui';
import type { ScreenProps } from '../navigation';

export default function NotificationSettings({navigation}: ScreenProps<'Notifications'>) {
  const {member} = useSession(), action = useAction();
  const memberId = member?.id;
  const setActionError = action.setError;
  const [prefs, setPrefs] = useState(defaultReminders), [time, setTime] = useState('18:00'), [ready, setReady] = useState(false);
  useEffect(() => { if (memberId) void getReminders(memberId).then(p => {setPrefs(p); setTime(`${String(p.hour).padStart(2,'0')}:${String(p.minute).padStart(2,'0')}`); setReady(true);}).catch(() => setActionError('Could not load reminder settings.')); }, [memberId, setActionError]);
  return <Screen title="Notifications" onBack={navigation.goBack}>
    {Platform.OS === 'web' && <Notice text="Reminders and lock-screen controls are available in the installed Android app." />}
    <Card>
      <Txt bold>Your reminders</Txt>
      {([['workouts','Scheduled workouts'],['checkins','Weekly check-in · Sunday'],['weighins','Scheduled weigh-ins']] as const).map(([key,label]) => <Row key={key}>
        <Txt style={{flex: 1}}>{label}</Txt><Switch accessibilityLabel={label} value={prefs[key]} disabled={!ready || action.busy} trackColor={{true: c.lime}} onValueChange={value => setPrefs({...prefs,[key]: value})} />
      </Row>)}
      <Input label="Reminder time (24 hour, HH:MM)" value={time} onChangeText={setTime} maxLength={5} />
      <Txt muted size={12}>Reminders use your phone’s local time and refresh for the next four weeks when you open the app. Weigh-ins follow your weigh-in schedule.</Txt>
      <Button title="Save reminders" disabled={!ready || Platform.OS === 'web'} loading={action.busy} onPress={() => void action.run(async () => {
        if (!/^\d{2}:\d{2}$/.test(time)) throw new Error('Enter a time such as 18:30.');
        const [hour, minute] = time.split(':').map(Number);
        if (member) await saveReminders(member.id, {...prefs,hour,minute});
        action.setMessage('Reminder settings saved.');
      })} />
    </Card>
    <Card><Txt bold>Workout controls</Txt>
      <Txt muted>Enter your reps and load, open the exercise’s information icon and choose “Use lock-screen controls”. Complete set confirms those values; Next exercise skips ahead without logging unfinished work. You can prepare several exercises in order.</Txt>
      <Txt muted size={12}>Your phone controls lock-screen visibility. Keep PocketPT signed in. Open the app to edit values or resolve a save conflict.</Txt>
      <Button title="End workout controls" secondary onPress={() => void action.run(stopWorkoutControls)} />
    </Card>
    <Notice error text={action.error} /><Notice text={action.message} />
  </Screen>;
}
