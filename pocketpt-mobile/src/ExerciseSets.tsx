import { useEffect, useRef, useState } from "react";
import { ActivityIndicator, Pressable, TextInput, View } from "react-native";
import { randomUUID } from "expo-crypto";
import type { Exercise, ExerciseCompletion, LoggedSet } from "./types";
import { Button, Card, Icon, Notice, Row, Txt, c, confirm, font, num } from "./ui";
import { targetLabel } from "./CoachingProfileForm";
import { discardPreparedExercise } from './workoutNotifications';

type DraftSet = {
  id: string;
  weight: string;
  reps: string;
  seconds: string;
  distance_m: string;
  rpe: string;
  completed: boolean;
};
const text = (value: number | null | undefined) =>
  value == null ? "" : String(value);
export function initialSets(
  exercise: Exercise,
  saved?: ExerciseCompletion,
  previous?: LoggedSet[],
): DraftSet[] {
  if (saved?.sets)
    return saved.sets.map((item) => ({
      ...item,
      weight: text(item.weight),
      reps: text(item.reps),
      seconds: text(item.seconds),
      distance_m: text(item.distance_m),
      rpe: text(item.rpe),
    }));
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
  return rows.map((row) => ({
    ...row,
    weight: row.weight.trim() ? num(row.weight) : null,
    reps: row.reps.trim() ? num(row.reps) : null,
    seconds: row.seconds.trim() ? num(row.seconds) : null,
    distance_m: row.distance_m.trim() ? num(row.distance_m) : null,
    rpe: row.rpe.trim() ? num(row.rpe) : null,
  }));
}

