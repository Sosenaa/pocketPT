import { useCallback, useEffect, useRef, useState } from "react";
import { AppState, Linking, Pressable, View } from "react-native";
import { CameraView, useCameraPermissions } from "expo-camera";
import { useIsFocused } from "@react-navigation/native";
import { randomUUID } from "expo-crypto";
import { api } from "../api";
import { useAction, useResource } from "../hooks";
import type { ScreenProps } from "../navigation";
import type {
  FoodSearchResults,
  FoodSearchSource,
  Nutrition,
  SearchedFood,
  MealOccasion,
} from "../types";
import { OccasionPicker } from "../foodOccasions";
import { nutrients, Macros } from "../components";
import {
  Button,
  Card,
  Input,
  Loader,
  Notice,
  Row,
  Screen,
  Txt,
  c,
  dayLabel,
  fmt,
  num,
  today,
} from "../ui";

export function SearchScreen({ route, navigation }: ScreenProps<"Search">) {
  const [query, setQuery] = useState(""),
    [source, setSource] = useState<FoodSearchSource>("cofid"),
    [page, setPage] = useState(1),
    [result, setResult] = useState<FoodSearchResults | null>(null),
    [busy, setBusy] = useState(false),
    [error, setError] = useState(""),
    [retry, setRetry] = useState(0);
  useEffect(() => {
    const controller = new AbortController();
    const timer = setTimeout(() => {
      if (query.trim().length < 3) return;
      void api<FoodSearchResults>(
        `foodSearch?source=${source}&query=${encodeURIComponent(query.trim())}&page=${page}`,
        { signal: controller.signal },
      )
        .then((data) => {
          if (!controller.signal.aborted) setResult(data);
        })
        .catch((err) => {
          if (!controller.signal.aborted) setError(err.message);
        })
        .finally(() => {
          if (!controller.signal.aborted) setBusy(false);
        });
    }, 600);
    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [query, source, page, retry]);
  function prepareSearch() {
    setResult(null);
    setError("");
    setBusy(query.trim().length >= 3);
  }
  return (
    <Screen
      title="Find your food"
      subtitle={`Adding to ${dayLabel(route.params.date)}`}
      onBack={navigation.goBack}
    >
      <Input
        label="Food, brand or supermarket"
        placeholder="e.g. chicken breast, cooked"
        value={query}
        autoFocus
        autoCorrect={false}
        returnKeyType="search"
        maxLength={120}
        onChangeText={(text) => {
          setQuery(text);
          setPage(1);
          setResult(null);
          setError("");
          setBusy(text.trim().length >= 3);
        }}
      />
      <Row>
        {(
          [
            ["cofid", "Everyday foods"],
            ["open_food_facts", "UK brands"],
          ] as const
        ).map(([key, title]) => (
          <View key={key} style={{ flex: 1 }}>
            <Button
              title={title}
              secondary={source !== key}
              onPress={() => {
                setSource(key);
                setPage(1);
                prepareSearch();
              }}
            />
          </View>
        ))}
      </Row>
      <Txt muted size={13}>
        {source === "cofid"
          ? "Choose raw or cooked to match how you weighed it."
          : "Search UK-listed packs. Include the brand for a closer match."}
      </Txt>
      <Loader
        loading={busy}
        error={error}
        retry={() => { prepareSearch(); setRetry((v) => v + 1); }}
      />
      {query.trim().length < 3 && (
        <Notice text="Type at least 3 characters. Results appear as you type." />
      )}
      {result?.foods.length === 0 && (
        <Notice text="No matches. Try a shorter name, switch sources or enter the label yourself." />
      )}
      {result?.foods.map((food) => (
        <Pressable
          accessibilityRole="button"
          key={food.id}
          onPress={() =>
            navigation.navigate("FoodDetail", {
              date: route.params.date,
              foodId: food.id,
              source,
              occasion: route.params.occasion,
              replacement: route.params.replacement,
            })
          }
        >
          <Card>
            <Txt bold>{food.name}</Txt>
            <Txt muted size={12}>
              {[food.brand, food.quantity].filter(Boolean).join(" · ") || ""}
            </Txt>
            <Txt size={12} style={{ color: c.lime }}>
              View nutrition →
            </Txt>
          </Card>
        </Pressable>
      ))}
      {result && result.total_pages > 1 && (
        <Row>
          <View style={{ flex: 1 }}>
            <Button
              title="Previous"
              secondary
              disabled={page === 1}
              onPress={() => { prepareSearch(); setPage((p) => p - 1); }}
            />
          </View>
          <Txt muted>
            {page} / {result.total_pages}
          </Txt>
          <View style={{ flex: 1 }}>
            <Button
              title="Next"
              secondary
              disabled={page >= result.total_pages}
              onPress={() => { prepareSearch(); setPage((p) => p + 1); }}
            />
          </View>
        </Row>
      )}
      <Button
        title="Enter food manually"
        secondary
        onPress={() =>
          navigation.navigate("ManualFood", {
            date: route.params.date,
            occasion: route.params.occasion,
            replacement: route.params.replacement,
          })
        }
      />
    </Screen>
  );
}
export function validBarcode(code: string) {
  if (!/^(\d{8}|\d{12}|\d{13}|\d{14})$/.test(code)) return false;
  const sum = code
    .slice(0, -1)
    .split("")
    .reverse()
    .reduce((s, d, i) => s + Number(d) * (i % 2 === 0 ? 3 : 1), 0);
  return (sum + Number(code.at(-1))) % 10 === 0;
}
export function ScanScreen({ route, navigation }: ScreenProps<"Scan">) {
  const [permission, requestPermission] = useCameraPermissions();
  const focused = useIsFocused();
  const [active, setActive] = useState(AppState.currentState === "active");
  const [mode, setMode] = useState<"camera" | "fallback" | "manual">("camera");
  const [ready, setReady] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const [torch, setTorch] = useState(false);
  const [code, setCode] = useState("");
  const [error, setError] = useState("");
  const [lockedState, setLockedState] = useState(false);
  const requested = useRef(false),
    locked = useRef(false),
    mounted = useRef(true);
  const available = useRef(focused && active);
  const cameraLive =
    mode === "camera" &&
    !!permission?.granted &&
    focused &&
    active &&
    !lockedState;
  useEffect(() => { available.current = focused && active; }, [focused, active]);

  useEffect(() => {
    mounted.current = true;
    const sub = AppState.addEventListener("change", (state) =>
      setActive(state === "active"),
    );
    return () => {
      mounted.current = false;
      sub.remove();
    };
  }, []);
  const startCamera = useCallback(async () => {
    setReady(false);
    setTorch(false);
    setError("");
    try {
      const result = permission?.granted
        ? permission
        : await requestPermission();
      if (!mounted.current || !available.current) return;
      if (result.granted) {
        setMode("camera");
        setAttempt((v) => v + 1);
      } else {
        setMode("manual");
        setError(
          "Camera access was declined. You can enter the barcode instead.",
        );
      }
    } catch {
      if (mounted.current && available.current) {
        setMode("manual");
        setError("The camera could not open. Enter the barcode instead.");
      }
    }
  }, [permission, requestPermission]);
  useEffect(() => {
    if (!permission || !focused || !active || requested.current) return;
    let current = true;
    void Promise.resolve().then(() => { if (current) { requested.current = true; void startCamera(); } });
    return () => { current = false; };
  }, [permission, focused, active, startCamera]);
  useEffect(() => {
    if (!focused || !active) {
      let current = true;
      void Promise.resolve().then(() => { if (current) { setReady(false); setTorch(false); } });
      return () => { current = false; };
    }
  }, [focused, active]);
  useEffect(() => {
    if (!ready || !cameraLive) return;
    const timer = setTimeout(() => {
      setReady(false);
      setTorch(false);
      setMode("fallback");
    }, 10000);
    return () => clearTimeout(timer);
  }, [ready, cameraLive, attempt]);
  function select(raw: string, camera = false) {
    if (!available.current || (camera && !cameraLive) || locked.current)
      return;
    const value = raw.trim();
    if (!validBarcode(value)) {
      setError("Check the barcode digits and try again.");
      return;
    }
    locked.current = true;
    setLockedState(true);
    setReady(false);
    setMode("fallback");
    navigation.replace("FoodDetail", {
      date: route.params.date,
      barcode: value,
      occasion: route.params.occasion,
      replacement: route.params.replacement,
    });
  }
  return (
    <Screen
      title={mode === "camera" ? undefined : "Scan your food"}
      onBack={navigation.goBack}
    >
      {mode === "camera" ? (
        <>
          {cameraLive ? (
            <View
              style={{
                height: 420,
                borderRadius: 18,
                overflow: "hidden",
                borderWidth: 1,
                borderColor: c.lime,
              }}
            >
              <CameraView
                key={attempt}
                testID="barcode-camera"
                style={{ flex: 1 }}
                facing="back"
                enableTorch={torch}
                barcodeScannerSettings={{
                  barcodeTypes: ["ean13", "ean8", "upc_a", "upc_e", "itf14"],
                }}
                onCameraReady={() => {
                  if (cameraLive) setReady(true);
                }}
                onBarcodeScanned={({ data }) => {
                  if (validBarcode(data)) select(data, true);
                }}
                onMountError={() => {
                  setReady(false);
                  setMode("manual");
                  setError("Camera unavailable. Enter the barcode instead.");
                }}
              />
            </View>
          ) : (
            <Loader loading error="" retry={() => {}} />
          )}
          <Txt muted>Hold the barcode inside the camera view.</Txt>
          {cameraLive && (
            <Button
              title={torch ? "Torch off" : "Torch on"}
              secondary
              icon="flashlight-outline"
              onPress={() => setTorch((v) => !v)}
            />
          )}
        </>
      ) : (
        <>
          <Txt muted>
            {mode === "fallback"
              ? "No barcode found yet. Try scanning again or enter the digits on the pack."
              : "Enter the digits printed below the barcode on your pack."}
          </Txt>
          <Notice error text={error} />
          <Button
            title="Scan again"
            icon="camera-outline"
            onPress={() => void startCamera()}
          />
          {mode === "fallback" && (
            <Button
              title="Enter barcode"
              secondary
              onPress={() => setMode("manual")}
            />
          )}
          {mode === "manual" && (
            <>
              {permission && !permission.granted && !permission.canAskAgain && (
                <Button
                  title="Open app settings"
                  secondary
                  onPress={() => void Linking.openSettings()}
                />
              )}
              <Input
                label="Barcode digits"
                keyboardType="number-pad"
                value={code}
                maxLength={14}
                onChangeText={setCode}
              />
              <Button
                title="Find product"
                disabled={!code.trim()}
                onPress={() => select(code)}
              />
            </>
          )}
        </>
      )}
    </Screen>
  );
}
const blank = () =>
  Object.fromEntries(nutrients.map(([key]) => [key, ""])) as Record<
    keyof Nutrition,
    string
  >;
function numeric(values: Record<keyof Nutrition, string>) {
  if (
    Object.values(values).some(
      (value) =>
        !value.trim() || !Number.isFinite(num(value)) || num(value) < 0,
    )
  )
    throw new Error(
      "Enter calories and all three macros, using 0 where the label says zero.",
    );
  return Object.fromEntries(
    nutrients.map(([key]) => [key, num(values[key])]),
  ) as Nutrition;
}
export function FoodDetailScreen({
  route,
  navigation,
}: ScreenProps<"FoodDetail">) {
  const { date, barcode, foodId, source } = route.params;
  const [occasion, setOccasion] = useState<MealOccasion | undefined>(
    route.params.occasion,
  );
  const resource = useResource<SearchedFood>(
      barcode
        ? `foodBarcode/${barcode}`
        : `foodSearch/${encodeURIComponent(foodId!)}?source=${source}`,
    ),
    action = useAction();
  const [amount, setAmount] = useState("100"),
    [servings, setServings] = useState(false),
    [editing, setEditing] = useState(false),
    [name, setName] = useState(""),
    [brand, setBrand] = useState(""),
    [unit, setUnit] = useState<"g" | "ml">("g"),
    [values, setValues] = useState(blank),
    [serving, setServing] = useState("");
  const request = useRef(randomUUID()),
    food = resource.data;
  const multiplier =
    (num(amount) * (servings ? food?.serving?.amount || 0 : 1)) / 100;
  function editLabel() {
    if (food) {
      setName(food.name);
      setBrand(food.brand);
      setUnit(food.basis.unit || "g");
      setValues(
        Object.fromEntries(
          nutrients.map(([key]) => [
            key,
            food.nutrition[key] == null ? "" : String(food.nutrition[key]),
          ]),
        ) as typeof values,
      );
      setServing(food.serving ? String(food.serving.amount) : "");
    }
    setEditing(true);
  }
  const labelForm = Boolean(
    barcode && (editing || (!food && !resource.loading)),
  );
  return (
    <Screen
      title={labelForm ? "Save your label" : "Check your food"}
      subtitle={dayLabel(date)}
      onBack={navigation.goBack}
      footer={
        !labelForm && food?.can_log ? (
          <>
            <Notice error text={action.error} />
            <Button
              title={route.params.replacement ? 'Save replacement' : "Add to diary"}
              loading={action.busy}
              disabled={date > today() && !route.params.replacement}
              onPress={() =>
                void action.run(async () => {
                  if (!occasion)
                    throw new Error(
                      "Choose Breakfast, Lunch, Dinner or Snacks.",
                    );
                  if (
                    !amount.trim() ||
                    !Number.isFinite(num(amount)) ||
                    num(amount) <= 0
                  )
                    throw new Error("Enter the amount you ate.");
                  await api(route.params.replacement ? 'foodDiary/ingredients/replace' : "foodDiary/food", {
                    method: "POST",
                    body: {
                      date,
                      occasion,
                      amount: num(amount),
                      unit: servings ? "serving" : food.basis.unit,
                      selection_token: food.selection_token,
                      request_id: request.current,
                      ...(route.params.replacement ? { replacement: route.params.replacement } : {}),
                    },
                  });
                  navigation.popTo("Main", {
                    screen: "Food",
                    params: { date },
                  });
                })
              }
            />
          </>
        ) : undefined
      }
    >
      <Loader
        loading={resource.loading && !food}
        error={resource.error}
        retry={resource.refresh}
      />
      {route.params.replacement && <Notice text={`Replacing ${route.params.replacement.name}. ${date > today() ? 'This stays planned and unticked until the day itself.' : 'Saving replaces the original and marks this food as eaten.'}`} />}
      <Notice error text={action.error} />
      {labelForm ? (
        <>
          <Notice text="Save the values printed per 100 g or 100 ml. This label is private to your account and will be recognised next time." />
          <Input
            label="Food name"
            value={name}
            maxLength={120}
            onChangeText={setName}
          />
          <Input
            label="Brand (optional)"
            value={brand}
            maxLength={120}
            onChangeText={setBrand}
          />
          <Row>
            {(["g", "ml"] as const).map((value) => (
              <View key={value} style={{ flex: 1 }}>
                <Button
                  title={`Per 100 ${value}`}
                  secondary={unit !== value}
                  onPress={() => setUnit(value)}
                />
              </View>
            ))}
          </Row>
          {nutrients.map(([key, label, suffix]) => (
            <Input
              key={key}
              label={`${label} (${suffix}) per 100 ${unit}`}
              keyboardType="decimal-pad"
              value={values[key]}
              onChangeText={(value) =>
                setValues((previous) => ({ ...previous, [key]: value }))
              }
              maxLength={10}
            />
          ))}
          <Input
            label={`Serving size in ${unit} (optional)`}
            keyboardType="decimal-pad"
            value={serving}
            maxLength={10}
            onChangeText={setServing}
          />
          <Button
            title="Save label"
            loading={action.busy}
            onPress={() =>
              void action.run(async () => {
                const nutrition = numeric(values);
                if (
                  serving.trim() &&
                  (!Number.isFinite(num(serving)) || num(serving) <= 0)
                )
                  throw new Error(
                    "Enter a positive serving size, or leave it blank.",
                  );
                const saved = await api<SearchedFood>(
                  `foodBarcode/${barcode}`,
                  {
                    method: "PUT",
                    body: {
                      name,
                      brand,
                      unit,
                      nutrition,
                      serving_amount: serving.trim() ? num(serving) : null,
                    },
                  },
                );
                resource.setData(saved);
                setEditing(false);
              })
            }
          />
          {food && (
            <Button
              title="Cancel changes"
              secondary
              onPress={() => setEditing(false)}
            />
          )}
        </>
      ) : (
        food && (
          <>
            <Card>
              <Txt bold size={24}>
                {food.name}
              </Txt>
              {!!food.brand && <Txt muted>{food.brand}</Txt>}
              <Txt muted size={12}>
                Per 100 {food.basis.unit || "(unit unknown)"} ·{" "}
                {food.source === "cofid" ? "Prepared as named" : "As sold"}
              </Txt>
              {nutrients.map(([key, label, suffix]) => (
                <Row key={key}>
                  <View style={{ flex: 1 }}>
                    <Txt muted>{label}</Txt>
                  </View>
                  <Txt bold>
                    {food.nutrition[key] == null
                      ? "Unknown"
                      : `${fmt(food.nutrition[key], 1)} ${suffix}`}
                  </Txt>
                </Row>
              ))}
            </Card>
            {food.notes?.map((note, i) => (
              <Notice key={i} text={note} />
            ))}
            {food.can_log ? (
              <>
                <OccasionPicker
                  value={occasion}
                  disabled={action.busy}
                  onChange={(value) => {
                    setOccasion(value);
                    request.current = randomUUID();
                  }}
                />
                <Card>
                  <Txt bold size={21}>
                    Your portion
                  </Txt>
                  <Input
                    label={
                      servings
                        ? "Number of servings"
                        : `Amount eaten (${food.basis.unit})`
                    }
                    keyboardType="decimal-pad"
                    maxLength={10}
                    value={amount}
                    onChangeText={(value) => {
                      setAmount(value);
                      request.current = randomUUID();
                    }}
                  />
                  {food.serving?.unit === food.basis.unit && (
                    <Row>
                      <View style={{ flex: 1 }}>
                        <Button
                          title={food.basis.unit!}
                          secondary={servings}
                          onPress={() => {
                            setServings(false);
                            setAmount("100");
                            request.current = randomUUID();
                          }}
                        />
                      </View>
                      <View style={{ flex: 1 }}>
                        <Button
                          title={`Serving (${food.serving.label})`}
                          secondary={!servings}
                          onPress={() => {
                            setServings(true);
                            setAmount("1");
                            request.current = randomUUID();
                          }}
                        />
                      </View>
                    </Row>
                  )}
                  {Number.isFinite(multiplier) && multiplier > 0 && (
                    <Macros
                      totals={
                        Object.fromEntries(
                          nutrients.map(([key]) => [
                            key,
                            food.nutrition[key]! * multiplier,
                          ]),
                        ) as Nutrition
                      }
                    />
                  )}
                </Card>
              </>
            ) : (
              <Notice text="Nutrition or units are missing. Enter the values from your pack to log this product." />
            )}
            {barcode && (
              <Button
                title={
                  food.source === "user_label"
                    ? "Edit my label"
                    : "Use values on my pack"
                }
                secondary
                onPress={editLabel}
              />
            )}
            {!barcode && !food.can_log && (
              <Button
                title="Enter manually"
                secondary
                onPress={() =>
                  navigation.navigate("ManualFood", { date, occasion, replacement: route.params.replacement })
                }
              />
            )}
            {food.source_url.startsWith("https://") && (
              <Button
                title="View data source"
                secondary
                onPress={() => void Linking.openURL(food.source_url)}
              />
            )}
          </>
        )
      )}
    </Screen>
  );
}
export function ManualFoodScreen({
  route,
  navigation,
}: ScreenProps<"ManualFood">) {
  const [occasion, setOccasion] = useState<MealOccasion | undefined>(
    route.params.occasion,
  );
  const [name, setName] = useState(""),
    [quantity, setQuantity] = useState(""),
    [values, setValues] = useState(blank),
    action = useAction(),
    request = useRef(randomUUID());
  function change() {
    request.current = randomUUID();
  }
  return (
    <Screen
      title="Quick add food"
      subtitle={dayLabel(route.params.date)}
      onBack={navigation.goBack}
      footer={
        <>
          <Notice error text={action.error} />
          <Button
            title={route.params.replacement ? 'Save replacement' : "Add to diary"}
            loading={action.busy}
            disabled={route.params.date > today() && !route.params.replacement}
            onPress={() =>
              void action.run(async () => {
                if (!occasion)
                  throw new Error("Choose Breakfast, Lunch, Dinner or Snacks.");
                const totals = numeric(values);
                if (!name.trim()) throw new Error("Give your food a name.");
                await api(route.params.replacement ? 'foodDiary/ingredients/replace' : "foodDiary/manual", {
                  method: "POST",
                  body: {
                    date: route.params.date,
                    occasion,
                    name,
                    quantity,
                    totals,
                    request_id: request.current,
                    ...(route.params.replacement ? { replacement: route.params.replacement } : {}),
                  },
                });
                navigation.popTo("Main", {
                  screen: "Food",
                  params: { date: route.params.date },
                });
              })
            }
          />
        </>
      }
    >
      <Notice text="Enter nutrition for the amount you ate. For a reusable pack label, use Scan food instead." />
      {route.params.replacement && <Notice text={`Replacing ${route.params.replacement.name}. ${route.params.date > today() ? 'This stays planned and unticked until the day itself.' : 'Saving replaces the original and marks this food as eaten.'}`} />}
      <OccasionPicker
        value={occasion}
        disabled={action.busy}
        onChange={(value) => {
          setOccasion(value);
          change();
        }}
      />
      <Input
        label="Food name"
        autoFocus
        value={name}
        maxLength={120}
        onChangeText={(value) => {
          setName(value);
          change();
        }}
      />
      <Input
        label="Amount description (optional)"
        placeholder="e.g. one sandwich"
        value={quantity}
        maxLength={60}
        onChangeText={(value) => {
          setQuantity(value);
          change();
        }}
      />
      {nutrients.map(([key, label, suffix]) => (
        <Input
          key={key}
          label={`${label} (${suffix}) for your portion`}
          keyboardType="decimal-pad"
          maxLength={10}
          value={values[key]}
          onChangeText={(value) => {
            setValues((previous) => ({ ...previous, [key]: value }));
            change();
          }}
        />
      ))}
      <Notice error text={action.error} />
    </Screen>
  );
}
