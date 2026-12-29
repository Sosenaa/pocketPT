import { useEffect, useRef, useState } from "react";
import { ActivityIndicator, Pressable, TextInput, View } from "react-native";
import { randomUUID } from "expo-crypto";
import type { Exercise, ExerciseCompletion, LoggedSet } from "./types";
import type { ComparableSets, WorkoutRecommendation } from "./contracts/tracking";
import { Button, Card, Icon, Input, Notice, Row, Txt, c, confirm, font, num } from "./ui";
import {loadWithUnit,measurementConvention} from './coachingUnits';
import { targetLabel } from "./CoachingProfileForm";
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
  if(recommendation.status==='recovery_hold')return recommendation.message;
  const sentences=recommendation.message.match(/[^.!?]+[.!?]?/g)?.map(sentence=>sentence.trim()) ?? [];
  return sentences.reverse().find(sentence=>/^(Try|Consider|Aim|Confirm|Avoid|Repeat)\b/i.test(sentence)
    && !/^Repeat manageable work within the planned targets/i.test(sentence)) ?? null;
}
export function initialSets(
  exercise: Exercise,
  saved?: ExerciseCompletion,
  previous?: LoggedSet[],
): DraftSet[] {
  const alpha=exercise.prescription?.alpha_policy==='pocketpt.private-alpha.stage84.v1';
  if (saved?.sets)
    return saved.sets.map((item) => {
      const {rir,setup_note,...rest}=item;
      return ({
      ...rest,
      weight: text(item.weight),
      reps: text(item.reps),
      seconds: text(item.seconds),
      distance_m: text(item.distance_m),
      rpe: text(item.rpe),
      ...(alpha?{rir:text(rir),setup_note:setup_note || ''}:{}),
    });});
  if(alpha)return exercise.prescription!.targets.map((_,i)=>({id:`set-${i+1}`,weight:'',reps:'',seconds:'',distance_m:'',rpe:'',rir:'',setup_note:'',completed:false}));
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
  const [showSetDetails,setShowSetDetails]=useState<number|null>(null);
  const [controlMessage, setControlMessage] = useState('');
  const [localError, setLocalError] = useState(''), [saving, setSaving] = useState(false);
  const savingLock = useRef(false);
  const confirmedInput = useRef<Record<number,string>>({});
  const inputs = useRef<Record<string, TextInput | null>>({});
  const [rows, setRows] = useState(() =>
      initialSets(exercise, saved, previous),
    ),
    [dirty, setDirty] = useState(false);
  const revision = saved?.revision || 0;
  const alpha=exercise.prescription?.alpha_policy==='pocketpt.private-alpha.stage84.v1';
  const unit=exercise.prescription?.measurement_unit;
  const guidance = saved && recommendation?.status!=='recovery_hold' ? undefined : recommendation;
  const progression=conciseProgression(guidance);
  const safetyAdjustment=exercise.adjustment?.reason && /recover|pain|injur|concern|hold|stop/i.test(exercise.adjustment.reason)
    ? exercise.adjustment.reason : null;
  const lastPerformance = guidance?.previous ?? comparable;
  const unweighted=alpha && ['bodyweight','band_setup'].includes(exercise.prescription?.measurement_unit || '');
  const [baseRevision, setBaseRevision] = useState(revision);
  const [recovered,setRecovered]=useState(false);
  const [persisted,setPersisted]=useState(false);
  const dirtyRef=useRef(dirty);dirtyRef.current=dirty;
  useEffect(()=>{
    if(!draftScope || disabled || recovered)return;
    let active=true;
    void readWorkoutDraft(draftScope).then(draft=>{
      if(!active || dirtyRef.current || !draft || !Array.isArray(draft.rows))return;
      const expected=initialSets(exercise,saved,previous);
      if(draft.rows.length!==expected.length || !draft.rows.every((row:DraftSet,i:number)=>row.id===expected[i].id))return;
      setRows(draft.rows);setBaseRevision(draft.revision);setDirty(true);setPersisted(true);
    }).catch(()=>{}).finally(()=>{if(active)setRecovered(true);});
    return()=>{active=false;};
  },[draftScope,disabled,recovered,exercise,saved,previous]);
  useEffect(()=>{
    if(!draftScope || !dirty)return;
    setPersisted(false);
    let active=true;
    void writeWorkoutDraft(draftScope,{rows,revision:baseRevision}).then(()=>{if(active)setPersisted(true);}).catch(()=>{});
    return()=>{active=false;};
  },[draftScope,dirty,rows,baseRevision]);
  const resetVersion = JSON.stringify([exercise, saved, previous]);
  const lastResetVersion = useRef(resetVersion);
  useEffect(() => {
    if (!dirty && lastResetVersion.current !== resetVersion) {
      lastResetVersion.current = resetVersion;
      setRows(initialSets(exercise, saved, previous));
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
  function validActual(row:DraftSet) {
    const reps=num(row.reps);
    if(!row.reps.trim()||!Number.isInteger(reps)||reps<1||reps>1000)return false;
    if(unweighted)return exercise.prescription?.measurement_unit!=='band_setup'||!!row.setup_note?.trim();
    return !!row.weight.trim()&&Number.isFinite(num(row.weight))&&num(row.weight)>=0&&num(row.weight)<=2000;
  }
  function confirmActual(index:number) {
    if(!alpha||disabled||savingLock.current||rows[index].completed||!validActual(rows[index]))return;
    const signature=[rows[index].weight,rows[index].reps,rows[index].setup_note].join('|');
    if(confirmedInput.current[index]===signature)return;
    confirmedInput.current[index]=signature;
    void save(rows.map((row,i)=>i===index?{...row,completed:true}:row),index);
  }
  function edit(
    index: number,
    key: "weight" | "reps" | "seconds" | "distance_m" | "rpe" | "rir",
    value: string,
  ) {
    delete confirmedInput.current[index];
    void discardPreparedExercise(exercise.exercise_id).catch(() => {});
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
    for (let i = 0; i < next.length; i++) {
      if (!next[i].completed) continue;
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
      const result = await onSave(serializeSets(next), baseRevision);
      if (result) {
        setRows(initialSets(exercise, result, previous));
        setBaseRevision(result.revision || 0);
        setDirty(false);
        if(draftScope)void writeWorkoutDraft(draftScope,null).catch(()=>{});
        if(toggled!=null)onConfirmedSet?.(toggled,tapped,result.sets?.[toggled]?.completed===true);
      } else if(toggled!=null)delete confirmedInput.current[toggled];
    } catch (failure) {
      if(toggled!=null)delete confirmedInput.current[toggled];
      setRows(next.map((row,index)=>index===toggled?{...row,completed:rows[index].completed}:row));setDirty(true);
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
      {!open && guidance?.status==='recovery_hold' && <Notice text={guidance.message} />}
      {open && (
        <>
          {progression && <Txt size={12}>{progression}</Txt>}
          {showGuidance && <View style={{ gap: 6 }}>
            {exercise.adjustment && !safetyAdjustment && <Txt muted>{exercise.adjustment.reason}</Txt>}
            {lastPerformance?.sets[0] && <Txt muted size={12}>Last recorded · {lastPerformance.date} · {lastPerformance.sets[0].reps} reps{lastPerformance.sets[0].weight==null?'':` · ${loadWithUnit(lastPerformance.sets[0].weight,lastPerformance.unit)}`}</Txt>}
            {guidance?.suggested_load_kg!=null && guidance.previous && <Txt muted size={12}>Suggested load · {loadWithUnit(guidance.suggested_load_kg,guidance.previous.unit)}</Txt>}
            {exercise.prescription && <>
              <Txt bold size={13}>Current prescription</Txt>
              {exercise.prescription.targets.map((target, i) => <Txt key={i} muted size={11}>Target {i + 1}: {targetLabel(target, unit)}</Txt>)}
              {exercise.prescription.instructions && <>
                <Txt bold size={12}>Coaching note (not the current load prescription)</Txt>
                <Txt muted size={12}>{exercise.prescription.instructions}</Txt>
              </>}
            </>}
            <Txt muted size={12}>{alpha?`${measurementConvention(unit)}. RIR means reps you could still do with good form. The target is guidance; actual RIR is optional and stays unknown if blank.`:timed?'Enter actual time or distance, then tick Done.':'Enter actual load and reps, then tick Done.'}</Txt>
          </View>}
          <Notice error text={localError || error} />
          {dirty && <Notice text={persisted?'Draft saved on this phone. Confirm it to update your training history.':'Unsaved changes'} />}
          {dirty && baseRevision!==revision && <>
            <Txt muted>Saved on the server</Txt>
            {saved?.sets?.map((set,i)=><Txt key={set.id ?? i} muted size={12}>{i+1}. {set.reps ?? '—'} reps · {set.weight ?? '—'} · {set.completed?'Done':'Open'}</Txt>)}
            <Button title="Keep my edits against the latest version" secondary onPress={()=>{setBaseRevision(revision);setLocalError('Review your edits, then save to confirm.');}} />
          </>}
          {alpha && unit && unit!=='kg_total' && unit!=='kg_stack' && <Txt muted size={12}>{measurementConvention(unit)}</Txt>}
          {alpha && exercise.prescription?.measurement_unit==='band_setup' && <Input label={`${exercise.name}, actual band and anchor setup`} value={rows[0]?.setup_note || ''} editable={!disabled && !saving} onChangeText={s=>{setRows(old=>old.map(r=>({...r,setup_note:s})));setDirty(true);}} />}
          {saved && !saved.sets && saved.sets_completed == null && (
            <Notice text="Previously completed without set details. Recording sets will replace that earlier completion." />
          )}
          {alpha && <><Txt bold size={14}>Working sets</Txt>{sameWorkingPrescription && <Txt muted size={12}>{targetSummary(workingTargets[0])}</Txt>}{workingTargets[0]?.rir!=null && sameWorkingPrescription && <Txt size={12} style={{color:c.lime}}>Aim to leave {workingTargets[0].rir} reps in reserve.</Txt>}</>}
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
                  ref={element => { inputs.current[`${index}-${field}`] = element; }}
                  accessibilityLabel={`${exercise.name}, set ${index + 1}, ${field === "weight" ? "weight in kilograms" : field === 'distance_m' ? 'distance in metres' : field === 'rpe' ? 'effort out of ten' : field}`}
                  editable={!disabled && !saving}
                  value={row[field as "weight" | "reps" | "seconds" | "distance_m" | "rpe" | "rir"] || ''}
                  onChangeText={(value) =>
                    edit(index, field as "weight" | "reps" | "seconds" | "distance_m" | "rpe" | "rir", value)
                  }
                  onEndEditing={()=>confirmActual(index)}
                  onSubmitEditing={()=>confirmActual(index)}
                  keyboardType={
                    field === "weight" || field === "distance_m" ? "decimal-pad" : "numeric"
                  }
                  selectTextOnFocus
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
            {alpha && <Pressable accessibilityRole="button" accessibilityLabel={`Additional details for set ${index+1}`} onPress={()=>setShowSetDetails(showSetDetails===index?null:index)} style={{minHeight:30,justifyContent:'center'}}><Txt muted size={11}>{showSetDetails===index?'Hide details':'Set details'}</Txt></Pressable>}
            {alpha && showSetDetails===index && <><Input label="Actual RIR (optional)" value={row.rir||''} editable={!disabled&&!saving} onChangeText={value=>edit(index,'rir',value)} keyboardType="numeric" /><Txt muted size={11}>Leave blank if unknown.</Txt></>}
            </View>
          ))}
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
            {fields.filter(field=>field!=='rir').map(field=><TextInput key={field} accessibilityLabel={`${exercise.name}, warm-up ${index+1}, ${field}`} editable={!disabled&&!saving} value={row[field as 'weight'|'reps']||''} onChangeText={value=>edit(index,field as 'weight'|'reps',value)} onEndEditing={()=>confirmActual(index)} onSubmitEditing={()=>confirmActual(index)} keyboardType={field==='weight'?'decimal-pad':'numeric'} placeholder={field==='weight'?'—':`${exercise.prescription?.targets[index]?.reps_min ?? 'reps'}`} placeholderTextColor={c.muted} style={{flex:1,minHeight:48,textAlign:'center',color:c.text,fontSize:16,fontFamily:font.medium}} />)}
            <Pressable accessibilityRole="checkbox" accessibilityLabel={`${exercise.name}, warm-up ${index+1} complete`} accessibilityState={{checked:row.completed}} disabled={disabled||saving} onPress={()=>{delete confirmedInput.current[index];void save(rows.map((item,i)=>i===index?{...item,completed:!item.completed}:item),index);}} style={{width:48,minHeight:48,alignItems:'center',justifyContent:'center'}}><Icon name={row.completed?'checkbox':'square-outline'} color={row.completed?c.lime:c.muted} size={26} /></Pressable>
            </View>
            <Pressable accessibilityRole="button" accessibilityLabel={`Additional details for warm-up ${index+1}`} onPress={()=>setShowSetDetails(showSetDetails===index?null:index)} style={{minHeight:30,justifyContent:'center'}}><Txt muted size={11}>{showSetDetails===index?'Hide details':'Set details'}</Txt></Pressable>
            {showSetDetails===index && <Input label="Actual warm-up RIR (optional)" value={row.rir||''} editable={!disabled&&!saving} onChangeText={value=>edit(index,'rir',value)} keyboardType="numeric" />}
          </View>)}
          {onPrepareControls && showGuidance && <Button title="Use lock-screen controls" secondary icon="notifications-outline" disabled={disabled || saving} onPress={() => void (async () => {
            try { await onPrepareControls(serializeSets(rows), baseRevision); setLocalError(''); setControlMessage('Controls ready. The lock-screen tick confirms these values.'); }
            catch (failure) { setLocalError(failure instanceof Error ? failure.message : 'Could not enable controls.'); }
          })()} />}
          {!!controlMessage && <Notice text={controlMessage} />}
          {(!!error || (dirty && baseRevision !== revision)) && (
            <Button
              title="Reload saved sets"
              secondary
              disabled={disabled}
              onPress={() => {
                setRows(initialSets(exercise, saved, previous));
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
