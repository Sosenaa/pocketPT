import {useState} from 'react';
import {View} from 'react-native';
import Svg,{Circle} from 'react-native-svg';
import {unitName} from './coachingUnits';
import type {ExerciseComparison} from './contracts/progress';
import {useResource} from './hooks';
import {Button,Card,Heading,Input,Loader,Txt,dayLabel,fmt} from './ui';

type List = {exercises:{key:string;name:string}[]};
type History = {sessions:{date:string;exercise_id:number;workout_id:number;partial:boolean;unit:string|null;sets:{weight:number|null;reps:number;rir:number|null;setup_note:string|null}[]}[];next_cursor:string|null};
const units:Record<string,string>={kg_total:'kg total',kg_per_hand:'kg each',kg_stack:'kg stack',kg_assistance:'kg assistance',kg_added:'kg added'};

export function comparisonLabel(item:ExerciseComparison) {
  const amount=fmt(Math.abs(item.delta),2);
  if(item.direction==='unchanged')return 'Matched previous result';
  if(item.metric==='assistance')return `${amount} kg ${item.delta<0?'less':'more'} assistance`;
  const unit=item.metric==='load'?units[item.unit] ?? 'kg':'reps';
  return `${item.delta>0?'+':'−'}${amount} ${unit}${item.reps!=null?` at ${item.reps} reps`:''}`;
}

function ObservationChart({item,history,days,end}:{item:ExerciseComparison;history:History|null;days:number;end:string}) {
  const last=Date.parse(end);
  const first=last-(days-1)*86400000;
  const points=new Map<string,number>();
  for(const session of history?.sessions ?? []){
    if(session.unit!==item.unit)continue;
    for(const set of session.sets){
      if(item.setup && set.setup_note?.trim().toLowerCase()!==item.setup)continue;
      const loadMetric=item.metric==='load'||item.metric==='assistance';
      if(loadMetric && (set.weight==null||set.reps!==item.reps))continue;
      if(item.metric==='reps_at_load' && set.weight!==item.fixed_load)continue;
      const value=loadMetric?set.weight!:set.reps;
      const existing=points.get(session.date);
      points.set(session.date,existing==null?value:item.metric==='assistance'?Math.min(value,existing):Math.max(value,existing));
    }
  }
  points.set(item.first.date,item.first.value);
  points.set(item.latest.date,item.latest.value);
  const values=Array.from(points.entries()).sort(([a],[b])=>a.localeCompare(b));
  if(values.length<2)return null;
  const minimum=Math.min(...values.map(([,value])=>value));
  const span=Math.max(...values.map(([,value])=>value))-minimum || 1;
  return <View accessibilityLabel={`${item.label}, recorded results`}>
    <Svg width="100%" height={80} viewBox="0 0 300 80">
      {values.map(([date,value])=><Circle key={date} cx={8+284*(Date.parse(date)-first)/(last-first)} cy={70-60*(value-minimum)/span} r={4} fill="#bffa00" />)}
    </Svg>
    {values.map(([date,value])=><Txt muted size={12} key={date}>{dayLabel(date)} · {fmt(value,2)} {item.metric.startsWith('reps')?'reps':units[item.unit]}</Txt>)}
  </View>;
}

function HistoryPage({exercise,days,end,comparisons}:{exercise:string;days:number;end:string;comparisons:ExerciseComparison[]}) {
  const [cursor,setCursor]=useState<string|null>(null);
  const resource=useResource<History>(`progress/exercises/${encodeURIComponent(exercise)}/history?days=${days}&end=${end}${cursor?`&cursor=${encodeURIComponent(cursor)}`:''}`,true);
  return <>
    <Loader loading={resource.loading} error={resource.error} retry={resource.refresh} />
    {comparisons.filter(item=>item.exercise_key===exercise).map(item=><View key={JSON.stringify([item.exercise_key,item.variant,item.unit,item.setup,item.metric,item.reps,item.fixed_load])}>
      <Txt bold>{comparisonLabel(item)}{item.record?' · Personal record':''}</Txt>
      <Txt muted>{item.metric.startsWith('reps')?'Repetitions':units[item.unit]} · {item.setup || 'Recorded results'}</Txt>
      <ObservationChart item={item} history={resource.data} days={days} end={end} />
    </View>)}
    {resource.data?.sessions.map(session=><Card key={`${session.date}:${session.exercise_id}`}>
      <Txt bold>{dayLabel(session.date)}{session.partial?' · Partial session':''}</Txt>
      <Txt muted>{session.unit?unitName[session.unit] ?? session.unit:'Load convention unavailable'}</Txt>
      {session.sets.map((set,i)=><Txt key={i}>{set.reps} reps{set.weight==null?'':` · ${fmt(set.weight,2)} ${session.unit?units[session.unit] ?? '': ''}`}{set.rir==null?'':` · RIR ${set.rir}`}{set.setup_note?` · ${set.setup_note}`:''}</Txt>)}
    </Card>)}
    {cursor && <Button title="Latest sessions" secondary onPress={()=>setCursor(null)} />}
    {!!resource.data?.next_cursor && <Button title="Older sessions" secondary onPress={()=>setCursor(resource.data?.next_cursor ?? null)} />}
  </>;
}

export function ExerciseProgress({days,end,comparisons}:{days:number;end:string;comparisons?:ExerciseComparison[]}) {
  const [selected,setSelected]=useState(''),[search,setSearch]=useState('');
  const list=useResource<List>(`progress/exercises?days=${days}&end=${end}`,true);
  return <Card><Heading title="Exercise history" />
    {comparisons===undefined?<Txt muted>Comparable records are unavailable on this server.</Txt>:comparisons.length===0?
      <Txt muted>Log compatible sets on two separate days to compare results.</Txt>:
      comparisons.slice(0,3).map((item,i)=><View key={i}><Txt bold>{item.label}</Txt><Txt>{comparisonLabel(item)}{item.record?' · Personal record':''}</Txt></View>)}
    <Loader loading={list.loading} error={list.error} retry={list.refresh} />
    {list.data && <><Input label="Find an exercise" value={search} onChangeText={setSearch} />
      {list.data.exercises.filter(item=>item.name.toLowerCase().includes(search.trim().toLowerCase())).slice(0,15).map(item=><Button key={item.key} title={item.name} secondary onPress={()=>setSelected(item.key)} />)}
      {selected && <HistoryPage key={`${selected}:${days}:${end}`} exercise={selected} days={days} end={end} comparisons={comparisons ?? []} />}</>}
  </Card>;
}
