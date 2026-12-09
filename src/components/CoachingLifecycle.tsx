import {useEffect, useRef, useState} from 'react';
import {API_BASE_URL} from '../api';
import {dateKey} from '../utils/dates';

type Target = {repeat:number; reps_min:number; reps_max:number; load_kg:number|null};
type Exercise = {name:string; prescription:{exercise_key:string; targets:Target[]}};
type Report = {schema_version:number;observed_on:string;recovery:string;technique:string;difficulty:string;energy:string;sleep:string;
  interruption_days:number;limitations:{status:string;avoid_exercises:string[]};phase_review_requested:boolean;
  preferences?:{avoid:string[];prefer:string[]};exercise_feedback:{exercise_key:string;effort:string;load_increment_kg:number|null;plateau_reviewed:boolean}[];notes:string};
type Decision = {id?:number;decision_id:number;expected_revision:number;status:string;action?:string;assessment:string;questions?:string[];
  changes:{exercise_key:string;before_targets:Target[];after_targets:Target[];reason:string}[];applied?:boolean};
const fresh = ():Report => ({schema_version:1,observed_on:dateKey(),recovery:'unknown',technique:'unknown',difficulty:'unknown',energy:'unknown',sleep:'unknown',
  interruption_days:0,limitations:{status:'unknown',avoid_exercises:[]},phase_review_requested:false,exercise_feedback:[],notes:''});
const label = (value:string) => value.replaceAll('_',' ');
const format = (rows:Target[]) => rows.map(t=>`${t.repeat} × ${t.reps_min}–${t.reps_max} · ${t.load_kg==null?'load to calibrate':`${t.load_kg} kg`}`).join('; ');

