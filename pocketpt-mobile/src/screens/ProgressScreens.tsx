import { useEffect, useState } from "react";
import { ReportIssue } from "../ReportIssue";
import { Pressable, View } from "react-native";
import { api } from "../api";
import { Trend } from "../components";
import {ExerciseProgress} from "../ExerciseProgress";
import { useAction, useResource, useToday } from "../hooks";
import { useNav, type ScreenProps } from "../navigation";
import type {
  CheckinAnswers,
  ProgressData,
  Review,
} from "../types";
import {
  Button,
  Icon,
  dayLabel,
  c,
  Card,
  Choice,
  DateSelector,
  Heading,
  Input,
  Loader,
  Notice,
  Row,
  Screen,
  Txt,
  fmt,
  today,
} from "../ui";

export function ProgressScreen() {
  const nav = useNav(),
    [days, setDays] = useState(30),
    [periodOpen, setPeriodOpen] = useState(false),
    end = useToday(),
    resource = useResource<ProgressData>(`progress?days=${days}&end=${end}`);
  const data = resource.data,
    insights = data?.insights;
  function milestones(current: number, unit: string) {
    return (
      <Row>
        {[3, 7, 30].map((count) => (
          <View
            key={count}
            style={{ flex: 1, alignItems: "center", gap: 6 }}
            accessibilityLabel={`${count} ${unit}: ${current >= count ? "achieved" : "not yet achieved"}`}
          >
            <Icon
              name={current >= count ? "checkmark-circle" : "ellipse-outline"}
              color={current >= count ? c.lime : c.muted}
            />
            <Txt size={12} muted={current < count}>
              {count} {unit}
            </Txt>
          </View>
        ))}
      </Row>
    );
  }
  return (
    <Screen refreshing={resource.loading} onRefresh={resource.refresh}
      report={<ReportIssue screen="Progress" context={{ date: end, days, errors: [!!resource.error && "progress_load"] }} />}>
      <View style={{ alignSelf: "flex-end" }}>
        <Button
          title={`Last ${days} days`}
          secondary
          icon={periodOpen ? "chevron-up" : "chevron-down"}
          onPress={() => setPeriodOpen(!periodOpen)}
        />
      </View>
      {periodOpen && (
        <Row>
          {[7, 30, 90].map((value) => (
            <View key={value} style={{ flex: 1 }}>
              <Button
                title={`${value} days`}
                secondary={value !== days}
                onPress={() => {
                  setDays(value);
                  setPeriodOpen(false);
                }}
              />
            </View>
          ))}
        </Row>
      )}
      <Loader
        loading={resource.loading && !data}
        error={resource.error}
        retry={resource.refresh}
      />
      {data && (
        <>
          <Card>
            <Heading
              title="Weight"
              action="Record weigh-in"
              onPress={() => nav.navigate("LogWeight")}
            />
            <Row>
              <View style={{ flex: 1 }}>
                <Txt bold size={34}>
                  {fmt(data.weight.latest?.weight_kg, 1)}{" "}
                  <Txt muted size={15}>
                    kg
                  </Txt>
                </Txt>
                <Txt muted size={12}>
                  {data.weight.latest
                    ? `Last logged ${dayLabel(data.weight.latest.date)}`
                    : "No weigh-ins recorded"}
                </Txt>
              </View>
            </Row>
            {data.weight.change_kg != null ? (
              <>
                <Txt bold size={18} style={{ color: c.lime }}>
                  {data.weight.change_kg === 0
                    ? "No recorded weight change"
                    : `${fmt(Math.abs(data.weight.change_kg), 1)} kg ${data.weight.change_kg < 0 ? "down" : "up"}`}{" "}
                  over {days} days
                </Txt>
                <Txt muted size={12}>
                  {fmt(data.weight.first?.weight_kg, 1)} →{" "}
                  {fmt(
                    data.weight.entries[data.weight.entries.length - 1]
                      ?.weight_kg,
                    1,
                  )}{" "}
                  kg
                </Txt>
              </>
            ) : (
              <Txt muted size={12}>
                Record two weigh-ins within this period to compare the change.
              </Txt>
            )}
            <Trend
              values={data.weight.entries.map((entry) => ({
                date: entry.date,
                value: entry.weight_kg,
              }))}
            />
            <Row>
              <View style={{ flex: 1 }}>
                <Txt muted size={12}>
                  {data.tracking?.next_weigh_in
                    ? `${data.tracking.weigh_in_due ? "Weigh-in due" : "Next weigh-in"}: ${dayLabel(data.tracking.next_weigh_in)}`
                    : "No weigh-in reminder set"}
                </Txt>
              </View>
              <Pressable
                accessibilityRole="button"
                accessibilityLabel="Change weigh-in schedule"
                style={{ minHeight: 44, justifyContent: "center" }}
                onPress={() => nav.navigate("WeighInSettings")}
              >
                <Txt size={12} style={{ color: c.lime }}>
                  Schedule
                </Txt>
              </Pressable>
            </Row>
          </Card>
          <ExerciseProgress days={days} end={end} comparisons={insights?.exercise_comparisons} />
          <Card>
            <Heading title="Training totals" />
            <Txt>{data.training.completed_workouts} workouts completed</Txt>
            {!!data.training.volume_kg && <Txt muted>{fmt(data.training.volume_kg)} kg recorded external-load volume</Txt>}
            <Txt muted>Assistance, per-hand loads, band work and bodyweight work have separate measurements.</Txt>
            {!!data.training.logged_seconds && <Txt muted>{fmt(data.training.logged_seconds / 60)} minutes of timed work</Txt>}
          </Card>
          <Card>
            <Heading title="Macro consistency" />
            <Txt bold size={26}>
              {insights?.macro_on_target_days || 0} / {days} days on target
            </Txt>
            <Txt muted size={12}>
              Calories, protein, carbs and fat within{" "}
              {fmt((insights?.macro_tolerance || 0.1) * 100)}%. Fully logged
              days only.
            </Txt>
            <Txt muted size={11}>
              Latest seven days
            </Txt>
            <Row>
              {insights?.macro_days.slice(-7).map((day) => (
                <View
                  key={day.date}
                  style={{ flex: 1, alignItems: "center", gap: 6 }}
                  accessibilityLabel={`${dayLabel(day.date)}: ${day.on_target ? "all targets met" : day.confirmed ? "outside targets" : "logging not confirmed"}`}
                >
                  <Txt muted size={11}>
                    {new Date(`${day.date}T12:00:00`).toLocaleDateString(
                      "en-GB",
                      { weekday: "narrow" },
                    )}
                  </Txt>
                  <Icon
                    name={
                      day.on_target
                        ? "checkmark-circle"
                        : day.confirmed
                          ? "close-circle-outline"
                          : "ellipse-outline"
                    }
                    color={day.on_target ? c.lime : c.muted}
                    size={23}
                  />
                </View>
              ))}
            </Row>
            <Txt muted size={11}>
              Confirm the full day in Food. Missing or partial diaries don’t
              count as a macro success.
            </Txt>
          </Card>
          <Card>
            <Heading title="Workout streak" />
            <Row>
              <Icon name="flame-outline" size={36} />
              <View style={{ flex: 1 }}>
                <Txt bold size={29}>
                  {insights?.workout_streak.available===false?'Unavailable':`${insights?.workout_streak.current || 0} workouts`}
                </Txt>
                <Txt muted size={12}>
                  {insights?.workout_streak.available===false?'The past schedule could not be confirmed.':'Consecutive scheduled sessions completed'}
                </Txt>
              </View>
            </Row>
            {insights?.workout_streak.available!==false && milestones(insights?.workout_streak.current || 0, "workouts")}
            <Txt muted size={11}>
              Rest days don’t break your streak. Today’s session remains open
              until the day ends.
            </Txt>
            <Row>
              <View style={{ flex: 1 }}>
                <Txt size={13}>Macro streak</Txt>
              </View>
              <Txt bold>{insights?.macro_streak || 0} days</Txt>
            </Row>
            <Row>
              <View style={{ flex: 1 }}>
                <Txt size={13}>Food logging streak</Txt>
              </View>
              <Txt bold>{insights?.food_logging_streak || 0} days</Txt>
            </Row>
          </Card>
        </>
      )}
      <Button
        title="Weekly check-in"
        icon="chatbubble-ellipses-outline"
        onPress={() => nav.navigate("Checkin", { end })}
      />
    </Screen>
  );
}
const questions: [
  keyof Omit<CheckinAnswers, "notes">,
  string,
  [string, string][],
][] = [
  [
    "hunger",
    "How has your hunger been?",
    [
      ["low", "Low"],
      ["manageable", "Manageable"],
      ["high", "High"],
    ],
  ],
  [
    "energy",
    "How is your energy?",
    [
      ["low", "Low"],
      ["okay", "Okay"],
      ["good", "Good"],
    ],
  ],
  [
    "recovery",
    "How well are you recovering?",
    [
      ["poor", "Poorly"],
      ["okay", "Okay"],
      ["good", "Well"],
    ],
  ],
  [
    "difficulty",
    "How did training feel?",
    [
      ["easy", "Easy"],
      ["manageable", "Manageable"],
      ["hard", "Hard"],
    ],
  ],
  [
    "food_logging",
    "How complete was your food logging?",
    [
      ["complete", "Complete"],
      ["partial", "Partly logged"],
      ["none", "Not logged"],
    ],
  ],
  [
    "plan_following",
    "How closely did you follow your plan?",
    [
      ["mostly", "Mostly"],
      ["partly", "Partly"],
      ["not_yet", "Not yet"],
    ],
  ],
  [
    "technique",
    "How confident is your exercise technique?",
    [
      ["confident", "Confident"],
      ["unsure", "Unsure"],
    ],
  ],
];
export function CheckinScreen({ route, navigation }: ScreenProps<"Checkin">) {
  const [end, setEnd] = useState(route.params?.end || today()),
    resource = useResource<Review>(`progress/review?end=${end}`),
    [answers, setAnswers] = useState<CheckinAnswers>({
      hunger: "",
      energy: "",
      recovery: "",
      difficulty: "",
      food_logging: "",
      plan_following: "",
      technique: "",
      notes: "",
    }),
    [step, setStep] = useState(0),
    [editing, setEditing] = useState(false),
    action = useAction();
  useEffect(() => {
    let active = true;
    void Promise.resolve().then(() => {
      if (!active) return;
      if (resource.data?.feedback) setAnswers(resource.data.feedback);
      else setAnswers({
        hunger: "",
        energy: "",
        recovery: "",
        difficulty: "",
        food_logging: "",
        plan_following: "",
        technique: "",
        notes: "",
      });
      setStep(0);
      setEditing(false);
    });
    return () => { active = false; };
  }, [resource.data]);
  const reviewing = Boolean(resource.data?.feedback && !editing),
    visible = questions.slice(step * 2, step * 2 + 2);
  return (
    <Screen
      title={reviewing ? "Your weekly review" : "Weekly check-in"}
      report={<ReportIssue screen="Weekly review" context={{
        date: end, recommendations: reviewing ? resource.data?.recommendations.map(rec =>
          [rec.title, rec.reason, rec.next_step].join("\n")) : undefined,
        errors: [!!resource.error && "review_load", !!action.error && "review_action"],
      }} />}
      subtitle={`Week ending ${end}`}
      onBack={() => {
        if (!reviewing && step > 0) setStep(step - 1);
        else navigation.goBack();
      }}
      footer={
        !reviewing && !resource.loading && !resource.error ? (
          <Button
            title={step < 3 ? "Continue" : "Save check-in"}
            loading={action.busy}
            onPress={() => {
              if (visible.some(([key]) => !answers[key])) {
                action.setError("Choose an answer for each question.");
                return;
              }
              action.setError("");
              if (step < 3) setStep(step + 1);
              else
                void action.run(async () => {
                  await api("progress/checkin", {
                    method: "PUT",
                    body: { week_end: end, ...answers },
                  });
                  setEditing(false);
                  await resource.refresh();
                });
            }}
          />
        ) : undefined
      }
    >
      {reviewing && <DateSelector value={end} maxToday onChange={setEnd} />}
      <Loader
        loading={resource.loading}
        error={resource.error}
        retry={resource.refresh}
      />
      <Notice error text={action.error} />
      {reviewing ? (
        <>
          <Card>
            <Txt bold size={21}>
              Based on your week
            </Txt>
            <Txt muted>{resource.data?.summary}</Txt>
          </Card>
          {resource.data?.recommendations.map((rec) => (
            <Card key={rec.id}>
              <Txt bold size={20}>
                {rec.title}
              </Txt>
              <Txt muted>{rec.reason}</Txt>
              <Txt>{rec.next_step}</Txt>
            </Card>
          ))}
          <Button
            title="Review training adjustments"
            icon="options-outline"
            onPress={() => navigation.navigate("Main", { screen: "Train" })}
          />
          <Button
            title="Edit my answers"
            secondary
            onPress={() => {
              setEditing(true);
              setStep(0);
            }}
          />
          <Txt muted size={12}>
            Guidance uses recorded activity and your answers. Missing logs can
            limit the review.
          </Txt>
        </>
      ) : (
        !resource.loading &&
        !resource.error && (
          <>
            <Txt muted size={13}>
              Step {step + 1} of 4 · Think about the last seven days.
            </Txt>
            {visible.map(([key, title, choices]) => (
              <Card key={key}>
                <Txt bold size={21}>
                  {title}
                </Txt>
                {choices.map(([value, label]) => (
                  <Choice
                    key={value}
                    title={label}
                    selected={answers[key] === value}
                    onPress={() =>
                      setAnswers((previous) => ({ ...previous, [key]: value }))
                    }
                  />
                ))}
              </Card>
            ))}
            {step === 3 && (
              <Input
                label="Anything else to share? (optional)"
                multiline
                maxLength={600}
                value={answers.notes}
                onChangeText={(notes) =>
                  setAnswers((previous) => ({ ...previous, notes }))
                }
              />
            )}
          </>
        )
      )}
    </Screen>
  );
}
