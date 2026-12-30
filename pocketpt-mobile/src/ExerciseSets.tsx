import { useEffect, useRef, useState } from "react";
import { ActivityIndicator, Pressable, TextInput, View } from "react-native";
import { randomUUID } from "expo-crypto";
import type { Exercise, ExerciseCompletion, LoggedSet } from "./types";
import type { ComparableSets, WorkoutRecommendation } from "./contracts/tracking";
import { Button, Card, Icon, Input, Notice, Row, Txt, c, confirm, font, num } from "./ui";
import {loadWithUnit,measurementConvention} from './coachingUnits';
import { discardPreparedExercise } from './workoutNotifications';
import {readWorkoutDraft,writeWorkoutDraft} from './workoutDrafts';

type DraftSet = {
  id: string;
  weight: string;
  reps: string;
  seconds: string;
  distance_m: string;
  rpe: string;
  rir?: string;
  setup_note?: string;
  completed: boolean;
};
const text = (value: number | null | undefined) =>
  value == null ? "" : String(value);
function conciseProgression(recommendation?:WorkoutRecommendation) {
  if(!recommendation)return null;
  if(recommendation.status==='recovery_hold')return null;
  const sentences=recommendation.message.match(/[^.!?]+[.!?]?/g)?.map(sentence=>sentence.trim()) ?? [];
  return sentences.reverse().find(sentence=>/^(Try|Consider|Aim|Confirm|Avoid|Repeat)\b/i.test(sentence)
    && !/^Repeat manageable work within the planned targets/i.test(sentence)) ?? null;
}
export function midpointReps(min?:number|null,max?:number|null):string {
  if(min==null||max==null||!Number.isFinite(min)||!Number.isFinite(max)||min<1||max<min)return '';
  return String(Math.round((min+max)/2));
}
export function initialSets(
  exercise: Exercise,
  saved?: ExerciseCompletion,
  previous?: LoggedSet[],
  recommendation?: WorkoutRecommendation,
): DraftSet[] {
  const alpha=exercise.prescription?.alpha_policy==='pocketpt.private-alpha.stage84.v1';
  const suggestion=(index:number)=>{
    const target=exercise.prescription!.targets[index];
    const prior=previous?.[index];
    const reps=prior?.reps!=null && target.reps_min!=null && target.reps_max!=null
      && prior.reps>=target.reps_min && prior.reps<=target.reps_max ? String(prior.reps)
      : midpointReps(target.reps_min,target.reps_max);
    const load=recommendation?.status!=='recovery_hold' && recommendation?.suggested_load_kg!=null
      ? recommendation.suggested_load_kg : prior?.weight ?? target.load_kg;
    return {weight:text(load),reps};
  };
  if (saved?.sets)
    return saved.sets.map((item,index) => {
      const {rir,setup_note,...rest}=item;
      return ({
      ...rest,
      weight: item.weight==null && alpha && !item.completed?suggestion(index).weight:text(item.weight),
      reps: item.reps==null && alpha && !item.completed?suggestion(index).reps:text(item.reps),
      seconds: text(item.seconds),
      distance_m: text(item.distance_m),
      rpe: text(item.rpe),
      ...(alpha?{rir:text(rir),setup_note:setup_note || ''}:{}),
    });});
  if(alpha)return exercise.prescription!.targets.map((_,i)=>({id:`set-${i+1}`,...suggestion(i),seconds:'',distance_m:'',rpe:'',rir:'',setup_note:'',completed:false}));
  const count = Math.max(
    Number(exercise.sets) || 1,
    saved?.sets_completed || 0,
  );
  return Array.from({ length: count }, (_, i) => ({
    id: `set-${i + 1}`,
    weight: text(saved?.sets_completed ? saved.weight : previous?.[i]?.weight),
    reps: text(saved?.sets_completed ? saved.reps : previous?.[i]?.reps),
    seconds: text(previous?.[i]?.seconds),
    distance_m: text(previous?.[i]?.distance_m),
    rpe: "",
    completed: !!saved?.sets_completed && i < saved.sets_completed,
  }));
}
export function serializeSets(
  rows: DraftSet[],
): (LoggedSet & { id: string })[] {
  return rows.map((row) => {
    const {rir,setup_note,...rest}=row;
    return ({
    ...rest,
    weight: row.weight.trim() ? num(row.weight) : null,
    reps: row.reps.trim() ? num(row.reps) : null,
    seconds: row.seconds.trim() ? num(row.seconds) : null,
    distance_m: row.distance_m.trim() ? num(row.distance_m) : null,
    rpe: row.rpe.trim() ? num(row.rpe) : null,
    ...(rir!==undefined?{rir:rir.trim()?num(rir):null}:{}),
    ...(setup_note!==undefined?{setup_note}:{}),
  });});
}

