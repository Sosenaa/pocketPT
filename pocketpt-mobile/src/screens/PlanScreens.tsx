import { FoodDayScreen } from "./DiaryScreens";
import { ReportIssue } from "../ReportIssue";
import { workoutIssueContext } from "../issueDiagnostics";
import { useEffect, useState } from "react";
import { randomUUID } from "expo-crypto";
import { MuscleMap } from "../MuscleMap";
import { ExerciseSets } from "../ExerciseSets";
import { TrainingAuditSummary } from '../TrainingAuditSummary';
import { prepareWorkoutControls, discardPreparedExercise } from '../workoutNotifications';
import { useSession } from '../session';
import HypertrophyCoachScreen from '../HypertrophyCoachScreen';
import { coachingApi } from '../coachingApi';
import type { BottomTabScreenProps } from "@react-navigation/bottom-tabs";
import type { Tabs } from "../navigation";
import { View } from "react-native";
import { api, ApiError, API_BASE_URL_CONFIGURED } from "../api";
import type { CoachingAccess } from "../coachingTypes";
import { Bar } from "../components";
import { useAction, useResource, useSelectedDate } from "../hooks";
import { useNav, type ScreenProps } from "../navigation";
import type { ExerciseCompletion, TrainingDiary, TrainingPlan } from "../types";
import {
  Button,
  c,
  Card,
  DateSelector,
  Heading,
  Icon,
  Input,
  Loader,
  Notice,
  Row,
  Screen,
  Txt,
  confirm,
  fmt,
  num,
  today,
  weekDay,
} from "../ui";

