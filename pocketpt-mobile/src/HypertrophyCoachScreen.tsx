import {useCallback,useEffect,useRef,useState} from 'react';
import {BackHandler,View} from 'react-native';
import DateTimePicker from '@react-native-community/datetimepicker';
import {randomUUID} from 'expo-crypto';
import {coachingApi} from './coachingApi';
import type {CoachingAssessment,CoachingCandidate,CoachingJob,CoachingPlan,CoachingRoadmap,CoachingStatus} from './coachingTypes';
import {ExerciseSets} from './ExerciseSets';
import {unitName} from './coachingUnits';
import {ProfessorProgress} from './ProfessorProgress';
import {MuscleMap} from './MuscleMap';
import type {Exercise,ExerciseCompletion,LoggedSet,TrainingDiary} from './types';
import {Screen,Button,Card,Choice,Input,Loader,Notice,Row,Txt,confirm,today} from './ui';
import {useSession} from './session';
import {TrainingReadiness, emptyReadiness, readinessComplete} from './TrainingReadiness';

const DAYS=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
const screenQuestions: Record<string,string>={symptoms:'Current/recent chest pain, fainting or unexplained severe breathlessness?',clinician_limits:'Condition, medication or clinician advice requiring exercise guidance?',pain_injury_illness:'Current pain, injury or illness needing exercise modification?',other_uncertainty:'Other unresolved restriction or uncertainty about exercising?'};
function tomorrow(day: string) {const d=new Date(day+'T12:00:00');d.setDate(d.getDate()+1);return localDate(d);}
function localDate(d: Date) {return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;}
function shift(day:string,n:number) {const d=new Date(day+'T12:00:00');d.setDate(d.getDate()+n);return localDate(d);}
function monday(day:string) {const d=new Date(day+'T12:00:00');return shift(day,-((d.getDay()+6)%7));}
function Roadmap({value}:{value:CoachingRoadmap}) {return <Card><Txt bold>Your roadmap</Txt><Txt>{value.assessment}</Txt>{value.phases.map(p=><View key={p.id} style={{gap:6}}><Txt bold>{p.purpose}</Txt><Txt muted>{p.horizon_weeks} weeks - reviewed at the exit criteria, not automatic progression.</Txt>{p.exit_criteria.map((x,i)=><Txt key={i} muted size={12}>{x}</Txt>)}</View>)}</Card>;}

