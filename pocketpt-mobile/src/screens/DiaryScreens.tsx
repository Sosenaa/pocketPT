import { useEffect, useState } from "react";
import type { BottomTabScreenProps } from "@react-navigation/bottom-tabs";
import type { Tabs } from "../navigation";
import { View } from "react-native";
import { api } from "../api";
import { useAction, useResource, useSelectedDate, useToday } from "../hooks";
import { useNav } from "../navigation";
import { useSession } from "../session";
import type { FoodDiary, TrainingDiary, TrainingPlan } from "../types";
import { NutritionCard, Macros } from "../components";
import {
  Button,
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
    { member } = useSession();
  const date = useToday();
  const food = useResource<FoodDiary>(`foodDiary?date=${date}`),
    training = useResource<TrainingPlan>(`getTrainingPlan?date=${date}`, true),
    totals = useResource<TrainingDiary>(`trainingDiary?date=${date}`);
  const workout = training.data?.workouts.find(
    (w) => w.day_name === weekDay(date) && w.exercises.length > 0,
  );
  function refresh() {
    void food.refresh();
    void training.refresh();
    void totals.refresh();
  }
  return (
    <Screen
      title={`Hi, ${member?.name?.split(" ")[0] || member?.username}`}
      subtitle={dayLabel(date)}
      onRefresh={refresh}
      refreshing={food.loading}
    >
      <Heading title="Your day, your pace" />
      <Loader
        loading={food.loading && !food.data}
        error={food.error}
        retry={refresh}
      />
      {food.data && <NutritionCard diary={food.data} />}
      <Row>
        <View style={{ flex: 1 }}>
          <Button
            title="Scan food"
            icon="barcode-outline"
            onPress={() => nav.navigate("Scan", { date })}
          />
        </View>
        <View style={{ flex: 1 }}>
          <Button
            title="Search"
            secondary
            icon="search"
            onPress={() => nav.navigate("Search", { date })}
          />
        </View>
      </Row>
      <Card>
        <Heading title="Today’s training" />
        <Loader
          loading={training.loading && !training.data}
          error={training.error}
          retry={training.refresh}
        />
        <Txt bold size={23}>
          {workout?.focus ||
            (training.data ? "Rest and recover" : "Build your first plan")}
        </Txt>
        <Txt muted>
          {workout
            ? `${workout.exercise_duration} · ${workout.exercises.length} exercises`
            : training.data
              ? "A rest day is part of your programme."
              : "Set up a personalised training week in More."}
        </Txt>
        {totals.data && (
          <Txt muted size={13}>
            {totals.data.day_totals.completed_exercises} exercises completed ·{" "}
            {fmt(totals.data.day_totals.logged_volume_kg)} kg logged volume
          </Txt>
        )}
        <Button
          title={training.data ? "Open training" : "Set up training"}
          secondary
          icon="barbell-outline"
          onPress={() =>
            nav.navigate("Main", { screen: training.data ? "Train" : "More" })
          }
        />
      </Card>
      <Card>
        <Heading title="Keep moving forward" />
        <Txt muted>
          Record your weight and check in each week to review your progress.
        </Txt>
        <Button
          title="View progress"
          secondary
          icon="trending-up-outline"
          onPress={() => nav.navigate("Main", { screen: "Progress" })}
        />
      </Card>
    </Screen>
  );
}
export function DiaryScreen({ route }: BottomTabScreenProps<Tabs, "Food">) {
  const nav = useNav(),
    [date, setDate] = useSelectedDate(),
    diary = useResource<FoodDiary>(`foodDiary?date=${date}`),
    action = useAction();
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
      {diary.data && <NutritionCard diary={diary.data} />}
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
        <Card key={entry.id}>
          <Txt bold size={18}>
            {entry.name}
          </Txt>
          <Txt muted size={13}>
            {[entry.brand, entry.quantity].filter(Boolean).join(" · ")}
          </Txt>
          <Macros totals={entry.totals} />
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
        </Card>
      ))}
      <Button
        title="View suggested meals"
        secondary
        icon="restaurant-outline"
        onPress={() => nav.navigate("MealPlan", { date })}
      />
    </Screen>
  );
}
