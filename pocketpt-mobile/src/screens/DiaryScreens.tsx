import { useEffect, useRef, useState } from "react";
import { randomUUID } from "expo-crypto";
import type { BottomTabScreenProps } from "@react-navigation/bottom-tabs";
import type { Tabs } from "../navigation";
import { Pressable, View } from "react-native";
import { api } from "../api";
import { useAction, useResource, useSelectedDate, useToday } from "../hooks";
import { useNav } from "../navigation";
import type {
  FoodDiary,
  ProgressData,
  TrainingDiary,
  TrainingPlan,
  SavedWeeklyDiet,
  Preferences,
} from "../types";
import { NutritionCard } from "../components";
import { RoundAction, WorkoutHero, WeekStrip } from "../visuals";
import { FoodRows } from "../FoodRows";
import {
  Button,
  Icon,
  c,
  Card,
  DateSelector,
  Heading,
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

export function HomeScreen() {
  const nav = useNav(),
    date = useToday();
  const food = useResource<FoodDiary>(`foodDiary?date=${date}`),
    training = useResource<TrainingPlan>(`getTrainingPlan?date=${date}`, true),
    totals = useResource<TrainingDiary>(`trainingDiary?date=${date}`),
    progress = useResource<ProgressData>(`progress?days=7&end=${date}`);
  const workout = training.data?.workouts.find(
    (w) => w.day_name === weekDay(date) && w.exercises.length > 0,
  );
  function refresh() {
    void food.refresh();
    void training.refresh();
    void totals.refresh();
    void progress.refresh();
  }
  return (
    <Screen
      headerRight={
        <RoundAction
          icon="person-outline"
          label="Your account"
          onPress={() => nav.navigate("Main", { screen: "More" })}
        />
      }
      onRefresh={refresh}
      refreshing={food.loading}
    >
      <Loader
        loading={food.loading && !food.data}
        error={food.error}
        retry={refresh}
      />
      {food.data && (
        <NutritionCard
          diary={food.data}
          onScan={() => nav.navigate("Scan", { date })}
        />
      )}
      <Loader
        loading={training.loading && !training.data}
        error={training.error || totals.error}
        retry={() => {
          void training.refresh();
          void totals.refresh();
        }}
      />
      <WorkoutHero
        eyebrow="TODAY’S TRAINING"
        title={
          workout?.focus ||
          (training.data
            ? "Rest and recover"
            : training.loading
              ? "Loading your plan…"
              : training.error
                ? "Training unavailable"
                : "Build your first plan")
        }
        subtitle={
          workout
            ? `${workout.exercise_duration} · ${workout.exercises.length} exercises`
            : training.data
              ? "Recovery is part of your programme."
              : "Your programme, built around you."
        }
      >
        {totals.data && workout && (
          <Txt muted size={12}>
            {totals.data.day_totals.completed_exercises} complete ·{" "}
            {fmt(totals.data.day_totals.logged_volume_kg)} kg logged volume
          </Txt>
        )}
        <View style={{ alignSelf: "flex-start" }}>
          <Button
            title={
              workout
                ? "Open workout"
                : training.data
                  ? "View training"
                  : "Set up training"
            }
            icon="barbell-outline"
            onPress={() =>
              training.data
                ? nav.navigate("Main", { screen: "Train", params: { date } })
                : nav.navigate("Main", { screen: "More" })
            }
          />
        </View>
      </WorkoutHero>
      <Heading title="This week" />
      <WeekStrip
        date={date}
        completedDates={progress.data?.daily
          .filter((day) => day.completed_workouts > 0)
          .map((day) => day.date)}
        onChange={(selected) =>
          nav.navigate("Main", { screen: "Train", params: { date: selected } })
        }
      />
      <Loader loading={false} error={progress.error} retry={progress.refresh} />
      <Card>
        <Pressable
          accessibilityRole="button"
          accessibilityLabel="View your weight progress"
          onPress={() => nav.navigate("Main", { screen: "Progress" })}
        >
          <Row>
            <Icon name="scale-outline" />
            <View style={{ flex: 1, gap: 3 }}>
              <Txt bold>Weight progress</Txt>
              <Txt muted size={12}>
                {progress.data?.tracking?.next_weigh_in
                  ? `${progress.data.tracking.weigh_in_due ? "Weigh-in due" : "Next weigh-in"}: ${dayLabel(progress.data.tracking.next_weigh_in)}`
                  : progress.data?.weight.latest
                    ? `Last logged ${dayLabel(progress.data.weight.latest.date)}`
                    : "Choose a weigh-in schedule in More"}
              </Txt>
            </View>
            <Txt bold size={22}>
              {fmt(progress.data?.weight.latest?.weight_kg, 1)}{" "}
              <Txt muted size={12}>
                kg
              </Txt>
            </Txt>
            <Icon name="chevron-forward" color={c.muted} size={18} />
          </Row>
        </Pressable>
        {progress.data?.tracking?.weigh_in_due && (
          <Button
            title="Log weight"
            icon="scale-outline"
            onPress={() => nav.navigate("LogWeight")}
          />
        )}
      </Card>
    </Screen>
  );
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
  useEffect(() => {
    if (initialDate) setDate(initialDate);
  }, [initialDate]);
  const day = saved.data?.plan.days.find(
    (day) => day.day_name === weekDay(date),
  );
  const rows = diary.data?.rows || [];
  function refresh() {
    void diary.refresh();
    void saved.refresh();
    void prefs.refresh();
  }
  function generate() {
    confirm(
      "Create suggested meals?",
      "Create meals using your saved targets and meals per day? Existing food logs are kept.",
      () =>
        void action.run(async () => {
          const settings = prefs.data;
          if (!settings?.targets)
            throw new Error("Save your nutrition targets in More first.");
          await api("weeklyDietPlan", {
            method: "POST",
            body: {
              target_mode: settings.target_calculation.mode,
              ...(settings.target_calculation.mode === "manual"
                ? { targets: settings.targets }
                : {}),
              meals_per_day: settings.meals_per_day,
            },
          });
          setDate(today());
          refresh();
        }),
    );
  }
  return (
    <Screen onBack={onBack} onRefresh={refresh} refreshing={diary.loading}>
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
          const key = `${date}|${entry.reference}|${entry.revision || 0}`;
          const requestId = swapRequests.current[key] ||= randomUUID();
          setSwapping(entry.reference!);
          void action.run(async () => {
            try {
              diary.setData(await api<FoodDiary>('foodDiary/ingredients/refresh', { method: 'POST', body: {date, reference: entry.reference, expected_revision: entry.revision || 0, request_id: requestId} }));
            } finally { setSwapping(null); }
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
            title={saved.data ? "Create a new meal plan" : "Create meal plan"}
            disabled={prefs.loading || action.busy}
            loading={action.busy}
            onPress={generate}
          />
          {day?.meals.map((meal) => (
            <Button
              key={meal.slot_id || meal.meal_type}
              secondary
              title={`Swap ${meal.meal_type === "snack" ? "snack" : meal.meal_type}`}
              disabled={
                date < today() ||
                action.busy ||
                (saved.data?.plan_settings != null &&
                  saved.data.id !== saved.data.plan_settings.plan_id) ||
                rows.some(
                  (row) =>
                    row.slot_id === (meal.slot_id || meal.meal_type) &&
                    row.id > 0,
                )
              }
              onPress={() =>
                void action.run(async () => {
                  await api("weeklyDietPlan/refreshMeal", {
                    method: "POST",
                    body: {
                      plan_id: saved.data!.id,
                      day_name: weekDay(date),
                      slot_id: meal.slot_id || meal.meal_type,
                      date,
                    },
                  });
                  refresh();
                })
              }
            />
          ))}
          <Button
            title="Shopping list"
            secondary
            icon="basket-outline"
            onPress={() => nav.navigate("Shopping")}
          />
        </>
      )}
    </Screen>
  );
}
