import {Button,Card,Choice,Txt} from './ui';

export type IndividualCapabilities={
  version:1;duration:'temporary'|'permanent'|'unknown';mobility:'full'|'limited'|'unknown';
  weight_bearing:{left_leg:'yes'|'no'|'unknown';right_leg:'yes'|'no'|'unknown'};
  range_of_motion:{left_arm:'full'|'limited'|'none'|'unknown';right_arm:'full'|'limited'|'none'|'unknown';left_leg:'full'|'limited'|'none'|'unknown';right_leg:'full'|'limited'|'none'|'unknown'};
  balance:'stable'|'limited'|'unknown';grip:{left:'yes'|'no'|'unknown';right:'yes'|'no'|'unknown'};
  transfer:'independent'|'assisted'|'unavailable'|'unknown';accessible_equipment:string[];
  confirmed_exercises:string[];avoid_exercises:string[];setup_confirmed:boolean;
};
export type CapabilityExercise={key:string;name:string;equipment:string[]};
export const emptyCapabilities=():IndividualCapabilities=>({version:1,duration:'unknown',mobility:'unknown',
  weight_bearing:{left_leg:'unknown',right_leg:'unknown'},
  range_of_motion:{left_arm:'unknown',right_arm:'unknown',left_leg:'unknown',right_leg:'unknown'},
  balance:'unknown',grip:{left:'unknown',right:'unknown'},transfer:'unknown',
  accessible_equipment:[],confirmed_exercises:[],avoid_exercises:[],setup_confirmed:false});

function setChoice<T extends string>(value:T,choices:readonly T[],change:(next:T)=>void) {
  return choices.map(option=><Button key={option} title={option.replaceAll('_',' ')} secondary={value!==option} onPress={()=>change(option)} />);
}
function toggle(items:string[],key:string):string[] {return items.includes(key)?items.filter(item=>item!==key):[...items,key];}

export function CapabilityReadiness({value,onChange,exercises}:{value:IndividualCapabilities;onChange:(next:IndividualCapabilities)=>void;exercises:CapabilityExercise[]}) {
  const update=(patch:Partial<IndividualCapabilities>)=>onChange({...value,...patch,setup_confirmed:false});
  const equipment=[...new Set(exercises.flatMap(exercise=>exercise.equipment))].sort();
  return <Card><Txt bold>Individual movement capabilities</Txt>
    <Txt muted>Record what you can do now. A diagnosis, injury label or mobility aid does not establish ability. Choose only exercises and setups you have checked; uncertainty pauses generation.</Txt>
    <Card><Txt>Duration of limitation</Txt>{setChoice(value.duration,['temporary','permanent','unknown'] as const,duration=>update({duration}))}</Card>
    <Card><Txt>Mobility</Txt>{setChoice(value.mobility,['full','limited','unknown'] as const,mobility=>update({mobility}))}</Card>
    {(['left_leg','right_leg'] as const).map(side=><Card key={side}><Txt>{side.replace('_',' ')} weight bearing</Txt>{setChoice(value.weight_bearing[side],['yes','no','unknown'] as const,answer=>update({weight_bearing:{...value.weight_bearing,[side]:answer}}))}</Card>)}
    {(['left_arm','right_arm','left_leg','right_leg'] as const).map(side=><Card key={side}><Txt>{side.replace('_',' ')} range of motion</Txt>{setChoice(value.range_of_motion[side],['full','limited','none','unknown'] as const,answer=>update({range_of_motion:{...value.range_of_motion,[side]:answer}}))}</Card>)}
    <Card><Txt>Balance with your usual support</Txt>{setChoice(value.balance,['stable','limited','unknown'] as const,balance=>update({balance}))}</Card>
    {(['left','right'] as const).map(side=><Card key={side}><Txt>{side} hand grip</Txt>{setChoice(value.grip[side],['yes','no','unknown'] as const,answer=>update({grip:{...value.grip,[side]:answer}}))}</Card>)}
    <Card><Txt>Transfer to equipment</Txt>{setChoice(value.transfer,['independent','assisted','unavailable','unknown'] as const,transfer=>update({transfer}))}</Card>
    <Card><Txt bold>Equipment you can access and use</Txt>{equipment.map(key=><Choice key={key} title={key.replaceAll('_',' ')} selected={value.accessible_equipment.includes(key)} onPress={()=>update({accessible_equipment:toggle(value.accessible_equipment,key)})} />)}</Card>
    <Card><Txt bold>Exercises checked for your current ability and setup</Txt><Txt muted>Only confirmed exercises can be offered. Mark an exercise Avoid when it must not be prescribed.</Txt>
      {exercises.map(exercise=><Card key={exercise.key}><Txt>{exercise.name}</Txt>
        <Choice title="Can perform with the current setup" selected={value.confirmed_exercises.includes(exercise.key)} onPress={()=>update({confirmed_exercises:toggle(value.confirmed_exercises,exercise.key),avoid_exercises:value.avoid_exercises.filter(key=>key!==exercise.key)})} />
        <Choice title="Avoid this exercise" selected={value.avoid_exercises.includes(exercise.key)} onPress={()=>update({avoid_exercises:toggle(value.avoid_exercises,exercise.key),confirmed_exercises:value.confirmed_exercises.filter(key=>key!==exercise.key)})} />
      </Card>)}</Card>
    <Choice title="I checked each selected movement, setup, transfer and equipment access for my current ability" selected={value.setup_confirmed} onPress={()=>onChange({...value,setup_confirmed:!value.setup_confirmed})} />
  </Card>;
}
