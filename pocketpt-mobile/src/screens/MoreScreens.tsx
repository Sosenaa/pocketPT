import { useEffect, useState } from "react";
import { ReportIssue } from "../ReportIssue";
import { Linking, Pressable, View } from "react-native";
import Constants from "expo-constants";
import { api, ApiError, API_URL } from "../api";
import { coachingApi } from "../coachingApi";
import { useAction, useResource, useToday } from "../hooks";
import { usePlanGeneration } from '../planGeneration';
import { ProfessorProgress } from '../ProfessorProgress';
import { useNav, type ScreenProps } from "../navigation";
import { useSession } from "../session";
import type { CoachingProfile, Preferences, Shopping } from "../types";
import type { CoachingAccess } from "../coachingTypes";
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

export function ShoppingScreen({ navigation, route }: ScreenProps<"Shopping">) {
  const current=useToday();
  const selected=route?.params?.date;
  const through=route?.params?.through;
  const query=`?date=${encodeURIComponent(selected ?? current)}${through ? `&through=${encodeURIComponent(through)}` : ''}`;
  const resource = useResource<Shopping>(`shoppingList${query}`),
    action = useAction(),
    [basketView, setBasketView] = useState(false),
    [name, setName] = useState(""),
    [quantity, setQuantity] = useState("");
  const data = resource.data;
  const unavailable=Boolean(selected && data && !data.revision);
  const items=data?.items.filter(item=>!unavailable || item.source==='custom');
  return (
    <Screen
      title="Shopping list"
      subtitle={
        items
          ? `${items.filter((item) => item.in_basket).length} of ${items.length} in your basket`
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
      {unavailable && <Notice text="Shopping for the selected dates is unavailable on this server. Your own items are still available." />}
      {data?.date && data.through && <Txt muted>{data.date} to {data.through}</Txt>}
      <Row>
        <View style={{ flex: 1 }}>
          <Button
            title={`To buy (${items?.filter((item) => !item.in_basket).length || 0})`}
            secondary={basketView}
            onPress={() => setBasketView(false)}
          />
        </View>
        <View style={{ flex: 1 }}>
          <Button
            title={`In basket (${items?.filter((item) => item.in_basket).length || 0})`}
            secondary={!basketView}
            onPress={() => setBasketView(true)}
          />
        </View>
      </Row>
      {items &&
        items.length > 0 &&
        !items.some((item) => item.in_basket === basketView) && (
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
      {items?.length === 0 && !unavailable && (
        <Notice text="Your list is empty. Add your own items below, or create a meal plan for an ingredient list." />
      )}
      {data && items ? items.filter((item) => item.in_basket === basketView)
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
                        `shoppingList/items/${encodeURIComponent(item.id)}${query}`,
                        {
                          method: "PATCH",
                          body: {
                            in_basket: !item.in_basket,
                            plan_id: data.plan_id,
                            revision: data.revision,
                          },
                        },
                      ),
                    );
                  } catch (error) {
                    resource.setData(previous);
                    if(error instanceof ApiError && error.status===409)await resource.refresh();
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
                      : [item.quantity || `${fmt(item.grams)} g`,item.measurement_state].filter(Boolean).join(' · ')}
                  </Txt>
                  {item.needs_recheck && <Txt muted size={12}>Amount changed. Check your basket.</Txt>}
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
                            `shoppingList/items/${encodeURIComponent(item.id)}${query}`,
                            { method: "DELETE" },
                          ),
                        );
                      }),
                  )
                }
              />
            )}
          </Card>
        )) : null}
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
                await api<Shopping>(`shoppingList/items${query}`, {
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
  const memberId=session.member?.id;
  const [coachingAccess, setCoachingAccess] = useState<{status:'checking'|'ready'|'error'; value?:CoachingAccess; error?:string}>({status:'checking'});
  const [accessAttempt, setAccessAttempt] = useState(0);
  useEffect(() => {
    let active = true;
    void Promise.resolve().then(() => { if (active) setCoachingAccess({status:'checking'}); });
    if (memberId) void coachingApi<CoachingAccess>("access")
      .then(value => { if (active) setCoachingAccess({status:'ready',value}); })
      .catch(error => { if (active) setCoachingAccess({status:'error',error:error instanceof Error ? error.message : 'The coaching access check failed.'}); });
    return () => { active = false; };
  }, [memberId,accessAttempt]);
  const hypertrophyRequested = coachingAccess.value?.hypertrophy_required === true || coaching.data?.primary_goal === 'hypertrophy';
  const coachingAvailable = coachingAccess.status === 'ready' && coachingAccess.value?.allowed === true && coachingAccess.value.enabled === true;
  const mayUseLegacyTraining = coachingAccess.status === 'ready' && coachingAccess.value?.hypertrophy_required === false && Boolean(coaching.data) && coaching.data?.primary_goal !== 'hypertrophy';
  if (generation.active) return <Screen report={<ReportIssue screen="More" />}>
    <ProfessorProgress stage={generation.stage} goal={coaching.data?.primary_goal} />
  </Screen>;
  return (
    <Screen
      title="Your PocketPT"
      report={<ReportIssue screen="More" context={{
        errors: [!!prefs.error && "settings_load", coachingAccess.status === "error" && "coaching_access",
          !!action.error && "coaching_action"],
      }} />}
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
      {hypertrophyRequested && <Card>
        <Heading title="Hypertrophy coaching" />
        <Notice error={!coachingAvailable} text={coachingAvailable
          ? 'Available in the Train tab. Programme generation, review and acceptance remain separately controlled.'
          : coachingAccess.status === 'checking'
          ? 'Checking whether Stage 8.4 coaching is available for this account. No legacy programme will be generated.'
          : coachingAccess.status === 'error'
            ? `Could not verify coaching access: ${coachingAccess.error} No legacy programme will be generated.`
            : coachingAccess.value?.code === 'schema_missing'
              ? 'Coaching is authorised but its account setup is incomplete. Your existing training history is untouched; no legacy programme will be generated.'
              : coachingAccess.value?.code === 'temporarily_disabled' || coachingAccess.value?.code === 'paused'
                ? 'Hypertrophy coaching is temporarily unavailable. Your existing training history is untouched; no legacy programme will be generated.'
                : 'Hypertrophy coaching is not enabled for this account yet. Your existing training history is untouched; no legacy programme will be generated.'} />
        {!coachingAvailable && <Button title="Retry access check" secondary onPress={() => setAccessAttempt(value => value + 1)} />}
      </Card>}
      {mayUseLegacyTraining && <Card>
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
        title="About PocketPT"
        secondary
        icon="information-circle-outline"
        onPress={() => nav.navigate("About")}
      />
      <Button title="Account & privacy" secondary icon="person-outline" onPress={()=>nav.navigate('AccountPrivacy')} />
      <Button
        title="Log out"
        secondary
        destructive
        disabled={action.busy}
        onPress={() =>
          confirm(
            "Log out?",
            "Your food, training and progress stay saved in your account.",
            () => void action.run(async () => {
              try {
                await session.logout();
              } catch (error) {
                if (!(error instanceof ApiError) || error.status !== 0) throw error;
                confirm(
                  "Sign out on this device?",
                  "PocketPT couldn't confirm that the server ended this session. You can sign out here and use Sign out everywhere when you're back online.",
                  () => void action.run(session.clearLocalSession),
                );
              }
            }),
          )
        }
      />
    </Screen>
  );
}
export function AboutScreen({ navigation }: ScreenProps<"About">) {
  return (
    <Screen title="About PocketPT" onBack={navigation.goBack}>
      <Card>
        <Txt bold size={23}>
          Your plan. Your pace.
        </Txt>
        <Txt muted>
          Version {Constants.expoConfig?.version} · build {Constants.expoConfig?.android?.versionCode}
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