export default function HypertrophyCoachScreen() {
  const {member}=useSession();
  const authenticated=Boolean(member);
  const [loading,setLoading]=useState(true),[busy,setBusy]=useState(false),[error,setError]=useState(''),[notice,setNotice]=useState('');
  const [pane,setPane]=useState('programme');
  const [readiness,setReadiness]=useState(emptyReadiness);
  const [status,setStatus]=useState<CoachingStatus|null>(null),[plan,setPlan]=useState<CoachingPlan|null>(null),[jobs,setJobs]=useState<CoachingJob[]>([]),[candidate,setCandidate]=useState<CoachingCandidate|null>(null);
  const [onboardingDefaults,setOnboardingDefaults]=useState<CoachingAssessment|null>(null);
  const [selectedDate,setSelectedDate]=useState(today()),[diary,setDiary]=useState<TrainingDiary|null>(null),[opened,setOpened]=useState<number|null>(null),[review,setReview]=useState<{reason:string;action:string;incomplete_performance_evidence:boolean;logs:unknown[];reports:unknown[];decision_history?:{id:number;kind:string;body_json:string}[]}|null>(null);
  const [start,setStart]=useState(''),[pickDate,setPickDate]=useState(false),[wholeReviewed,setWholeReviewed]=useState(false),[athleteReviewed,setAthleteReviewed]=useState(false),[reviewNotes,setReviewNotes]=useState('');
  const [showWorkload,setShowWorkload]=useState(false);
  const [assessmentStep,setAssessmentStep]=useState(0);
  const generationKey=useRef(randomUUID()),actionLock=useRef(false);
  const refresh=useCallback(async()=>{
    const [s,p,j,r,d]=await Promise.all([coachingApi<CoachingStatus>('status'),coachingApi<{plan:CoachingPlan|null}>('plan'),coachingApi<{jobs:CoachingJob[]}>('generations'),coachingApi<typeof review>('manual-review'),coachingApi<{body_details:CoachingAssessment['body_details']|null;profile:CoachingAssessment['profile']|null}>('onboarding-defaults')]);
    setStatus(s);setPlan(p.plan);setJobs(j.jobs);setReview(r);
    setOnboardingDefaults(d.body_details&&d.profile?{body_details:d.body_details,profile:d.profile,allow_time_flexibility:false,session_time_limits:{}}:null);
  },[]);
  useEffect(()=>{let active=true;void refresh().catch(e=>{if(active)setError(e instanceof Error?e.message:'Could not connect to coaching.');}).finally(()=>{if(active)setLoading(false);});return()=>{active=false;};},[refresh,member?.id]);
  useEffect(()=>{const back=BackHandler.addEventListener('hardwareBackPress',()=>{if(pane==='assessment' && assessmentStep>0){setAssessmentStep(assessmentStep-1);return true;}if(pane!=='home'){setPane('home');return true;}return false;});return()=>back.remove();},[pane,assessmentStep]);
  useEffect(()=>{if(plan){const dates=plan.workouts.map(w=>w.date).sort();const now=status?.today || today();setSelectedDate(now>=dates[0] && now<=dates[dates.length-1]?now:dates[0]);}},[plan?.plan_id]);
  const latestCandidate=status?.candidates.find(c=>c.state_revision===status.state.revision && (c.status==='validated_pending_human_review'||c.status==='reviewed_pending_acceptance'));
  useEffect(()=>{let cancelled=false;if(latestCandidate && pane==='programme') void coachingApi<CoachingCandidate>('candidates/'+latestCandidate.id).then(c=>{if(!cancelled)setCandidate(c);}).catch(e=>{if(!cancelled)setError(e.message);});return()=>{cancelled=true;};},[latestCandidate?.id,pane]);
  const activeJob=jobs.find(j=>j.status==='queued'||j.status==='running');
  useEffect(()=>{if(!activeJob)return;let cancelled=false;const timer=setInterval(()=>{void refresh().catch(e=>{if(!cancelled)setError(e.message);});},2000);return()=>{cancelled=true;clearInterval(timer);};},[activeJob?.id,refresh]);
  const workout=plan?.workouts.find(w=>w.date===selectedDate);
  useEffect(()=>{let stopped=false;setDiary(null);if(authenticated && workout)void coachingApi<TrainingDiary>(`diary?date=${selectedDate}&workout_id=${workout.id}`).then(d=>{if(!stopped)setDiary(d);}).catch(e=>{if(!stopped)setError(e.message);});return()=>{stopped=true;};},[authenticated,workout,selectedDate]);
  async function action(fn:()=>Promise<void>) {if(actionLock.current)return;actionLock.current=true;setBusy(true);setError('');setNotice('');try{await fn();}catch(e){setError(e instanceof Error?e.message:'Could not complete this action.');}finally{actionLock.current=false;setBusy(false);}}
  async function saveSets(exercise:Exercise,sets:(LoggedSet&{id:string})[],expected_revision:number):Promise<ExerciseCompletion|undefined> {
    try {const saved=await coachingApi<TrainingDiary>(`exercises/${exercise.exercise_id}/sets`,'PUT',{date:selectedDate,sets,expected_revision});setDiary(saved);setNotice('Actual results saved. Your prescription is unchanged.');return saved.completions.find(e=>e.exercise_id===exercise.exercise_id);}
    catch(e){setError(e instanceof Error?e.message:'Could not save actuals.');return undefined;}
  }
  const currentDay=status?.today || today();
  if(loading)return <Screen title="Coaching"><Loader loading error="" retry={()=>{}} /></Screen>;
  if(!authenticated)return <Screen title="Coaching"><Notice error text="Sign in to your PocketPT account to continue." /></Screen>;
  if(!status)return <Screen title="Coaching"><Loader loading error={error} retry={()=>void action(refresh)} /></Screen>;
  return <Screen title={pane==='home'?'Coaching':pane==='assessment'?'Athlete assessment':pane==='screening'?'Readiness':pane==='programme'?'Your programme':pane==='train'?'Workout':pane==='history'?'Training history':'Recovery & technique'}
    onBack={pane==='home'?undefined:()=>pane==='assessment' && assessmentStep>0?setAssessmentStep(assessmentStep-1):setPane('home')} onRefresh={()=>void action(refresh)} refreshing={busy}>
    <Notice error text={error} /><Notice text={notice} />{status.synthetic && <Notice text="SYNTHETIC TEST ENVIRONMENT - these observations are not real training evidence." />}
    {!status.enabled && <Notice error text="Hypertrophy coaching is paused. Your saved history remains available." />}
    {pane==='programme' && <>
      {!status.screening || status.screening.status!=='completed_no_reported_concerns' ? <>
        <TrainingReadiness value={readiness} onChange={setReadiness} />
        <Button title="Save readiness" disabled={busy||!status.assessment||!readinessComplete(readiness)} onPress={()=>void action(async()=>{await coachingApi('screening','PUT',{screening:{...readiness,observed_on:currentDay},expected_revision:status.state.revision});await refresh();setReadiness(emptyReadiness());})} />
      </> : null}
      {activeJob && <ProfessorProgress stage={activeJob.phase==='roadmap'?'reviewing':activeJob.phase==='draft'?'building':'checking'} goal="hypertrophy" />}
      {!activeJob && !latestCandidate && !plan && status.screening?.status==='completed_no_reported_concerns' && <>
        <Card><Txt bold size={22}>Your training programme</Txt><Txt muted>Your saved assessment is ready for training preparation.</Txt>
        <Button title={jobs.length?'Generate training again':'Generate training'} disabled={busy||!status.enabled||!status.generation_enabled} onPress={()=>void action(async()=>{await coachingApi('start-training','POST',{});await refresh();})} />
        {!status.generation_enabled && <Notice text="Training generation is temporarily unavailable. Your details are saved." />}</Card>
      </>}
      {jobs.filter(j=>j.status==='stopped'||j.status==='rejected'||j.status==='needs_information').slice(0,1).map(j=><Notice key={j.id} error text="The last programme could not be completed. Your assessment is saved. Review your details or try again when generation is available." />)}
      {plan && <Button title="Open workouts" onPress={()=>setPane('train')} />}
      {candidate && (candidate.status==='validated_pending_human_review'||candidate.status==='reviewed_pending_acceptance') && <>
        <Roadmap value={candidate.bundle.roadmap} />
        {candidate.validation.coaching_observations?.filter(x=>x.kind==='material_coaching_concern').map((x,i)=><Notice key={i} error text={x.message || x.question || 'Review this concern before accepting.'} />)}
        {candidate.validation.block?.weeks.map((week,wi)=><View key={wi} style={{gap:8}}>
          <Txt bold size={22}>Week {wi+1}</Txt>
          {week.workouts.filter(w=>w.exercises.length>0).map(w=><Card key={w.day_name}><Txt bold size={20}>{w.day_name} · {w.duration_minutes.toFixed(1)} min</Txt><Txt>{w.focus}</Txt>
            {w.exercises.map((e,i)=><View key={e.exercise_key} style={{gap:5,marginVertical:7}}><Txt bold>{i+1}. {e.name}</Txt>
              <Txt muted size={12}>{unitName[candidate.bundle.units[e.exercise_key]] || candidate.bundle.units[e.exercise_key]} · starting load unknown</Txt>
              {e.typed_prescription.sets.map((t,n)=><Txt key={n} size={13}>{t.set_type==='warmup'?'Warm-up':'Working'}: {t.repeat} × {t.reps_min}–{t.reps_max} reps · RIR {t.rir} · {t.rest_seconds}s rest</Txt>)}
            </View>)}</Card>)}
        </View>)}
        <Txt muted>Review the complete programme and its suitability for you before accepting.</Txt>
        <Button title="Accept programme" disabled={busy||!status.enabled||!status.acceptance_allowed||candidate.validation.mandatory_failures.length>0} onPress={()=>confirm('Accept programme?','This makes the reviewed programme your active training. Existing history is preserved.',()=>void action(async()=>{await coachingApi('accept-programme','POST',{candidate_id:candidate.id,digest:candidate.digest,expected_revision:status.state.revision,confirm_acceptance:true});setCandidate(null);await refresh();setPane('train');}))} />
      </>}
      <Row><Button title="Training history" secondary onPress={()=>{setPane('history');void action(refresh);}} /><Button title="Feedback" secondary onPress={()=>setPane('feedback')} /></Row>
    </>}
    {pane==='train' && <>{!plan?<Card><Txt>No accepted programme yet.</Txt><Button title="Open programme" onPress={()=>setPane('programme')} /></Card>:<><Txt muted>{plan.active?'Active reviewed programme':'Read-only previous version'}</Txt>{plan.provenance && <Card><Txt bold>Programme record</Txt><Txt muted>{plan.provenance.origin==='stage84_ai_generated'?'AI generated, independently validated and individually accepted':plan.provenance.origin==='manual_reviewed_import'?'Reviewed programme imported and independently validated':plan.provenance.origin?.replaceAll('_',' ')||'Source recorded'}</Txt>{!!plan.provenance.model_identifier && <Txt muted>{plan.provenance.model_identifier}{plan.provenance.reasoning_effort?` Â· ${plan.provenance.reasoning_effort} reasoning`:''}</Txt>}{!!plan.provenance.generated_at && <Txt muted>Generated {plan.provenance.generated_at.slice(0,10)}</Txt>}{!!plan.provenance.accepted_at && <Txt muted>Accepted {plan.provenance.accepted_at}</Txt>}</Card>}<Txt bold>Week of {monday(selectedDate)}</Txt><Row><Button title="Previous week" secondary disabled={!plan.workouts.some(w=>monday(w.date)===shift(monday(selectedDate),-7))} onPress={()=>setSelectedDate(shift(monday(selectedDate),-7))} /><Button title="Next week" secondary disabled={!plan.workouts.some(w=>monday(w.date)===shift(monday(selectedDate),7))} onPress={()=>setSelectedDate(shift(monday(selectedDate),7))} /></Row>{plan.workouts.filter(w=>w.exercises.length>0 && monday(w.date)===monday(selectedDate)).map(w=><Button key={w.id} title={`${w.day_name} ${w.date} - ${w.focus}`} secondary onPress={()=>{setSelectedDate(w.date);setOpened(null);}} />)}
      {workout && <><Txt bold size={22}>{workout.focus}</Txt><Txt>{workout.date} - {workout.duration} estimated</Txt>{workout.exercises.length>0 && <MuscleMap exercises={workout.exercises} />}<Txt muted>{diary?.workout_totals.completed_sets || 0} working sets logged. {diary?.completed_workout_ids.includes(workout.id)?'Workout complete.':''}</Txt>{selectedDate>currentDay && <Notice text="Future workout preview. Record actual results on the day, not invented future performance." />}
        {workout.exercises.map(e=><ExerciseSets key={`${e.exercise_id}-${selectedDate}`} exercise={e} saved={diary?.completions.find(x=>x.exercise_id===e.exercise_id)} open={opened===e.exercise_id} onToggle={()=>setOpened(opened===e.exercise_id?null:e.exercise_id)} disabled={!status.enabled||!plan.active||selectedDate>currentDay||!diary} error="" onSave={(rows,revision)=>saveSets(e,rows,revision)} onReload={()=>void action(async()=>setDiary(await coachingApi<TrainingDiary>(`diary?date=${selectedDate}&workout_id=${workout.id}`)))} />)}
      </>}</>}</>}
    {pane==='history' && <><Txt>{review?.reason}</Txt><Txt muted>{review?.incomplete_performance_evidence?'Incomplete evidence - progression held.':'Available for manual review; no automatic progression.'}</Txt>{status.candidates.filter(x=>x.status==='accepted').map(x=><Card key={x.id}><Txt bold>Accepted programme {x.id}{x.id===status.state.active_candidate?' - current':''}</Txt><Button title="View saved workouts" secondary onPress={()=>void action(async()=>{setPlan((await coachingApi<{plan:CoachingPlan}>(`plan?candidate_id=${x.id}`)).plan);setPane('train');})} />{x.id!==status.state.active_candidate && <Button title="Restore this reviewed version" disabled={busy||!status.enabled||!status.acceptance_allowed} secondary onPress={()=>confirm('Restore reviewed programme?','Only routing changes. All dated actuals and old prescriptions remain in history.',()=>void action(async()=>{await coachingApi('rollback','POST',{expected_revision:status.state.revision,candidate_id:x.id});await refresh();}))} />}</Card>)}
      {review?.logs.map((raw,i)=>{const entry=raw as {name?:string;date?:string;measurement_unit?:string;sets?:LoggedSet[]};return <Card key={i}><Txt bold>{entry.date} - {entry.name}</Txt><Txt muted>{unitName[entry.measurement_unit || '']}</Txt>{entry.sets?.map((s,n)=><Txt key={n} size={13}>{s.set_type==='warmup'?'Warm-up':'Working'} {n+1}: {s.reps ?? '?'} reps{s.weight==null?'':` - ${s.weight} kg`} - RIR {s.rir ?? 'unknown'} - {s.completed?'done':'partial'}</Txt>)}</Card>;})}
      {review?.decision_history?.filter(e=>e.kind==='manual_adjustment_proposed').map(e=>{const n=JSON.parse(e.body_json) as {kind:string;reason:string;proposed_change:string};return <Card key={e.id}><Txt bold>Proposed {n.kind} - awaiting review</Txt><Txt>{n.reason}</Txt><Txt>{n.proposed_change}</Txt><Txt muted>Your prescription has not changed.</Txt></Card>;})}</>}
    {pane==='feedback' && <><Feedback disabled={busy||!status.enabled} onSave={r=>action(async()=>{await coachingApi('observations','POST',{request_key:randomUUID(),report:{schema_version:1,observed_on:currentDay,...r}});await refresh();setNotice('Feedback saved for individual review. No automatic progression or regeneration.');})} onPause={()=>confirm('Pause PocketPT coaching?','New changes stop; history stays readable. Resuming requires the operator.',()=>void action(async()=>{await coachingApi('pause','POST',{});await refresh();}))} />
      {plan && <ManualProposal disabled={busy||!status.enabled} incomplete={review?.incomplete_performance_evidence!==false || review?.action==='manual_review_required'} onSave={r=>action(async()=>{await coachingApi('manual-proposals','POST',r);await refresh();setNotice('Proposal and its observation snapshot saved for individual review. Your current prescription is unchanged.');})} />}</>}
  </Screen>;
}

