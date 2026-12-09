import { useEffect, useState } from 'react';
import { API_BASE_URL } from '../api';
import '../styles/coaching-roadmap.css';
import CoachingLifecycle from './CoachingLifecycle';

type Phase = {id: string; purpose: string; horizon_weeks: number; horizon_reason: string;
  entry_criteria: string[]; exit_criteria: string[]; milestones: string[]};
type Roadmap = {revision: number; goal: {objective: string; target_date: string | null};
  block_effective_from?:string;
  roadmap: {assessment: string; effective_from?:string;current_phase_id: string; phases: Phase[]; assumptions: string[];
    lifecycle?:{phase_history:{phase_id:string;status:string}[]}}};

export default function CoachingRoadmap() {
  const [data, setData] = useState<Roadmap | null>(null);
  const [message, setMessage] = useState('Loading your strategy…');
  const [revision,setRevision]=useState(0);
  useEffect(() => {
    const controller = new AbortController();
    fetch(`${API_BASE_URL}/api/coaching/v1/roadmaps/current`, {credentials:'include', signal:controller.signal})
      .then(async response => {
        const body = await response.json();
        if (!response.ok) throw new Error(body.error || 'Your strategy could not load.');
        setData(body.current); setMessage(body.current ? '' : 'Your existing programme is saved. It does not yet have a strategic roadmap.');
      }).catch((error: Error) => { if (error.name !== 'AbortError') setMessage(error.message); });
    return () => controller.abort();
  }, [revision]);
  return <main className="pt-roadmap-page"><h1>Your training strategy</h1>
    {message && <p role="status">{message}</p>}
    {data && <><p>{data.roadmap.assessment}</p><p>Goal: {data.goal.objective.replaceAll('_', ' ')} · Revision {data.revision}</p>
      {!data.goal.target_date && <p>Ongoing development · Progress follows your results and review milestones.</p>}
      {data.roadmap.phases.map(phase => <section className="pt-roadmap-phase" key={phase.id}>
        <h2>{phase.id === data.roadmap.current_phase_id ? 'Current phase' : data.roadmap.lifecycle?.phase_history.some(p=>p.phase_id===phase.id&&p.status==='completed')?'Completed phase':data.roadmap.lifecycle?.phase_history.some(p=>p.phase_id===phase.id)?'Previous phase':'Provisional future phase'}</h2>
        <p>{phase.purpose}</p><p>{phase.horizon_weeks} week review horizon · {phase.horizon_reason}</p>
        <h3>Milestones</h3><ul>{phase.milestones.map(item => <li key={item}>{item}</li>)}</ul>
        <details><summary>When we review this phase</summary><ul>{phase.exit_criteria.map(item => <li key={item}>{item}</li>)}</ul></details>
      </section>)}<a href={`/TrainingPlan${data.block_effective_from?`?date=${data.block_effective_from}`:''}`}>View your scheduled workouts</a><CoachingLifecycle effectiveFrom={data.block_effective_from||data.roadmap.effective_from} onAccepted={()=>setRevision(v=>v+1)}/></>}
  </main>;
}