export function MealPlanScreen({ route, navigation }: ScreenProps<"MealPlan">) {
  return (
    <FoodDayScreen
      initialDate={route.params.date}
      onBack={navigation.goBack}
      planTools
    />
  );
}
function LegacyTrainScreen({ route }: {route:BottomTabScreenProps<Tabs, "Train">['route']}) {
  const {member} = useSession();
  const nav = useNav(),
    [date, setDate] = useSelectedDate(),
    plan = useResource<TrainingPlan>(`getTrainingPlan?date=${date}`, true),
    action = useAction();
  const setActionError = action.setError;
  const [expanded, setExpanded] = useState<Set<number>>(new Set()),
    [errorFor, setErrorFor] = useState<number | null>(null);
  const [showProgramme, setShowProgramme] = useState(false), [showWeek, setShowWeek] = useState(false);
  useEffect(() => {
    if (route.params?.date) setDate(route.params.date);
  }, [route.params?.date, setDate]);
  const workout = plan.data?.workouts.find(
    (w) => w.day_name === weekDay(date) && w.exercises.length > 0,
  );
  const diary = useResource<TrainingDiary>(
    `trainingDiary?date=${date}${workout ? `&workout_id=${workout.id}` : ""}`,
  );
  useEffect(() => {
    let active = true;
    void Promise.resolve().then(() => {
      if (!active) return;
      setExpanded(new Set(workout?.exercises.slice(0, 2).map(exercise => exercise.exercise_id) || []));
      setErrorFor(null);
      setActionError("");
    });
    return () => { active = false; };
  }, [date, workout?.id, workout?.exercises, setActionError]);
  const totalSets =
    workout?.exercises.reduce(
      (sum, exercise) =>
        sum +
        Math.max(
          Number(exercise.sets) || 1,
          diary.data?.completions.find(
            (e) => e.exercise_id === exercise.exercise_id,
          )?.sets?.length || 0,
        ),
      0,
    ) || 0;
  const complete =
    !!workout && !!diary.data?.completed_workout_ids.includes(workout.id);
  function refresh() {
    void plan.refresh();
    void diary.refresh();
  }
  return (
    <Screen refreshing={plan.loading || diary.loading} onRefresh={refresh}
      report={<ReportIssue screen="Train" context={{
        date, programme_id: plan.data?.plan_id,
        workouts: workout ? [workoutIssueContext(workout, date, diary.data)] : undefined,
        recommendations: [plan.data?.adjustment?.reason],
        errors: [!!plan.error && "plan_load", !!diary.error && "training_load", !!action.error && "workout_save"],
      }} />}>
      <DateSelector value={date} onChange={setDate} disabled={action.busy} />
      <Loader
        loading={(plan.loading && !plan.data) || (diary.loading && !diary.data)}
        error={plan.error || diary.error}
        retry={refresh}
      />
      {!plan.loading && !plan.data && !plan.error && (
        <Card>
          <Txt bold size={23}>
            Your training starts here
          </Txt>
          <Txt muted>
            Generate a personalised plan from your goal and available equipment.
          </Txt>
          <Button
            title="Set up my plan"
            onPress={() => nav.navigate("Main", { screen: "More" })}
          />
        </Card>
      )}
      {plan.data && (
        <>
          {plan.data.adjustment && (
            <Notice text={plan.data.adjustment.reason} />
          )}
          {workout ? (
            <>
              <Card>
                <Row>
                  <View style={{ flex: 1, gap: 7 }}>
                    <Txt muted size={11}>
                      {date === today() ? "TODAY’S WORKOUT" : "YOUR WORKOUT"}
                    </Txt>
                    <Txt bold size={25}>
                      {workout.focus}
                      {workout.optional ? ' · Optional' : ''}
                    </Txt>
                    <Txt muted size={13}>
                      Est. {workout.exercise_duration} · {workout.exercises.length}{" "}
                      exercises
                    </Txt>
                  </View>
                  {workout.exercises.some(e => e.prescription && e.prescription.kind !== 'resistance') && !workout.exercises.some(e => e.prescription?.kind === 'resistance')
                    ? <Icon name={workout.exercises.some(e => e.prescription?.kind === 'cycling') ? 'bicycle-outline' : workout.exercises.some(e => e.prescription?.kind === 'swimming') ? 'water-outline' : 'walk-outline'} size={60} color={c.lime} />
                    : <MuscleMap exercises={workout.exercises} />}
                </Row>
                <Row>
                  <View style={{ flex: 1 }}>
                    <Txt bold size={13}>
                      {diary.data?.workout_totals.completed_sets || 0} /{" "}
                      {totalSets} sets logged
                    </Txt>
                  </View>
                  <Txt muted size={12}>
                    {workout.exercises.some(e => e.prescription && e.prescription.kind !== 'resistance')
                      ? `${fmt((diary.data?.workout_totals.logged_seconds || 0) / 60)} min · ${fmt((diary.data?.workout_totals.logged_distance_m || 0) / 1000, 2)} km`
                      : `${fmt(diary.data?.workout_totals.logged_volume_kg)} kg volume`}
                  </Txt>
                </Row>
                <Bar
                  fraction={
                    (diary.data?.workout_totals.completed_sets || 0) /
                    Math.max(totalSets, 1)
                  }
                />
                {complete && (
                  <Txt bold size={13} style={{ color: c.lime }}>
                    Workout completed ✓
                  </Txt>
                )}
              </Card>
              <Heading title="Your exercises" />
              {date > today() && <Txt muted size={12}>Preview for {date}. Log your actual sets on the day of the session.</Txt>}
              {workout.exercises.map((exercise) => (
                <ExerciseSets
                  key={`${date}-${exercise.exercise_id}-${exercise.replacement_revision || 0}`}
                  exercise={exercise}
                  saved={diary.data?.completions.find(
                    (e) => e.exercise_id === exercise.exercise_id,
                  )}
                  previous={diary.data?.previous_sets?.[exercise.exercise_id]}
                  onPrepareControls={date === today() && member ? async (rows, revision) => {
                    await prepareWorkoutControls(member.id, date, exercise, rows, revision);
                    action.setMessage('Workout controls are ready. The tick confirms the values you entered.');
                  } : undefined}
                  onReplace={() => nav.navigate('ReplaceExercise', { date, exerciseId: exercise.exercise_id, name: exercise.name, revision: exercise.replacement_revision || 0 })}
                  canReplace={date >= today() && !action.busy && !plan.loading && !diary.loading && !diary.error && !complete && !diary.data?.completions.some(e => e.exercise_id === exercise.exercise_id) && !(workout as { session_type?: string }).session_type?.includes('event')}
                  open={expanded.has(exercise.exercise_id)}
                  onToggle={() =>
                    setExpanded((previous) => {
                      const next = new Set(previous);
                      if (next.has(exercise.exercise_id))
                        next.delete(exercise.exercise_id);
                      else next.add(exercise.exercise_id);
                      return next;
                    })
                  }
                  disabled={
                    action.busy ||
                    diary.loading ||
                    !!diary.error ||
                    date > today()
                  }
                  error={errorFor === exercise.exercise_id ? action.error : ""}
                  onReload={() => {
                    action.setError("");
                    void diary.refresh();
                  }}
                  onSave={async (rows, revision) => {
                    await discardPreparedExercise(exercise.exercise_id);
                    setErrorFor(exercise.exercise_id);
                    let saved: ExerciseCompletion | undefined;
                    await action.run(async () => {
                      const updated = await api<TrainingDiary>(
                        `trainingDiary/exercises/${exercise.exercise_id}`,
                        {
                          method: "PUT",
                          body: {
                            date,
                            sets: rows,
                            expected_revision: revision,
                            replacement_revision: exercise.replacement_revision || 0,
                          },
                        },
                      );
                      saved = updated.completions.find(
                        (e) => e.exercise_id === exercise.exercise_id,
                      );
                      diary.setData(updated);
                    });
                    return saved;
                  }}
                />
              ))}
              {date <= today() && (
                <Button
                  title={
                    complete
                      ? "Workout complete · Back to Home"
                      : "Finish workout"
                  }
                  disabled={action.busy || diary.loading || !!diary.error}
                  onPress={() =>
                    complete
                      ? nav.navigate("Main", { screen: "Home" })
                      : confirm(
                          "Finish this session?",
                          "Your checked sets are saved. Unchecked sets stay incomplete and unsaved edits are discarded. The workout streak advances when all sets are complete.",
                          () => nav.navigate("Main", { screen: "Home" }),
                        )
                  }
                />
              )}
            </>
          ) : (
            <Card>
              <Txt bold size={23}>
                Rest and recover
              </Txt>
              <Txt muted>
                No workout is scheduled for {weekDay(date)}. Take time to
                recover before your next session.
              </Txt>
            </Card>
          )}
          {plan.data.coaching && <Card>
            {plan.data.coaching.profile_status === 'changed' && <Notice text="Your training preferences have changed. Review this programme to match your current goal and availability." />}
            <Txt bold>{plan.data.coaching.repeating ? 'Continuing your routine' : plan.data.coaching.review_due ? 'Time to review your next block' : `Week ${plan.data.coaching.week} of 4`}</Txt>
            <Button title={showProgramme ? 'Hide programme details' : 'About this block'} secondary onPress={() => setShowProgramme(!showProgramme)} />
            {showProgramme && <>
              {plan.data.coaching.repeating && <Txt muted>Your current prescription continues. Log your results when you want your coach to review progression.</Txt>}
              <Txt muted>{plan.data.coaching.assessment}</Txt>
              <Txt>{plan.data.coaching.roadmap.find(w => w.week === plan.data?.coaching?.week)?.intent || 'Review your actual results and recovery with your coach before starting another block.'}</Txt>
              <TrainingAuditSummary audit={plan.data.coaching.audit} strategy={plan.data.coaching.strategy} week={plan.data.coaching.week} />
            </>}
            <Button title="Review my programme" secondary icon="chatbubble-ellipses-outline" onPress={() => nav.navigate('Coach')} />
          </Card>}
          {!plan.data.coaching && <Button title="Review my programme" secondary icon="chatbubble-ellipses-outline" onPress={() => nav.navigate('Coach')} />}
          <Button title={showWeek ? 'Hide weekly schedule' : 'View weekly schedule'} secondary onPress={() => setShowWeek(!showWeek)} />
          {showWeek && [...plan.data.workouts].sort((a, b) => (a.date || '').localeCompare(b.date || '')).map((item) => (
            <Card key={item.id}>
              <Txt bold>
                {item.day_name} · {item.focus}
                {item.optional ? ' · Optional' : ''}
              </Txt>
              <Txt muted size={13}>
                {item.exercises.length} exercises · Est. {item.exercise_duration}
              </Txt>
            </Card>
          ))}
        </>
      )}
    </Screen>
  );
}

