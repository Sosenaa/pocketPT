export type TrainingStrategy = {phase: string; rationale: string; progression: {increase: string; hold: string; reduce: string}; workload_budget?: {counting: string}};
export type TrainingAudit = {policy_version: string; counting_note: string; time_note: string;
  sources?: {id: string; title: string; url: string}[];
  weeks: {week: number; groups?: Record<string,{direct_sets:number; supporting_sets:number; equivalent_sets:number; frequency:number}> | null; muscles: Record<string,{direct_sets:number; supporting_sets:number; equivalent_sets:number; frequency:number}>}[]};
export default function TrainingAuditSummary({audit,strategy,week}: {audit?: TrainingAudit; strategy?: TrainingStrategy; week:number}) {
  const current = audit?.weeks.find(w => w.week === week);
  if (!audit || !current) return null;
  return <section aria-label="Calculated weekly workload">
    <h3>Weekly workload · {strategy?.phase || 'Planned'}</h3>
    {strategy && <p>{strategy.rationale}</p>}
    <div style={{overflowX:'auto'}}><table><thead><tr><th>Muscle</th><th>Direct sets</th><th>Supporting sets</th><th>Estimated sets</th><th>Days</th></tr></thead><tbody>
      {Object.entries(current.groups || current.muscles).map(([name,m]) => <tr key={name}><td>{name.replace(/_/g,' ')}</td><td>{m.direct_sets}</td><td>{m.supporting_sets}</td><td>{m.equivalent_sets}</td><td>{m.frequency}</td></tr>)}
    </tbody></table></div>
    <p>{strategy?.workload_budget?.counting || audit.counting_note}</p>
    {strategy && <dl><dt>When to progress</dt><dd>{strategy.progression.increase}</dd><dt>When to repeat</dt><dd>{strategy.progression.hold}</dd><dt>When to reduce</dt><dd>{strategy.progression.reduce}</dd></dl>}
    <p>{audit.time_note}</p><small>Evidence policy {audit.policy_version}. Benchmarks do not establish your individual optimal dose.</small>
    <ul>{audit.sources?.map(s => <li key={s.id}><a href={s.url} target="_blank" rel="noopener noreferrer">{s.title}</a></li>)}</ul>
  </section>;
}
