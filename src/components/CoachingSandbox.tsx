import {useEffect,useRef,useState} from 'react';
import {API_BASE_URL} from '../api';
import '../styles/coaching-roadmap.css';

type Status={fixture_only:boolean;date:string;real_today:string;username?:string;has_roadmap?:boolean};
type Target={repeat:number;reps_min:number;reps_max:number;load_kg:number|null;rest_seconds:number;effort:string;set_type:string};
type SessionPreview={day_name:string;focus:string;exercises:{name:string;role:string;targets:Target[]}[]};
type Proposal={status:string;assessment?:string;questions?:string[];roadmap_id:number;
  roadmap:{assessment:string;phases:{id:string;purpose:string;horizon_weeks:number;milestones:string[]}[]};
  block:{weeks:{workouts:SessionPreview[]}[]}};
const days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
const nextDay=(key:string)=>{const d=new Date(key+'T12:00:00');d.setDate(d.getDate()+1);return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;};

export default function CoachingSandbox(){
  const [status,setStatus]=useState<Status|null>(null),[error,setError]=useState(''),[busy,setBusy]=useState(false),[step,setStep]=useState(1);
  const [username,setUsername]=useState('test-'+crypto.randomUUID().slice(0,8));
  const [body,setBody]=useState({age:'32',weight:'90',height:'174',gender:'male',goal:'gain_muscle',trainingEnvironment:'full_gym',activity:'medium_activity'});
  const [experience,setExperience]=useState('intermediate'),[minutes,setMinutes]=useState('60'),[available,setAvailable]=useState(['Monday','Tuesday','Thursday','Friday']);
  const [focus,setFocus]=useState('Balanced'),[baseline,setBaseline]=useState(''),[equipment,setEquipment]=useState(''),[limitations,setLimitations]=useState('unknown');
  const [proposal,setProposal]=useState<Proposal|null>(null),[notice,setNotice]=useState('');
  const key=useRef(crypto.randomUUID()),lock=useRef(false);
  async function send(path:string,payload:unknown,method='POST'){
    const response=await fetch(`${API_BASE_URL}${path}`,{method,credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    const result=await response.json();if(!response.ok)throw new Error(result.error||result.message||'This sandbox action could not finish.');return result;
  }
  useEffect(()=>{fetch(`${API_BASE_URL}/api/coaching-sandbox/status`,{credentials:'include'}).then(async r=>{
    if(!r.ok)throw new Error('Start the isolated --sandbox preview to use this screen.');const s=await r.json();if(!s.fixture_only)throw new Error('Disposable environment required.');setStatus(s);if(s.has_roadmap)setStep(4);
  }).catch(e=>setError(e.message));},[]);
  async function act(action:()=>Promise<void>){if(lock.current)return;lock.current=true;setBusy(true);setError('');try{await action();}catch(e){setError(e instanceof Error?e.message:'Sandbox action failed.');}finally{lock.current=false;setBusy(false);}}
  async function create(){
    const password='demo-only-local';
    await send('/api/register',{username,name:'Sandbox',lastName:'Tester',email:`${username}@example.invalid`,password,confirmPassword:password});
    await send('/api/login',{username,password});setStep(2);
    if(status){const d=new Date(status.real_today+'T12:00:00');d.setDate(d.getDate()-15);const key=d.toISOString().slice(0,10);await send('/api/coaching-sandbox/clock',{date:key});setStatus({...status,date:key});}
  }
  async function generate(){
    if(!status||!available.length)throw new Error('Choose at least one training day.');
    await send('/api/userDetails',body);
    await send('/api/trainingCoach/profile',{primary_goal:'hypertrophy',sport:'resistance',experience,available_days:available,
      session_minutes:Number(minutes),specific_focus:focus==='Balanced'?'':focus,baseline,equipment,
      limitations:limitations==='none'?'':limitations==='active'?'New unassessed pain or limitation.':'Not sure about current limitations.'},'PUT');
    key.current=crypto.randomUUID();
    const result=await send('/api/coaching/v1/roadmap-proposals',{discipline_id:'hypertrophy',goal:{objective:'build_muscle'},request_key:key.current,start_date:nextDay(status.date)});
    setProposal(result);key.current=crypto.randomUUID();if(result.status==='proposal')setStep(3);
  }
  async function accept(){
    if(!status||!proposal)return;
    await send(`/api/coaching/v1/proposals/${proposal.roadmap_id}/accept`,{expected_revision:0});
    // Planning occurred at an explicit historical TEST clock, never backdated production.
    await send('/api/coaching-sandbox/clock',{date:status.real_today});
    setStatus({...status,date:status.real_today});setStep(4);
  }
  async function seed(){const result=await send('/api/coaching-sandbox/seed-observations',{confirm_synthetic:true});setNotice(`${result.exercises_added} exercise observations added. These are scripted test results, not your performance.`);}
  return <main className="pt-roadmap-page"><h1>Coaching test environment</h1>
    <p role="status">Disposable local accounts and data. Offline fixture programmes; no paid AI calls or professional validation. Use dummy details and no production password.</p>
    {error&&<p role="alert">{error}</p>}
    {status&&<><p>Step {step} of 4 · Test date {status.date} · Data is discarded when this preview stops.</p>
      {step===1&&<section className="pt-roadmap-phase"><h2>Create a test account</h2><fieldset disabled={busy}>
        <label>Disposable username<input value={username} onChange={e=>setUsername(e.target.value.replace(/[^a-z0-9_-]/g,''))}/></label>
        <p>Local-only password: demo-only-local</p><button onClick={()=>void act(create)}>Create disposable account</button>
      </fieldset></section>}
      {step===2&&<section className="pt-roadmap-phase pt-lifecycle"><h2>Your hypertrophy assessment</h2><fieldset disabled={busy}>
        <p>The supplied numbers are synthetic examples. Unknown starting loads remain unknown.</p>
        <div className="pt-lifecycle-fields">{(['age','weight','height'] as const).map(field=><label key={field}>{field}<input type="number" value={body[field]} onChange={e=>setBody({...body,[field]:e.target.value})}/></label>)}
          <label>Experience<select value={experience} onChange={e=>setExperience(e.target.value)}>{['beginner','intermediate','advanced'].map(v=><option key={v}>{v}</option>)}</select></label>
          <label>Minutes per training day<input type="number" min="15" max="180" value={minutes} onChange={e=>setMinutes(e.target.value)}/></label>
          <label>Muscle priority<select value={focus} onChange={e=>setFocus(e.target.value)}>{['Balanced','Chest','Back','Legs','Shoulders','Arms'].map(v=><option key={v}>{v}</option>)}</select></label>
          <label>Training environment<select value={body.trainingEnvironment} onChange={e=>setBody({...body,trainingEnvironment:e.target.value})}>{['full_gym','basic_gym','home_gym','home_bodyweight'].map(v=><option key={v} value={v}>{v.replaceAll('_',' ')}</option>)}</select></label>
          <label>Current limitations<select value={limitations} onChange={e=>setLimitations(e.target.value)}><option value="unknown">Not specified</option><option value="none">No current limitations</option><option value="active">Unassessed pain or restriction</option></select></label>
        </div><fieldset><legend>Available days</legend>{days.map(day=><label key={day}><input type="checkbox" checked={available.includes(day)} onChange={e=>setAvailable(days.filter(d=>d===day?e.target.checked:available.includes(d)))}/>{day}</label>)}</fieldset>
        <label>Recent training and recovery (leave blank if unknown)<textarea value={baseline} maxLength={2000} onChange={e=>setBaseline(e.target.value)}/></label>
        <label>Equipment details or exclusions<input value={equipment} onChange={e=>setEquipment(e.target.value)}/></label>
        <button onClick={()=>void act(generate)}>{busy?'Preparing fixture…':'Generate test roadmap and programme'}</button>
        {proposal?.status==='needs_information'&&<div><p>{proposal.assessment}</p><ul>{proposal.questions?.map(q=><li key={q}>{q}</li>)}</ul></div>}
      </fieldset></section>}
      {step===3&&proposal&&<section className="pt-roadmap-phase"><h2>Review before accepting</h2><p>{proposal.roadmap.assessment}</p>
        {proposal.roadmap.phases.map(p=><div key={p.id}><h3>{p.purpose}</h3><p>{p.horizon_weeks} week review window</p><ul>{p.milestones.map(m=><li key={m}>{m}</li>)}</ul></div>)}
        <h3>Complete first week</h3>{proposal.block.weeks[0].workouts.map(s=><div key={s.day_name}><h4>{s.day_name}: {s.focus}</h4>{s.exercises.map((e,i)=><p key={i}><strong>{e.name}</strong> · {e.role}<br/>{e.targets.map((t,j)=><span key={j}>{t.repeat} × {t.reps_min}–{t.reps_max}, {t.load_kg==null?'load unknown':`${t.load_kg} kg`}, rest {t.rest_seconds}s · {t.effort}<br/></span>)}</p>)}</div>)}
        <button disabled={busy} onClick={()=>void act(accept)}>Accept in disposable environment</button></section>}
      {step===4&&<section className="pt-roadmap-phase"><h2>Try the full coaching lifecycle</h2><p>Planning used an explicit past test date so you can log the resulting sessions now. The sandbox clock is restored to today.</p>
        <p><a href="/CoachingPreview">Open roadmap and weekly review</a> · <a href={`/TrainingPlan?date=${status.real_today}`}>Open today’s workout and actual set logging</a></p>
        <p>Log your test sets manually, or explicitly fill past sessions with labelled synthetic results to explore progression. Existing actuals are skipped.</p>
        <button disabled={busy} onClick={()=>void act(seed)}>Fill past sessions with synthetic results</button>{notice&&<p role="status">{notice}</p>}
        <p>Use the weekly review to report recovery, technique, equipment preferences and effort; inspect the proposed changes before accepting. Corrected reports and new logs should stale older proposals.</p>
      </section>}
    </>}
  </main>;
}
