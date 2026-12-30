import { useEffect, useState } from "react";
import { BackHandler, Keyboard, Platform, View } from "react-native";
import { useFocusEffect } from "@react-navigation/native";
import { useCallback } from "react";
import * as SecureStore from "expo-secure-store";
import { api } from "../api";
import { useSession } from "../session";
import { useAction } from "../hooks";
import { usePlanGeneration } from '../planGeneration';
import { ProfessorProgress } from '../ProfessorProgress';
import { CoachingProfileForm, coachingDefault, goalNames } from "../CoachingProfileForm";
import {buildMuscle, compositionFromLegacy, compositionGoals, nutritionGoal, TrainingGoalChoices} from "../TrainingGoalChoices";
import {
  Button,
  Card,
  Choice,
  Input,
  Loader,
  Notice,
  Row,
  Screen,
  Txt,
  c,
  confirm,
  fmt,
  num,
} from "../ui";
import type { ScreenProps } from "../navigation";
import type {
  AutomaticNutritionTargets,
  Nutrition,
  Preferences,
  Profile,
  CoachingProfile,
} from "../types";

const activities = [
  ["low_activity", "Low activity", "Mostly sitting, little regular exercise"],
  [
    "medium_activity",
    "Moderately active",
    "Regular exercise and some daily movement",
  ],
  [
    "high_activity",
    "Highly active",
    "Frequent training or a physically active day",
  ],
] as const;
const gyms = [
  ["full_gym", "Full gym", "Machines, cables and free weights"],
  ["basic_gym", "Basic gym", "A smaller range of equipment"],
  ["home_gym", "Home gym", "Your own weights or machines"],
  ["home_bodyweight", "Bodyweight at home", "Little or no equipment"],
  ["mixed", "A mix of locations", "Gym and home sessions"],
] as const;
const targetFields = [
  ["energy_kcal", "Calories (kcal)"],
  ["protein_g", "Protein (g)"],
  ["carbohydrates_g", "Carbs (g)"],
  ["fat_g", "Fat (g)"],
] as const;
type Draft = {
  coaching: CoachingProfile;
  profile: Profile;
  mode: "macros" | "meal_plan";
  target_mode: "manual" | "automatic";
  targets: Record<keyof Nutrition, string>;
  meals_per_day: number;
};
const initial: Draft = {
  coaching: coachingDefault,
  profile: {
    age: "",
    weight: "",
    height: "",
    gender: "",
    goal: "",
    activity: "",
    trainingEnvironment: "",
  },
  mode: "macros",
  target_mode: "automatic",
  targets: { energy_kcal: "", protein_g: "", carbohydrates_g: "", fat_g: "" },
  meals_per_day: 3,
};
const titles = [
  "Your training goals",
  "A little about you",
  "How active are you?",
  "Where will you train?",
  "How do you want to eat?",
  "Ready when you are",
];

