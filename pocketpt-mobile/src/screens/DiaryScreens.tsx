import { useEffect, useRef, useState } from "react";
import { ReportIssue } from "../ReportIssue";
import { randomUUID } from "expo-crypto";
import type { BottomTabScreenProps } from "@react-navigation/bottom-tabs";
import type { Tabs } from "../navigation";
import type {MealPlanPreview} from "../contracts/diet";
import { View } from "react-native";
import { api, ApiError } from "../api";
import { useAction, useResource, useSelectedDate, useToday } from "../hooks";
import { useNav } from "../navigation";
import type {
  FoodDiary,
  ProgressData,
  TrainingPlan,
  SavedWeeklyDiet,
  Preferences,
} from "../types";
import { NutritionCard } from "../components";
import { RoundAction, WorkoutHero, WeekStrip } from "../visuals";
import { FoodRows } from "../FoodRows";
import {
  Button,
  Card,
  DateSelector,
  Heading,
  Input,
  Loader,
  Notice,
  Row,
  Screen,
  Txt,
  confirm,
  dayLabel,
  fmt,
  today,
  weekDay,
} from "../ui";

type HomeTraining = {
  date:string;today:string;state:'standard'|'review'|'generating'|'options'|'upcoming'|'ended'|'workout'|'rest';
  start?:string;end?:string;paused?:boolean;pending_review?:boolean;
  next?:{date:string;id:number};
  sessions:{id:number;focus:string;duration:string;planned:number;done:number;complete:boolean}[];
};

export function HomeScreen() {
  const nav=useNav(), current=useToday(), [date,setDate]=useSelectedDate();
  const food=useResource<FoodDiary>(`foodDiary?date=${date}`);
  const training=useResource<HomeTraining>(`home/training?date=${date}`,true);
  const fallback=!training.loading && !training.error && (!training.data || training.data.state==='standard');
  const standard=useResource<TrainingPlan>(`getTrainingPlan?date=${date}`,false,fallback);
  const progress=useResource<ProgressData>(`progress?days=7&end=${date>current?current:date}`);
  const status=training.data;
  const legacy=standard.data?.workouts.find(w=>w.day_name===weekDay(date) && w.exercises.length>0);
  const workout=status?.sessions[0];
  const selectedToday=status?.today ?? current;
  const openTrain=(selected=date,workoutId?:number,savedWorkout=false)=>nav.navigate('Main',{screen:'Train',params:{date:selected,workoutId,intentId:randomUUID(),...(savedWorkout ? {savedWorkout} : {})}});
  const title=workout?.focus ?? legacy?.focus ?? ({
    review:'Programme ready to review',generating:'Your programme is being prepared',options:'Your training options',
    upcoming:`Programme starts ${status?.start ?? ''}`,ended:'Programme complete',rest:'Rest day',standard:standard.data?'Rest day':'Your training',workout:'Your workout',
  }[status?.state ?? 'options'] || 'Your training');
  const action=workout?(date>selectedToday||status?.paused?'Preview workout':date<selectedToday?'View history':
    workout.complete?'View summary':workout.done?'Resume workout':'Start workout'):
    legacy?'View workout':status?.state==='upcoming'?'Preview programme':status?.state==='rest'&&status.next?'View next workout':
    status?.state==='review'?'Review programme':status?.state==='generating'?'View progress':status?.state==='ended'?'View training history':'View training options';
  function refresh(){void food.refresh();void training.refresh();void standard.refresh();void progress.refresh();}
  return <Screen onRefresh={refresh} refreshing={food.loading||training.loading}
    report={<ReportIssue screen="Home" context={{
      date, programme_id: !workout && legacy ? standard.data?.plan_id : undefined,
      workouts: workout ? status?.sessions.map(session => ({
        workout_id: session.id, focus: session.focus, planned_sets: session.planned,
        logged_sets: session.done, completed: session.complete,
      })) : legacy ? [{ workout_id: legacy.id, focus: legacy.focus }] : undefined,
      errors: [!!food.error && "food_load", !!(training.error || standard.error) && "training_load", !!progress.error && "progress_load"],
    }} />}
    headerRight={<RoundAction icon="person-outline" label="Your account" onPress={()=>nav.navigate('Main',{screen:'More'})} />}>
    <DateSelector value={date} onChange={setDate} />
    {date!==selectedToday && <Button title="Back to today" secondary onPress={()=>setDate(selectedToday)} />}
    <Loader loading={training.loading || standard.loading} error={training.error || standard.error} retry={()=>{void training.refresh();void standard.refresh();}} />
    {!training.error && !standard.error && !training.loading && !standard.loading && <WorkoutHero eyebrow="TRAINING" title={title}
      subtitle={workout?`Est. ${workout.duration} · ${workout.done} / ${workout.planned} working sets`:legacy?`Est. ${legacy.exercise_duration} · ${legacy.exercises.length} exercises`:'View your schedule'}>
      <Button title={action} icon="barbell-outline" onPress={()=>{
        if((status?.state==='upcoming'||status?.state==='rest')&&status.next)openTrain(status.next.date,status.next.id);
        else openTrain(date,workout?.id ?? legacy?.id,Boolean(legacy));
      }} />
      {status?.sessions.slice(1).map(session=><Button key={session.id} title={session.focus} secondary onPress={()=>openTrain(date,session.id)} />)}
    </WorkoutHero>}
    <Loader loading={food.loading && !food.data} error={food.error} retry={food.refresh} />
    {food.data && <NutritionCard diary={food.data} onScan={()=>nav.navigate('Scan',{date})} />}
    <Heading title="This week" />
    <WeekStrip date={date} completedDates={progress.data?.daily.filter(day=>day.completed_workouts>0).map(day=>day.date)} onChange={setDate} />
    <Loader loading={false} error={progress.error} retry={progress.refresh} />
    {progress.data?.weight.latest && <Card>
      <Txt bold>Last weigh-in · {fmt(progress.data.weight.latest.weight_kg,1)} kg</Txt>
      <Txt muted>{dayLabel(progress.data.weight.latest.date)}</Txt>
      <Button title="View progress" secondary onPress={()=>nav.navigate('Main',{screen:'Progress'})} />
    </Card>}
    {progress.data?.tracking?.weigh_in_due && date===selectedToday && <Button title="Log weight" icon="scale-outline" onPress={()=>nav.navigate('LogWeight')} />}
  </Screen>;
}