export function ExerciseSets({
  exercise,
  saved,
  previous,
  open,
  onToggle,
  disabled,
  error,
  onSave,
  onReload,
  onReplace,
  canReplace = false,
  onPrepareControls,
}: {
  exercise: Exercise;
  saved?: ExerciseCompletion;
  previous?: LoggedSet[];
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
}) {
  const [showGuidance, setShowGuidance] = useState(false);
  const [controlMessage, setControlMessage] = useState('');
  const [localError, setLocalError] = useState(''), [saving, setSaving] = useState(false);
  const savingLock = useRef(false);
  const inputs = useRef<Record<string, TextInput | null>>({});
  const [rows, setRows] = useState(() =>
      initialSets(exercise, saved, previous),
    ),
    [dirty, setDirty] = useState(false);
  const revision = saved?.revision || 0;
  const [baseRevision, setBaseRevision] = useState(revision);
  const previousKey = JSON.stringify(previous);
  useEffect(() => {
    if (!dirty) {
      setRows(initialSets(exercise, saved, previous));
      setBaseRevision(revision);
    }
  }, [
    revision,
    saved?.exercise_id,
    saved?.sets_completed,
    saved?.weight,
    saved?.reps,
    previousKey,
  ]);
  const endurance = !!exercise.prescription && exercise.prescription.kind !== 'resistance' && exercise.prescription.kind !== 'timed';
  const timed = (!!exercise.prescription && exercise.prescription.kind !== 'resistance') || /\b(sec(?:ond)?s?|min(?:ute)?s?)\b|\d\s*s\b/i.test(
      exercise.reps,
    ),
    done = saved?.sets
      ? saved.sets.filter((row) => row.completed).length
      : saved?.sets_completed || 0;
  const planned = Number(saved?.planned_sets || exercise.sets) || 1;
  function edit(
    index: number,
    key: "weight" | "reps" | "seconds" | "distance_m" | "rpe",
    value: string,
  ) {
    void discardPreparedExercise(exercise.exercise_id).catch(() => {});
    setControlMessage('');
    setRows((old) =>
      old.map((row, i) => (i === index ? { ...row, [key]: value } : row)),
    );
    setDirty(true);
    setLocalError('');
  }
  async function save(next: DraftSet[]) {
    if (savingLock.current || disabled) return;
    for (let i = 0; i < next.length; i++) {
      if (!next[i].completed) continue;
      const required = timed ? (endurance && next[i].distance_m.trim() ? ['distance_m'] : ['seconds']) : ['weight', 'reps'];
      for (const key of required as ('weight' | 'reps' | 'seconds' | 'distance_m')[]) {
        const raw = next[i][key], value = num(raw);
        if (!raw.trim() || !Number.isFinite(value) || value < (key === 'weight' ? 0 : 1) || (key === 'reps' && !Number.isInteger(value))) {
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
      }
    } catch (failure) {
      setLocalError(failure instanceof Error ? failure.message : 'Could not save this set. Please try again.');
    } finally {
      savingLock.current = false;
      setSaving(false);
    }
  }
  return (
    <Card style={{ padding: 12, gap: 10 }}>
      <Row>
      <Pressable
        accessibilityRole="button"
        accessibilityLabel={`${exercise.name}, ${done} of ${rows.length} sets logged`}
        accessibilityState={{ expanded: open }}
        onPress={onToggle}
        style={{ minHeight: 58, flex: 1 }}
      >
        <Row>
          <View style={{ flex: 1, gap: 3 }}>
            <Txt bold size={16}>
              {exercise.name}
              {exercise.prescription?.optional ? ' · Optional' : ''}
            </Txt>
            <Txt muted size={12}>
              {done} / {rows.length} {timed ? 'intervals' : 'sets'}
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
      {open && (
        <>
          {showGuidance && <View style={{ gap: 6 }}>
            {exercise.adjustment && <Txt muted>{exercise.adjustment.reason}</Txt>}
            {exercise.prescription && <>
              <Txt muted size={13}>{exercise.prescription.instructions}</Txt>
              {exercise.prescription.targets.map((target, i) => <Txt key={i} muted size={11}>Target {i + 1}: {targetLabel(target)}</Txt>)}
            </>}
            <Txt muted size={12}>{timed ? 'Enter the time or distance you actually completed, then tick Done to save.' : 'Enter the load and reps you actually completed, then tick Done to save each set. Use 0 kg for bodyweight. Only checked sets add to your totals.'}</Txt>
          </View>}
          <Notice error text={localError || error} />
          {saved && !saved.sets && saved.sets_completed == null && (
            <Notice text="Previously completed without set details. Recording sets will replace that earlier completion." />
          )}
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
            {!timed && (
              <Txt muted size={12} style={{ flex: 1, textAlign: "center" }}>
                Weight (kg)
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
          {rows.map((row, index) => (
            <View key={row.id}>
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
                {index + 1}
              </Txt>
              {(!timed ? ["weight", "reps"] : endurance ? ["seconds", "distance_m"] : ["seconds"]).map((field) => (
                <TextInput
                  key={field}
                  ref={element => { inputs.current[`${index}-${field}`] = element; }}
                  accessibilityLabel={`${exercise.name}, set ${index + 1}, ${field === "weight" ? "weight in kilograms" : field === 'distance_m' ? 'distance in metres' : field === 'rpe' ? 'effort out of ten' : field}`}
                  editable={!disabled && !saving}
                  value={row[field as "weight" | "reps" | "seconds" | "distance_m" | "rpe"]}
                  onChangeText={(value) =>
                    edit(index, field as "weight" | "reps" | "seconds" | "distance_m" | "rpe", value)
                  }
                  keyboardType={
                    field === "weight" || field === "distance_m" ? "decimal-pad" : "numeric"
                  }
                  selectTextOnFocus
                  maxLength={field === "weight" || field === 'distance_m' ? 8 : 5}
                  placeholder={field === "weight" ? (exercise.prescription?.targets[index]?.load_kg != null ? String(exercise.prescription.targets[index].load_kg) : "kg") : field === 'distance_m' ? 'm' : field === 'seconds' ? 's' : exercise.prescription?.targets[index]?.reps_min != null ? `${exercise.prescription.targets[index].reps_min}${exercise.prescription.targets[index].reps_max !== exercise.prescription.targets[index].reps_min ? `–${exercise.prescription.targets[index].reps_max}` : ''}` : 'reps'}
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
                onPress={() =>
                  void save(
                    rows.map((item, i) =>
                      i === index
                        ? { ...item, completed: !item.completed }
                        : item,
                    ),
                  )
                }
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
                onReload();
              }}
            />
          )}
          <Row>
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
          </Row>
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
