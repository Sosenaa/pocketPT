import type { BodyCompositionGoal, CoachingProfile } from './types';
import { Choice, Txt } from './ui';

const objectiveLabels = ['Build strength', 'Improve endurance', 'Hybrid training', 'General fitness'] as const;

export const compositionGoals = [
  ['lose_fat','Lose fat','lose_weight'],
  ['maintain_weight','Maintain weight','maintain_weight'],
  ['gain_muscle_mass','Gain muscle mass','gain_muscle'],
  ['body_recomposition','Body recomposition','maintain_weight'],
] as const;

export function nutritionGoal(goal: BodyCompositionGoal) {
  return compositionGoals.find(([key])=>key===goal)![2];
}

export function compositionFromLegacy(goal: string): BodyCompositionGoal {
  if(goal==='lose_weight') return 'lose_fat';
  if(goal==='gain_muscle') return 'gain_muscle_mass';
  return 'maintain_weight';
}

export function buildMuscle(profile: CoachingProfile, goal?: BodyCompositionGoal): CoachingProfile {
  return {...profile,training_objective:'build_muscle',primary_goal:'hypertrophy',sport:'resistance',
    body_composition_goal:goal ?? profile.body_composition_goal};
}

export function TrainingGoalChoices({profile,onChange,legacyGoal}:{
  profile:CoachingProfile;onChange:(next:CoachingProfile)=>void;legacyGoal?:string;
}) {
  const selected=profile.training_objective==='build_muscle';
  return <>
    <Txt bold>Training objective</Txt>
    <Choice title="Build muscle" icon="body-outline" selected={selected}
      onPress={()=>onChange(buildMuscle(profile,!selected && legacyGoal ? compositionFromLegacy(legacyGoal):undefined))} />
    {objectiveLabels.map(title=><Choice key={title} title={title} description="Coming soon"
      icon="lock-closed-outline" selected={false} disabled onPress={()=>{}} />)}
    {selected && <>
      <Txt bold>Body-composition goal</Txt>
      {compositionGoals.map(([key,title])=><Choice key={key} title={title}
        selected={profile.body_composition_goal===key} onPress={()=>onChange(buildMuscle(profile,key))} />)}
    </>}
  </>;
}
