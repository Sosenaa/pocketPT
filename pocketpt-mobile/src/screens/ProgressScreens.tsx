import { useEffect, useState } from "react";
import { View } from "react-native";
import { api } from "../api";
import { Trend } from "../components";
import { useAction, useResource, useSelectedDate } from "../hooks";
import { useNav, type ScreenProps } from "../navigation";
import type {
  Adjustment,
  CheckinAnswers,
  ProgressData,
  Review,
} from "../types";
import {
  Button,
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
  confirm,
  fmt,
  num,
  today,
} from "../ui";

export function ProgressScreen() {
  const nav = useNav(),
    [days, setDays] = useState(30),
    [end, setEnd] = useSelectedDate(),
    [weight, setWeight] = useState(""),
    [weightDate, setWeightDate] = useSelectedDate(),
    resource = useResource<ProgressData>(`progress?days=${days}&end=${end}`),
    action = useAction();
  const data = resource.data;
  return (
    <Screen
      title="Your progress"
      subtitle="Small steps add up."
      refreshing={resource.loading}
      onRefresh={resource.refresh}
    >
      <DateSelector value={end} maxToday onChange={setEnd} />
      <Row>
        {[7, 30, 90].map((count) => (
          <View key={count} style={{ flex: 1 }}>
            <Button
              title={`${count} days`}
              secondary={count !== days}
              onPress={() => setDays(count)}
            />
          </View>
        ))}
      </Row>
      <Loader
        loading={resource.loading && !data}
        error={resource.error}
        retry={resource.refresh}
      />
      {data && (
        <>
          <Card>
            <Txt muted>Latest recorded weight</Txt>
            <Txt bold size={36}>
              {fmt(data.weight.latest?.weight_kg, 1)} <Txt muted>kg</Txt>
            </Txt>
            <Txt muted size={12}>
              {data.weight.latest?.date || "No weigh-ins yet"}
            </Txt>
            <Trend
              values={data.weight.entries.map((entry) => ({
                date: entry.date,
                value: entry.weight_kg,
              }))}
            />
            <Txt muted size={13}>
              7-day average: {fmt(data.weight.recent_week.average_kg, 1)} kg ·{" "}
              {data.weight.recent_week.checkins} weigh-ins
            </Txt>
            <Txt muted size={13}>
              Previous week: {fmt(data.weight.previous_week.average_kg, 1)} kg ·{" "}
              {data.weight.previous_week.checkins} weigh-ins
            </Txt>
          </Card>
          <Card>
            <Heading title="Nutrition" />
            <Txt bold size={25}>
              {fmt(data.nutrition.average_calories)} kcal{" "}
              <Txt size={13} muted>
                average on logged days
              </Txt>
            </Txt>
            <Txt muted>
              {data.nutrition.logged_days} / {days} days logged ·{" "}
              {fmt(data.nutrition.average_protein_g)} g average protein
            </Txt>
            <Txt muted size={12}>
              Missing days are excluded. A partially logged day can lower the
              average.
            </Txt>
          </Card>
          <Card>
            <Heading title="Training" />
            <Txt bold size={28}>
              {data.training.completed_workouts} workouts
            </Txt>
            <Txt muted>
              {data.training.completed_exercises} exercises completed ·{" "}
              {fmt(data.training.volume_kg)} kg recorded volume
            </Txt>
            {data.training.exercises.slice(0, 6).map((exercise) => (
              <View key={exercise.exercise_id} style={{ gap: 4 }}>
                <Txt bold size={14}>
                  {exercise.name}
                </Txt>
                <Txt muted size={12}>
                  {exercise.sessions} sessions · latest {exercise.latest.sets} ×{" "}
                  {exercise.latest.reps} × {fmt(exercise.latest.weight_kg)} kg
                </Txt>
              </View>
            ))}
          </Card>
        </>
      )}
      <Card>
        <Heading title="Log your weight" />
        <DateSelector
          value={weightDate}
          maxToday
          disabled={action.busy}
          onChange={setWeightDate}
        />
        <Input
          label="Weight (kg)"
          keyboardType="decimal-pad"
          value={weight}
          maxLength={8}
          onChangeText={setWeight}
        />
        <Notice error text={action.error} />
        <Notice text={action.message} />
        <Button
          title="Save weigh-in"
          loading={action.busy}
          onPress={() =>
            void action.run(async () => {
              if (
                !weight.trim() ||
                !Number.isFinite(num(weight)) ||
                num(weight) < 20 ||
                num(weight) > 400
              )
                throw new Error("Enter a weight between 20 and 400 kg.");
              await api("progress/weight", {
                method: "PUT",
                body: { date: weightDate, weight_kg: num(weight) },
              });
              setWeight("");
              action.setMessage(
                "Weigh-in saved. Nutrition targets can be reviewed in More.",
              );
              await resource.refresh();
            })
          }
        />
      </Card>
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
    if (resource.data?.feedback) setAnswers(resource.data.feedback);
    else
      setAnswers({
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
  }, [resource.data]);
  const reviewing = Boolean(resource.data?.feedback && !editing),
    visible = questions.slice(step * 2, step * 2 + 2);
  return (
    <Screen
      title={reviewing ? "Your weekly review" : "Weekly check-in"}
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
            onPress={() => navigation.navigate("Adjustments", { end })}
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
export function AdjustmentsScreen({
  route,
  navigation,
}: ScreenProps<"Adjustments">) {
  const { end } = route.params,
    resource = useResource<{ proposals: Adjustment[] }>(
      `trainingAdjustments?end=${end}`,
    ),
    action = useAction(),
    [clarification, setClarification] = useState("");
  const latest = resource.data?.proposals[0];
  function generate() {
    void action.run(async () => {
      await api("trainingAdjustments", {
        method: "POST",
        body: {
          review_end: end,
          ...(latest?.proposal.decision === "needs_information"
            ? { clarification, clarification_for: latest.id }
            : {}),
        },
      });
      setClarification("");
      await resource.refresh();
    });
  }
  return (
    <Screen
      title="Training review"
      subtitle={`Check-in ${end}`}
      onBack={navigation.goBack}
      onRefresh={resource.refresh}
      refreshing={resource.loading}
    >
      <Notice text="Request a review using your plan, recorded performance and check-in. Any suggested changes are shown before you apply them." />
      <Loader
        loading={resource.loading}
        error={resource.error}
        retry={resource.refresh}
      />
      <Notice error text={action.error} />
      {resource.data?.proposals.map((proposal) => (
        <Card key={proposal.id}>
          <Txt muted size={12}>
            {proposal.status.toUpperCase()} · {proposal.start_date} to{" "}
            {proposal.end_date}
          </Txt>
          <Txt bold size={22}>
            {proposal.proposal.title}
          </Txt>
          <Txt muted>{proposal.proposal.reason}</Txt>
          {proposal.proposal.questions.map((question, index) => (
            <Txt key={index}>{question}</Txt>
          ))}
          {proposal.proposal.changes.map((change) => (
            <Card key={change.exercise_id}>
              <Txt bold>
                {change.name} · {change.date}
              </Txt>
              <Txt muted size={13}>
                Before: {change.before.sets} × {change.before.reps}
                {change.before.weight_kg != null
                  ? ` · ${change.before.weight_kg} kg`
                  : ""}
              </Txt>
              <Txt size={13}>
                After: {change.after.sets} × {change.after.reps}
                {change.after.weight_kg != null
                  ? ` · ${change.after.weight_kg} kg`
                  : ""}
              </Txt>
              <Txt muted size={12}>
                {change.reason}
              </Txt>
            </Card>
          ))}
          <Txt>{proposal.proposal.follow_up}</Txt>
          {proposal.status === "proposed" &&
            proposal.proposal.decision === "adjust" && (
              <Button
                title="Apply these changes"
                loading={action.busy}
                onPress={() =>
                  confirm(
                    "Apply training changes?",
                    `Use these temporary adjustments from ${proposal.start_date} to ${proposal.end_date}?`,
                    () =>
                      void action.run(async () => {
                        await api(`trainingAdjustments/${proposal.id}/apply`, {
                          method: "POST",
                          body: {},
                        });
                        await resource.refresh();
                      }),
                  )
                }
              />
            )}
          {proposal.status === "applied" && (
            <Button
              title="Stop adjustment"
              secondary
              loading={action.busy}
              onPress={() =>
                confirm(
                  "Stop adjustment?",
                  "Future sessions return to your base plan. Completed sessions stay saved.",
                  () =>
                    void action.run(async () => {
                      await api(`trainingAdjustments/${proposal.id}/stop`, {
                        method: "POST",
                        body: {},
                      });
                      await resource.refresh();
                    }),
                )
              }
            />
          )}
        </Card>
      ))}
      {latest?.proposal.decision === "needs_information" && (
        <Input
          label="Your reply"
          multiline
          maxLength={600}
          value={clarification}
          onChangeText={setClarification}
        />
      )}
      <Button
        title={
          latest?.proposal.decision === "needs_information"
            ? "Send reply for review"
            : "Request AI review"
        }
        loading={action.busy}
        disabled={
          resource.loading ||
          !!resource.error ||
          (latest?.proposal.decision === "needs_information" &&
            !clarification.trim())
        }
        onPress={generate}
      />
    </Screen>
  );
}
