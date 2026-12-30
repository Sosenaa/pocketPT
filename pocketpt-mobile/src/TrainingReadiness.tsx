import {Button, Card, Choice, Input, Row, Txt} from './ui';
import {CapabilityReadiness,emptyCapabilities,type CapabilityExercise,type IndividualCapabilities} from './CapabilityReadiness';

export const readinessQuestions: Record<string,string> = {
  symptoms:'Current or recent chest pain, fainting or unexplained severe breathlessness?',
  clinician_limits:'A condition, medication or clinician advice requiring exercise guidance?',
  pain_injury_illness:'Current pain, injury or illness needing exercise modification?',
  other_uncertainty:'Any other unresolved restriction or uncertainty about exercising?',
};
export type ReadinessAnswers = {answers: Record<string,string>; restrictions:string; attested:boolean;capabilities?:IndividualCapabilities};
export const emptyReadiness = ():ReadinessAnswers => ({answers:{}, restrictions:'', attested:false});
export const readinessComplete = (value:ReadinessAnswers) => value.attested && Object.keys(readinessQuestions).every(k=>['no','yes','unknown'].includes(value.answers[k]));

export function TrainingReadiness({value,onChange,capabilityExercises}:{value:ReadinessAnswers;onChange:(value:ReadinessAnswers)=>void;capabilityExercises?:CapabilityExercise[]}) {
  return <Card><Txt bold>Training readiness</Txt><Txt muted>Answer for how you are feeling now. A concern or uncertainty will pause training generation until it is appropriately reviewed.</Txt>
    {Object.entries(readinessQuestions).map(([key,label])=><Card key={key}><Txt>{label}</Txt><Row>{['no','yes','unknown'].map(answer=><Button key={answer} title={answer==='unknown'?'Not sure':answer==='yes'?'Yes':'No'} secondary={value.answers[key]!==answer} onPress={()=>onChange({...value,answers:{...value.answers,[key]:answer},attested:false})} />)}</Row></Card>)}
    <Input label="Restrictions or advice (if any)" multiline value={value.restrictions} onChangeText={restrictions=>onChange({...value,restrictions,attested:false})} />
    {capabilityExercises && <CapabilityReadiness exercises={capabilityExercises} value={value.capabilities ?? emptyCapabilities()} onChange={capabilities=>onChange({...value,capabilities,attested:false})} />}
    <Choice title="These are my current answers" selected={value.attested} onPress={()=>onChange({...value,attested:!value.attested})} />
  </Card>;
}