export default function SetupScreen({
  navigation,
  route,
}: ScreenProps<"Setup">) {
  const session = useSession();
  const editing = Boolean(route.params?.editing);
  const [draft, setDraft] = useState<Draft>(initial);
  const [step, setStep] = useState(0);
  const [showTraining, setShowTraining] = useState(false);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [draftNote, setDraftNote] = useState("");
  const [preparing, setPreparing] = useState(false);
  const [estimate, setEstimate] = useState<AutomaticNutritionTargets | null>(
    null,
  );
  const [estimateError, setEstimateError] = useState("");
  const action = useAction();
  const generation = usePlanGeneration();
  const needsEstimate = step >= 4;
  const draftKey = `pocketpt.setup.${session.member?.id}`;
  const load = useCallback(async () => {
    setLoading(true);
    setLoadError("");
    try {
      const [data, prefs, coaching] = await Promise.all([
        api<{ profile: Profile | null }>("userDetails"),
        api<Preferences>("nutritionPreferences"),
        api<CoachingProfile>("trainingCoach/profile"),
      ]);
      const profile = data.profile
        ? (Object.fromEntries(
            Object.entries(data.profile).map(([key, value]) => [
              key,
              String(value),
            ]),
          ) as Profile)
        : initial.profile;
      let next: Draft = {
        coaching,
        profile,
        mode: prefs.mode,
        meals_per_day: prefs.meals_per_day,
        target_mode: prefs.target_calculation.mode,
        targets: prefs.targets
          ? (Object.fromEntries(
              targetFields.map(([key]) => [key, String(prefs.targets![key])]),
            ) as Draft["targets"])
          : initial.targets,
      };
      if (!editing) {
        const saved =
          Platform.OS === "web"
            ? sessionStorage.getItem(draftKey)
            : await SecureStore.getItemAsync(draftKey);
        if (saved) {
          try {
            const parsed = JSON.parse(saved);
            if (
              parsed.draft &&
              Object.keys(initial.profile).every(
                (key) => typeof parsed.draft.profile?.[key] === "string",
              ) &&
              ["macros", "meal_plan"].includes(parsed.draft.mode) &&
              ["manual", "automatic"].includes(parsed.draft.target_mode) &&
              targetFields.every(
                ([key]) => typeof parsed.draft.targets?.[key] === "string",
              )
            ) {
              const draftCoaching = { ...coaching, ...parsed.draft.coaching } as CoachingProfile;
              // Old drafts can carry the former default. Saved limits come from the account.
              delete draftCoaching.session_minutes;
              delete draftCoaching.weekly_minutes;
              if (coaching.session_minutes != null) {
                draftCoaching.session_minutes = coaching.session_minutes;
              }
              const legacyGoal=parsed.draft.profile.goal;
              const savedCoaching=parsed.draft.coaching;
              const legacyBuildMuscle=legacyGoal==='gain_muscle'
                && (!savedCoaching?.primary_goal || savedCoaching.primary_goal==='hypertrophy')
                && (!savedCoaching?.sport || savedCoaching.sport==='resistance');
              if (!savedCoaching?.training_objective) {
                delete draftCoaching.training_objective;
                delete draftCoaching.body_composition_goal;
              }
              const restored=!draftCoaching.training_objective && legacyBuildMuscle
                ? buildMuscle(draftCoaching,'gain_muscle_mass') : draftCoaching;
              next = { ...parsed.draft, coaching: restored,
                profile:{...parsed.draft.profile,goal:restored.body_composition_goal
                  ? nutritionGoal(restored.body_composition_goal) : legacyGoal} };
              setStep(restored.training_objective==='build_muscle' && restored.body_composition_goal
                ? Math.min(5, Math.max(0, Number(parsed.step) || 0)) : 0);
              setDraftNote("Your saved setup has been restored.");
            }
          } catch {
            /* An incomplete local draft is ignored; server data stays intact. */
          }
        }
      }
      setDraft(next);
    } catch (error) {
      setLoadError(
        error instanceof Error ? error.message : "Could not load your details.",
      );
    } finally {
      setLoading(false);
    }
  }, [editing, draftKey]);
  useEffect(() => {
    void load();
  }, [load]);
  useEffect(() => {
    if (loading || loadError || editing) return;
    const timer = setTimeout(() => {
      const value = JSON.stringify({ draft, step });
      if (Platform.OS === "web") sessionStorage.setItem(draftKey, value);
      else
        void SecureStore.setItemAsync(draftKey, value).catch(() =>
          setDraftNote(
            "Setup stays available while the app is open; device draft storage is unavailable.",
          ),
        );
    }, 400);
    return () => clearTimeout(timer);
  }, [draft, step, loading, loadError, editing, draftKey]);
  useEffect(() => {
    if (loading || !needsEstimate || draft.target_mode !== "automatic") return;
    const controller = new AbortController();
    setEstimate(null);
    setEstimateError("");
    void api<AutomaticNutritionTargets>("nutritionTargets/estimate", {
      method: "POST",
      body: draft.profile,
      signal: controller.signal,
    })
      .then((value) => {
        if (!controller.signal.aborted) setEstimate(value);
      })
      .catch((error) => {
        if (!controller.signal.aborted) setEstimateError(error.message);
      });
    return () => controller.abort();
  }, [draft.profile, draft.target_mode, loading, needsEstimate]);
  useFocusEffect(
    useCallback(() => {
      const handler = BackHandler.addEventListener("hardwareBackPress", () => {
        if (action.busy) return true;
        if (step > 0) {
          setStep((value) => value - 1);
          return true;
        }
        return false;
      });
      return () => handler.remove();
    }, [step, action.busy]),
  );
  function updateProfile(key: keyof Profile, value: string) {
    setDraft((previous) => ({
      ...previous,
      profile: { ...previous.profile, [key]: value },
    }));
  }
  function validation(index: number) {
    const p = draft.profile;
    if(index===0 && (!editing || draft.coaching.training_objective)){
      if(!draft.coaching.training_objective) return "Choose your training objective.";
      if(!draft.coaching.body_composition_goal) return "Choose your body-composition goal.";
    }
    if (
      index === 1 &&
      (!p.age.trim() ||
        !p.weight.trim() ||
        !p.height.trim() ||
        !Number.isInteger(num(p.age)) ||
        num(p.age) < 18 ||
        num(p.age) > 120 ||
        !Number.isFinite(num(p.weight)) ||
        num(p.weight) < 20 ||
        num(p.weight) > 400 ||
        !Number.isFinite(num(p.height)) ||
        num(p.height) < 100 ||
        num(p.height) > 250 ||
        !p.gender)
    )
      return "Enter age 18–120, weight 20–400 kg, height 100–250 cm and the sex input for the calorie equation.";
    if (index === 2 && !p.activity) return "Choose your usual activity level.";
    if (index === 2 && !draft.coaching.available_days.length) return "Choose your available training days.";
    if (index === 3 && !p.trainingEnvironment)
      return "Choose your training environment.";
    if (
      index === 4 &&
      draft.target_mode === "manual" &&
      targetFields.some(
        ([key]) =>
          !draft.targets[key].trim() ||
          !Number.isFinite(num(draft.targets[key])) ||
          num(draft.targets[key]) <= 0,
      )
    )
      return "Enter positive numbers for all four daily targets.";
    if (index === 4 && draft.target_mode === "automatic" && !estimate)
      return (
        estimateError ||
        "Wait for your target estimate, or choose your own targets."
      );
    return "";
  }
  const targets =
    draft.target_mode === "automatic"
      ? estimate?.targets
      : (Object.fromEntries(
          targetFields.map(([key]) => [key, num(draft.targets[key])]),
        ) as Nutrition);
  function next() {
    Keyboard.dismiss();
    action.setError("");
    const error = validation(step);
    if (error) {
      action.setError(error);
      return;
    }
    if (step < 5) {
      setStep(step + 1);
      return;
    }
    for (let index = 0; index < 5; index++) {
      const invalid = validation(index);
      if (invalid) {
        setStep(index);
        action.setError(invalid);
        return;
      }
    }
    void action.run(async () => {
      if (!editing)
        await api("mobile/setup", {
          method: "POST",
          body: { mode: draft.mode },
        });
      await api("userDetails", { method: "POST", body: { ...draft.profile, training_profile: draft.coaching } });
      await api<Preferences>("nutritionPreferences", {
        method: "PUT",
        body: {
          mode: draft.mode,
          target_mode: draft.target_mode,
          meals_per_day: draft.meals_per_day,
          ...(draft.target_mode === "manual" ? { targets } : {}),
        },
      });
      if (!editing) {
        setPreparing(true);
        try {
          await generation.run("mobile/setup/complete", {
            body: {},
            timeout: 150000,
          });
        } finally {
          setPreparing(false);
        }
      }
      if (Platform.OS === "web") sessionStorage.removeItem(draftKey);
      else await SecureStore.deleteItemAsync(draftKey).catch(() => {});
      if (editing) navigation.goBack();
      else session.finishSetup();
    });
  }
  function back() {
    if (action.busy) return;
    action.setError("");
    if (step) setStep(step - 1);
    else if (editing) navigation.goBack();
    else
      confirm(
        "Leave setup?",
        "Your draft will stay saved for this account.",
        () => {
          void action.run(session.logout);
        },
      );
  }
  if (preparing) return <Screen>
    <ProfessorProgress stage={generation.stage} goal={draft.coaching.primary_goal} />
    <Txt muted style={{textAlign: 'center'}}>Your details are saved. Any plan already created will be kept if you need to retry.</Txt>
  </Screen>;
  return (
    <Screen
      key={step}
      title={titles[step]}
      subtitle={
        step === 5 ? "Take a quick look before we get started." : undefined
      }
      onBack={back}
      footer={
        <>
          {step === 5 && <Notice error text={action.error} />}
          <Button
            title={
              editing && step === 5
                ? "Save changes"
                : step === 5
                  ? "Finish setup"
                  : "Continue"
            }
            loading={action.busy}
            disabled={
              loading ||
              Boolean(loadError) ||
              (step === 5 && draft.target_mode === "automatic" && !estimate)
            }
            onPress={next}
          />
        </>
      }
    >
      <Row>
        {Array.from({ length: 6 }, (_, index) => (
          <View
            key={index}
            style={{
              height: 5,
              flex: 1,
              borderRadius: 4,
              backgroundColor: index <= step ? c.lime : c.line,
            }}
          />
        ))}
      </Row>
      <Txt muted size={13}>
        Step {step + 1} of 6
      </Txt>
      <Loader loading={loading} error={loadError} retry={() => void load()} />
      <Notice text={draftNote} />
      {step !== 5 && <Notice error text={action.error} />}
      {!loading && !loadError && (
        <>
          {step === 0 && (
            <TrainingGoalChoices profile={draft.coaching} legacyGoal={editing ? draft.profile.goal : undefined}
              onChange={coaching=>setDraft(previous=>({...previous,coaching,
                profile:{...previous.profile,goal:coaching.body_composition_goal
                  ? nutritionGoal(coaching.body_composition_goal):previous.profile.goal}}))} />
          )}
          {step === 1 && (
            <>
              <Txt muted>
                Your details help estimate starting nutrition targets.
              </Txt>
              <Card>
                <Input
                  label="Age (years)"
                  keyboardType="number-pad"
                  maxLength={3}
                  value={draft.profile.age}
                  onChangeText={(value) => updateProfile("age", value)}
                />
                <Input
                  label="Height (cm)"
                  keyboardType="decimal-pad"
                  maxLength={8}
                  value={draft.profile.height}
                  onChangeText={(value) => updateProfile("height", value)}
                />
                <Input
                  label="Current weight (kg)"
                  keyboardType="decimal-pad"
                  maxLength={8}
                  value={draft.profile.weight}
                  onChangeText={(value) => updateProfile("weight", value)}
                />
              </Card>
              <Txt muted size={13}>
                Sex input for the calorie equation
              </Txt>
              <Row>
                {[
                  ["male", "Male"],
                  ["female", "Female"],
                ].map(([value, title]) => (
                  <View key={value} style={{ flex: 1 }}>
                    <Choice
                      title={title}
                      selected={draft.profile.gender === value}
                      onPress={() => updateProfile("gender", value)}
                    />
                  </View>
                ))}
              </Row>
            </>
          )}
          {step === 2 && (
            <>
              <Txt muted>
                Think about your usual week, including work and exercise.
              </Txt>
              {activities.map(([value, title, description]) => (
                <Choice
                  key={value}
                  title={title}
                  description={description}
                  selected={draft.profile.activity === value}
                  onPress={() => updateProfile("activity", value)}
                />
              ))}
              <Card>
                <Txt bold>{goalNames[draft.coaching.primary_goal]}{draft.coaching.body_composition_goal
                  ? ` · ${compositionGoals.find(([key])=>key===draft.coaching.body_composition_goal)?.[1]}` : ''}</Txt>
                <Txt muted>{draft.coaching.available_days.map(d => d.slice(0, 3)).join(', ')} · {draft.coaching.experience}</Txt>
                <Button title={showTraining ? 'Hide training preferences' : 'Change training preferences or add a focus'} secondary onPress={() => setShowTraining(!showTraining)} />
                {showTraining && <CoachingProfileForm value={draft.coaching} onChange={coaching => setDraft(previous => ({ ...previous, coaching }))} />}
              </Card>
            </>
          )}
          {step === 3 && (
            <>
              <Txt muted>We’ll match exercises to your equipment.</Txt>
              {gyms.map(([value, title, description]) => (
                <Choice
                  key={value}
                  title={title}
                  description={description}
                  selected={draft.profile.trainingEnvironment === value}
                  onPress={() => updateProfile("trainingEnvironment", value)}
                />
              ))}
            </>
          )}
          {step === 4 && (
            <>
              <Choice
                title="Track my macros"
                description="Choose your foods and log what you eat"
                icon="barcode-outline"
                selected={draft.mode === "macros"}
                onPress={() =>
                  setDraft((previous) => ({ ...previous, mode: "macros" }))
                }
              />
              <Choice
                title="Follow a meal plan"
                description="Use suggested meals with tailored portions"
                icon="restaurant-outline"
                selected={draft.mode === "meal_plan"}
                onPress={() =>
                  setDraft((previous) => ({ ...previous, mode: "meal_plan" }))
                }
              />
              <Card>
                <Txt size={20} bold>
                  Your daily targets
                </Txt>
                <Row>
                  <View style={{ flex: 1 }}>
                    <Button
                      title="Calculated"
                      secondary={draft.target_mode !== "automatic"}
                      onPress={() =>
                        setDraft((previous) => ({
                          ...previous,
                          target_mode: "automatic",
                        }))
                      }
                    />
                  </View>
                  <View style={{ flex: 1 }}>
                    <Button
                      title="My own"
                      secondary={draft.target_mode !== "manual"}
                      onPress={() =>
                        setDraft((previous) => ({
                          ...previous,
                          target_mode: "manual",
                          targets: estimate
                            ? (Object.fromEntries(
                                targetFields.map(([key]) => [
                                  key,
                                  String(estimate.targets[key]),
                                ]),
                              ) as Draft["targets"])
                            : previous.targets,
                        }))
                      }
                    />
                  </View>
                </Row>
                {draft.target_mode === "manual" ? (
                  targetFields.map(([key, title]) => (
                    <Input
                      key={key}
                      label={title}
                      keyboardType="decimal-pad"
                      maxLength={9}
                      value={draft.targets[key]}
                      onChangeText={(value) =>
                        setDraft((previous) => ({
                          ...previous,
                          targets: { ...previous.targets, [key]: value },
                        }))
                      }
                    />
                  ))
                ) : estimate ? (
                  <>
                    {targetFields.map(([key, title]) => (
                      <Row key={key}>
                        <View style={{ flex: 1 }}>
                          <Txt muted>{title}</Txt>
                        </View>
                        <Txt bold>{fmt(estimate.targets[key], 1)}</Txt>
                      </Row>
                    ))}
                    <Txt muted size={12}>
                      {estimate.notice}
                    </Txt>
                  </>
                ) : (
                  <Notice
                    error={Boolean(estimateError)}
                    text={
                      estimateError || "Calculating your starting estimate…"
                    }
                  />
                )}
              </Card>
              {draft.mode === "meal_plan" && (
                <Card>
                  <Txt bold>Meals and snacks per day</Txt>
                  <Row>
                    {[2, 3, 4, 5].map((count) => (
                      <View key={count} style={{ flex: 1 }}>
                        <Button
                          title={String(count)}
                          secondary={draft.meals_per_day !== count}
                          onPress={() =>
                            setDraft((previous) => ({
                              ...previous,
                              meals_per_day: count,
                            }))
                          }
                        />
                      </View>
                    ))}
                  </Row>
                  <Txt muted size={12}>
                    Snacks count towards this total. Dietary restrictions and
                    allergens are not supported yet.
                  </Txt>
                </Card>
              )}
              {editing && (
                <Notice text="Target changes start tomorrow. Today’s frozen targets and earlier food entries stay saved." />
              )}
            </>
          )}
          {step === 5 && (
            <>
              <Card>
                <Txt muted>Training focus</Txt>
                <Txt bold>{goalNames[draft.coaching.primary_goal]}{draft.coaching.body_composition_goal
                  ? ` · ${compositionGoals.find(([key])=>key===draft.coaching.body_composition_goal)?.[1]}` : ''}</Txt>
                <Txt>{draft.coaching.available_days.map(d => d.slice(0, 3)).join(', ')}</Txt>
                {!!draft.coaching.specific_focus && <Txt>{draft.coaching.specific_focus}</Txt>}
                <Button title="Edit training focus" secondary onPress={() => { setShowTraining(true); setStep(2); }} />
              </Card>
              <Card>
                <Txt muted>Your goal</Txt>
                <Txt bold size={23}>
                  {compositionGoals.find(([key])=>key===draft.coaching.body_composition_goal)?.[1]
                    ?? compositionGoals.find(([key])=>key===compositionFromLegacy(draft.profile.goal))?.[1]}
                </Txt>
                <Button
                  title="Edit goal"
                  secondary
                  onPress={() => setStep(0)}
                />
              </Card>
              <Card>
                <Txt muted>Your starting point</Txt>
                <Txt bold>
                  {draft.profile.age} years · {draft.profile.weight} kg ·{" "}
                  {draft.profile.height} cm
                </Txt>
                <Txt>
                  {
                    activities.find(
                      ([value]) => value === draft.profile.activity,
                    )?.[1]
                  }
                </Txt>
                <Txt>
                  {
                    gyms.find(
                      ([value]) => value === draft.profile.trainingEnvironment,
                    )?.[1]
                  }
                </Txt>
                <Button
                  title="Edit body details"
                  secondary
                  onPress={() => setStep(1)}
                />
              </Card>
              <Card>
                <Txt muted>Your nutrition</Txt>
                <Txt bold size={21}>
                  {draft.mode === "macros"
                    ? "Track my macros"
                    : "Follow a meal plan"}
                </Txt>
                <Txt size={26} bold>
                  {fmt(targets?.energy_kcal)} kcal
                </Txt>
                <Txt muted>
                  P {fmt(targets?.protein_g)} g · C{" "}
                  {fmt(targets?.carbohydrates_g)} g · F {fmt(targets?.fat_g)} g
                </Txt>
                <Button
                  title="Edit nutrition"
                  secondary
                  onPress={() => setStep(4)}
                />
              </Card>
              <Txt muted size={13}>
                {editing
                  ? "Saving your details keeps your existing plans."
                  : draft.mode === "meal_plan"
                    ? "Finish setup saves your details and prepares nutrition and training. Review your programme in Train."
                    : "Finish setup saves your details and prepares your training. Review your programme in Train."}
              </Txt>
            </>
          )}
        </>
      )}
    </Screen>
  );
}
