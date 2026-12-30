import {useCallback,useEffect,useRef,useState} from 'react';
import { ReportIssue } from "./ReportIssue";
import { workoutIssueContext } from "./issueDiagnostics";
import {AppState,BackHandler,View} from 'react-native';
import {randomUUID} from 'expo-crypto';
import {API_URL} from './api';
import {coachingApi} from './coachingApi';
import type {CoachingCandidate,CoachingJob,CoachingPlan,CoachingRoadmap,CoachingStatus} from './coachingTypes';
import {ExerciseSets} from './ExerciseSets';
import {measurementConvention,startingLoadRecommendation,unitName} from './coachingUnits';
import {ProfessorProgress} from './ProfessorProgress';
import {MuscleMap} from './MuscleMap';
import {Bar} from './components';
import type {Exercise,ExerciseCompletion,LoggedSet,TrainingDiary} from './types';
import {Screen,Button,Card,Choice,DateSelector,Input,Loader,Notice,Row,Txt,confirm,today} from './ui';
import {useSession} from './session';
import {resolveWorkoutDate,type WorkoutIntent} from './workoutDate';
import {useRestTimer,RestTimerCard} from './WorkoutRestTimer';

function shortWorkoutName(focus:string,day:string) {
  const match=focus.match(/\b(upper|lower|push|pull|legs|full body)\b(?:\s*([A-C1-3])\b)?/i);
  if(!match)return `${day} workout`;
  const part=match[1].toLowerCase();
  const name=part==='upper'?'Upper Body':part==='lower'||part==='legs'?'Lower Body':part==='full body'?'Full Body':part[0].toUpperCase()+part.slice(1);
  return `${name}${match[2]?` ${match[2].toUpperCase()}`:''}`;
}
function HistoricalRoadmap({value}:{value:CoachingRoadmap}) {
  if(!value.phases.some(phase=>phase.exit_criteria || phase.milestones))return null;
  return <Card><Txt bold>Your roadmap</Txt><Txt>{value.assessment}</Txt>{value.phases.map(phase=><View key={phase.id} style={{gap:6}}>
    <Txt bold>{phase.purpose}</Txt>
    <Txt muted>{phase.horizon_weeks} weeks{phase.exit_criteria?.length ? ' · Review at the exit criteria' : ''}</Txt>
    {phase.exit_criteria?.map((criterion,index)=><Txt key={index} muted size={12}>{criterion}</Txt>)}
  </View>)}</Card>;
}
function candidateWeeklyVolume(candidate:CoachingCandidate) {
  const exercises=(candidate.validation.block?.weeks ?? []).flatMap(week=>week.workouts.flatMap(workout=>workout.exercises));
  const targets:{set_type?:string;repeat:number}[]=exercises.flatMap(exercise=>
    exercise.targets
      ? exercise.targets.map(target=>({set_type:target.set_type,repeat:target.repeat}))
      : (exercise.typed_prescription?.sets ?? []).map(target=>({set_type:target.set_type,repeat:target.repeat})));
  return {
    working:candidate.validation.measurements?.weekly_working_sets ?? targets.filter(target=>target.set_type==='working').reduce((total,target)=>total+target.repeat,0),
    preparation:candidate.validation.preparation
      ? candidate.validation.preparation.reduce((total,row)=>total+(row.actual_ramp_sets ?? 0),0)
      : targets.filter(target=>target.set_type==='warmup').reduce((total,target)=>total+target.repeat,0),
  };
}

