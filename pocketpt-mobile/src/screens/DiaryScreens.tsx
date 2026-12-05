import { useEffect, useState } from "react";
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
  Nutrition,
} from "../types";
import { NutritionCard, zero } from "../components";
import { RoundAction, WorkoutHero, WeekStrip } from "../visuals";
import { occasions, occasionForSlot, OccasionTotals } from "../foodOccasions";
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
  const nav = useNav(),
    [date, setDate] = useSelectedDate(),
    diary = useResource<FoodDiary>(`foodDiary?date=${date}`),
    saved = useResource<SavedWeeklyDiet>(`weeklyDietPlan?date=${date}`, true),
    action = useAction(),
    [expanded, setExpanded] = useState<number | null>(null),
    [plannedExpanded, setPlannedExpanded] = useState<string | null>(null);
  useEffect(() => {
    if (route.params?.date) setDate(route.params.date);
  }, [route.params?.date]);
  useEffect(() => {
    setExpanded(null);
    setPlannedExpanded(null);
  }, [date]);
  const day = saved.data?.plan.days.find(
    (day) => day.day_name === weekDay(date),
  );
  const unassigned = diary.data?.entries.some((entry) => !entry.occasion);
  const groups: [(typeof occasions)[number][0] | null, string][] = [
    ...occasions,
    ...(unassigned ? [[null, "Unassigned food"] as [null, string]] : []),
  ];
  function refresh() {
    void diary.refresh();
    void saved.refresh();
  }
  return (
    <Screen onRefresh={refresh} refreshing={diary.loading}>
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
        <Notice text="Your planned meals are outside the target range for this day. Review your plan or adjust portions as needed." />
      )}
      {groups.map(([occasion, label]) => {
        const entries =
          diary.data?.entries.filter((entry) => entry.occasion === occasion) ||
          [];
        const totals = entries.reduce(
          (sum, entry) =>
            Object.fromEntries(
              Object.keys(zero).map((key) => [
                key,
                sum[key as keyof Nutrition] +
                  entry.totals[key as keyof Nutrition],
              ]),
            ) as Nutrition,
          { ...zero },
        );
        const planned =
          day?.meals.filter(
            (meal) =>
              occasionForSlot(meal.slot_id || meal.meal_type) === occasion &&
              !diary.data?.entries.some(
                (entry) => entry.slot_id === (meal.slot_id || meal.meal_type),
              ),
          ) || [];
        return (
          <Card key={occasion || "unassigned"} style={{ gap: 10 }}>
            <Heading
              title={label}
              action={occasion && date <= today() ? "+ Add food" : undefined}
              onPress={() =>
                occasion && nav.navigate("AddFood", { date, occasion })
              }
            />
            <OccasionTotals totals={totals} />
            {!occasion && (
              <Txt muted size={12}>
                Older entries have no meal occasion. Tap an entry to choose one.
              </Txt>
            )}
            {entries.map((entry) => (
              <View
                key={entry.id}
                style={{
                  borderTopWidth: 1,
                  borderColor: c.line,
                  paddingTop: 8,
                  gap: 8,
                }}
              >
                <Row>
                  <Icon name="checkmark-circle" size={20} />
                  <Pressable
                    accessibilityRole="button"
                    accessibilityLabel={`Edit ${entry.name}`}
                    onPress={() => nav.navigate("EditFood", { date, entry })}
                    style={{
                      flex: 1,
                      minHeight: 52,
                      justifyContent: "center",
                      gap: 3,
                    }}
                  >
                    <Txt bold size={15}>
                      {entry.name}
                    </Txt>
                    <Txt muted size={12}>
                      {[entry.brand, entry.quantity]
                        .filter(Boolean)
                        .join(" · ")}
                    </Txt>
                  </Pressable>
                  <View style={{ alignItems: "flex-end" }}>
                    <Txt bold>{fmt(entry.totals.energy_kcal)}</Txt>
                    <Txt muted size={11}>
                      kcal
                    </Txt>
                  </View>
                  <Pressable
                    accessibilityRole="button"
                    accessibilityLabel={`Options for ${entry.name}`}
                    accessibilityState={{ expanded: expanded === entry.id }}
                    style={{
                      minWidth: 44,
                      minHeight: 44,
                      alignItems: "center",
                      justifyContent: "center",
                    }}
                    onPress={() =>
                      setExpanded(expanded === entry.id ? null : entry.id)
                    }
                  >
                    <Icon name="ellipsis-vertical" size={19} color={c.muted} />
                  </Pressable>
                </Row>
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
                          void action.run(async () =>
                            diary.setData(
                              await api<FoodDiary>(
                                `foodDiary/entries/${entry.id}`,
                                { method: "DELETE" },
                              ),
                            ),
                          ),
                      )
                    }
                  />
                )}
              </View>
            ))}
            {planned.map((meal) => {
              const slot = meal.slot_id || meal.meal_type;
              return (
                <View
                  key={slot}
                  style={{
                    borderTopWidth: 1,
                    borderColor: c.line,
                    paddingTop: 10,
                    gap: 9,
                  }}
                >
                  <Txt size={11} style={{ color: c.muted }}>
                    PLANNED
                  </Txt>
                  <Pressable
                    accessibilityRole="button"
                    accessibilityLabel={`Ingredients for ${meal.meal_name}`}
                    accessibilityState={{ expanded: plannedExpanded === slot }}
                    onPress={() =>
                      setPlannedExpanded(plannedExpanded === slot ? null : slot)
                    }
                  >
                    <Txt bold size={16}>
                      {meal.meal_name}
                    </Txt>
                  </Pressable>
                  <OccasionTotals totals={meal.totals} planned />
                  {plannedExpanded === slot &&
                    meal.ingredients.map((ingredient, index) => (
                      <Row key={index}>
                        <View style={{ flex: 1 }}>
                          <Txt size={13}>{ingredient.name}</Txt>
                          <Txt muted size={11}>
                            {ingredient.measurement_state}
                          </Txt>
                        </View>
                        <Txt size={13}>
                          {fmt(ingredient.portion.portion_grams)} g
                        </Txt>
                      </Row>
                    ))}
                  <Button
                    title={
                      date > today() ? "Planned for this day" : "Log as eaten"
                    }
                    secondary
                    disabled={
                      date > today() ||
                      action.busy ||
                      diary.loading ||
                      !!diary.error
                    }
                    onPress={() =>
                      void action.run(async () =>
                        diary.setData(
                          await api<FoodDiary>("foodDiary/meal", {
                            method: "POST",
                            body: {
                              date,
                              occasion,
                              plan_id: saved.data!.id,
                              day_name: weekDay(date),
                              slot_id: slot,
                            },
                          }),
                        ),
                      )
                    }
                  />
                </View>
              );
            })}
            {!entries.length && !planned.length && (
              <Txt muted size={13}>
                {diary.loading ? "Loading…" : "No food logged yet"}
              </Txt>
            )}
          </Card>
        );
      })}
      {!!diary.data?.entries.length && date <= today() && (
        <Card>
          <Txt bold>
            {diary.data.logging_complete
              ? "Food logging complete"
              : "Finished logging your food?"}
          </Txt>
          <Txt muted size={12}>
            Confirm the full day so it can be checked against all four nutrition
            targets. Adding, editing or removing food reopens the day.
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
              void action.run(async () =>
                diary.setData(
                  await api<FoodDiary>("foodDiary/status", {
                    method: "PUT",
                    body: { date, completed: !diary.data!.logging_complete },
                  }),
                ),
              )
            }
          />
        </Card>
      )}
      {date > today() && (
        <Notice text="Future meals are shown as planned. Log them as eaten on the day itself." />
      )}
    </Screen>
  );
}
