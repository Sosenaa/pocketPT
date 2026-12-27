import { useState } from "react";
import { ReportIssue } from "../ReportIssue";
import { TrainingAuditSummary } from '../TrainingAuditSummary';
import { api } from "../api";
import { useAction, useResource } from "../hooks";
import { usePlanGeneration } from '../planGeneration';
import { ProfessorProgress } from '../ProfessorProgress';
import { CoachingProfileForm, goalNames, targetLabel } from "../CoachingProfileForm";
import type { CoachingProfile, CoachingProgramme } from "../types";
import type { ScreenProps } from "../navigation";
import { Button, Card, Input, Loader, Notice, Screen, Txt, confirm } from "../ui";

type Preview = { id: number | null; programme: CoachingProgramme; effective_from?: string };
export default function CoachScreen({ navigation }: ScreenProps<"Coach">) {
  const profile = useResource<CoachingProfile>("trainingCoach/profile");
  const [editing, setEditing] = useState(false), [feedback, setFeedback] = useState("");
  const [preview, setPreview] = useState<Preview | null>(null), [week, setWeek] = useState(1);
  const action = useAction();
  const generation = usePlanGeneration();
  if (generation.active) return <Screen title="Your coach" report={<ReportIssue screen="Your coach" />}>
    <ProfessorProgress stage={generation.stage} goal={profile.data?.primary_goal} review />
  </Screen>;
  return <Screen title="Your coach" onBack={navigation.goBack}
    report={<ReportIssue screen="Your coach" context={{
      recommendations: preview ? [preview.programme.assessment, ...preview.programme.questions] : undefined,
      workouts: preview?.programme.weeks.find(w => w.week === week)?.workouts.map(day => ({
        focus: day.focus, exercises: day.exercises.map(e => ({
          name: e.name, targets: e.targets, recommendations: [e.instructions],
        })),
      })),
      errors: [!!profile.error && "review_load", !!action.error && "review_action"],
    }} />}>
    <Loader loading={profile.loading} error={profile.error} retry={() => void profile.refresh()} />
    {profile.data && <>
      <Card>
        <Txt bold>{goalNames[profile.data.primary_goal]} · {profile.data.sport}</Txt>
        <Txt muted>{profile.data.available_days.map(d => d.slice(0, 3)).join(', ')}</Txt>
        <Button title={editing ? "Cancel changes" : "Edit goal and starting point"} secondary disabled={action.busy} onPress={() => { if (editing) void profile.refresh(); setEditing(!editing); }} />
        {editing && <>
          <CoachingProfileForm value={profile.data} onChange={v => { profile.setData(v); setPreview(null); }} />
          <Button title="Save training details" loading={action.busy} onPress={() => void action.run(async () => {
            await api('trainingCoach/profile', { method: 'PUT', body: profile.data }); setEditing(false);
          })} />
        </>}
      </Card>
      <Card>
        <Txt bold>How has training been going?</Txt>
        <Txt muted>Your coach reviews the actual sets, times, distances and check-ins you’ve saved. Tell us about missed sessions, energy, recovery and anything that felt too easy or too hard.</Txt>
        <Input label="Feedback or answers to your coach" multiline value={feedback} onChangeText={s => { setFeedback(s); setPreview(null); }} />
        <Button title="Review my programme" loading={action.busy} disabled={editing || profile.loading} onPress={() => void action.run(async () => {
          setPreview(null);
          setPreview(await generation.run<Preview>('trainingCoach/review', { body: { feedback }, timeout: 140000 }));
          setWeek(1);
        })} />
      </Card>
    </>}
    <Notice error text={action.error} />
    {preview && <>
      <Card>
        <Txt bold size={21}>{preview.programme.plan_name}</Txt>
        <Txt>{preview.programme.assessment}</Txt>
        {preview.programme.questions.map(q => <Txt key={q}>• {q}</Txt>)}
        {!!preview.id && <Txt muted>Proposed from {preview.effective_from}. Later weeks are provisional. Completed training stays saved.</Txt>}
      </Card>
      {preview.programme.weeks.map(w => <Card key={w.week}>
        <Button title={`Week ${w.week}${week === w.week ? ' · Hide sessions' : ' · View sessions'}`} secondary onPress={() => setWeek(week === w.week ? 0 : w.week)} />
        <Txt>{w.intent}</Txt>
        {week === w.week && <TrainingAuditSummary audit={preview.programme.coaching_metadata?.audit} strategy={preview.programme.strategy} week={w.week} />}
        {week === w.week && w.workouts.map(day => <Card key={day.day_name}>
          <Txt bold>{day.day_name} · {day.focus}{day.exercises.length > 0 && (' · Est. ' + day.duration_minutes + ' min')}</Txt>
          {day.exercises.map(e => <Card key={e.name}>
            <Txt bold>{e.name}</Txt><Txt muted>{e.instructions}</Txt>
            {e.targets.map((t, i) => <Txt key={i} size={12}>{t.repeat} × {targetLabel(t)}</Txt>)}
          </Card>)}
        </Card>)}
      </Card>)}
      {!!preview.id && <Button title="Use this programme" loading={action.busy} onPress={() => confirm('Apply this programme?', `Your new block starts ${preview.effective_from}. Today’s session and earlier results stay saved.`, () => void action.run(async () => {
        await api(`trainingCoach/reviews/${preview.id}/apply`, { method: 'POST', body: {} });
        navigation.navigate('Main', { screen: 'Train' });
      }))} />}
    </>}
  </Screen>;
}
