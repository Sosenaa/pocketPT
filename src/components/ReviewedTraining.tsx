import { useCallback, useEffect, useRef, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import type { CoachingCandidate, CoachingJob, CoachingPlan, CoachingStatus } from '../../pocketpt-mobile/src/coachingTypes';
import { API_BASE_URL } from '../api';

const questions = {
  symptoms: 'Current or recent chest pain, fainting or unexplained severe breathlessness?',
  clinician_limits: 'A condition, medication or clinician advice requiring exercise guidance?',
  pain_injury_illness: 'Current pain, injury or illness needing exercise modification?',
  other_uncertainty: 'Any other unresolved restriction or uncertainty about exercising?',
};

export default function ReviewedTraining() {
  const navigate = useNavigate();
  const [status, setStatus] = useState<CoachingStatus>();
  const [plan, setPlan] = useState<CoachingPlan | null>(null);
  const [job, setJob] = useState<CoachingJob>();
  const [candidate, setCandidate] = useState<CoachingCandidate>();
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [restrictions, setRestrictions] = useState('');
  const [attested, setAttested] = useState(false);
  const [editing, setEditing] = useState(false);
  const [reviewed, setReviewed] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const mutation = useRef(false);
  const requestKey = useRef<string | undefined>(undefined);

  const request = useCallback(async <T,>(path: string, options: RequestInit = {}): Promise<T> => {
    const response = await fetch(`${API_BASE_URL}/api/training/programmes/${path}`, {
      credentials: 'include', ...options, cache: 'no-store',
      headers: options.body ? { 'Content-Type': 'application/json' } : undefined,
    });
    if (response.status === 401) { navigate('/Login'); throw new Error('Please log in again.'); }
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Could not load your programme.');
    return data;
  }, [navigate]);

  const refresh = useCallback(async (signal?: AbortSignal) => {
    const [next, generations, schedule] = await Promise.all([
      request<CoachingStatus>('status', { signal }), request<{ jobs: CoachingJob[] }>('generations', { signal }),
      request<{ plan: CoachingPlan | null }>('plan', { signal }),
    ]);
    const pending = next.candidates.find(row => row.state_revision === next.state.revision &&
      ['validated_pending_human_review', 'reviewed_pending_acceptance'].includes(row.status));
    const preview = pending ? await request<CoachingCandidate>(`candidates/${pending.id}`, { signal }) : undefined;
    if (signal?.aborted) return;
    setStatus(next);
    setJob(generations.jobs.find(row => ['queued', 'running'].includes(row.status)) ?? generations.jobs[0]);
    setCandidate(preview);
    setPlan(schedule.plan);
  }, [request]);

  useEffect(() => {
    const controller = new AbortController();
    void request('access', { signal: controller.signal }).then(() => refresh(controller.signal))
      .catch(error => { if (!controller.signal.aborted) setError(error.message); });
    return () => controller.abort();
  }, [request, refresh]);

  const generating = job?.status === 'queued' || job?.status === 'running';
  useEffect(() => {
    if (!generating || busy) return;
    const controller = new AbortController();
    const timer = window.setTimeout(() => void refresh(controller.signal)
      .catch(error => { if (!controller.signal.aborted) setError(error.message); }), 2000);
    return () => { window.clearTimeout(timer); controller.abort(); };
  }, [job, generating, busy, refresh]);

  async function change<T>(path: string, body: object, onSuccess?: () => void, method = 'POST') {
    if (mutation.current) return;
    mutation.current = true;
    setBusy(true);
    setError('');
    try {
      await request<T>(path, { method, body: JSON.stringify(body) });
      onSuccess?.();
      if (path !== 'accept-programme') await refresh();
    } catch (error) {
      setError(error instanceof Error ? error.message : 'Could not complete this action.');
    } finally {
      mutation.current = false;
      setBusy(false);
    }
  }

  const failed = job && ['rejected', 'stopped', 'needs_information'].includes(job.status);
  const findings = failed ? job.result?.independent_validation : undefined;
  const block = candidate?.validation.block;
  const ready = status?.screening?.status === 'completed_no_reported_concerns';
  const expired = candidate && status && candidate.bundle.start_date <= status.today;
  const active = plan?.effective_until && status && plan.effective_until >= status.today &&
    (!plan.training_goal || plan.training_goal === status.assessment?.profile.primary_goal);
  return <section className="pt-panel" style={{ marginTop: 20 }}>
    <h2>Your programme</h2>
    {error && <p role="alert">{error}</p>}
    {!status && !error && <p role="status">Loading your programme…</p>}
    {status && <>
      {!status.enabled && <p>Programme changes are temporarily paused.</p>}
      {plan && <div>
        <h3>{plan.name}</h3>
        {plan.effective_from && <p>{plan.effective_from} to {plan.effective_until}</p>}
        {plan.assessment && <p>{plan.assessment}</p>}
        <Link to="/TrainingPlan">Open scheduled workouts</Link>
      </div>}
      {!status.assessment && <p>Save your personal details before completing training readiness.</p>}
      {status.screening?.status === 'requires_review' && <p>Your latest readiness answers require individual review.</p>}
      {status.enabled && status.assessment && (!status.screening || editing) && <fieldset disabled={busy || generating}>
        <legend>Training readiness</legend>
        {Object.entries(questions).map(([key, question]) => <label key={key} style={{ display: 'block' }}>{question}
          <select value={answers[key] ?? ''} onChange={event => {
            setAnswers(previous => ({ ...previous, [key]: event.target.value })); setAttested(false);
          }}>
            <option value="">Choose an answer</option><option value="no">No</option>
            <option value="yes">Yes</option><option value="unknown">Not sure</option>
          </select>
        </label>)}
        <label>Restrictions or advice <textarea value={restrictions} onChange={event => {
          setRestrictions(event.target.value); setAttested(false);
        }} /></label>
        <label><input type="checkbox" checked={attested} onChange={event => setAttested(event.target.checked)} /> These are my current answers</label>
        <button type="button" disabled={!attested || !Object.keys(questions).every(key => answers[key])}
          onClick={() => void change('screening', {
            screening: { answers, restrictions, attested, observed_on: status.today },
            expected_revision: status.state.revision,
          }, () => { setEditing(false); setReviewed(''); }, 'PUT')}>Save readiness</button>
      </fieldset>}
      {status.screening && !editing && <button type="button" disabled={busy || generating || !status.enabled}
        onClick={() => { setEditing(true); setReviewed(''); }}>Update readiness</button>}
      {ready && (!active || status.replacement_needed) && (!candidate || expired) && !editing && <button type="button" className="pt-primary-button"
        disabled={busy || generating || !status.generation_enabled} onClick={() => {
          requestKey.current ??= crypto.randomUUID();
          void change('start-training', { request_key: requestKey.current }, () => { requestKey.current = undefined; });
        }}>{generating ? 'Preparing your programme…' : status.replacement_needed ? 'Request a replacement programme'
          : status.state.active_candidate ? 'Request next programme' : 'Request programme'}</button>}
      {failed && <p role="status">{job.error || 'The request did not produce a programme for review.'}</p>}
      {findings?.questions?.map(question => <p key={question}>{question}</p>)}
      {findings?.mandatory_failures?.map((finding, index) => <p key={index}>{finding.message}</p>)}
      {candidate && block && !editing && !generating && <div key={candidate.digest}>
        <h3>Programme starting {candidate.bundle.start_date}</h3>
        <p>{candidate.bundle.prescription?.assessment ?? block.assessment}</p>
        {candidate.validation.coaching_observations?.filter(observation => observation.kind === 'material_coaching_concern')
          .map((observation, index) => <p key={index}>{observation.message ?? observation.question}</p>)}
        {block.weeks.map((week, index) => <section key={index}><h4>Week {index + 1}</h4>
          {week.workouts.filter(workout => workout.exercises.length).map(workout => <div key={workout.day_name}>
            <h5>{workout.day_name} · {workout.focus} · {workout.duration_minutes} min</h5>
            {workout.exercises.map((exercise, index) => <div key={index}>
              <strong>{exercise.name}</strong>
              <p>{exercise.instructions}</p>
              {(exercise.targets ?? exercise.typed_prescription.sets).map((target, index) => <p key={index}>
                {target.set_type === 'warmup' ? 'Warm-up' : 'Working'} · {target.repeat} ×{' '}
                {target.reps_min != null && `${target.reps_min}–${target.reps_max} reps `}
                {'seconds' in target && target.seconds != null && `${target.seconds}s `}
                {'distance_m' in target && target.distance_m != null && `${target.distance_m} m `}
                {'effort' in target && typeof target.effort === 'string' && target.effort}
                {' · '}{target.rest_seconds}s rest{target.rir != null && ` · ${target.rir} reps in reserve`}
                {target.load_kg != null && ` · ${target.load_kg} kg`}{candidate.bundle.units[exercise.exercise_key] && ` · ${candidate.bundle.units[exercise.exercise_key].replaceAll('_', ' ')}`}
              </p>)}
            </div>)}
          </div>)}
        </section>)}
        <label><input type="checkbox" checked={reviewed === candidate.digest}
          onChange={event => setReviewed(event.target.checked ? candidate.digest : '')} /> I reviewed the complete programme</label>
        <button type="button" className="pt-primary-button"
          disabled={reviewed !== candidate.digest || busy || !status.acceptance_allowed || expired ||
            candidate.validation.mandatory_failures.length > 0}
          onClick={() => void change('accept-programme', {
            candidate_id: candidate.id, digest: candidate.digest,
            expected_revision: status.state.revision, confirm_acceptance: true,
          }, () => navigate('/TrainingPlan'))}>Accept programme</button>
      </div>}
    </>}
  </section>;
}
