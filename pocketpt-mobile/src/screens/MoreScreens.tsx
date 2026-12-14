import { useEffect, useState } from "react";
import { Linking, Pressable, View } from "react-native";
import Constants from "expo-constants";
import { api, API_URL } from "../api";
import { coachingApi } from "../coachingApi";
import { useAction, useResource } from "../hooks";
import { usePlanGeneration } from '../planGeneration';
import { ProfessorProgress } from '../ProfessorProgress';
import { useNav, type ScreenProps } from "../navigation";
import { useSession } from "../session";
import type { CoachingProfile, Preferences, Shopping } from "../types";
import {
  Button,
  Card,
  Heading,
  Icon,
  Input,
  Loader,
  Notice,
  Row,
  Screen,
  Txt,
  c,
  confirm,
  fmt,
  today,
} from "../ui";

export function ShoppingScreen({ navigation }: ScreenProps<"Shopping">) {
  const resource = useResource<Shopping>("shoppingList"),
    action = useAction(),
    [basketView, setBasketView] = useState(false),
    [name, setName] = useState(""),
    [quantity, setQuantity] = useState("");
  const data = resource.data;
  return (
    <Screen
      title="Shopping list"
      subtitle={
        data
          ? `${data.items.filter((item) => item.in_basket).length} of ${data.items.length} in your basket`
          : undefined
      }
      onBack={navigation.goBack}
      refreshing={resource.loading}
      onRefresh={resource.refresh}
    >
      <Loader
        loading={resource.loading && !data}
        error={resource.error}
        retry={resource.refresh}
      />
      <Notice error text={action.error} />
      <Row>
        <View style={{ flex: 1 }}>
          <Button
            title={`To buy (${data?.items.filter((item) => !item.in_basket).length || 0})`}
            secondary={basketView}
            onPress={() => setBasketView(false)}
          />
        </View>
        <View style={{ flex: 1 }}>
          <Button
            title={`In basket (${data?.items.filter((item) => item.in_basket).length || 0})`}
            secondary={!basketView}
            onPress={() => setBasketView(true)}
          />
        </View>
      </Row>
      {data &&
        data.items.length > 0 &&
        !data.items.some((item) => item.in_basket === basketView) && (
          <Card>
            <Txt bold>
              {basketView
                ? "Your basket is empty"
                : "Everything is in your basket"}
            </Txt>
            <Txt muted>
              {basketView
                ? "Tick an item in To buy to move it here."
                : "Uncheck an item in In basket to return it to To buy."}
            </Txt>
          </Card>
        )}
      {data?.items.length === 0 && (
        <Notice text="Your list is empty. Add your own items below, or create a meal plan for an ingredient list." />
      )}
      {data?.items
        .filter((item) => item.in_basket === basketView)
        .map((item) => (
          <Card key={item.id}>
            <Pressable
              accessibilityRole="checkbox"
              accessibilityLabel={`${item.name}, ${item.quantity || `${fmt(item.grams)} g`}`}
              accessibilityState={{
                checked: item.in_basket,
                disabled: action.busy,
              }}
              disabled={action.busy}
              style={{ minHeight: 52, justifyContent: "center" }}
              onPress={() =>
                void action.run(async () => {
                  const previous = data;
                  resource.setData({
                    ...data,
                    items: data.items.map((value) =>
                      value.id === item.id
                        ? { ...value, in_basket: !item.in_basket }
                        : value,
                    ),
                  });
                  try {
                    resource.setData(
                      await api<Shopping>(
                        `shoppingList/items/${encodeURIComponent(item.id)}`,
                        {
                          method: "PATCH",
                          body: {
                            in_basket: !item.in_basket,
                            plan_id: data.plan_id,
                          },
                        },
                      ),
                    );
                  } catch (error) {
                    resource.setData(previous);
                    throw error;
                  }
                })
              }
            >
              <Row>
                <Icon
                  name={item.in_basket ? "checkbox" : "square-outline"}
                  color={item.in_basket ? c.lime : c.muted}
                />
                <View style={{ flex: 1 }}>
                  <Txt
                    bold
                    style={{
                      textDecorationLine: item.in_basket
                        ? "line-through"
                        : "none",
                      opacity: item.in_basket ? 0.6 : 1,
                    }}
                  >
                    {item.name}
                  </Txt>
                  <Txt muted size={12}>
                    {item.source === "custom"
                      ? item.quantity
                      : `${fmt(item.grams)} g · ${item.measurement_state}`}
                  </Txt>
                </View>
              </Row>
            </Pressable>
            {item.source === "custom" && (
              <Button
                title="Remove item"
                secondary
                disabled={action.busy}
                onPress={() =>
                  confirm(
                    "Remove item?",
                    item.name,
                    () =>
                      void action.run(async () => {
                        resource.setData(
                          await api<Shopping>(
                            `shoppingList/items/${encodeURIComponent(item.id)}`,
                            { method: "DELETE" },
                          ),
                        );
                      }),
                  )
                }
              />
            )}
          </Card>
        ))}
      <Card>
        <Heading title="Add your own item" />
        <Input
          label="Ingredient or item"
          maxLength={120}
          value={name}
          onChangeText={setName}
        />
        <Input
          label="Amount (optional)"
          maxLength={60}
          placeholder="e.g. 2 packs"
          value={quantity}
          onChangeText={setQuantity}
        />
        <Button
          title="Add to list"
          loading={action.busy}
          disabled={!name.trim()}
          onPress={() =>
            void action.run(async () => {
              resource.setData(
                await api<Shopping>("shoppingList/items", {
                  method: "POST",
                  body: { name, quantity },
                }),
              );
              setName("");
              setQuantity("");
              setBasketView(false);
            })
          }
        />
      </Card>
    </Screen>
  );
}
export function MoreScreen() {
  const generation = usePlanGeneration();
  const coaching = useResource<CoachingProfile>('trainingCoach/profile');
  const nav = useNav(),
    session = useSession(),
    prefs = useResource<Preferences>("nutritionPreferences"),
    action = useAction();
  const [experimentalCoachingAvailable, setExperimentalCoachingAvailable] = useState(false);
  useEffect(() => {
    let active = true;
    setExperimentalCoachingAvailable(false);
    if (session.member) void coachingApi<{ enabled: boolean }>("access")
      .then(value => { if (active) setExperimentalCoachingAvailable(value.enabled); })
      .catch(() => { if (active) setExperimentalCoachingAvailable(false); });
    return () => { active = false; };
  }, [session.member?.id]);
  if (generation.active) return <Screen>
    <ProfessorProgress stage={generation.stage} goal={coaching.data?.primary_goal} />
  </Screen>;
  return (
    <Screen
      title="Your PocketPT"
      subtitle={session.member?.username}
      onRefresh={prefs.refresh}
      refreshing={prefs.loading}
    >
      <Card>
        <Heading title="Profile & targets" />
        <Loader
          loading={prefs.loading && !prefs.data}
          error={prefs.error}
          retry={prefs.refresh}
        />
        {prefs.data && (
          <>
            <Txt bold size={23}>
              {prefs.data.mode === "macros"
                ? "Track my macros"
                : "Follow a meal plan"}
            </Txt>
            <Txt muted>
              {fmt(prefs.data.targets?.energy_kcal)} kcal ·{" "}
              {prefs.data.target_calculation.mode === "manual"
                ? "Your own targets"
                : "Calculated targets"}
            </Txt>
            {prefs.data.effective_from &&
              prefs.data.effective_from > today() && (
                <Notice
                  text={`Your new targets start ${prefs.data.effective_from}.`}
                />
              )}
          </>
        )}
        <Button
          title="Edit profile & nutrition"
          secondary
          icon="person-outline"
          onPress={() => nav.navigate("Setup", { editing: true })}
        />
      </Card>
      <Button
        title="Shopping list"
        secondary
        icon="basket-outline"
        onPress={() => nav.navigate("Shopping")}
      />
      <Button
        title="Weigh-in schedule"
        icon="calendar-outline"
        secondary
        onPress={() => nav.navigate("WeighInSettings")}
      />
      <Button title="Notifications" secondary icon="notifications-outline" onPress={() => nav.navigate('Notifications')} />
      <Button
        title="Suggested meal plan"
        secondary
        icon="restaurant-outline"
        onPress={() => nav.navigate("MealPlan", { date: today() })}
      />
      <Button
        title="Weekly check-in"
        secondary
        icon="chatbubble-ellipses-outline"
        onPress={() => nav.navigate("Checkin", {})}
      />
      {experimentalCoachingAvailable && <Button
        title="Hypertrophy coaching"
        secondary
        icon="barbell-outline"
        onPress={() => nav.navigate("HypertrophyCoach")}
      />}
      {!experimentalCoachingAvailable && <Card>
        <Heading title="Your training programme" />
        <Txt muted>
          Create a four-week block from your training goal and starting point. This replaces
          your active programme; earlier logs remain saved.
        </Txt>
        <Notice error text={action.error} />
        <Button
          title="Generate training plan"
          loading={action.busy}
          icon="barbell-outline"
          onPress={() =>
            confirm(
              "Create a training plan?",
              "AI will use your saved personal details to generate a new programme. This may take a minute. Your current programme will be replaced.",
              () =>
                void action.run(async () => {
                  await generation.run("generateTrainingPlan", {
                    body: {},
                    timeout: 140000,
                  });
                  nav.navigate("Main", { screen: "Train" });
                }),
            )
          }
        />
      </Card>}
      <Button
        title="About this test version"
        secondary
        icon="information-circle-outline"
        onPress={() => nav.navigate("About")}
      />
      <Button
        title="Log out"
        secondary
        destructive
        disabled={action.busy}
        onPress={() =>
          confirm(
            "Log out?",
            "Your food, training and progress stay saved in your account.",
            () => void action.run(session.logout),
          )
        }
      />
    </Screen>
  );
}
export function AboutScreen({ navigation }: ScreenProps<"About">) {
  return (
    <Screen title="PocketPT preview" onBack={navigation.goBack}>
      <Card>
        <Txt bold size={23}>
          Your plan. Your pace.
        </Txt>
        <Txt muted>
          Version {Constants.expoConfig?.version} · Android testing build
        </Txt>
        <Txt>
          Native food logging, training and progress tracking, connected to your
          PocketPT account.
        </Txt>
        <Txt muted size={12}>
          Internet access is required. Food nutrition should be checked against
          your label. Training volume only includes measured added load.
        </Txt>
      </Card>
      <Card>
        <Heading title="Scanning food" />
        <Txt muted>
          Tap the barcode icon to open the camera. Allow camera access on first
          use, then hold the barcode in view.
        </Txt>
        <Txt muted>
          After 10 seconds without a scan, choose Scan again or Enter barcode.
          If the camera is unavailable, barcode entry is available immediately.
        </Txt>
        <Txt muted>
          Check the product, portion and meal occasion before adding it. Food
          you add is ticked automatically. Generated ingredients stay unticked
          until you eat them.
        </Txt>
        <Txt muted>
          If a product is missing, you can save the values on your pack for next
          time. Camera pictures are not uploaded.
        </Txt>
      </Card>
      <Card>
        <Heading title="Food data" />
        <Txt muted>
          UK CoFID reference foods: public sector information under the Open
          Government Licence v3.0. Adapted for food search and portion tracking.
        </Txt>
        <Button
          title="Open Government Licence"
          secondary
          onPress={() =>
            void Linking.openURL(
              "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/",
            )
          }
        />
        <Txt muted>
          Branded foods: Open Food Facts contributors, Open Database Licence
          (ODbL). Labels you enter stay private to your account.
        </Txt>
        <Button
          title="Open Food Facts"
          secondary
          onPress={() =>
            void Linking.openURL("https://world.openfoodfacts.org/")
          }
        />
      </Card>
      <Txt muted size={12}>
        Connected to {API_URL}
      </Txt>
    </Screen>
  );
}
