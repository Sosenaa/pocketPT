import { useState } from "react";
import { View } from "react-native";
import type { CoachingProfile, TrainingTarget } from "./types";
import { Button, Input, Row, Txt } from "./ui";
import { loadWithUnit } from "./coachingUnits";

export const trainingDays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
export const coachingDefault: CoachingProfile = {
  primary_goal: "maintenance", sport: "resistance", experience: "beginner",
  available_days: ["Monday", "Wednesday", "Friday"],
  specific_focus: "", secondary_goal: "", baseline: "", equipment: "", limitations: "", event_type: "", event_date: null,
  primary_priority_kind: '', primary_priority: '', secondary_priority_kind: '', secondary_priority: '',
};
export const goalNames: Record<string, string> = {
  strength: "Strength", hypertrophy: "Build muscle", endurance: "Endurance", maintenance: "Maintain fitness", mixed: "Mixed goals",
};
export function targetLabel(t: TrainingTarget, unit?: string | null) {
  const parts = [
    t.reps_min != null ? `${t.reps_min}${t.reps_max !== t.reps_min ? `–${t.reps_max}` : ""} reps` : "",
    loadWithUnit(t.load_kg, unit) ?? "",
    t.seconds != null ? `${t.seconds} s` : "",
    t.distance_m != null ? `${t.distance_m} m` : "",
  ].filter(Boolean);
  return `${parts.join(" · ")} · ${t.effort} · ${t.rest_seconds}s rest`;
}

export function CoachingProfileForm({ value, onChange }: { value: CoachingProfile; onChange: (v: CoachingProfile) => void }) {
  const [specific, setSpecific] = useState(!!(value.specific_focus || value.primary_priority || value.secondary_priority || value.event_type || value.baseline || value.limitations));
  const set = <K extends keyof CoachingProfile>(key: K, next: CoachingProfile[K]) => {
    onChange({ ...value, [key]: next });
  };
  return <>
    <Txt bold>Your training goal</Txt>
    <Row style={{ flexWrap: "wrap" }}>
      {Object.entries(goalNames).map(([key, title]) => <Button key={key} title={title} secondary={value.primary_goal !== key} onPress={() => {
        const sport = key === 'strength' || key === 'hypertrophy' ? 'resistance'
          : key === 'endurance' && value.sport === 'resistance' ? 'running' : value.sport;
        onChange({ ...value, primary_goal: key, sport });
      }} />)}
    </Row>
    <Txt bold>Activity</Txt>
    <Row style={{ flexWrap: "wrap" }}>
      {[['resistance', 'Weights'], ['running', 'Running'], ['cycling', 'Cycling'], ['swimming', 'Swimming'], ['triathlon', 'Triathlon'], ['other', 'Other']].map(([key, title]) =>
        <Button key={key} title={title} secondary={value.sport !== key} onPress={() => {
          const primary_goal = key === 'resistance' && value.primary_goal === 'endurance' ? 'maintenance'
            : key !== 'resistance' && (value.primary_goal === 'strength' || value.primary_goal === 'hypertrophy')
              ? 'endurance' : value.primary_goal;
          onChange({ ...value, sport: key, primary_goal });
        }} />)}
    </Row>
    <Txt bold>Your experience in this activity</Txt>
    <Row style={{ flexWrap: "wrap" }}>{["beginner", "intermediate", "advanced"].map(key => <Button key={key} title={key} secondary={value.experience !== key} onPress={() => set("experience", key)} />)}</Row>
    <Txt bold>Days that work for you</Txt>
    <Row style={{ flexWrap: "wrap" }}>{trainingDays.map(day => <Button key={day} title={day.slice(0, 3)} secondary={!value.available_days.includes(day)} onPress={() => set("available_days", value.available_days.includes(day) ? value.available_days.filter(d => d !== day) : [...value.available_days, day])} />)}</Row>
    {value.session_minutes != null && <Txt muted>Saved session limit · {value.session_minutes} min per training day</Txt>}
    <Button title={specific ? "Hide specific focus" : "+ Add a specific focus or event"} secondary onPress={() => setSpecific(!specific)} />
    {specific && <View style={{ gap: 12 }}>
      {value.primary_goal === 'hypertrophy' ? <>
        <Txt bold>Primary priority (optional)</Txt>
        <Row style={{ flexWrap: 'wrap' }}>{[['exercise_performance','Improve a lift'],['muscle_development','Develop a muscle group']].map(([kind,label])=><Button key={kind} title={label} secondary={value.primary_priority_kind !== kind} onPress={()=>set('primary_priority_kind',kind as 'exercise_performance'|'muscle_development')} />)}</Row>
        <Input label="What do you want to prioritise?" placeholder="Barbell bench press or shoulders" value={value.primary_priority || ''} onChangeText={s=>set('primary_priority',s)} />
        <Txt bold>Secondary priority (optional)</Txt>
        <Row style={{ flexWrap: 'wrap' }}>{[['exercise_performance','Improve a lift'],['muscle_development','Develop a muscle group']].map(([kind,label])=><Button key={kind} title={label} secondary={value.secondary_priority_kind !== kind} onPress={()=>set('secondary_priority_kind',kind as 'exercise_performance'|'muscle_development')} />)}</Row>
        <Input label="Secondary focus" placeholder="Shoulders or incline press" value={value.secondary_priority || ''} onChangeText={s=>set('secondary_priority',s)} />
        <Txt muted size={12}>Leave these blank for balanced muscle development. Your coach will treat a lift goal differently from a muscle-building focus.</Txt>
      </> : <Input label="Anything specific? (optional)" placeholder="Bench press, shoulders, a first 5K…" value={value.specific_focus} onChangeText={s => set("specific_focus", s)} />}
      {value.primary_goal === 'strength' && <Row style={{ flexWrap: "wrap" }}>{['Squat', 'Bench press', 'Deadlift', 'Powerlifting total'].map(s => <Button key={s} title={s} secondary={value.specific_focus !== s} onPress={() => set('specific_focus', s)} />)}</Row>}
      <Input label="Secondary goal (optional)" placeholder="Build muscle first, maintain running second" value={value.secondary_goal} onChangeText={s => set("secondary_goal", s)} />
      <Input label="Event or contest type (optional)" placeholder="Marathon, sprint triathlon, bodybuilding…" value={value.event_type} onChangeText={s => set("event_type", s)} />
      {!!value.event_type && <Input label="Event date (YYYY-MM-DD)" value={value.event_date || ""} onChangeText={s => set("event_date", s || null)} />}
      <Input label="What can you comfortably do now? (optional)" placeholder="Weekly runs, longest run, recent lifts, swim confidence…" multiline value={value.baseline} onChangeText={s => set("baseline", s)} />
      <Input label="Equipment or access (optional)" placeholder="Bike, pool, specific weights…" value={value.equipment} onChangeText={s => set("equipment", s)} />
      <Input label="Anything affecting your training? (optional)" placeholder="Recovery, limitations, advice from your clinician…" multiline value={value.limitations} onChangeText={s => set("limitations", s)} />
      <Txt muted size={12}>Unknown starting numbers are fine. Your coach can use a manageable introductory session or ask a focused question.</Txt>
    </View>}
  </>;
}