export default function CoachingLifecycle({effectiveFrom,onAccepted}:{effectiveFrom?:string;onAccepted:()=>void}) {
  const [enabled,setEnabled]=useState(false),[report,setReport]=useState<Report>(fresh),[exercises,setExercises]=useState<Exercise[]>([]);
  const [saved,setSaved]=useState<{id:number;report:Report}|null>(null),[decision,setDecision]=useState<Decision|null>(null);
  const [history,setHistory]=useState<Decision[]>([]),[busy,setBusy]=useState(false),[error,setError]=useState(''),[notice,setNotice]=useState('');
  const lock=useRef(false),key=useRef(crypto.randomUUID());
  useEffect(()=>{
    const controller=new AbortController();
    async function load(){
      try {
        const flags=await fetch(`${API_BASE_URL}/api/coaching/v1/disciplines`,{credentials:'include',signal:controller.signal});
        if(!flags.ok)return;
        const data=await flags.json();if(!data.creation_enabled||!data.lifecycle_enabled)return;setEnabled(true);
        const selected=effectiveFrom&&effectiveFrom>dateKey()?effectiveFrom:dateKey();
        const results=await Promise.all([
          fetch(`${API_BASE_URL}/api/coaching/v1/review-reports/current`,{credentials:'include',signal:controller.signal}),
          fetch(`${API_BASE_URL}/api/coaching/v1/decisions`,{credentials:'include',signal:controller.signal}),
          fetch(`${API_BASE_URL}/api/getTrainingPlan?date=${selected}`,{credentials:'include',signal:controller.signal})]);
        for(let i=0;i<results.length;i++){
          if(!results[i].ok)continue;const body=await results[i].json();
          if(i===0){setSaved(body.current);if(body.current?.report.observed_on===dateKey()){
            const allowed=Object.keys(fresh());const clean=Object.fromEntries(Object.entries(body.current.report).filter(([k])=>allowed.includes(k)||k==='preferences'));
            setReport({...fresh(),...clean} as Report);
          }}
          if(i===1)setHistory(body.decisions);
          if(i===2){const map=new Map<string,Exercise>();for(const s of body.workouts||[])for(const e of s.exercises||[])if(e.prescription)map.set(e.prescription.exercise_key,e);setExercises([...map.values()]);}
        }
      }catch(e){if(!controller.signal.aborted)setError(e instanceof Error?e.message:'Could not load the review.');}
    }
    void load();return()=>controller.abort();
  },[effectiveFrom]);
  function update(patch:Partial<Report>){key.current=crypto.randomUUID();setReport(old=>({...old,...patch}));setDecision(null);}
  async function send(path:string,payload:unknown){
    const response=await fetch(`${API_BASE_URL}${path}`,{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    const body=await response.json();if(!response.ok)throw new Error(body.error||'Your review could not finish.');return body;
  }
  async function review(){
    if(lock.current)return;lock.current=true;setBusy(true);setError('');setNotice('');
    try {
      const preferences=report.preferences||saved?.report.preferences;
      const result=await send('/api/coaching/v1/review-reports',{request_key:key.current,report:{...report,...(preferences?{preferences}:{})},
        supersedes_id:saved?.report.observed_on===report.observed_on?saved.id:undefined});
      setSaved(result);key.current=crypto.randomUUID();
      setDecision(await send('/api/coaching/v1/reviews',{feedback:report.notes||'no feedback'}));
    }catch(e){setError(e instanceof Error?e.message:'Your review could not finish.');}
    finally{lock.current=false;setBusy(false);}
  }
  async function accept(){
    if(!decision||lock.current)return;lock.current=true;setBusy(true);setError('');
    try{await send(`/api/coaching/v1/reviews/${decision.decision_id}/accept`,{expected_revision:decision.expected_revision});
      setDecision({...decision,applied:true});setNotice('Accepted for upcoming training. Completed records are preserved.');onAccepted();
    }catch(e){setError(e instanceof Error?e.message:'Acceptance failed. Review the latest observations.');}
    finally{lock.current=false;setBusy(false);}
  }
  if(!enabled)return null;
  const options:{field:keyof Pick<Report,'recovery'|'technique'|'difficulty'|'energy'|'sleep'>;values:string[]}[]=[
    {field:'recovery',values:['unknown','good','mixed','poor']},{field:'technique',values:['unknown','confident','unsure']},
    {field:'difficulty',values:['unknown','easy','manageable','hard']},{field:'energy',values:['unknown','good','low']},{field:'sleep',values:['unknown','adequate','disrupted']}];
  return <section className="pt-roadmap-phase pt-lifecycle"><h2>Your training review</h2>
    <p>Log actual results first. Your coach will explain whether to maintain, progress or change your training.</p>
    <fieldset disabled={busy}><legend>How has training felt?</legend><div className="pt-lifecycle-fields">
      <label>Observed date<input type="date" value={report.observed_on} max={dateKey()} onChange={e=>update({observed_on:e.target.value})}/></label>
      {options.map(({field,values})=><label key={field}>{label(field)}<select value={report[field]} onChange={e=>update({[field]:e.target.value})}>{values.map(v=><option key={v} value={v}>{label(v)}</option>)}</select></label>)}
      <label>Known interruption (days)<input type="number" min="0" max="730" value={report.interruption_days} onChange={e=>update({interruption_days:Number(e.target.value)})}/></label>
      <label>Current limitations<select value={report.limitations.status} onChange={e=>update({limitations:{status:e.target.value,avoid_exercises:[]}})}><option value="unknown">Not specified</option><option value="none">No current limitations</option><option value="active">A symptom or restriction needs attention</option></select></label>
    </div><label>Anything that changed?<textarea maxLength={2000} value={report.notes} onChange={e=>update({notes:e.target.value})}/></label>
      <label><input type="checkbox" checked={report.phase_review_requested} onChange={e=>update({phase_review_requested:e.target.checked})}/> Review whether my phase milestones are met</label>
      <details><summary>Exercise effort, available weight steps and preferences</summary>
        {exercises.map(e=>{
          const id=e.prescription.exercise_key,f=report.exercise_feedback.find(item=>item.exercise_key===id)||{exercise_key:id,effort:'unknown',load_increment_kg:null,plateau_reviewed:false};
          const change=(patch:Partial<typeof f>)=>update({exercise_feedback:[...report.exercise_feedback.filter(item=>item.exercise_key!==id),{...f,...patch}]});
          const prefs=report.preferences||saved?.report.preferences||{avoid:[],prefer:[]};
          return <div className="pt-lifecycle-exercise" key={id}><strong>{e.name}</strong>
            <label>Effort<select value={f.effort} onChange={event=>change({effort:event.target.value})}>{['unknown','too_easy','appropriate','too_hard'].map(v=><option key={v} value={v}>{label(v)}</option>)}</select></label>
            <label>Available load step (kg)<input type="number" min="0.1" max="10" step="0.1" value={f.load_increment_kg??''} placeholder="Leave unknown if unsure" onChange={event=>change({load_increment_kg:event.target.value?Number(event.target.value):null})}/></label>
            <label><input type="checkbox" checked={f.plateau_reviewed} onChange={event=>change({plateau_reviewed:event.target.checked})}/> I reviewed effort, technique and recovery for this plateau</label>
            <label><input type="checkbox" checked={prefs.avoid.includes(id)} onChange={event=>update({preferences:{...prefs,avoid:event.target.checked?[...prefs.avoid,id]:prefs.avoid.filter(k=>k!==id),prefer:prefs.prefer.filter(k=>k!==id)}})}/> Prefer an alternative exercise</label>
          </div>;
        })}
      </details><button type="button" onClick={()=>void review()}>{busy?'Reviewing…':'Save report and review'}</button>
    </fieldset>
    {error&&<p role="alert">{error}</p>}{notice&&<p role="status">{notice}</p>}
    {decision&&<section aria-live="polite"><h3>{label(decision.action||decision.status)}</h3><p>{decision.assessment}</p>
      {!!decision.questions?.length&&<ul>{decision.questions.map(q=><li key={q}>{q}</li>)}</ul>}
      {decision.changes.map((c,i)=><p key={i}><strong>{exercises.find(e=>e.prescription.exercise_key===c.exercise_key)?.name||label(c.exercise_key)}</strong><br/>{format(c.before_targets)} → {format(c.after_targets)}<br/>{c.reason}</p>)}
      {decision.status==='adaptation_proposal'&&!decision.applied&&<button type="button" disabled={busy} onClick={()=>void accept()}>Accept for upcoming training</button>}
    </section>}
    <details><summary>Previous coaching decisions</summary>{history.slice(0,10).map(item=><p key={item.id||item.decision_id}><strong>{label(item.action||item.status)}</strong> · {item.applied?'Accepted':'Recorded'}<br/>{item.assessment}</p>)}</details>
  </section>;
}
