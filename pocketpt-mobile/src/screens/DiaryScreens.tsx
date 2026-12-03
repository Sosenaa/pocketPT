import { useEffect, useState } from "react";
import type { BottomTabScreenProps } from "@react-navigation/bottom-tabs";
import type { Tabs } from "../navigation";
import { Pressable, View } from "react-native";
import { api } from "../api";
import { useAction, useResource, useSelectedDate, useToday } from "../hooks";
import { useNav } from "../navigation";
import { useSession } from "../session";
import type {
  FoodDiary,
  ProgressData,
  TrainingDiary,
  TrainingPlan,
} from "../types";
import { NutritionCard, Macros } from "../components";
import {
  foodPhoto,
  Thumbnail,
  RoundAction,
  QuickAction,
  WorkoutHero,
  WeekStrip,
  NutritionTabs,
} from "../visuals";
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
    { member } = useSession(),
    date = useToday();
  const food = useResource<FoodDiary>(`foodDiary?date=${date}`),
    training = useResource<TrainingPlan>(`getTrainingPlan?date=${date}`, true),
    totals = useResource<TrainingDiary>(`trainingDiary?date=${date}`),
    progress = useResource<ProgressData>(`progress?days=7&end=${date}`);
  const workout = training.data?.workouts.find(
    (w) => w.day_name === weekDay(date) && w.exercises.length > 0,
  );
  const hour = new Date().getHours(),
    greeting =
      hour < 12
        ? "Good morning"
        : hour < 18
          ? "Good afternoon"
          : "Good evening";
  function refresh() {
    void food.refresh();
    void training.refresh();
    void totals.refresh();
    void progress.refresh();
  }
  return (
    <Screen
      title={`${greeting}, ${member?.name?.split(" ")[0] || member?.username}`}
      subtitle={dayLabel(date)}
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
      {food.data && <NutritionCard diary={food.data} />}
      <Row>
        <QuickAction
          title="Log food"
          icon="add-circle-outline"
          onPress={() =>
            nav.navigate("Main", { screen: "Food", params: { date } })
          }
        />
        <QuickAction
          title="Log weight"
          icon="scale-outline"
          onPress={() => nav.navigate("LogWeight")}
        />
      </Row>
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
                : "Your next chapter")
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
            title={training.data ? "Open workout" : "Set up training"}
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
      <Pressable
        accessibilityRole="button"
        accessibilityLabel="View your weight progress"
        onPress={() => nav.navigate("Main", { screen: "Progress" })}
      >
        <Card>
          <Row>
            <Icon name="trending-up-outline" />
            <View style={{ flex: 1 }}>
              <Txt bold>Weight progress</Txt>
              <Txt muted size={12}>
                {progress.data?.weight.latest
                  ? `Last logged ${progress.data.weight.latest.date}`
                  : "Your recorded weigh-ins"}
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
        </Card>
      </Pressable>
    </Screen>
  );
}
export function DiaryScreen({ route }: BottomTabScreenProps<Tabs, "Food">) {
  const nav = useNav(),
    [date, setDate] = useSelectedDate(),
    diary = useResource<FoodDiary>(`foodDiary?date=${date}`),
    action = useAction(),
    [expanded, setExpanded] = useState<number | null>(null);
  useEffect(() => {
    if (route.params?.date) setDate(route.params.date);
  }, [route.params?.date]);
  return (
    <Screen
      title="Food diary"
      subtitle="Log what works for you."
      refreshing={diary.loading}
      onRefresh={diary.refresh}
    >
      <DateSelector
        value={date}
        maxToday
        disabled={action.busy}
        onChange={setDate}
      />
      <Loader
        loading={diary.loading && !diary.data}
        error={diary.error}
        retry={diary.refresh}
      />
      <NutritionTabs
        active="diary"
        onDiary={() => {}}
        onPlan={() => nav.navigate("MealPlan", { date })}
      />
      {diary.data && <NutritionCard diary={diary.data} compact />}
      <Button
        title="Scan a barcode"
        icon="barcode-outline"
        onPress={() => nav.navigate("Scan", { date })}
      />
      <Row>
        <View style={{ flex: 1 }}>
          <Button
            title="Search foods"
            secondary
            onPress={() => nav.navigate("Search", { date })}
          />
        </View>
        <View style={{ flex: 1 }}>
          <Button
            title="Quick add"
            secondary
            onPress={() => nav.navigate("ManualFood", { date })}
          />
        </View>
      </Row>
      <Notice error text={action.error} />
      <Heading title="Food eaten" />
      {diary.data?.entries.length === 0 && (
        <Card>
          <Txt bold>Start with your next meal</Txt>
          <Txt muted>
            Scan, search or enter the nutrition from your pack. Suggested meals
            count once you log them as eaten.
          </Txt>
        </Card>
      )}
      {diary.data?.entries.map((entry) => (
        <Card key={entry.id} style={{ padding: 12 }}>
          <Pressable
            accessibilityRole="button"
            accessibilityLabel={`${entry.name}, ${fmt(entry.totals.energy_kcal)} calories, show options`}
            accessibilityState={{ expanded: expanded === entry.id }}
            onPress={() => setExpanded(expanded === entry.id ? null : entry.id)}
          >
            <Row>
              <Thumbnail source={foodPhoto(entry.name)} size={58} />
              <View style={{ flex: 1, gap: 2 }}>
                <Txt bold size={15}>
                  {entry.name}
                </Txt>
                <Txt muted size={11}>
                  {[entry.brand, entry.quantity].filter(Boolean).join(" · ")}
                </Txt>
                <Txt muted size={10}>
                  P {fmt(entry.totals.protein_g)} · C{" "}
                  {fmt(entry.totals.carbohydrates_g)} · F{" "}
                  {fmt(entry.totals.fat_g)} g
                </Txt>
              </View>
              <View style={{ alignItems: "flex-end" }}>
                <Txt bold>{fmt(entry.totals.energy_kcal)}</Txt>
                <Txt muted size={10}>
                  kcal
                </Txt>
                <Icon
                  name={expanded === entry.id ? "chevron-up" : "chevron-down"}
                  color={c.muted}
                  size={15}
                />
              </View>
            </Row>
          </Pressable>
          {expanded === entry.id && (
            <Button
              title="Remove entry"
              secondary
              disabled={action.busy}
              onPress={() =>
                confirm(
                  "Remove food?",
                  `Remove ${entry.name} from ${dayLabel(date)}?`,
                  () =>
                    void action.run(async () => {
                      diary.setData(
                        await api<FoodDiary>(`foodDiary/entries/${entry.id}`, {
                          method: "DELETE",
                        }),
                      );
                    }),
                )
              }
            />
          )}
        </Card>
      ))}
      {Boolean(diary.data?.entries.length) && (
        <Txt muted size={10}>
          Food photos are illustrative. Nutrition comes from your logged entry.
        </Txt>
      )}
      <Button
        title="View suggested meals"
        secondary
        icon="restaurant-outline"
        onPress={() => nav.navigate("MealPlan", { date })}
      />
    </Screen>
  );
}
