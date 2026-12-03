import { useEffect, useState } from "react";
import type { BottomTabScreenProps } from "@react-navigation/bottom-tabs";
import type { Tabs } from "../navigation";
import {
  WorkoutHero,
  Thumbnail,
  photos,
  foodPhoto,
  NutritionTabs,
} from "../visuals";
import { Pressable, View } from "react-native";
import { api } from "../api";
import { Bar, Macros } from "../components";
import { useAction, useResource, useSelectedDate } from "../hooks";
import { useNav, type ScreenProps } from "../navigation";
import type {
  FoodDiary,
  Preferences,
  SavedWeeklyDiet,
  TrainingDiary,
  TrainingPlan,
} from "../types";
import {
  Button,
  Icon,
  c,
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
  fmt,
  num,
  today,
  weekDay,
} from "../ui";

export function MealPlanScreen({ route, navigation }: ScreenProps<"MealPlan">) {
  const [date, setDate] = useState(route.params.date),
    [expanded, setExpanded] = useState<string | null>(null);
  const saved = useResource<SavedWeeklyDiet>(
      `weeklyDietPlan?date=${date}`,
      true,
    ),
    diary = useResource<FoodDiary>(`foodDiary?date=${date}`),
    prefs = useResource<Preferences>("nutritionPreferences"),
    action = useAction();
  const day = saved.data?.plan.days.find(
    (day) => day.day_name === weekDay(date),
  );
  function generate() {
    confirm(
      "Create suggested meals?",
      "This creates a new meal plan using your saved targets and meals per day. Saved food entries stay in your diary. Dietary restrictions and allergies are not supported yet.",
      () =>
        void action.run(async () => {
          const p = prefs.data;
          if (!p?.targets)
            throw new Error("Set your nutrition targets in More first.");
          await api("weeklyDietPlan", {
            method: "POST",
            body: {
              target_mode: p.target_calculation.mode,
              ...(p.target_calculation.mode === "manual"
                ? { targets: p.targets }
                : {}),
              meals_per_day: p.meals_per_day,
            },
          });
          setDate(today());
          await saved.refresh();
          await prefs.refresh();
        }),
    );
  }
  return (
    <Screen
      title="Suggested meals"
      subtitle="A plan you can adapt to your day."
      onBack={navigation.goBack}
      refreshing={saved.loading}
      onRefresh={() => {
        void saved.refresh();
        void diary.refresh();
      }}
    >
      <NutritionTabs
        active="plan"
        onDiary={() =>
          navigation.popTo("Main", { screen: "Food", params: { date } })
        }
        onPlan={() => {}}
      />
      <DateSelector value={date} onChange={setDate} disabled={action.busy} />
      <Loader
        loading={saved.loading && !saved.data}
        error={saved.error || prefs.error || diary.error}
        retry={() => {
          void saved.refresh();
          void prefs.refresh();
          void diary.refresh();
        }}
      />
      <Notice error text={action.error} />
      {!saved.loading && !saved.data && !saved.error && (
        <Card>
          <Txt bold size={22}>
            Choose your own food or use a plan
          </Txt>
          <Txt muted>
            Suggested meals are optional. Create a week of ideas with portions
            matched to your targets.
          </Txt>
          <Button
            title="Create meal plan"
            disabled={prefs.loading || action.busy}
            loading={action.busy}
            onPress={generate}
          />
        </Card>
      )}
      {saved.data?.scheduled && (
        <Notice
          text={`Updated meals start ${saved.data.scheduled.effective_from}.`}
        />
      )}
      {day?.variety_notice && <Notice text={day.variety_notice} />}
      {day && !day.within_target_tolerance && (
        <Notice text="This day falls outside the plan’s target tolerance. Check its totals before following it." />
      )}
      {day?.meals.map((meal) => {
        const slot = meal.slot_id || meal.meal_type,
          logged = diary.data?.entries.some((entry) => entry.slot_id === slot);
        return (
          <Card key={slot}>
            <Txt muted size={12}>
              {meal.meal_type.replaceAll("_", " ").toUpperCase()}
            </Txt>
            <Row>
              <Thumbnail source={foodPhoto(meal.meal_name)} size={72} />
              <View style={{ flex: 1 }}>
                <Txt bold size={20}>
                  {meal.meal_name}
                </Txt>
                <Txt muted size={11}>
                  Suggested meal · illustrative photo
                </Txt>
              </View>
            </Row>
            <Macros totals={meal.totals} />
            <Button
              title={logged ? "Logged as eaten ✓" : "Log as eaten"}
              disabled={
                logged ||
                action.busy ||
                diary.loading ||
                Boolean(diary.error) ||
                date > today()
              }
              onPress={() =>
                void action.run(async () => {
                  diary.setData(
                    await api<FoodDiary>("foodDiary/meal", {
                      method: "POST",
                      body: {
                        date,
                        plan_id: saved.data!.id,
                        day_name: weekDay(date),
                        slot_id: slot,
                      },
                    }),
                  );
                })
              }
            />
            <Button
              title={
                expanded === slot
                  ? "Hide ingredients"
                  : "Ingredients & portions"
              }
              secondary
              onPress={() => setExpanded(expanded === slot ? null : slot)}
            />
            {expanded === slot &&
              meal.ingredients.map((ingredient, index) => (
                <Row key={index}>
                  <View style={{ flex: 1 }}>
                    <Txt size={13}>{ingredient.name}</Txt>
                    <Txt muted size={11}>
                      {ingredient.measurement_state}
                    </Txt>
                  </View>
                  <Txt>{fmt(ingredient.portion.portion_grams)} g</Txt>
                </Row>
              ))}
            {date >= today() &&
              (!saved.data!.plan_settings ||
                saved.data!.id === saved.data!.plan_settings.plan_id) && (
                <Button
                  title="Swap this meal"
                  secondary
                  loading={action.busy}
                  onPress={() =>
                    void action.run(async () => {
                      const next = await api<SavedWeeklyDiet>(
                        "weeklyDietPlan/refreshMeal",
                        {
                          method: "POST",
                          body: {
                            plan_id: saved.data!.id,
                            day_name: weekDay(date),
                            slot_id: slot,
                            date,
                          },
                        },
                      );
                      saved.setData(next);
                    })
                  }
                />
              )}
          </Card>
        );
      })}
      {day && (
        <Card>
          <Heading title="Planned totals" />
          <Macros totals={day.totals} />
          <Txt muted size={12}>
            Meals only count towards food eaten when you log them.
          </Txt>
        </Card>
      )}
      <Button
        title="Shopping list"
        secondary
        icon="basket-outline"
        onPress={() => navigation.navigate("Shopping")}
      />
      {saved.data && (
        <Button
          title="Create a new meal plan"
          secondary
          disabled={prefs.loading || action.busy}
          onPress={generate}
        />
      )}
    </Screen>
  );
}
export function TrainScreen({ route }: BottomTabScreenProps<Tabs, "Train">) {
  const nav = useNav(),
    [date, setDate] = useSelectedDate(),
    plan = useResource<TrainingPlan>(`getTrainingPlan?date=${date}`, true),
    action = useAction();
  const [expanded, setExpanded] = useState<number | null>(null);
  useEffect(() => {
    if (route.params?.date) setDate(route.params.date);
  }, [route.params?.date]);
  useEffect(() => setExpanded(null), [date]);
  const workout = plan.data?.workouts.find(
    (w) => w.day_name === weekDay(date) && w.exercises.length > 0,
  );
  const diary = useResource<TrainingDiary>(
    `trainingDiary?date=${date}${workout ? `&workout_id=${workout.id}` : ""}`,
  );
  return (
    <Screen
      title="Training"
      subtitle="One session at a time."
      refreshing={plan.loading || diary.loading}
      onRefresh={() => {
        void plan.refresh();
        void diary.refresh();
      }}
    >
      <DateSelector value={date} onChange={setDate} disabled={action.busy} />
      <Loader
        loading={plan.loading && !plan.data}
        error={plan.error || diary.error}
        retry={() => {
          void plan.refresh();
          void diary.refresh();
        }}
      />
      <Notice error text={action.error} />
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
          <Txt muted size={13}>
            {plan.data.plan_name}
          </Txt>
          {workout ? (
            <>
              <WorkoutHero
                eyebrow={`${weekDay(date).toUpperCase()}’S WORKOUT`}
                title={workout.focus}
                subtitle={`${workout.exercise_duration} · ${workout.exercises.length} exercises`}
              >
                <Bar
                  fraction={
                    (diary.data?.workout_totals.completed_exercises || 0) /
                    Math.max(workout.exercises.length, 1)
                  }
                />
                <Txt size={12}>
                  {diary.data?.workout_totals.completed_exercises || 0} /{" "}
                  {workout.exercises.length} complete ·{" "}
                  {fmt(diary.data?.day_totals.logged_volume_kg)} kg daily volume
                </Txt>
              </WorkoutHero>
              <Heading title="Your exercises" />
              {workout.exercises.map((exercise) => {
                const done = diary.data?.completions.find(
                    (entry) => entry.exercise_id === exercise.exercise_id,
                  ),
                  latest = diary.data?.latest_logs[exercise.exercise_id];
                return (
                  <Card key={exercise.exercise_id}>
                    <Pressable
                      accessibilityRole="button"
                      accessibilityLabel={`${exercise.name}, ${done ? "completed" : "not completed"}, show results`}
                      accessibilityState={{
                        expanded: expanded === exercise.exercise_id,
                      }}
                      onPress={() =>
                        setExpanded(
                          expanded === exercise.exercise_id
                            ? null
                            : exercise.exercise_id,
                        )
                      }
                    >
                      <Row>
                        <Thumbnail source={photos.equipment} size={58} />
                        <View style={{ flex: 1, gap: 3 }}>
                          <Txt bold size={16}>
                            {exercise.name}
                          </Txt>
                          <Txt muted size={12}>
                            {exercise.sets} sets · {exercise.reps}
                            {/\b(sec(?:ond)?s?|min(?:ute)?s?)\b|\d\s*s\b/i.test(
                              exercise.reps,
                            )
                              ? ""
                              : " reps"}
                            {exercise.target_weight_kg != null
                              ? ` · ${exercise.target_weight_kg} kg target`
                              : ""}
                          </Txt>
                        </View>
                        <Icon
                          name={
                            done
                              ? "checkmark-circle"
                              : expanded === exercise.exercise_id
                                ? "chevron-up"
                                : "chevron-down"
                          }
                          color={done ? c.lime : c.muted}
                          size={23}
                        />
                      </Row>
                    </Pressable>
                    {expanded === exercise.exercise_id && (
                      <>
                        {exercise.adjustment && (
                          <Notice text={exercise.adjustment.reason} />
                        )}
                        {done?.sets_completed != null ? (
                          <Txt size={13}>
                            {done.sets_completed} × {done.reps} ×{" "}
                            {fmt(done.weight)} kg recorded
                          </Txt>
                        ) : (
                          latest && (
                            <Txt muted size={12}>
                              Last log {latest.logged_on}:{" "}
                              {latest.sets_completed ?? "—"} × {latest.reps} ×{" "}
                              {fmt(latest.weight)} kg
                            </Txt>
                          )
                        )}
                        {date <= today() && (
                          <>
                            <Button
                              title={done ? "Update results" : "Log exercise"}
                              secondary={Boolean(done)}
                              disabled={
                                action.busy || diary.loading || !!diary.error
                              }
                              onPress={() =>
                                nav.navigate("LogExercise", {
                                  date,
                                  workoutId: workout.id,
                                  exerciseId: exercise.exercise_id,
                                  name: exercise.name,
                                  sets: exercise.sets,
                                  reps: exercise.reps,
                                  weight: exercise.target_weight_kg,
                                })
                              }
                            />
                            {done && (
                              <Button
                                title="Undo completion"
                                secondary
                                disabled={action.busy}
                                onPress={() =>
                                  confirm(
                                    "Undo exercise?",
                                    "This removes its completion from the daily total.",
                                    () =>
                                      void action.run(async () => {
                                        diary.setData(
                                          await api<TrainingDiary>(
                                            `trainingDiary/exercises/${exercise.exercise_id}?date=${date}`,
                                            { method: "DELETE" },
                                          ),
                                        );
                                      }),
                                  )
                                }
                              />
                            )}
                          </>
                        )}
                      </>
                    )}
                  </Card>
                );
              })}
              <Txt muted size={10}>
                Equipment photos are illustrative. Open an exercise to record
                results.
              </Txt>
              {date <= today() && (
                <Button
                  title={
                    diary.data?.completed_workout_ids.includes(workout.id)
                      ? "Workout completed ✓"
                      : "Mark workout complete"
                  }
                  disabled={
                    diary.loading ||
                    !!diary.error ||
                    diary.data?.completed_workout_ids.includes(workout.id)
                  }
                  loading={action.busy}
                  onPress={() =>
                    confirm(
                      "Complete workout?",
                      "Any unlogged exercises will be marked complete without measured volume. Log your exercise results first if you want volume tracked.",
                      () =>
                        void action.run(async () => {
                          diary.setData(
                            await api<TrainingDiary>(
                              `trainingDiary/workouts/${workout.id}`,
                              { method: "PUT", body: { date } },
                            ),
                          );
                        }),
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
          <Heading title="Your week" />
          {plan.data.workouts.map((workout) => (
            <Card key={workout.id}>
              <Txt bold>
                {workout.day_name} · {workout.focus}
              </Txt>
              <Txt muted size={13}>
                {workout.exercises.length} exercises ·{" "}
                {workout.exercise_duration}
              </Txt>
            </Card>
          ))}
        </>
      )}
    </Screen>
  );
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