export function TrainScreen({ route, navigation }: BottomTabScreenProps<Tabs, "Train">) {
  const {member}=useSession();
  const memberId=member?.id;
  const [focused, setFocused] = useState(() => navigation?.isFocused?.() ?? true);
  useEffect(() => {
    const focus = navigation?.addListener?.('focus', () => setFocused(true));
    const blur = navigation?.addListener?.('blur', () => setFocused(false));
    return () => { focus?.(); blur?.(); };
  }, [navigation]);
  const [gate,setGate]=useState<{kind:'checking'|'legacy'|'coaching'|'error';message?:string}>({kind:'checking'});
  const [attempt,setAttempt]=useState(0);
  useEffect(()=>{
    let active=true;
    void Promise.resolve().then(()=>{if(active)setGate({kind:'checking'});});
    if(!memberId){void Promise.resolve().then(()=>{if(active)setGate({kind:'error',message:'Your PocketPT session is unavailable. Sign in again to load training.'});});return()=>{active=false;};}
    if(!API_BASE_URL_CONFIGURED){void Promise.resolve().then(()=>{if(active)setGate({kind:'error',message:'PocketPT cannot check coaching access because this build has no backend address. Update the app or contact support; no legacy plan was loaded.'});});return()=>{active=false;};}
    void coachingApi<CoachingAccess>('access').then(result=>{
      if(!result || typeof result.allowed!=='boolean')throw new Error('The backend returned an invalid coaching access response. Retry the check; no legacy plan was loaded.');
      if(!active)return;
      if(typeof result.hypertrophy_required!=='boolean' && result.code!=='backend_unavailable')throw new Error('The backend could not confirm your training goal. Retry the check; no legacy plan was loaded.');
      if(result.code==='account_not_found'){
        setGate({kind:'error',message:'PocketPT could not match this session to an account. Sign in again; no legacy plan was loaded.'});return;
      }
      if(result.code==='backend_unavailable'){
        setGate({kind:'error',message:'The coaching service could not read its account setup. Check your connection and retry; no legacy plan was loaded.'});return;
      }
      if(result.hypertrophy_required===false){setGate({kind:'legacy'});return;}
      if(!result.allowed){
        if(result.hypertrophy_required){
          const message=result.code==='account_configuration_missing'
            ?'Hypertrophy coaching is not configured for this PocketPT service yet. Your existing training history is untouched; no legacy workout was loaded.'
            :result.code==='not_allowlisted'
              ?'Hypertrophy coaching is not enabled for this account yet. Your existing training history is untouched; no legacy workout was loaded.'
              :'Hypertrophy coaching is unavailable for this account. Your existing training history is untouched; no legacy workout was loaded.';
          setGate({kind:'error',message});return;
        }
        setGate({kind:'legacy'});return;
      }
      if(result.code==='schema_missing'){
        setGate({kind:'error',message:'Your account is authorised for Stage 8.4, but its coaching data setup is incomplete. Please retry shortly; your existing training history is untouched.'});return;
      }
      if(result.code==='account_not_found'){
        setGate({kind:'error',message:'The configured coaching account could not be found. Please contact support; no legacy plan was loaded.'});return;
      }
      if(result.code==='backend_unavailable'){
        setGate({kind:'error',message:'The coaching service could not read its account setup. Check your connection and retry; no legacy plan was loaded.'});return;
      }
      if(!result.enabled){
        setGate({kind:'error',message:result.code==='paused'
          ?'Hypertrophy coaching is paused for this account. Your existing training history is untouched.'
          :'Hypertrophy coaching is temporarily disabled for this account. Your existing training history is untouched.'});return;
      }
      setGate({kind:'coaching'});
    }).catch(error=>{
      if(!active)return;
      let message='Could not verify your coaching access. Check your connection and retry; no legacy plan was loaded.';
      if(error instanceof ApiError && error.status===401)message='Your PocketPT session expired. Sign in again to load training.';
      else if(error instanceof ApiError && error.status===404)message='This backend version cannot verify coaching access. Update the PocketPT service or retry later; no legacy plan was loaded.';
      else if(error instanceof ApiError && error.status===0)message=`Could not verify your coaching access: ${error.message} Retry the check; no legacy plan was loaded.`;
      else if(error instanceof Error && error.message)message=`Could not verify your coaching access: ${error.message} Retry the check; no legacy plan was loaded.`;
      setGate({kind:'error',message});
    });
    return()=>{active=false;};
  },[memberId,attempt]);
  if(gate.kind==='checking')return <Screen title="Train" report={<ReportIssue screen="Train" />}><Loader loading error="" retry={()=>setAttempt(n=>n+1)} /></Screen>;
  if(gate.kind==='error')return <Screen title="Train" report={<ReportIssue screen="Train" context={{errors:["coaching_access"]}} />}><Notice error text={gate.message} /><Button title="Retry access check" secondary onPress={()=>setAttempt(n=>n+1)} /></Screen>;
  return gate.kind==='coaching'?<HypertrophyCoachScreen key={member?.id} intent={route.params} focused={focused} />:<LegacyTrainScreen route={route} />;
}

