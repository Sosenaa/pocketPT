import { useEffect, useState } from "react";
import { Pressable, TextInput, View } from "react-native";
import { randomUUID } from "expo-crypto";
import type { Exercise, ExerciseCompletion, LoggedSet } from "./types";
import { Button, Card, Icon, Notice, Row, Txt, c, confirm, font, num } from "./ui";
import { Thumbnail, photos } from "./visuals";
import { targetLabel } from "./CoachingProfileForm";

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
}) {
  const [showGuidance, setShowGuidance] = useState(false);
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
    setRows((old) =>
      old.map((row, i) => (i === index ? { ...row, [key]: value } : row)),
    );
    setDirty(true);
  }
  async function save(next: DraftSet[]) {
    const result = await onSave(serializeSets(next), baseRevision);
    if (result) {
      setRows(initialSets(exercise, result, previous));
      setBaseRevision(result.revision || 0);
      setDirty(false);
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
          <Thumbnail source={photos.equipment} size={48} />
          <View style={{ flex: 1, gap: 3 }}>
            <Txt bold size={16}>
              {exercise.name}
              {exercise.prescription?.optional ? ' · Optional' : ''}
            </Txt>
            <Txt muted size={12}>
              {exercise.prescription ? `${exercise.prescription.targets.length} ${timed ? 'intervals' : 'sets'}` : `Target: ${exercise.reps}`}
              {timed || exercise.prescription ? "" : " reps per set"}
            </Txt>
          </View>
          <Txt muted size={12}>
            {done} / {rows.length}
          </Txt>
          <Icon
            name={open ? "chevron-up" : "chevron-forward"}
            size={18}
            color={c.muted}
          />
        </Row>
      </Pressable>
      {onReplace && <Pressable accessibilityRole="button" accessibilityLabel={`Replace ${exercise.name}`} accessibilityState={{ disabled: !canReplace }} disabled={!canReplace}
        onPress={() => dirty ? confirm('Replace this exercise?', 'Unsaved edits to this exercise will be discarded if you choose a replacement.', onReplace) : onReplace()}
        style={{ width: 44, minHeight: 48, alignItems: 'center', justifyContent: 'center', opacity: canReplace ? 1 : 0.35 }}>
        <Icon name="refresh-outline" size={20} color={c.lime} />
      </Pressable>}
      </Row>
      {open && (
        <>
          {exercise.adjustment && <Notice text={exercise.adjustment.reason} />}
          {exercise.prescription && <>
            <Pressable accessibilityRole="button" accessibilityLabel={`Technique and targets for ${exercise.name}`} accessibilityState={{ expanded: showGuidance }} onPress={() => setShowGuidance(!showGuidance)} style={{ minHeight: 44, justifyContent: 'center' }}>
              <Txt muted size={12}>Technique & targets {showGuidance ? '⌃' : '⌄'}</Txt>
            </Pressable>
            {showGuidance && <View style={{ gap: 6 }}>
              <Txt muted size={13}>{exercise.prescription.instructions}</Txt>
              {exercise.prescription.targets.map((target, i) => <Txt key={i} muted size={11}>{i + 1}: {targetLabel(target)}</Txt>)}
              <Txt muted size={11}>Log actual results below. RIR = reps left; RPE = effort out of 10.</Txt>
            </View>}
          </>}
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
            {endurance && <><Txt muted size={12} style={{ flex: 1, textAlign: 'center' }}>Metres</Txt><Txt muted size={12} style={{ flex: 1, textAlign: 'center' }}>RPE / 10</Txt></>}
            {exercise.prescription && !timed && <Txt muted size={12} style={{ flex: 1, textAlign: 'center' }}>RPE / 10</Txt>}
            <Txt muted size={12} style={{ width: 48, textAlign: "center" }}>
              Done
            </Txt>
          </View>
          {rows.map((row, index) => (
            <View key={row.id}>
            {exercise.prescription?.targets[index] && <Txt muted size={11} style={{ paddingVertical: 5 }}>Target {index + 1}: {targetLabel(exercise.prescription.targets[index]).split(' · ').filter(part => /reps$| kg$| s$| m$/.test(part)).join(' · ')}</Txt>}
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
              {(!timed ? exercise.prescription ? ["weight", "reps", "rpe"] : ["weight", "reps"] : endurance ? ["seconds", "distance_m", "rpe"] : ["seconds"]).map((field) => (
                <TextInput
                  key={field}
                  accessibilityLabel={`${exercise.name}, set ${index + 1}, ${field === "weight" ? "weight in kilograms" : field === 'distance_m' ? 'distance in metres' : field === 'rpe' ? 'effort out of ten' : field}`}
                  editable={!disabled}
                  value={row[field as "weight" | "reps" | "seconds" | "distance_m" | "rpe"]}
                  onChangeText={(value) =>
                    edit(index, field as "weight" | "reps" | "seconds" | "distance_m" | "rpe", value)
                  }
                  keyboardType={
                    field === "weight" || field === "distance_m" || field === "rpe" ? "decimal-pad" : "number-pad"
                  }
                  selectTextOnFocus
                  maxLength={field === "weight" || field === 'distance_m' ? 8 : 5}
                  placeholder={field === "weight" ? "kg" : field === 'distance_m' ? 'm' : field === 'rpe' ? '1–10' : field === 'seconds' ? 's' : field}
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
                    borderWidth: 0,
                    backgroundColor: "transparent",
                  }}
                />
              ))}
              <Pressable
                accessibilityRole="checkbox"
                accessibilityLabel={`${exercise.name}, set ${index + 1} complete`}
                accessibilityState={{ checked: row.completed, disabled }}
                disabled={disabled}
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
                <Icon
                  name={row.completed ? "checkbox" : "square-outline"}
                  color={row.completed ? c.lime : c.muted}
                  size={26}
                />
              </Pressable>
            </View>
            </View>
          ))}
          <Notice error text={error} />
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
