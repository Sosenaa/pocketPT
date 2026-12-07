import { useEffect, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { API_BASE_URL } from '../api';
import TrainingAuditSummary from './TrainingAuditSummary';
import type { TrainingAudit, TrainingStrategy } from './TrainingAuditSummary';

type Profile = { primary_goal: string; sport: string; experience: string; available_days: string[];
  session_minutes: number; weekly_minutes: number; specific_focus: string; secondary_goal: string;
  baseline: string; equipment: string; limitations: string; event_type: string; event_date: string | null };
type Target = { repeat: number; reps_min: number | null; reps_max: number | null; load_kg: number | null;
  seconds: number | null; distance_m: number | null; rest_seconds: number; effort: string };
type Preview = { id: number | null; effective_from?: string; programme: { plan_name: string; assessment: string; questions: string[];
  strategy?: TrainingStrategy; coaching_metadata?: {audit?: TrainingAudit};
  weeks: {week: number; intent: string; workouts: {day_name: string; focus: string; duration_minutes: number;
    exercises: {name: string; instructions: string; targets: Target[]}[]}[]}[] } };
const days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
const goals = {strength: 'Strength', hypertrophy: 'Build muscle', endurance: 'Endurance', maintenance: 'Maintain fitness', mixed: 'Mixed goals'};

export default function TrainingCoach() {
  const [profile, setProfile] = useState<Profile | null>(null), [feedback, setFeedback] = useState('');
  const [preview, setPreview] = useState<Preview | null>(null), [busy, setBusy] = useState(false), [error, setError] = useState('');
  const navigate = useNavigate();
  useEffect(() => {
    const controller = new AbortController();
    fetch(`${API_BASE_URL}/api/trainingCoach/profile`, {credentials: 'include', signal: controller.signal})
      .then(async response => {
        if (response.status === 401) { navigate('/Login'); return; }
        if (!response.ok) throw new Error('Could not load your training details.');
        const p = await response.json(); if (!controller.signal.aborted) setProfile(p);
      }).catch(e => { if (!controller.signal.aborted) setError(e.message); });
    return () => controller.abort();
  }, [navigate]);
  async function request(path: string, body: object, method = 'POST') {
    const response = await fetch(`${API_BASE_URL}/api/${path}`, { method, credentials: 'include', signal: AbortSignal.timeout(140000), headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body) });
    if (response.status === 401) { navigate('/Login'); throw new Error('Please log in again.'); }
    const data = await response.json(); if (!response.ok) throw new Error(data.error || 'Could not complete this request.');
    return data;
  }
  function set<K extends keyof Profile>(key: K, value: Profile[K]) { setProfile(p => p ? {...p, [key]: value} : p); setPreview(null); }
  async function review() {
    if (busy || !profile) return; setBusy(true); setError(''); setPreview(null);
    try { await request('trainingCoach/profile', profile, 'PUT'); setPreview(await request('trainingCoach/review', { feedback })); }
    catch (e) { setError(e instanceof Error ? e.message : 'Could not review your training.'); }
    finally { setBusy(false); }
  }
  return <main className="pt-training-page">
    <header className="pt-diet-header"><div><h1>Your coach</h1><p>Training built around your goal, starting point and actual results.</p></div><Link to="/TrainingPlan">Back to training</Link></header>
    {error && <p role="alert" className="pt-training-message is-error">{error}</p>}
    {profile && <section className="pt-panel">
      <fieldset disabled={busy} style={{ display: 'grid', gap: 16 }}>
        <legend>Your training details</legend>
        <label>Training goal <select value={profile.primary_goal} onChange={e => set('primary_goal', e.target.value)}>{Object.entries(goals).map(([key, value]) => <option key={key} value={key}>{value}</option>)}</select></label>
        <label>Activity <select value={profile.sport} onChange={e => set('sport', e.target.value)}>{['resistance', 'running', 'cycling', 'swimming', 'triathlon', 'other'].map(v => <option key={v}>{v}</option>)}</select></label>
        <label>Experience <select value={profile.experience} onChange={e => set('experience', e.target.value)}>{['beginner', 'intermediate', 'advanced'].map(v => <option key={v}>{v}</option>)}</select></label>
        <div role="group" aria-label="Available training days">{days.map(day => <label key={day} style={{ marginRight: 12 }}><input type="checkbox" checked={profile.available_days.includes(day)} onChange={() => set('available_days', profile.available_days.includes(day) ? profile.available_days.filter(d => d !== day) : [...profile.available_days, day])} /> {day.slice(0, 3)}</label>)}</div>
        <label>Time available per training day (minutes) <input type="number" min="10" max="360" value={profile.session_minutes} onChange={e => set('session_minutes', Number(e.target.value))} /></label>
        <details><summary>Add a specific focus or event</summary><div style={{ display: 'grid', gap: 12, marginTop: 12 }}>
          {([['specific_focus', 'Specific focus'], ['secondary_goal', 'Secondary goal'], ['baseline', 'What can you comfortably do now?'], ['equipment', 'Equipment and access'], ['limitations', 'Anything affecting your training?'], ['event_type', 'Event / contest type']] as const).map(([key, label]) => <label key={key}>{label} <input value={profile[key]} maxLength={1200} onChange={e => set(key, e.target.value)} /></label>)}
          <label>Event date <input type="date" value={profile.event_date || ''} onChange={e => set('event_date', e.target.value || null)} /></label>
        </div></details>
        <label>How has training been going? <textarea rows={3} value={feedback} maxLength={2000} onChange={e => { setFeedback(e.target.value); setPreview(null); }} /></label>
        <p>Your coach reviews saved actual sets, times, distances and check-ins. Unknown starting numbers can be calibrated in a manageable first session.</p>
        <button type="button" className="pt-primary-button" onClick={() => void review()}>{busy ? 'Preparing and reviewing your programme…' : 'Review my programme'}</button>
      </fieldset>
    </section>}
    {preview && <section className="pt-panel" style={{ marginTop: 20 }}>
      <h2>{preview.programme.plan_name}</h2><p>{preview.programme.assessment}</p>
      {preview.programme.questions.map(q => <p key={q}>{q}</p>)}
      {preview.programme.weeks.map(w => <details key={w.week} style={{ marginBottom: 20 }}><summary>Week {w.week}</summary><p>{w.intent}</p>
        <TrainingAuditSummary audit={preview.programme.coaching_metadata?.audit} strategy={preview.programme.strategy} week={w.week} />
        {w.workouts.map(d => <div key={d.day_name} style={{ borderTop: '1px solid #343a30', padding: 12 }}><h3>{d.day_name} · {d.focus} · {d.duration_minutes} min</h3>
          {d.exercises.map(e => <div key={e.name}><h4>{e.name}</h4><p>{e.instructions}</p>{e.targets.map((t, i) => <p key={i}>{t.repeat} × {t.reps_min != null ? `${t.reps_min}–${t.reps_max} reps · ` : ''}{t.load_kg != null ? `${t.load_kg} kg · ` : ''}{t.seconds ? `${t.seconds}s · ` : ''}{t.distance_m ? `${t.distance_m}m · ` : ''}{t.effort} · {t.rest_seconds}s rest</p>)}</div>)}
        </div>)}
      </details>)}
      {!!preview.id && <><p>Starts {preview.effective_from}. Later weeks are provisional. Today’s session and earlier results stay saved.</p><button className="pt-primary-button" type="button" disabled={busy} onClick={async () => {
        setBusy(true); setError('');
        try { await request(`trainingCoach/reviews/${preview.id}/apply`, {}); navigate('/TrainingPlan'); }
        catch (e) { setError(e instanceof Error ? e.message : 'Could not apply this programme.'); }
        finally { setBusy(false); }
      }}>Use this programme</button></>}
    </section>}
  </main>;
}