export function ReplaceExerciseScreen({ route, navigation }: ScreenProps<'ReplaceExercise'>) {
  const { date, exerciseId, name, revision } = route.params;
  const [reason, setReason] = useState(''), [requestId] = useState(randomUUID);
  const action = useAction();
  return <Screen title="Replace exercise" onBack={navigation.goBack}
    report={<ReportIssue screen="Replace exercise" context={{ date, exercise_id: exerciseId, errors: [!!action.error && "coaching_action"] }} />}
    footer={<Button title="Find a replacement" loading={action.busy} onPress={() => void action.run(async () => {
    await api(`trainingDiary/exercises/${exerciseId}/replace`, { method: 'POST', timeout: 55000, body: { date, reason, request_id: requestId, replacement_revision: revision } });
    navigation.goBack();
  })} />}>
    <Card>
      <Txt bold size={20}>{name}</Txt>
      <Txt muted>Choose an alternative for this session using different equipment. Your sets and targets stay the same; the suggested weight will reset.</Txt>
      <Input label="What’s unavailable? (optional)" placeholder="E.g. cable machine busy; dumbbells available" multiline maxLength={600} value={reason} onChangeText={setReason} editable={!action.busy} />
    </Card>
    <Notice error text={action.error} />
  </Screen>;
}
export function LogExerciseScreen({
  route,
  navigation,
}: ScreenProps<"LogExercise">) {
  const p = route.params,
    diary = useResource<TrainingDiary>(
      `trainingDiary?date=${p.date}&workout_id=${p.workoutId}`,
    ),
    action = useAction();
  const [weight, setWeight] = useState(""),
    [reps, setReps] = useState(""),
    [sets, setSets] = useState(""),
    [measured, setMeasured] = useState(false);
  const timed = /\b(sec(?:ond)?s?|min(?:ute)?s?)\b|\d\s*s\b/i.test(p.reps);
  return (
    <Screen
      title={p.name}
      report={<ReportIssue screen="Log exercise" context={{
        date: p.date, exercise_id: p.exerciseId,
        workouts: [workoutIssueContext({ id: p.workoutId, exercises: [{
          exercise_id: p.exerciseId, name: p.name, sets: p.sets, reps: p.reps,
        }] }, p.date, diary.data)],
        errors: [!!diary.error && "training_load", !!action.error && "workout_save"],
      }} />}
      subtitle={`${p.sets} sets · ${p.reps}${timed ? "" : " reps"} · ${p.date}`}
      onBack={navigation.goBack}
      footer={
        <Button
          title={measured ? "Save results & complete" : "Mark complete"}
          loading={action.busy}
          disabled={diary.loading || !!diary.error}
          onPress={() =>
            void action.run(async () => {
              let performance = {};
              if (measured) {
                if (
                  !weight.trim() ||
                  !Number.isFinite(num(weight)) ||
                  num(weight) < 0 ||
                  !reps.trim() ||
                  !Number.isInteger(num(reps)) ||
                  num(reps) < 1 ||
                  !sets.trim() ||
                  !Number.isInteger(num(sets)) ||
                  num(sets) < 1
                )
                  throw new Error(
                    "Enter a non-negative load, positive whole reps and completed sets.",
                  );
                performance = {
                  weight: num(weight),
                  reps: num(reps),
                  sets_completed: num(sets),
                };
              }
              await api(`trainingDiary/exercises/${p.exerciseId}`, {
                method: "PUT",
                body: { date: p.date, ...performance },
              });
              navigation.goBack();
            })
          }
        />
      }
    >
      <Loader
        loading={diary.loading}
        error={diary.error}
        retry={diary.refresh}
      />
      <Notice error text={action.error} />
      {!timed && (
        <>
          <Button
            title={
              measured
                ? "Just mark complete instead"
                : "Record weight, reps and sets"
            }
            secondary
            onPress={() => {
              if (!measured) {
                const saved = diary.data?.completions.find(
                  (e) => e.exercise_id === p.exerciseId,
                );
                setWeight(saved?.weight != null ? String(saved.weight) : "");
                setReps(saved?.reps != null ? String(saved.reps) : "");
                setSets(
                  saved?.sets_completed != null
                    ? String(saved.sets_completed)
                    : "",
                );
              }
              setMeasured(!measured);
            }}
          />
          {measured && (
            <Card>
              <Input
                label="Added weight per rep (kg)"
                placeholder="0 for no added load"
                keyboardType="decimal-pad"
                value={weight}
                maxLength={8}
                onChangeText={setWeight}
              />
              <Input
                label="Reps per completed set"
                keyboardType="number-pad"
                value={reps}
                maxLength={4}
                onChangeText={setReps}
              />
              <Input
                label="Sets completed"
                keyboardType="number-pad"
                value={sets}
                maxLength={3}
                onChangeText={setSets}
              />
            </Card>
          )}
        </>
      )}
      <Notice
        text={
          measured
            ? "Use reps and load that were the same across these sets. Volume = added weight × reps × sets. Bodyweight and timed work aren’t estimated."
            : "Completion is saved without inventing weight or reps. Unmeasured exercises don’t add training volume."
        }
      />
    </Screen>
  );
}
