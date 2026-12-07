import { Linking, Pressable, View } from 'react-native';
import type { TrainingAudit, TrainingStrategy } from './types';
import { Row, Txt } from './ui';

export function TrainingAuditSummary({audit, strategy, week}: {audit?: TrainingAudit; strategy?: TrainingStrategy; week: number}) {
  const current = audit?.weeks.find(w => w.week === week);
  if (!current || !audit) return null;
  return <View style={{gap: 10}}>
    <Txt bold>Weekly workload · {strategy?.phase || 'Planned'}</Txt>
    {strategy && <Txt muted size={13}>{strategy.rationale}</Txt>}
    <Row><Txt muted size={11} style={{flex: 1}}>Muscle group</Txt><Txt muted size={11}>Direct / Support / Est. · Days</Txt></Row>
    {Object.entries(current.groups || current.muscles).map(([name, m]) => <Row key={name}>
      <Txt size={12} style={{flex: 1}}>{name.replace(/_/g, ' ')}</Txt>
      <Txt size={12}>{m.direct_sets} / {m.supporting_sets} / {m.equivalent_sets} · {m.frequency}</Txt>
    </Row>)}
    <Txt muted size={11}>{strategy?.workload_budget?.counting || audit.counting_note}</Txt>
    {strategy && <>
      <Txt bold size={13}>When to progress</Txt><Txt muted size={12}>{strategy.progression.increase}</Txt>
      <Txt bold size={13}>When to repeat</Txt><Txt muted size={12}>{strategy.progression.hold}</Txt>
      <Txt bold size={13}>When to reduce</Txt><Txt muted size={12}>{strategy.progression.reduce}</Txt>
    </>}
    <Txt muted size={11}>{audit.time_note}</Txt>
    {current.sessions.filter(s => s.planned_minutes).map(s => <Txt key={s.day_name} muted size={11}>{s.day_name}: approximately {s.estimated_minutes} / {s.planned_minutes} min</Txt>)}
    {!!audit.issues?.length && <Txt muted size={12}>Session changes affect the original workload targets. Review your programme if these changes will continue.</Txt>}
    <Txt muted size={10}>Evidence policy {audit.policy_version}. Benchmarks guide planning; they do not establish your individual optimal dose.</Txt>
    {audit.sources?.map(source => <Pressable key={source.id} accessibilityRole="link" onPress={() => void Linking.openURL(source.url).catch(() => {})} style={{minHeight: 44, justifyContent: 'center'}}><Txt size={12}>{source.title} ↗</Txt></Pressable>)}
  </View>;
}