export default function HypertrophyCoachScreen({intent,focused=true,onSavedWorkouts,onEditPreferences}:{intent?:(WorkoutIntent & {programme?:boolean});focused?:boolean;onSavedWorkouts?:()=>void;onEditPreferences?:()=>void}={}) {
  const {member}=useSession();
  const authenticated=Boolean(member);
  const [loading,setLoading]=useState(true),[busy,setBusy]=useState(false),[error,setError]=useState(''),[notice,setNotice]=useState('');
  const [pane,setPane]=useState('programme');
  const [foreground,setForeground]=useState(AppState.currentState!=='background');
  const [status,setStatus]=useState<CoachingStatus|null>(null),[plan,setPlan]=useState<CoachingPlan|null>(null),[jobs,setJobs]=useState<CoachingJob[]>([]),[candidate,setCandidate]=useState<CoachingCandidate|null>(null);
  const [selectedDate,setSelectedDate]=useState(today()),[diary,setDiary]=useState<TrainingDiary|null>(null),[opened,setOpened]=useState<number|null>(null),[review,setReview]=useState<{reason:string;action:string;incomplete_performance_evidence:boolean;block_complete?:boolean;logs:unknown[];reports:unknown[];decision_history?:{id:number;kind:string;body_json:string}[]}|null>(null);
  const [replacementPicker,setReplacementPicker]=useState<{exerciseId:number;revision:number;alternatives:{key:string;name:string}[];message:string|null;date:string;selected?:string;requestId:string}|null>(null);
  const actionLock=useRef(false);
  const generationKey=useRef<string | null>(null);
  const refresh=useCallback(async()=>{
    const [s,p,j,r]=await Promise.all([coachingApi<CoachingStatus>('status'),coachingApi<{plan:CoachingPlan|null}>('plan'),coachingApi<{jobs:CoachingJob[]}>('generations'),coachingApi<typeof review>('manual-review')]);
    const unchanged=<T,>(previous:T,next:T)=>JSON.stringify(previous)===JSON.stringify(next)?previous:next;
    setStatus(previous=>unchanged(previous,s));setPlan(previous=>unchanged(previous,p.plan));setJobs(previous=>unchanged(previous,j.jobs));setReview(previous=>unchanged(previous,r));
    return s;
  },[]);
  useEffect(()=>{let active=true;void refresh().catch(e=>{if(active)setError(e instanceof Error?e.message:'Could not connect to coaching.');}).finally(()=>{if(active)setLoading(false);});return()=>{active=false;};},[refresh,member?.id]);
  useEffect(()=>{const back=BackHandler.addEventListener('hardwareBackPress',()=>{if(pane!=='programme'){setPane('programme');return true;}return false;});return()=>back.remove();},[pane]);
  const handledIntent=useRef<typeof intent>(undefined);
  const initialPlan=useRef(false);
  const [requestedWorkout,setRequestedWorkout]=useState<number>();
  useEffect(()=>{
    if(intent?.programme && handledIntent.current!==intent){
      handledIntent.current=intent;
      initialPlan.current=true;
      setPane('programme');
      return;
    }
    if(!plan)return;
    if(intent?.date && handledIntent.current!==intent){
      handledIntent.current=intent;
      initialPlan.current=true;
      setSelectedDate(intent.date);setRequestedWorkout(intent.workoutId);setOpened(null);setPane('train');
    }else if(!initialPlan.current){
      initialPlan.current=true;
      setSelectedDate(status?.today ?? today());setPane('train');
    }
  },[intent,plan,status?.today]);
  useEffect(()=>{if(focused && !intent?.date && pane==='train')setSelectedDate(status?.today ?? today());},[focused]);
  const latestCandidate=status?.candidates.find(c=>c.state_revision===status.state.revision && (c.status==='validated_pending_human_review'||c.status==='reviewed_pending_acceptance'));
  useEffect(()=>{let cancelled=false;if(latestCandidate && pane==='programme') void coachingApi<CoachingCandidate>('candidates/'+latestCandidate.id).then(c=>{if(!cancelled)setCandidate(c);}).catch(e=>{if(!cancelled)setError(e.message);});return()=>{cancelled=true;};},[latestCandidate,pane]);
  const currentCandidate=latestCandidate && candidate?.id===latestCandidate.id?candidate:null;
  const activeJob=jobs.find(j=>j.status==='queued'||j.status==='running');
  const latestJob=jobs[0];
  const reviewedCandidate=useRef<number | undefined>(undefined);
  useEffect(()=>{
    if(latestCandidate && reviewedCandidate.current!==latestCandidate.id){
      reviewedCandidate.current=latestCandidate.id;
      setPane('programme');
    }
  },[latestCandidate]);
  const coachingQuestions=(latestJob?.status==='needs_information'?latestJob.result?.independent_validation?.questions:undefined)
    ?? status?.capability_questions;
  const durationFailure=latestJob?.status==='rejected'
    ? latestJob.result?.independent_validation?.mandatory_failures
      ?.filter(failure=>failure.id==='explicit_duration').map(failure=>failure.message).filter(Boolean).join('\n')
    : undefined;
  const expiredCandidate=Boolean(currentCandidate && currentCandidate.bundle.start_date<=(status?.today || today()));
  useEffect(()=>{const subscription=AppState.addEventListener('change',state=>{
    setForeground(state==='active');
    if(state==='active' && authenticated)void refresh().catch(e=>setError(e instanceof Error?e.message:'Could not refresh coaching.'));
  });return()=>subscription.remove();},[authenticated,refresh]);
  useEffect(()=>{
    if(!activeJob||!foreground||!authenticated)return;
    let cancelled=false;
    let pending=false;
    const timer=setInterval(()=>{
      if(pending)return;
      pending=true;
      void refresh().catch(e=>{if(!cancelled)setError(e.message);}).finally(()=>{pending=false;});
    },2000);
    return()=>{cancelled=true;clearInterval(timer);};
  },[activeJob,authenticated,foreground,refresh]);
  const resolved=plan?resolveWorkoutDate(plan,status?.today ?? today(),{date:selectedDate,workoutId:requestedWorkout}):null;
  const workout=resolved?.workout;
  const visibleDiary=diary?.date===selectedDate && diary.workout_id===workout?.id?diary:null;
  const workoutScope=workout?`${member?.id}:${plan?.plan_id}:${selectedDate}:${workout.id}`:'';
  const scope=useRef(workoutScope);scope.current=workoutScope;
  const saveLock=useRef(false), diaryVersion=useRef(0);
  const timer=useRestTimer(member?.id,workoutScope);
  const [summary,setSummary]=useState(false);
  const diaryPath=pane==='train' && workout?`diary?date=${selectedDate}&workout_id=${workout.id}`:'';
  const reloadDiary=useCallback(async(signal?:AbortSignal)=>{
    if(!diaryPath)return;
    const version=++diaryVersion.current;
    const data=await coachingApi<TrainingDiary>(diaryPath,'GET',undefined,signal);
    if(!signal?.aborted && scope.current===workoutScope && version===diaryVersion.current)setDiary(data);
    return data;
  },[diaryPath,workoutScope]);
  const diaryLoadKey=`${member?.id ?? ''}:${diaryPath}`;
  const loadedDiaryPath=useRef('');
  useEffect(()=>{
    const controller=new AbortController();
    if(loadedDiaryPath.current!==diaryLoadKey){
      loadedDiaryPath.current=diaryLoadKey;
      setDiary(null);setSummary(false);
    }
    if(authenticated && focused && foreground && diaryPath)void reloadDiary(controller.signal).catch(e=>{if(!controller.signal.aborted)setError(e.message);});
    return()=>controller.abort();
  },[authenticated,focused,foreground,diaryPath,diaryLoadKey,reloadDiary]);
  async function action(fn:()=>Promise<unknown>) {if(actionLock.current)return;actionLock.current=true;setBusy(true);setError('');setNotice('');try{await fn();}catch(e){setError(e instanceof Error?e.message:'Could not complete this action.');}finally{actionLock.current=false;setBusy(false);}}
  async function saveSets(exercise:Exercise,sets:(LoggedSet&{id:string})[],expected_revision:number):Promise<ExerciseCompletion|undefined> {
    if(saveLock.current)throw new Error('Another set is being saved. Try again shortly.');
    saveLock.current=true;
    ++diaryVersion.current;
    try {
      const saved=await coachingApi<TrainingDiary>(`exercises/${exercise.exercise_id}/sets`,'PUT',{date:selectedDate,sets,expected_revision,replacement_revision:exercise.replacement_revision??0});
      if(scope.current===workoutScope)setDiary(previous => ({
        ...saved,
        recommendations: previous?.date===saved.date && previous.workout_id===saved.workout_id
          ? previous.recommendations : undefined,
      }));
      return saved.completions.find(e=>e.exercise_id===exercise.exercise_id);
    }catch(error){
      const refreshed=scope.current===workoutScope?await reloadDiary().catch(()=>undefined):undefined;
      const recorded=refreshed?.completions.find(e=>e.exercise_id===exercise.exercise_id);
      const fields=['id','weight','reps','seconds','distance_m','rpe','rir','setup_note','completed'] as const;
      if(recorded?.sets?.length===sets.length && recorded.sets.every((row,i)=>
        fields.every(field=>(row[field]??null)===(sets[i][field]??null))))return recorded;
      throw error;
    }finally{saveLock.current=false;}
  }
  async function openReplacement(exercise:Exercise){
    await action(async()=>{
      const options=await coachingApi<{replacement_revision:number;alternatives:{key:string;name:string}[];message:string|null}>(`exercises/${exercise.exercise_id}/alternatives?date=${selectedDate}`);
      setReplacementPicker({exerciseId:exercise.exercise_id,revision:options.replacement_revision,alternatives:options.alternatives,message:options.message,date:selectedDate,requestId:randomUUID()});
    });
  }
  const currentDay=status?.today || today();
  const trainingGoal = status?.assessment?.profile?.primary_goal;
  const goalChanged = Boolean(plan?.training_goal && trainingGoal && plan.training_goal !== trainingGoal);
  const replacementNeeded = status?.replacement_needed ?? goalChanged;
  if(loading)return <Screen title="Coaching" report={<ReportIssue screen="Coaching" />}><Loader loading error="" retry={()=>{}} /></Screen>;
  if(!authenticated)return <Screen title="Coaching"><Notice error text="Sign in to your PocketPT account to continue." /></Screen>;
  if(!status)return <Screen title="Coaching" report={<ReportIssue screen="Coaching" context={{errors:[!!error && "training_load"]}} />}><Loader loading error={error} retry={()=>void action(refresh)} /></Screen>;
  const reportScreen = pane==='programme'?'Programme':
    pane==='train'?'Workout':pane==='history'?'Training history':pane==='feedback'?'Recovery & technique':'Coaching';
  const shownCandidate = pane==='programme' && !activeJob && currentCandidate &&
    (currentCandidate.status==='validated_pending_human_review'||currentCandidate.status==='reviewed_pending_acceptance') ? currentCandidate : null;
  return <Screen title={pane==='home'?'Train':pane==='programme'?'Your programme':pane==='train'?'Workout':pane==='history'?'Training history':'Recovery & technique'}
    report={<ReportIssue screen={reportScreen} context={{
      date: pane==='train' ? selectedDate : undefined,
      programme_id: pane==='train' || pane==='programme' ? plan?.plan_id : undefined,
      candidate_id: shownCandidate?.id ?? (pane==='train' ? plan?.candidate_id : undefined),
      workouts: pane==='train' && workout ? [workoutIssueContext(workout,selectedDate,visibleDiary,
        Boolean(plan?.active && status.enabled && !summary))] :
        shownCandidate?.validation.block?.weeks.flatMap(week => week.workouts.filter(w => w.exercises.length).map(w => ({
          focus:w.focus, exercises:w.exercises.map(e => ({
            exercise_key:e.exercise_key, name:e.name, measurement_unit:shownCandidate.bundle.units[e.exercise_key],
            targets:(e.targets ?? e.typed_prescription?.sets ?? []).map((t,index)=>({ ...t, rir:t.rir ?? e.typed_prescription?.sets[index]?.rir })),
            recommendations:[e.instructions],
          })),
        }))),
      recommendations: pane==='programme' ? [
        plan?.assessment, shownCandidate?.bundle.prescription?.assessment ?? shownCandidate?.validation.block?.assessment,
        ...(coachingQuestions ?? []),
      ] : pane==='history' ? [review?.reason] : undefined,
      errors: [(!!error || (pane==='programme' && !!durationFailure)) && "coaching_action"],
    }} />}
    onBack={pane==='programme'?undefined:()=>setPane('programme')} onRefresh={()=>void action(refresh)} refreshing={busy}>
    <Notice error text={error} /><Notice text={notice} />{status.synthetic && <Notice text="SYNTHETIC TEST ENVIRONMENT - these observations are not real training evidence." />}
    {!status.enabled && <Notice error text="Programme changes are paused. You can view your saved training history." />}
    {pane==='programme' && <>
      {onEditPreferences && <Button title="Edit training preferences" secondary disabled={busy || !!activeJob} onPress={onEditPreferences} />}
      {activeJob && <>
        <ProfessorProgress stage={activeJob.phase==='roadmap'?'reviewing':activeJob.phase==='draft'?'building':'checking'} goal={trainingGoal} />
        <Button title={activeJob.phase==='cancel_requested'?'Cancelling…':'Cancel generation'} secondary
          disabled={busy || activeJob.phase==='cancel_requested'} onPress={()=>void action(async()=>{
            await coachingApi(`generations/${activeJob.id}/cancel`,'POST',{});
            await refresh();
          })} />
      </>}
      {!activeJob && (!latestCandidate || expiredCandidate) && <Card>
        {expiredCandidate && <Notice text="This programme’s start date has passed. Generate a new one to review." />}
        <Button title="Generate new programme" disabled={busy||!status.enabled||!status.generation_enabled} onPress={()=>void action(async()=>{
          generationKey.current ??= randomUUID();
          await coachingApi('start-training','POST',{request_key:generationKey.current,...(status.state.active_candidate ? {replace_current:true}: {})});
          generationKey.current=null;
          await refresh();
        })} />
        {plan?.active && !replacementNeeded && (review?.block_complete===true || (!!plan.effective_until && plan.effective_until<currentDay)) &&
          <Button title="Continue programme" secondary disabled={busy||!status.enabled||!status.generation_enabled} onPress={()=>void action(async()=>{
            generationKey.current ??= randomUUID();
            await coachingApi('start-training','POST',{request_key:generationKey.current});
            generationKey.current=null;
            await refresh();
          })} />}
        {!status.generation_enabled && <Notice text="Training generation is temporarily unavailable. Your preferences are saved." />}
      </Card>}
      {latestJob?.status==='cancelled' && <Notice text="Programme generation cancelled." />}
      {coachingQuestions?.length ? <Card>
        <Txt bold>More information needed</Txt>
        {coachingQuestions.map((question,index)=><Txt key={index}>{question}</Txt>)}
        <Txt muted>Review your training preferences before requesting training again.</Txt>
      </Card> : durationFailure ? <Notice error text={durationFailure} />
      : (latestJob?.status==='stopped'||latestJob?.status==='rejected'||latestJob?.status==='needs_information') &&
        <Notice error text="The last programme could not be completed. Your assessment is saved. Review your details or try again when generation is available." />}
      {plan && <Card>
        <Txt bold size={20}>{plan.name}</Txt>
        {plan.effective_from && <Txt bold size={18}>Programme start date: {plan.effective_from}</Txt>}
        {plan.effective_until && <Txt muted>Programme ends: {plan.effective_until}</Txt>}
        {plan.working_sets != null && <Txt>Weekly working sets: {plan.working_sets}</Txt>}
        {plan.preparation_sets != null && <Txt muted>Preparation sets (warm-ups): {plan.preparation_sets} - not counted in working-set volume</Txt>}
        {plan.assessment && <><Txt bold>Coaching assessment</Txt><Txt>{plan.assessment}</Txt></>}
      </Card>}
      {plan?.provenance?.model_identifier && <Txt muted>Programme model: {plan.provenance.model_identifier}</Txt>}
      {plan && <Button title="Open workouts" onPress={()=>{setSelectedDate(currentDay);setRequestedWorkout(undefined);setOpened(null);setPane('train');}} />}
      {!activeJob && currentCandidate && candidate && (candidate.status==='validated_pending_human_review'||candidate.status==='reviewed_pending_acceptance') && <>
        <HistoricalRoadmap value={candidate.bundle.roadmap} />
        <Card>
          <Txt bold size={18}>Programme start date: {candidate.bundle.start_date}</Txt>
          {!candidate.validation.block?.weeks.some(week=>week.workouts.some(w=>w.exercises.some(e=>e.kind))) && (()=>{const volume=candidateWeeklyVolume(candidate);return <>
            <Txt>Weekly working sets: {volume.working}</Txt>
            <Txt muted>Preparation sets (warm-ups): {volume.preparation} - not counted in working-set volume</Txt>
          </>;})()}
        </Card>
        {(()=>{const assessment=candidate.bundle.prescription?.assessment ?? candidate.validation.block?.assessment;return assessment ? <Card>
          <Txt bold size={18}>Coaching assessment</Txt>
          <Txt>{assessment}</Txt>
        </Card> : null;})()}
        {candidate.validation.coaching_observations?.filter(x=>x.kind==='material_coaching_concern').map((x,i)=><Notice key={i} error text={x.message || x.question || 'Review this concern before accepting.'} />)}
        <Txt bold size={20}>Current working prescription</Txt>
        {candidate.validation.block?.weeks.map((week,wi)=><View key={wi} style={{gap:8}}>
          <Txt bold size={22}>Week {wi+1}</Txt>
          {week.workouts.filter(w=>w.exercises.length>0).map(w=>{
            const exerciseNotes=w.exercises.filter(e=>e.instructions);
            return <Card key={w.day_name}>
              <Txt bold size={20}>{w.day_name} · Est. {Math.round(w.duration_minutes)} min</Txt>
              <Txt bold size={14}>Current working prescription</Txt>
              {w.exercises.map((e,i)=>{
                const typed=e.typed_prescription?.sets ?? [];
                if (e.kind) return <View key={i} style={{gap:5,marginVertical:7}}>
                  <Txt bold>{i+1}. {e.name}</Txt>
                  {e.targets?.map((t,n)=><Txt key={n}>{t.repeat} × {t.seconds ? `${t.seconds}s ` : ''}{t.distance_m ? `${t.distance_m} m ` : ''}{t.reps_min ? `${t.reps_min}–${t.reps_max} reps ` : ''}{t.effort} · {t.rest_seconds}s rest</Txt>)}
                </View>;
                const targets=(e.targets ?? typed).map((t,index)=>t.rir==null && typed[index]?.rir!=null ? {...t,rir:typed[index].rir} : t);
                const unit=candidate.bundle.units[e.exercise_key];
                const startingLoads=Array.from(new Set(targets.filter(t=>t.set_type==='working').map(t=>startingLoadRecommendation(t,unit)).filter((label):label is string=>label!==null)));
                return <View key={e.exercise_key} style={{gap:5,marginVertical:7}}><Txt bold>{i+1}. {e.name}</Txt>
                  <Txt muted size={12}>{measurementConvention(unit)}</Txt>
                  {startingLoads.map((label,n)=><Txt key={n} size={13}>{label}</Txt>)}
                  {targets.map((t,n)=><Txt key={n} size={13}>{t.set_type==='warmup'?'Preparation (warm-up)':'Working'}: {t.repeat} × {t.reps_min}–{t.reps_max} reps · RIR {t.rir ?? 'unknown'} · {t.rest_seconds}s rest</Txt>)}
                </View>;
              })}
              {(w.focus || exerciseNotes.length>0) && <View style={{gap:4,marginTop:6}}>
                <Txt bold size={13}>Coaching guidance (not the current load prescription)</Txt>
                {w.focus && <Txt muted size={12}>Session focus: {w.focus}</Txt>}
                {exerciseNotes.map(e=><Txt key={e.exercise_key} muted size={11}>{e.name}: {e.instructions}</Txt>)}
              </View>}
            </Card>;
          })}
        </View>)}
        <Txt muted>Review the complete programme and its suitability for you before accepting.</Txt>
        {candidate.status==='validated_pending_human_review' && <MeasurementChoices key={candidate.digest} candidate={candidate} disabled={busy||!status.enabled}
          onSave={units=>void action(async()=>{setCandidate(await coachingApi<CoachingCandidate>(`candidates/${candidate.id}/units`,'POST',
            {candidate_digest:candidate.digest,request_key:randomUUID(),units}));await refresh();})} />}
        <Button title="Discard programme" secondary destructive disabled={busy||!status.enabled}
          onPress={()=>confirm('Discard this preview?','You can generate another programme.',()=>void action(async()=>{
            await coachingApi(`candidates/${candidate.id}/discard`,'POST',{});
            setCandidate(null);
            await refresh();
          }))} />
        <Button title="Accept programme" disabled={busy||expiredCandidate||!status.enabled||!status.acceptance_allowed||candidate.validation.mandatory_failures.length>0} onPress={()=>confirm('Accept programme?','This makes the reviewed programme your active training. Existing history is preserved.',()=>void action(async()=>{await coachingApi('accept-programme','POST',{candidate_id:candidate.id,digest:candidate.digest,expected_revision:status.state.revision,confirm_acceptance:true});setCandidate(null);const refreshed=await refresh();setSelectedDate(refreshed.today);setRequestedWorkout(undefined);setPane('train');}))} />
      </>}
      <Row><Button title="Training history" secondary onPress={()=>{setPane('history');void action(refresh);}} /><Button title="Feedback" secondary onPress={()=>setPane('feedback')} /></Row>
    </>}
    {pane==='train' && plan && resolved && <>
      <DateSelector value={selectedDate} onChange={day=>{setReplacementPicker(null);setSelectedDate(day);setRequestedWorkout(undefined);setOpened(null);}} />
      {!plan.active && <Notice text="Previous programme. Saved results are read-only." />}
      {resolved.state==='upcoming' && <Card><Txt>Your programme starts {resolved.start}.</Txt></Card>}
      {resolved.state==='rest' && <Card><Txt bold>Rest day</Txt></Card>}
      {resolved.state==='ended' && <Card><Txt>No workout scheduled. Your programme ran from {resolved.start} to {resolved.end}.</Txt></Card>}
      {resolved.state==='changed' && <Card><Txt>The selected workout has changed.</Txt><Button title="Reload this date" onPress={()=>{setRequestedWorkout(undefined);void action(refresh);}} /></Card>}
      {workout && <><Card style={{gap:8}}>
        <Row><View style={{flex:1,gap:4}}><Txt muted size={11}>YOUR WORKOUT</Txt>
          <Txt bold size={24}>{shortWorkoutName(workout.focus,workout.day_name)}</Txt>
          <Txt muted size={13}>{Math.round(Number.parseFloat(workout.duration))} min · {workout.exercises.length} exercises</Txt>
        </View><MuscleMap exercises={workout.exercises} /></Row>
        {(()=>{const required=workout.exercises.filter(e=>!e.prescription?.optional);
          const planned=required.reduce((n,e)=>n+(e.prescription?.targets.filter(t=>t.set_type==='working').length ?? (Number(e.sets)||0)),0);
          const completed=required.reduce((n,e)=>n+(visibleDiary?.completions.find(c=>c.exercise_id===e.exercise_id)?.sets?.filter(s=>s.completed&&s.set_type==='working').length ?? 0),0);
          const volume=visibleDiary?.workout_totals.logged_volume_kg ?? 0;
          return <><Row><Txt bold size={13} style={{flex:1}}>{completed} / {planned} working sets</Txt><Txt muted size={12}>{volume} kg volume</Txt></Row><Bar fraction={completed/Math.max(planned,1)} /></>;
        })()}
      </Card>
        {visibleDiary?.completed_workout_ids.includes(workout.id) && <Txt bold size={13}>Workout complete ✓</Txt>}
        {summary ? <Card><Txt>Your saved sets are kept. Unfinished sets stay open.</Txt><Button title="Resume workout" onPress={()=>setSummary(false)} /></Card> :
          workout.exercises.map(e=><View style={{gap:8}} key={`${workoutScope}:${e.exercise_id}:${e.prescription?.exercise_key}:${e.replacement_revision??0}`}><ExerciseSets exercise={e}
            saved={visibleDiary?.completions.find(x=>x.exercise_id===e.exercise_id)} comparable={visibleDiary?.comparable_sets?.[e.exercise_id]}
            recommendation={plan.active && status.enabled ? visibleDiary?.recommendations?.[e.exercise_id] : undefined}
            open={opened===e.exercise_id} onToggle={()=>setOpened(opened===e.exercise_id?null:e.exercise_id)}
            disabled={!status.enabled||!plan.active||!visibleDiary} error=""
            draftScope={plan.active?`${API_URL}:${workoutScope}:${e.exercise_id}:${e.prescription?.exercise_key}:${e.replacement_revision??0}`:undefined}
            onReplace={e.prescription?.alpha_policy?()=>void openReplacement(e):undefined}
            canReplace={Boolean(status.enabled&&plan.active&&selectedDate>=currentDay&&visibleDiary&&!visibleDiary.completions.some(row=>row.exercise_id===e.exercise_id))}
            onConfirmedSet={(index,tap,done)=>{
              if(scope.current!==workoutScope)return;
              if(!done){timer.stop();return;}
              const laterExercise=workout.exercises.slice(workout.exercises.indexOf(e)+1).some(item=>!item.prescription?.optional && !visibleDiary?.completions.find(row=>row.exercise_id===item.exercise_id)?.is_complete);
              const laterSet=e.prescription?.targets.slice(index+1).some((target,offset)=>target.set_type==='working' && !visibleDiary?.completions.find(row=>row.exercise_id===e.exercise_id)?.sets?.[index+offset+1]?.completed);
              if(laterExercise||laterSet)timer.start(e.prescription?.targets[index]?.rest_seconds ?? 0,tap);
            }}
            onSave={(rows,revision)=>saveSets(e,rows,revision)} onReload={()=>void action(async()=>{await reloadDiary();})} />
        {replacementPicker?.date===selectedDate && replacementPicker.exerciseId===e.exercise_id && <Card style={{gap:6}}><Txt bold>Choose a replacement</Txt>
          {replacementPicker.message && <Txt muted>{replacementPicker.message}</Txt>}
          {replacementPicker.alternatives.map(option=><Choice key={option.key} title={option.name}
            selected={replacementPicker.selected===option.key}
            onPress={()=>setReplacementPicker({...replacementPicker,selected:option.key,requestId:randomUUID()})} />)}
          {!!replacementPicker.alternatives.length && <Button title="Confirm replacement" disabled={busy||!replacementPicker.selected}
            onPress={()=>void action(async()=>{
              await coachingApi(`exercises/${replacementPicker.exerciseId}/replace`,'POST',{
                date:replacementPicker.date,exercise_key:replacementPicker.selected,
                replacement_revision:replacementPicker.revision,request_id:replacementPicker.requestId});
              setReplacementPicker(null);
              await refresh();
              await reloadDiary();
            })} />}
          <Button title="Keep original exercise" secondary disabled={busy} onPress={()=>setReplacementPicker(null)} />
        </Card>}
        </View>)}
        {plan.active && <RestTimerCard timer={timer} />}
        {!summary && <Button title="Finish for now" secondary onPress={()=>{timer.stop();setSummary(true);}} />}
      </>}
      <Button title="View programme" secondary onPress={()=>{
        setPane('programme');
        if(!plan.active)void action(refresh);
      }} />
    </>}
    {pane==='history' && <><Txt>{review?.reason}</Txt><Txt muted>{review?.incomplete_performance_evidence?'Incomplete evidence - progression held.':'Available for manual review; no automatic progression.'}</Txt>{onSavedWorkouts && <Button title="Browse workouts by date" secondary onPress={onSavedWorkouts} />}{status.candidates.filter(x=>x.status==='accepted').map(x=><Card key={x.id}><Txt bold>Accepted programme {x.id}{x.id===status.state.active_candidate?' - current':''}</Txt><Button title="View saved workouts" secondary onPress={()=>void action(async()=>{setPlan((await coachingApi<{plan:CoachingPlan}>(`plan?candidate_id=${x.id}`)).plan);setPane('train');})} />{x.id!==status.state.active_candidate && <Button title="Restore this reviewed version" disabled={busy||!status.enabled||!status.acceptance_allowed} secondary onPress={()=>confirm('Restore reviewed programme?','Only routing changes. All dated actuals and old prescriptions remain in history.',()=>void action(async()=>{await coachingApi('rollback','POST',{expected_revision:status.state.revision,candidate_id:x.id});await refresh();}))} />}</Card>)}
      {review?.logs.map((raw,i)=>{const entry=raw as {name?:string;date?:string;measurement_unit?:string;sets?:LoggedSet[]};return <Card key={i}><Txt bold>{entry.date} - {entry.name}</Txt><Txt muted>{unitName[entry.measurement_unit || '']}</Txt>{entry.sets?.map((s,n)=><Txt key={n} size={13}>{s.set_type==='warmup'?'Warm-up':'Working'} {n+1}: {s.reps ?? '?'} reps{s.weight==null?'':` - ${s.weight} kg`} - RIR {s.rir ?? 'unknown'} - {s.completed?'done':'partial'}</Txt>)}</Card>;})}
      {review?.decision_history?.filter(e=>e.kind==='manual_adjustment_proposed').map(e=>{const n=JSON.parse(e.body_json) as {kind:string;reason:string;proposed_change:string};return <Card key={e.id}><Txt bold>Proposed {n.kind} - awaiting review</Txt><Txt>{n.reason}</Txt><Txt>{n.proposed_change}</Txt><Txt muted>Your prescription has not changed.</Txt></Card>;})}</>}
    {pane==='feedback' && <><Feedback disabled={busy||!status.enabled} onSave={r=>action(async()=>{await coachingApi('observations','POST',{request_key:randomUUID(),report:{schema_version:1,observed_on:currentDay,...r}});await refresh();setNotice('Feedback saved for individual review. No automatic progression or regeneration.');})} onPause={()=>confirm('Pause PocketPT coaching?','New changes stop; history stays readable. Resuming requires the operator.',()=>void action(async()=>{await coachingApi('pause','POST',{});await refresh();}))} />
      {plan && <ManualProposal disabled={busy||!status.enabled} incomplete={review?.incomplete_performance_evidence!==false || review?.action==='manual_review_required'} onSave={r=>action(async()=>{await coachingApi('manual-proposals','POST',r);await refresh();setNotice('Proposal and its observation snapshot saved for individual review. Your current prescription is unchanged.');})} />}</>}
  </Screen>;
}

function MeasurementChoices({candidate,disabled,onSave}:{candidate:CoachingCandidate;disabled:boolean;onSave:(units:Record<string,string>)=>void}) {
  const [open,setOpen]=useState(false);
  const [units,setUnits]=useState(candidate.bundle.units);
  const choices=Object.entries(candidate.unit_options ?? {}).filter(([,options])=>options.length>1);
  if(!choices.length)return null;
  return <>
    <Button title={open?'Hide measurement choices':'Change measurement units'} secondary onPress={()=>setOpen(!open)} />
    {open && <Card>{choices.map(([key,options])=><View key={key}>
      <Txt bold>{key.replaceAll('_',' ')}</Txt>
      {options.map(unit=><Choice key={unit} title={unitName[unit] ?? unit} selected={units[key]===unit} onPress={()=>setUnits({...units,[key]:unit})} />)}
    </View>)}<Button title="Save units" disabled={disabled||JSON.stringify(units)===JSON.stringify(candidate.bundle.units)} onPress={()=>onSave(units)} /></Card>}
  </>;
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
