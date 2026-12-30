import { useState } from 'react';
import { api } from '../api';
import { CoachingProfileForm } from '../CoachingProfileForm';
import { useAction, useResource } from '../hooks';
import type { ScreenProps } from '../navigation';
import { TrainingGoalChoices } from '../TrainingGoalChoices';
import type { CoachingProfile, Profile } from '../types';
import { Button, Loader, Notice, Screen } from '../ui';

export default function TrainingPreferencesScreen({navigation}: ScreenProps<'TrainingPreferences'>) {
  const profile=useResource<CoachingProfile>('trainingCoach/profile');
  const body=useResource<{profile:Profile|null}>('userDetails');
  const [draft,setDraft]=useState<CoachingProfile>();
  const action=useAction();
  const value=draft ?? profile.data;
  return <Screen title="Training preferences" onBack={navigation.goBack}>
    <Loader loading={profile.loading && !value} error={profile.error} retry={profile.refresh} />
    {value && <>
      <TrainingGoalChoices profile={value} onChange={setDraft} legacyGoal={body.data?.profile?.goal} />
      <CoachingProfileForm value={value} onChange={setDraft} />
      <Notice error text={action.error} />
      <Button title="Save training preferences" loading={action.busy} disabled={!draft || !value.available_days.length || (!!value.training_objective && !value.body_composition_goal)}
        onPress={()=>void action.run(async()=>{
          await api('trainingCoach/profile',{method:'PUT',body:value});
          navigation.goBack();
        })} />
    </>}
  </Screen>;
}