function Feedback({disabled,onSave,onPause}:{disabled:boolean;onSave:(v:Record<string,unknown>)=>Promise<void>;onPause:()=>void}) {
  const [value,setValue]=useState<Record<string,string>>({recovery:'unknown',technique:'unknown',difficulty:'unknown',energy:'unknown',sleep:'unknown',limitations:'unknown'}),[notes,setNotes]=useState('');
  return <><Txt>Report what you actually observed. Unknown is permitted. Missing observations hold progression; reported problems receive manual review.</Txt>{Object.entries({recovery:['unknown','good','mixed','poor'],technique:['unknown','confident','unsure'],difficulty:['unknown','easy','manageable','hard'],energy:['unknown','good','low'],sleep:['unknown','adequate','disrupted'],limitations:['unknown','none','active']}).map(([k,choices])=><Card key={k}><Txt bold>{k}</Txt>{choices.map(v=><Choice key={v} title={`${k}: ${v}`} selected={value[k]===v} onPress={()=>setValue({...value,[k]:v})} />)}</Card>)}<Input label="Recovery or technique observations" multiline value={notes} onChangeText={setNotes} /><Button title="Save observations" disabled={disabled} onPress={()=>void onSave({...value,limitations:{status:value.limitations,avoid_exercises:[]},notes})} /><Button title="Pause PocketPT coaching" secondary destructive disabled={disabled} onPress={onPause} /></>;
}

function ManualProposal({disabled,incomplete,onSave}:{disabled:boolean;incomplete:boolean;onSave:(v:Record<string,string>)=>Promise<void>}) {
  const [kind,setKind]=useState('maintain'),[reason,setReason]=useState(''),[change,setChange]=useState('');
  return <Card><Txt bold>Request an adjustment review</Txt><Txt muted>Record a proposed change against your saved actuals and feedback. This does not apply a change or regenerate your week. Changes still need individual review and independent validation.</Txt>
    {['maintain','reduce','substitute','progress'].map(k=><Choice key={k} title={k} selected={kind===k} onPress={()=>setKind(k)} />)}
    {incomplete && kind==='progress' && <Notice text="Progression is held while performance evidence is incomplete or a concern needs review." />}
    <Input label="Observed reason for review" multiline value={reason} onChangeText={setReason} /><Input label="Proposed adjustment for review" multiline value={change} onChangeText={setChange} />
    <Button title="Save adjustment proposal" secondary disabled={disabled||reason.trim().length<10||change.trim().length<10||(kind==='progress'&&incomplete)} onPress={()=>void onSave({kind,reason,proposed_change:change})} /></Card>;
}