export function DiaryScreen({ route }: BottomTabScreenProps<Tabs, "Food">) {
  return <FoodDayScreen initialDate={route.params?.date} />;
}

export function FoodDayScreen({
  initialDate,
  onBack,
  planTools = false,
}: {
  initialDate?: string;
  onBack?: () => void;
  planTools?: boolean;
}) {
  const nav = useNav(),
    [date, setDate] = useSelectedDate();
  const diary = useResource<FoodDiary>(`foodDiary/ingredients?date=${date}`);
  const saved = useResource<SavedWeeklyDiet>(
    `weeklyDietPlan?date=${date}`,
    true,
  );
  const prefs = useResource<Preferences>("nutritionPreferences");
  const action = useAction();
  const swapRequests = useRef<Record<string, string>>({});
  const [swapping, setSwapping] = useState<string | null>(null);
  const [ingredientSwap,setIngredientSwap]=useState<{preview:string;before:{name:string;quantity:string;eaten?:boolean};after:{name:string;quantity:string;totals:{energy_kcal:number}};request:{date:string;reference:string;expected_revision:number;request_id:string}}|null>(null);
  useEffect(() => {
    if (initialDate) setDate(initialDate);
  }, [initialDate, setDate]);
  const day = saved.data?.plan.days.find(
    (day) => day.day_name === weekDay(date),
  );
  const rows = diary.data?.rows || [];
  function refresh() {
    void diary.refresh();
    void saved.refresh();
    void prefs.refresh();
  }
  const [proposal,setProposal]=useState<{value:MealPlanPreview;confirmation:string}|null>(null);
  const [recipe,setRecipe]=useState('');
  const [portion,setPortion]=useState<{food:string;grams:string}|null>(null);
  const [locks,setLocks]=useState<string[]>([]);
  function prepare(operation:'week'|'swap',slot_id?:string) {
    void action.run(async()=>{
      const settings=prefs.data;
      if(!settings?.targets)throw new Error('Save your nutrition targets in More first.');
      try {
        const value=await api<MealPlanPreview>('weeklyDietPlan/preview',{method:'POST',body:{
          operation,start_date:date<today()?today():date,preference_id:settings.id ?? null,
          ...(operation==='swap'?{plan_id:saved.data?.id,slot_id}:{locks}),
        }});
        setRecipe('');setPortion(null);setProposal({value,confirmation:randomUUID()});
      }catch(error){
        if(error instanceof ApiError && error.status===404)throw new Error('Meal previews are unavailable on this server. You can still log food.');
        throw error;
      }
    });
  }
  function commitProposal(){
    if(!proposal)return;
    void action.run(async()=>{
      await api('weeklyDietPlan/commit',{method:'POST',body:{preview:proposal.value.preview,
        expected_revision:proposal.value.base_revision,request_key:proposal.confirmation}});
      setProposal(null);refresh();
    });
  }
  function changePortion(day:string,slot:string) {
    if(!proposal || !portion)return;
    void action.run(async()=>{
      const grams=Number(portion.grams.replace(',','.'));
      if(!Number.isFinite(grams) || grams<=0)throw new Error('Enter a positive amount in grams.');
      const value=await api<MealPlanPreview>('weeklyDietPlan/preview',{method:'POST',body:{
        operation:'portion',preview:proposal.value.preview,date:day,slot_id:slot,food_key:portion.food,grams,
      }});
      setProposal({value,confirmation:randomUUID()});
      setPortion(null);
    });
  }
  return (
    <Screen onBack={onBack} onRefresh={refresh} refreshing={diary.loading}
      report={<ReportIssue screen={planTools ? "Meal plan" : "Food"} context={{
        date, meal_plan_id: day ? saved.data?.id : undefined,
        errors: [!!diary.error && "food_load", !!saved.error && "plan_load", !!action.error && "food_action"],
      }} />}>
      <DateSelector value={date} disabled={action.busy} onChange={setDate} />
      <Loader
        loading={diary.loading && !diary.data}
        error={diary.error || saved.error}
        retry={refresh}
      />
      {diary.data && (
        <NutritionCard
          diary={diary.data}
          compact
          onScan={() => nav.navigate("Scan", { date })}
        />
      )}
      <Notice error text={action.error} />
      {day?.variety_notice && <Notice text={day.variety_notice} />}
      {day && !day.within_target_tolerance && (
        <Notice text="Your proposed food is outside the target range for this day. You can adjust individual portions." />
      )}
      <FoodRows
        rows={rows}
        busy={action.busy || diary.loading || !!diary.error}
        loading={diary.loading}
        canLog={date <= today()}
        onAdd={(occasion) => nav.navigate("AddFood", { date, occasion })}
        onEdit={(entry) => nav.navigate("EditFood", { date, entry })}
        refreshingReference={swapping}
        onReplace={(entry) => {
          if (action.busy) return;
          const key=`${date}|${entry.reference}|${entry.revision || 0}`;
          const request_id=swapRequests.current[key] ||= randomUUID();
          const request={date,reference:entry.reference!,expected_revision:entry.revision || 0,request_id};
          setSwapping(entry.reference!);
          void action.run(async()=>{
            try {
              const result=await api<Omit<NonNullable<typeof ingredientSwap>,'request'>>('foodDiary/ingredients/swap-preview',{method:'POST',body:request});
              setIngredientSwap({...result,request});
            }catch(error){
              if(error instanceof ApiError && error.status===404)throw new Error('Ingredient swap preview is unavailable. Reload your diary or add the ingredient yourself.');
              throw error;
            }finally{setSwapping(null);}
          });
        }}
        onRemove={(entry) => confirm('Remove food?', `Remove ${entry.name} from this day? You can add your own food afterwards.`, () => void action.run(async () => {
          diary.setData(await api<FoodDiary>('foodDiary/ingredients', { method: 'PUT', body: { date, reference: entry.reference, expected_revision: entry.revision || 0, remove: true } }));
        }))}
        onToggle={(row) =>
          void action.run(async () =>
            diary.setData(
              await api<FoodDiary>("foodDiary/ingredients", {
                method: "PUT",
                body: {
                  date,
                  reference: row.reference,
                  expected_revision: row.revision || 0,
                  eaten: row.eaten === false,
                },
              }),
            ),
          )
        }
      />
      {ingredientSwap && ingredientSwap.request.date===date && <Card><Heading title="Ingredient swap preview" />
        <Txt>{ingredientSwap.before.name} · {ingredientSwap.before.quantity}</Txt>
        <Txt bold>{ingredientSwap.after.name} · {ingredientSwap.after.quantity}</Txt>
        <Txt muted>{fmt(ingredientSwap.after.totals.energy_kcal)} kcal in the new portion</Txt>
        {ingredientSwap.before.eaten && <Notice text="Confirming this correction updates the totals for food already logged." />}
        <Row style={{flexWrap:'wrap'}}><Button title="Cancel swap" secondary onPress={()=>setIngredientSwap(null)} />
          <Button title="Confirm swap" loading={action.busy} onPress={()=>void action.run(async()=>{
            const data=await api<FoodDiary>('foodDiary/ingredients/swap-commit',{method:'POST',body:{...ingredientSwap.request,preview:ingredientSwap.preview}});
            delete swapRequests.current[`${date}|${ingredientSwap.request.reference}|${ingredientSwap.request.expected_revision}`];
            diary.setData(data);setIngredientSwap(null);
          })} /></Row>
      </Card>}
      {!!diary.data?.entries.length && date <= today() && (
        <Card>
          <Txt bold>
            {diary.data.logging_complete
              ? "Food logging complete"
              : "Finished logging your food?"}
          </Txt>
          <Txt muted size={12}>
            Confirm the full day to check all four targets. Changing food
            reopens the day.
          </Txt>
          <Button
            title={
              diary.data.logging_complete
                ? "Reopen food logging"
                : "Finish food logging"
            }
            secondary={diary.data.logging_complete}
            loading={action.busy}
            onPress={() =>
              void action.run(async () => {
                await api("foodDiary/status", {
                  method: "PUT",
                  body: { date, completed: !diary.data!.logging_complete },
                });
                await diary.refresh();
              })
            }
          />
        </Card>
      )}
      {date > today() && (
        <Notice text="Proposed ingredients are shown unticked. Tick them once eaten on the day itself." />
      )}
      {proposal && <Card>
        <Heading title={proposal.value.operation==='week'?'Meal plan preview':'Meal swap preview'} />
        <Notice text="Check ingredients against your needs. The catalogue does not verify allergens." />
        {proposal.value.dates.map(day=><View key={day.date} style={{gap:8}}>
          <Txt bold>{dayLabel(day.date)} · {fmt(day.totals.energy_kcal)} kcal</Txt>
          <Txt muted>Calorie difference from target · {fmt(day.differences.energy_kcal.difference)} kcal</Txt>
          {day.meals.map(meal=>{
            const slot=meal.slot_id ?? meal.meal_type;
            const row=`${day.date}:${slot}`;
            return <View key={row}><Button title={meal.meal_name} secondary disabled={action.busy} onPress={()=>{
              setRecipe(recipe===row?'':row);setPortion(null);
            }} />
              {recipe===row && <Card>
                <Txt muted>One planned serving · {fmt(meal.totals.energy_kcal)} kcal · {fmt(meal.totals.protein_g)} g protein</Txt>
                {meal.ingredients.map(ingredient=><View key={ingredient.food_key}>
                  <Txt>{ingredient.name} · {fmt(ingredient.portion.portion_grams)} g · {ingredient.measurement_state}</Txt>
                  {!proposal.value.plan.locks?.[row] && (portion?.food===ingredient.food_key ? <>
                    <Input label={`${ingredient.name} portion in grams`} keyboardType="decimal-pad" value={portion.grams}
                      onChangeText={grams=>setPortion({food:ingredient.food_key,grams})} />
                    <Button title="Update portion" secondary loading={action.busy} onPress={()=>changePortion(day.date,slot)} />
                  </>:<Button title={`Change ${ingredient.name} amount`} secondary disabled={action.busy}
                    onPress={()=>setPortion({food:ingredient.food_key,grams:String(ingredient.portion.portion_grams)})} />)}
                </View>)}
                <Txt muted>Preparation time and recipe instructions are unavailable for this meal.</Txt>
              </Card>}
            </View>;
          })}
        </View>)}
        <Txt muted>{proposal.value.plan.shopping_list.length} ingredients on the updated shopping list</Txt>
        <Row style={{flexWrap:'wrap'}}><Button title="Cancel preview" secondary disabled={action.busy} onPress={()=>setProposal(null)} />
          <Button title="Confirm meal plan" disabled={portion!==null} loading={action.busy} onPress={commitProposal} /></Row>
      </Card>}
      {planTools && (
        <>
          <Heading title="Meal plan options" />
          {!saved.data && (
            <Txt muted>
              Create suggested ingredients, or add your own food to each
              occasion.
            </Txt>
          )}
          <Button
            title="Preview meal plan"
            disabled={prefs.loading || action.busy}
            loading={action.busy}
            onPress={()=>prepare('week')}
          />
          {day?.meals.map(meal=>{
            const slot=meal.slot_id ?? meal.meal_type;
            const key=`${date}:${slot}`;
            return <Card key={slot}>
              <Txt bold>{meal.meal_name}</Txt>
              <Row style={{flexWrap:'wrap'}}>
                <Button title={locks.includes(key)?'Meal locked':'Keep this meal'} secondary onPress={()=>setLocks(old=>old.includes(key)?old.filter(item=>item!==key):[...old,key])} />
                <Button title="Preview swap" secondary disabled={date<today() || action.busy || locks.includes(key) || rows.some(row=>row.slot_id===slot && row.id>0)} onPress={()=>prepare('swap',slot)} />
              </Row>
            </Card>;
          })}
          <Button
            title="Shopping list"
            secondary
            icon="basket-outline"
            onPress={() => nav.navigate("Shopping",{date})}
          />
        </>
      )}
    </Screen>
  );
}
