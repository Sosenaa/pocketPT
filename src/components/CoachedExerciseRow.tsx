import { useRef, useState } from 'react';
import type { ExerciseCompletion, ExercisePerformance, LoggedSet } from '../types/tracking';
import type { TrainingExercise } from './TrainingExerciseRow';

type Props = { exercise: TrainingExercise; saved?: ExerciseCompletion; disabled: boolean; onSave: (value: ExercisePerformance) => Promise<boolean> };
export default function CoachedExerciseRow({ exercise, saved, disabled, onSave }: Props) {
  const p = exercise.prescription!;
  const [rows, setRows] = useState<LoggedSet[]>(() => saved?.sets || p.targets.map((_, i) => ({ id: `set-${i+1}`, weight: null, reps: null, seconds: null, distance_m: null, rpe: null, completed: false })));
  const [baseRevision, setBaseRevision] = useState(saved?.revision || 0), [busy, setBusy] = useState(false), [error, setError] = useState('');
  const canonical = (sets: LoggedSet[] | undefined) => sets ? JSON.stringify(sets.map(s => [s.id, s.weight ?? null, s.reps ?? null, s.seconds ?? null, s.distance_m ?? null, s.rpe ?? null, s.completed])) : '';
  const lastSaved = useRef(canonical(saved?.sets));
  const timed = p.kind !== 'resistance';
  const fields: (keyof Pick<LoggedSet, 'weight' | 'reps' | 'seconds' | 'distance_m' | 'rpe'>)[] = timed ? p.kind === 'timed' ? ['seconds', 'rpe'] : ['seconds', 'distance_m', 'rpe'] : ['weight', 'reps', 'rpe'];
  const labels = { weight: 'kg', reps: 'Reps', seconds: 'Seconds', distance_m: 'Metres', rpe: 'RPE / 10' };
  async function save(next: LoggedSet[]) {
    if (busy || disabled) return;
    setBusy(true); setError('');
    try {
      if (await onSave({ sets: next, expected_revision: baseRevision })) {
        setRows(next);
        if (canonical(next) !== lastSaved.current) setBaseRevision(baseRevision+1);
        lastSaved.current = canonical(next);
      } else setError('Could not save. Reload saved sets if another device changed this session.');
    } finally { setBusy(false); }
  }
  return <article className="pt-panel" style={{ marginBottom: 12 }}>
    <h3>{exercise.name}{p.optional ? ' · Optional' : ''}</h3><p>{p.instructions}</p>
    <div style={{ overflowX: 'auto' }}><table style={{ width: '100%' }}>
      <thead><tr><th>Set / interval</th>{fields.map(f => <th key={f}>{labels[f]}</th>)}<th>Done</th></tr></thead>
      <tbody>{rows.map((row, i) => <tr key={row.id}>
        <td style={{ maxWidth: 240 }}>{i+1}<small style={{ display: 'block' }}>{p.targets[i] && [p.targets[i].reps_min != null ? `${p.targets[i].reps_min}–${p.targets[i].reps_max} reps` : '', p.targets[i].load_kg != null ? `${p.targets[i].load_kg} kg` : '', p.targets[i].seconds ? `${p.targets[i].seconds}s` : '', p.targets[i].distance_m ? `${p.targets[i].distance_m}m` : '', p.targets[i].effort, `${p.targets[i].rest_seconds}s rest`].filter(Boolean).join(' · ')}</small></td>
        {fields.map(f => <td key={f}><input aria-label={`${exercise.name} set ${i+1} ${labels[f]}`} type="number" min={f === 'weight' ? 0 : 1} max={f === 'rpe' ? 10 : undefined} step={f === 'reps' || f === 'seconds' ? 1 : 'any'} style={{ width: 78, background: 'transparent', color: 'inherit', border: 0, padding: 10 }} value={row[f] ?? ''} disabled={disabled || busy} onChange={e => setRows(old => old.map((r, n) => n === i ? { ...r, [f]: e.target.value === '' ? null : Number(e.target.value) } : r))} /></td>)}
        <td><input type="checkbox" aria-label={`${exercise.name} set ${i+1} done`} checked={row.completed} disabled={disabled || busy} onChange={() => void save(rows.map((r, n) => n === i ? {...r, completed: !r.completed} : r))} /></td>
      </tr>)}</tbody>
    </table></div>
    {error && <p role="alert">{error}</p>}
    <button className="pt-training-outline" type="button" disabled={disabled || busy} onClick={() => { setRows(saved?.sets || p.targets.map((_, i) => ({ id: `set-${i+1}`, weight: null, reps: null, seconds: null, completed: false }))); setBaseRevision(saved?.revision || 0); lastSaved.current = canonical(saved?.sets); setError(''); }}>Reload saved sets</button>
    <button className="pt-primary-button" type="button" disabled={disabled || busy} onClick={() => void save(rows)}>{busy ? 'Saving…' : 'Save actual results'}</button>
  </article>;
}