export function ExerciseSets({
  exercise,
  saved,
  previous,
  comparable,
  recommendation,
  open,
  onToggle,
  disabled,
  error,
  onSave,
  onReload,
  onReplace,
  canReplace = false,
  onPrepareControls,
  draftScope,
  onConfirmedSet,
}: {
  exercise: Exercise;
  saved?: ExerciseCompletion;
  previous?: LoggedSet[];
  comparable?: ComparableSets;
  recommendation?: WorkoutRecommendation;
  open: boolean;
  onToggle: () => void;
  disabled: boolean;
  error: string;
  onSave: (
    rows: (LoggedSet & { id: string })[],
    revision: number,
  ) => Promise<ExerciseCompletion | undefined>;
  onReload: () => void;
  onReplace?: () => void;
  canReplace?: boolean;
  onPrepareControls?: (rows: (LoggedSet & {id: string})[], revision: number) => Promise<void>;
  draftScope?:string;
  onConfirmedSet?:(index:number,tapped:number,completed:boolean)=>void;
}) {
  const [showGuidance, setShowGuidance] = useState(false);
  const [showWarmups,setShowWarmups]=useState(false);
  const [warmupLoggingNA,setWarmupLoggingNA]=useState(false);
  const [controlMessage, setControlMessage] = useState('');
  const [localError, setLocalError] = useState(''), [saving, setSaving] = useState(false);
  const savingLock = useRef(false);
  const confirmedInput = useRef<Record<number,string>>({});
  const inputs = useRef<Record<string, TextInput | null>>({});
  const inputRefCallbacks = useRef<Record<string,(element:TextInput|null)=>void>>({});
  const inputRef = (key:string) => (inputRefCallbacks.current[key] ??= (element:TextInput|null)=>{inputs.current[key]=element;});
  const editedFields = useRef<Record<string,Set<string>>>({});
  const preparedDiscard = useRef(false);
  const [rows, setRows] = useState(() =>
      initialSets(exercise, saved, comparable?.sets, recommendation),
    ),
    [dirty, setDirty] = useState(false);
  const revision = saved?.revision || 0;
  const alpha=exercise.prescription?.alpha_policy==='pocketpt.private-alpha.stage84.v1';
  const unit=exercise.prescription?.measurement_unit;
  const guidance = saved && recommendation?.status!=='recovery_hold' ? undefined : recommendation;
  const progression=conciseProgression(guidance);
  const safetyHold=guidance?.status==='recovery_hold' && guidance.message!=='Hold progression and review your training feedback before increasing demand.' ? guidance.message : null;
  const safetyAdjustment=exercise.adjustment?.reason && /recover|pain|injur|concern|hold|stop/i.test(exercise.adjustment.reason)
    ? exercise.adjustment.reason : null;
  const lastPerformance = guidance?.previous ?? comparable;
  const seededPrevious=comparable?.sets ?? guidance?.previous?.sets;
  const unweighted=alpha && ['bodyweight','band_setup'].includes(exercise.prescription?.measurement_unit || '');
  const [baseRevision, setBaseRevision] = useState(revision);
  const [recovered,setRecovered]=useState(false);
  const [draftStatus,setDraftStatus]=useState<'idle'|'saving'|'saved'|'failed'>('idle');
  const draftWrite=useRef(0);
  const dirtyRef=useRef(dirty);dirtyRef.current=dirty;
  const clearEditedFields=()=>{editedFields.current={};};
  useEffect(()=>{
    if(!draftScope || disabled || recovered)return;
    let active=true;
    void readWorkoutDraft(draftScope).then(draft=>{
      if(!active || dirtyRef.current || !draft || !Array.isArray(draft.rows))return;
      const expected=initialSets(exercise,saved,seededPrevious,recommendation);
      if(draft.rows.length!==expected.length || !draft.rows.every((row:DraftSet,i:number)=>row.id===expected[i].id))return;
      clearEditedFields();
      for(const row of draft.rows as DraftSet[])
        editedFields.current[row.id]=new Set(Array.isArray(draft.edited?.[row.id])?draft.edited[row.id]:[]);
      setRows(draft.rows.map((row:DraftSet)=>({...row,completed:expected.find(item=>item.id===row.id)?.completed===true})));
      setBaseRevision(draft.revision);setDirty(true);setDraftStatus('saved');
    }).catch(()=>{}).finally(()=>{if(active)setRecovered(true);});
    return()=>{active=false;};
  },[draftScope,disabled,recovered,exercise,saved,seededPrevious,recommendation]);
  useEffect(()=>{
    if(!draftScope || !dirty)return;
    const version=++draftWrite.current;
    setDraftStatus('saving');
    const edited=Object.fromEntries(Object.entries(editedFields.current).map(([id,fields])=>[id,[...fields]]));
    void writeWorkoutDraft(draftScope,{rows,revision:baseRevision,edited}).then(()=>{
      if(version===draftWrite.current)setDraftStatus('saved');
    }).catch(()=>{if(version===draftWrite.current)setDraftStatus('failed');});
  },[draftScope,dirty,rows,baseRevision]);
  const resetVersion = JSON.stringify([exercise, saved, previous, comparable, recommendation]);
  const lastResetVersion = useRef(resetVersion);
  useEffect(() => {
    if (!dirty && lastResetVersion.current !== resetVersion) {
      lastResetVersion.current = resetVersion;
      clearEditedFields();
      setRows(initialSets(exercise, saved, seededPrevious, recommendation));
      setBaseRevision(revision);
    }
  }, [dirty, exercise, saved, previous, revision, resetVersion]);
  const endurance = !!exercise.prescription && exercise.prescription.kind !== 'resistance' && exercise.prescription.kind !== 'timed';
  const timed = (!!exercise.prescription && exercise.prescription.kind !== 'resistance') || /\b(sec(?:ond)?s?|min(?:ute)?s?)\b|\d\s*s\b/i.test(
      exercise.reps,
    ),
    done = saved?.sets
      ? saved.sets.filter((row,i) => row.completed && (!alpha || exercise.prescription?.targets[i]?.set_type!=='warmup')).length
      : saved?.sets_completed || 0;
  const planned = Number(saved?.planned_sets || exercise.sets) || 1;
  const rowCount=alpha?exercise.prescription!.targets.filter(t=>t.set_type!=='warmup').length:rows.length;
  const fields=alpha ? (unweighted?['reps','rir']:['weight','reps','rir']) : !timed?['weight','reps']:endurance?['seconds','distance_m']:['seconds'];
  const warmupCount=alpha?exercise.prescription!.targets.filter(t=>t.set_type==='warmup').length:0;
  const warmupTargets=alpha?exercise.prescription!.targets.filter(t=>t.set_type==='warmup'):[];
  const workingTargets=alpha?exercise.prescription!.targets.filter(t=>t.set_type==='working'):[];
  const sameWorkingPrescription=workingTargets.length>0&&workingTargets.every(t=>t.reps_min===workingTargets[0].reps_min&&t.reps_max===workingTargets[0].reps_max&&t.rest_seconds===workingTargets[0].rest_seconds&&t.rir===workingTargets[0].rir);
  const sameWarmupPrescription=warmupTargets.length>0&&warmupTargets.every(t=>t.reps_min===warmupTargets[0].reps_min&&t.reps_max===warmupTargets[0].reps_max&&t.rest_seconds===warmupTargets[0].rest_seconds);
  const targetSummary=(t:typeof workingTargets[number])=>`${t.reps_min}${t.reps_max!==t.reps_min?`–${t.reps_max}`:''} reps · ${t.rest_seconds}s rest`;
  const setLabel=(index:number)=>`${alpha && exercise.prescription?.targets[index]?.set_type==='warmup'?'warm-up':'set'} ${index+1}`;
  function validActual(row:DraftSet) {
    const reps=num(row.reps);
    if(!row.reps.trim()||!Number.isInteger(reps)||reps<1||reps>1000)return false;
    if(unweighted)return exercise.prescription?.measurement_unit!=='band_setup'||!!row.setup_note?.trim();
    return !!row.weight.trim()&&Number.isFinite(num(row.weight))&&num(row.weight)>=0&&num(row.weight)<=2000;
  }
  function edit(
    index: number,
    key: "weight" | "reps" | "seconds" | "distance_m" | "rpe" | "rir" | "setup_note",
    value: string,
  ) {
    delete confirmedInput.current[index];
    const rowId=rows[index]?.id;
    if(rowId)(editedFields.current[rowId] ??= new Set()).add(key);
    if(onPrepareControls && !preparedDiscard.current){
      preparedDiscard.current=true;
      void discardPreparedExercise(exercise.exercise_id).catch(() => {});
    }
    setControlMessage('');
    setRows((old) =>
      old.map((row, i) => (i === index ? { ...row, [key]: value } : row)),
    );
    setDirty(true);
    setLocalError('');
  }
  async function save(next: DraftSet[], toggled?:number) {
    if (savingLock.current || disabled) return;
    const tapped=Date.now();
    if(alpha && baseRevision!==revision){if(toggled!=null)delete confirmedInput.current[toggled];setLocalError('Saved sets changed. Compare them before reapplying your draft.');return;}
    if(alpha && toggled==null && !next.some(row=>row.completed)){
      setLocalError('Your edits remain a phone draft. Tick Done to record actual performance.');
      return;
    }
    for (let i = 0; i < next.length; i++) {
      if (!next[i].completed) continue;
      if (alpha && !validActual(next[i])) {
        if(toggled!=null)delete confirmedInput.current[toggled];
        setLocalError(`Set ${i+1}: enter valid actual weight and reps before ticking Done.`);return;
      }
      const required = unweighted?['reps']:timed ? (endurance && next[i].distance_m.trim() ? ['distance_m'] : ['seconds']) : ['weight', 'reps'];
      if(alpha && next[i].rir?.trim() && (!Number.isFinite(num(next[i].rir!)) || num(next[i].rir!)<0 || num(next[i].rir!)>10)) {
        if(toggled!=null)delete confirmedInput.current[toggled];
        setLocalError(`Set ${i+1}: actual RIR must be 0-10 or blank for unknown.`);return;
      }
      if(alpha && exercise.prescription?.measurement_unit==='band_setup' && !next[i].setup_note?.trim()) {
        if(toggled!=null)delete confirmedInput.current[toggled];
        setLocalError('Record the actual band and anchor setup before ticking Done.');return;
      }
      for (const key of required as ('weight' | 'reps' | 'seconds' | 'distance_m')[]) {
        const raw = next[i][key], value = num(raw);
        if (!raw.trim() || !Number.isFinite(value) || value < (key === 'weight' ? 0 : 1) || (key === 'reps' && !Number.isInteger(value))) {
          if(toggled!=null)delete confirmedInput.current[toggled];
          setLocalError(`Set ${i + 1}: enter ${key === 'weight' ? 'the weight in kg (0 for bodyweight)' : key === 'reps' ? 'your completed reps as a whole number' : key === 'distance_m' ? 'the distance in metres' : 'the time in seconds'} before ticking Done.`);
          inputs.current[`${i}-${key}`]?.focus();
          return;
        }
      }
    }
    savingLock.current = true;
    setSaving(true);
    setLocalError('');
    try {
      const result = await onSave(serializeSets(alpha?next.map(row=>row.completed?row:{...row,weight:'',reps:'',rir:'',setup_note:''}):next), baseRevision);
      if (result) {
        const serverRows=initialSets(exercise, result, seededPrevious, recommendation);
        const retainDraft=alpha && next.some((row,index)=>!row.completed && (editedFields.current[row.id]?.size ||
          row.weight!==initialSets(exercise,saved,seededPrevious,recommendation)[index]?.weight || row.reps!==initialSets(exercise,saved,seededPrevious,recommendation)[index]?.reps));
        if(!retainDraft)clearEditedFields();
        setRows(retainDraft?serverRows.map((row,index)=>row.completed?row:next[index]):serverRows);
        setBaseRevision(result.revision || 0);
        setDirty(Boolean(retainDraft));
        if(draftScope && !retainDraft)void writeWorkoutDraft(draftScope,null).catch(()=>{});
        if(toggled!=null)onConfirmedSet?.(toggled,tapped,result.sets?.[toggled]?.completed===true);
      } else if(toggled!=null)delete confirmedInput.current[toggled];
    } catch (failure) {
      if(toggled!=null)delete confirmedInput.current[toggled];
      setRows(next.map((row,index)=>({...row,completed:rows[index].completed})));setDirty(true);
      setLocalError(failure instanceof Error ? failure.message : 'Could not save this set. Please try again.');
    } finally {
      savingLock.current = false;
      setSaving(false);
    }
  }
  return (
    <Card style={{ padding: 12, gap: 5 }}>
      <Row>
      <Pressable
        accessibilityRole="button"
        accessibilityLabel={`${exercise.name}, ${done} of ${rowCount} sets logged`}
        accessibilityState={{ expanded: open }}
        onPress={onToggle}
        style={{ minHeight: 48, flex: 1 }}
      >
        <Row>
          <View style={{ flex: 1, gap: 3 }}>
            <Txt bold size={16}>
              {exercise.name}
              {exercise.prescription?.optional ? ' · Optional' : ''}
            </Txt>
            <Txt muted size={12}>
              {done} / {rowCount} {alpha?'working sets':timed ? 'intervals' : 'sets'}
              {!exercise.prescription ? ` · ${exercise.reps}${timed ? '' : ' reps'}` : ''}
            </Txt>
          </View>
          <Icon
            name={open ? "chevron-up" : "chevron-forward"}
            size={18}
            color={c.muted}
          />
        </Row>
      </Pressable>
      <Pressable accessibilityRole="button" accessibilityLabel={`Information for ${exercise.name}`} accessibilityState={{ expanded: showGuidance }} onPress={() => { if (!open) onToggle(); setShowGuidance(!showGuidance); }} style={{ width: 40, minHeight: 48, alignItems: 'center', justifyContent: 'center' }}>
        <Icon name="information-circle-outline" size={22} color={c.muted} />
      </Pressable>
      {onReplace && <Pressable accessibilityRole="button" accessibilityLabel={`Replace ${exercise.name}`} accessibilityState={{ disabled: !canReplace }} disabled={!canReplace}
        onPress={() => dirty ? confirm('Replace this exercise?', 'Unsaved edits to this exercise will be discarded if you choose a replacement.', onReplace) : onReplace()}
        style={{ width: 44, minHeight: 48, alignItems: 'center', justifyContent: 'center', opacity: canReplace ? 1 : 0.35 }}>
        <Icon name="refresh-outline" size={20} color={c.lime} />
      </Pressable>}
      </Row>
      {safetyAdjustment && <Notice text={safetyAdjustment} />}
      {safetyHold && <Notice text={safetyHold} />}
      {open && (
        <>
          {progression && <Txt size={12}>{progression}</Txt>}
          {showGuidance && <View style={{ gap: 6 }}>
            {alpha && <Txt muted size={12}>Use a controlled range of motion and keep your technique steady. Stop the set if form breaks down.</Txt>}
            {exercise.adjustment && !safetyAdjustment && <Txt muted>{exercise.adjustment.reason}</Txt>}
            {lastPerformance?.sets[0] && <Txt muted size={12}>Last recorded · {lastPerformance.date} · {lastPerformance.sets[0].reps} reps{lastPerformance.sets[0].weight==null?'':` · ${loadWithUnit(lastPerformance.sets[0].weight,lastPerformance.unit)}`}</Txt>}
            {guidance?.suggested_load_kg!=null && guidance.previous && <Txt muted size={12}>Suggested load · {loadWithUnit(guidance.suggested_load_kg,guidance.previous.unit)}</Txt>}
            {!alpha && exercise.prescription?.instructions && <Txt muted size={12}>{exercise.prescription.instructions}</Txt>}
            <Txt muted size={12}>{alpha?`${measurementConvention(unit)}. RIR means reps you could still do with good form. The target is guidance; actual RIR is optional and stays unknown if blank.`:timed?'Enter actual time or distance, then tick Done.':'Enter actual load and reps, then tick Done.'}</Txt>
            {alpha && <View style={{ gap: 4 }}>
              <Txt muted size={12}>Actual RIR (optional, one per set)</Txt>
              {rows.map((row,index)=>(
                <Row key={row.id}>
                  <Txt muted size={12} style={{ flex: 1 }}>{setLabel(index)}</Txt>
                  <TextInput
                    accessibilityLabel={`Actual RIR for ${setLabel(index)} (optional)`}
                    value={row.rir||''}
                    editable={!disabled&&!saving}
                    onChangeText={value=>edit(index,'rir',value)}
                    keyboardType="numeric"
                    maxLength={3}
                    placeholder="—"
                    placeholderTextColor={c.muted}
                    underlineColorAndroid="transparent"
                    style={{ width: 64, minHeight: 40, textAlign: 'center', color: c.text, fontSize: 15, fontFamily: font.medium, borderWidth: 1, borderColor: c.line, borderRadius: 10, paddingVertical: 6 }}
                  />
                </Row>
              ))}
              <Txt muted size={11}>Leave blank if unknown. Prescribed RIR stays separate from actual RIR.</Txt>
            </View>}
          </View>}
          <Notice error text={localError || error} />
          <Txt muted size={11} numberOfLines={1} style={{ minHeight: 16 }}>{dirty?(draftStatus==='saved'?'Draft saved on this phone.':draftStatus==='failed'?'Could not save phone draft.':'Saving phone draft…'):''}</Txt>
          {dirty && baseRevision!==revision && <>
            <Txt muted>Saved on the server</Txt>
            {saved?.sets?.map((set,i)=><Txt key={set.id ?? i} muted size={12}>{i+1}. {set.reps ?? '—'} reps · {set.weight ?? '—'} · {set.completed?'Done':'Open'}</Txt>)}
            <Button title="Keep my edits against the latest version" secondary onPress={()=>{setBaseRevision(revision);setLocalError('Review your edits, then save to confirm.');}} />
          </>}
          {alpha && unit && unit!=='kg_total' && unit!=='kg_stack' && <Txt muted size={12}>{measurementConvention(unit)}</Txt>}
          {alpha && exercise.prescription?.measurement_unit==='band_setup' && <Input label={`${exercise.name}, actual band and anchor setup`} value={rows[0]?.setup_note || ''} editable={!disabled && !saving} onChangeText={s=>edit(0,'setup_note',s)} />}
          {saved && !saved.sets && saved.sets_completed == null && (
            <Notice text="Previously completed without set details. Recording sets will replace that earlier completion." />
          )}
          {alpha && <><Txt bold size={14}>Working sets</Txt>{sameWorkingPrescription && <Txt muted size={12}>{targetSummary(workingTargets[0])}{workingTargets[0]?.rir==null?'':` · ${workingTargets[0].rir} RIR`}</Txt>}</>}
          <View
            style={{
              flexDirection: "row",
              alignItems: "center",
              paddingVertical: 4,
            }}
          >
            <Txt muted size={12} style={{ width: 36 }}>
              Set
            </Txt>
            {!timed && (!unweighted || alpha) && (
              <Txt muted size={12} style={{ flex: 1, textAlign: "center" }}>
                {alpha && unit==='bodyweight'?'Weight':alpha && unit==='band_setup'?'Setup':alpha && unit==='kg_per_hand'?'kg/hand':alpha && unit==='kg_assistance'?'Assist kg':alpha && unit==='kg_added'?'Added kg':alpha && unit==='kg_stack'?'Stack kg':'Weight (kg)'}
              </Txt>
            )}
            <Txt muted size={12} style={{ flex: 1, textAlign: "center" }}>
              {timed ? "Seconds" : "Reps"}
            </Txt>
            {endurance && <Txt muted size={12} style={{ flex: 1, textAlign: 'center' }}>Metres</Txt>}
            <Txt muted size={12} style={{ width: 48, textAlign: "center" }}>
              Done
            </Txt>
          </View>
          {rows.map((row,index)=>({row,index})).filter(({index})=>!alpha||exercise.prescription?.targets[index]?.set_type!=='warmup').map(({row,index}) => (
            <View key={row.id}>
            {alpha && !sameWorkingPrescription && exercise.prescription?.targets[index]?.set_type==='working' && <Txt muted size={11}>{targetSummary(exercise.prescription.targets[index])}{exercise.prescription.targets[index].rir==null?'':` · aim for ${exercise.prescription.targets[index].rir} RIR`}</Txt>}
            <View
              style={{
                flexDirection: "row",
                alignItems: "center",
                borderTopWidth: 1,
                borderColor: c.line,
                minHeight: 52,
              }}
            >
              <Txt size={15} style={{ width: 36 }}>
                {alpha
                  ? (exercise.prescription?.targets[index]?.set_type==='warmup'?'W':'')+exercise.prescription!.targets.slice(0,index+1).filter(t=>t.set_type===exercise.prescription!.targets[index].set_type).length
                  : index+1}
              </Txt>
              {unweighted && <Txt muted size={12} style={{flex:1,textAlign:'center'}}>{unit==='bodyweight'?'Bodyweight':'Band'}</Txt>}
              {fields.filter(field=>field!=='rir').map((field) => (
                <TextInput
                  key={field}
                  ref={inputRef(`${index}-${field}`)}
                  accessibilityLabel={`${exercise.name}, set ${index + 1}, ${field === "weight" ? "weight in kilograms" : field === 'distance_m' ? 'distance in metres' : field === 'rpe' ? 'effort out of ten' : field}`}
                  editable={!disabled && !saving}
                  value={row[field as "weight" | "reps" | "seconds" | "distance_m" | "rpe" | "rir"] || ''}
                  onChangeText={(value) =>
                    edit(index, field as "weight" | "reps" | "seconds" | "distance_m" | "rpe" | "rir", value)
                  }
                  keyboardType={
                    field === "weight" || field === "distance_m" ? "decimal-pad" : "numeric"
                  }
                  maxLength={field === "weight" || field === 'distance_m' ? 8 : 5}
                  placeholder={field === "weight" ? (exercise.prescription?.targets[index]?.load_kg != null ? String(exercise.prescription.targets[index].load_kg) : "—") : field === 'distance_m' ? 'm' : field === 'seconds' ? 's' : exercise.prescription?.targets[index]?.reps_min != null ? `${exercise.prescription.targets[index].reps_min}${exercise.prescription.targets[index].reps_max !== exercise.prescription.targets[index].reps_min ? `–${exercise.prescription.targets[index].reps_max}` : ''}` : 'reps'}
                  placeholderTextColor={c.muted}
                  underlineColorAndroid="transparent"
                  style={{
                    flex: 1,
                    minWidth: 0,
                    minHeight: 48,
                    textAlign: "center",
                    color: c.text,
                    fontSize: 16,
                    fontFamily: font.medium,
                    paddingVertical: 8,
                    paddingHorizontal: 8,
                    borderWidth: 0,
                    backgroundColor: "transparent",
                  }}
                />
              ))}
              <Pressable
                accessibilityRole="checkbox"
                accessibilityLabel={`${exercise.name}, set ${index + 1} complete`}
                accessibilityState={{ checked: row.completed, disabled: disabled || saving, busy: saving }}
                disabled={disabled || saving}
                onPress={() => {
                  delete confirmedInput.current[index];
                  void save(
                    rows.map((item, i) =>
                      i === index
                        ? { ...item, completed: !item.completed }
                        : item,
                    ), index,
                  );
                }}
                style={{
                  minWidth: 48,
                  minHeight: 48,
                  alignItems: "center",
                  justifyContent: "center",
                }}
              >
                {saving ? <ActivityIndicator size="small" color={c.lime} /> : <Icon
                  name={row.completed ? "checkbox" : "square-outline"}
                  color={row.completed ? c.lime : c.muted}
                  size={26}
                />}
              </Pressable>
            </View>
            </View>
          ))}
          {alpha && rows.some((row,index)=>exercise.prescription?.targets[index]?.set_type==='working'&&!row.completed) &&
            <Button title="Complete all sets" secondary disabled={disabled||saving} onPress={()=>{
              const remaining=rows.map((row,index)=>exercise.prescription?.targets[index]?.set_type==='working'?{...row,completed:true}:row);
              const invalid=remaining.findIndex((row,index)=>!rows[index].completed && row.completed && !validActual(row));
              if(invalid>=0){setLocalError(`Set ${invalid+1}: enter valid actual weight and reps before completing all sets.`);return;}
              void save(remaining);
            }} />}
          {warmupCount>0 && <Pressable accessibilityRole="button" accessibilityLabel="Warm-up sets" accessibilityState={{expanded:showWarmups}} onPress={()=>{setShowWarmups(!showWarmups);setWarmupLoggingNA(false);}} style={{minHeight:44,justifyContent:'center'}}>
            <Row><Txt bold size={13} style={{flex:1}}>Warm-up · {warmupCount} sets</Txt><Txt muted size={12}>{warmupLoggingNA?'Logging N/A':'Optional'}</Txt><Icon name={showWarmups?'chevron-up':'chevron-down'} color={c.muted} /></Row>
          </Pressable>}
          {showWarmups && sameWarmupPrescription && <Txt muted size={12}>{targetSummary(warmupTargets[0])}</Txt>}
          {showWarmups && <Pressable accessibilityRole="button" accessibilityLabel="Warm-up logging N/A" onPress={()=>{setWarmupLoggingNA(true);setShowWarmups(false);}} style={{minHeight:36,justifyContent:'center'}}><Txt muted size={12}>N/A for logging</Txt></Pressable>}
          {showWarmups && rows.map((row,index)=>({row,index})).filter(({index})=>exercise.prescription?.targets[index]?.set_type==='warmup').map(({row,index})=><View key={row.id}>
            {!sameWarmupPrescription && <Txt muted size={11}>{targetSummary(exercise.prescription!.targets[index])}</Txt>}
            <View style={{flexDirection:'row',alignItems:'center',borderTopWidth:1,borderColor:c.line,minHeight:48}}>
            <Txt style={{width:36}}>{index+1}</Txt>
            {unweighted && <Txt muted size={12} style={{flex:1,textAlign:'center'}}>{unit==='bodyweight'?'Bodyweight':'Band'}</Txt>}
            {fields.filter(field=>field!=='rir').map(field=><TextInput key={field} ref={inputRef(`${index}-${field}`)} accessibilityLabel={`${exercise.name}, warm-up ${index+1}, ${field}`} editable={!disabled&&!saving} value={row[field as 'weight'|'reps']||''} onChangeText={value=>edit(index,field as 'weight'|'reps',value)} keyboardType={field==='weight'?'decimal-pad':'numeric'} placeholder={field==='weight'?'—':`${exercise.prescription?.targets[index]?.reps_min ?? 'reps'}`} placeholderTextColor={c.muted} style={{flex:1,minHeight:48,textAlign:'center',color:c.text,fontSize:16,fontFamily:font.medium}} />)}
            <Pressable accessibilityRole="checkbox" accessibilityLabel={`${exercise.name}, warm-up ${index+1} complete`} accessibilityState={{checked:row.completed}} disabled={disabled||saving} onPress={()=>{delete confirmedInput.current[index];void save(rows.map((item,i)=>i===index?{...item,completed:!item.completed}:item),index);}} style={{width:48,minHeight:48,alignItems:'center',justifyContent:'center'}}><Icon name={row.completed?'checkbox':'square-outline'} color={row.completed?c.lime:c.muted} size={26} /></Pressable>
            </View>
          </View>)}
          {onPrepareControls && showGuidance && <Button title="Use lock-screen controls" secondary icon="notifications-outline" disabled={disabled || saving} onPress={() => void (async () => {
            try { await onPrepareControls(serializeSets(rows), baseRevision); preparedDiscard.current=false; setLocalError(''); setControlMessage('Controls ready. The lock-screen tick confirms these values.'); }
            catch (failure) { setLocalError(failure instanceof Error ? failure.message : 'Could not enable controls.'); }
          })()} />}
          {!!controlMessage && <Notice text={controlMessage} />}
          {(!!error || (dirty && baseRevision !== revision)) && (
            <Button
              title="Reload saved sets"
              secondary
              disabled={disabled}
              onPress={() => {
                clearEditedFields();
                setRows(initialSets(exercise, saved, seededPrevious, recommendation));
                setBaseRevision(revision);
                setDirty(false);
                if(draftScope)void writeWorkoutDraft(draftScope,null).catch(()=>{});
                onReload();
              }}
            />
          )}
          {!alpha && <Row>
            <Pressable
              accessibilityRole="button"
              accessibilityLabel={`Add set to ${exercise.name}`}
              disabled={disabled || rows.length >= 30}
              style={{
                minHeight: 44,
                justifyContent: "center",
                flex: 1,
                opacity: rows.length >= 30 ? 0.4 : 1,
              }}
              onPress={() => {
                setRows((old) => [
                  ...old,
                  {
                    id: randomUUID(),
                    weight: "",
                    reps: "",
                    seconds: "",
                    distance_m: "",
                    rpe: "",
                    completed: false,
                  },
                ]);
                setDirty(true);
              }}
            >
              <Txt bold size={13} style={{ color: c.lime }}>
                + Add set
              </Txt>
            </Pressable>
            {rows.length > planned && !rows[rows.length - 1].completed && (
              <Pressable
                accessibilityRole="button"
                disabled={disabled}
                style={{ minHeight: 44, justifyContent: "center" }}
                onPress={() => {
                  setRows((old) => old.slice(0, -1));
                  setDirty(true);
                }}
              >
                <Txt muted size={12}>
                  Remove extra set
                </Txt>
              </Pressable>
            )}
          </Row>}
          {dirty && (
            <>
              <Button
                title="Save changes"
                secondary
                loading={disabled}
                onPress={() => void save(rows)}
              />
            </>
          )}
        </>
      )}
    </Card>
  );
}
