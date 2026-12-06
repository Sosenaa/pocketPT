import { useRef, useState } from "react";
import { randomUUID } from "expo-crypto";
import { api } from "../api";
import { Macros } from "../components";
import { OccasionPicker, occasions } from "../foodOccasions";
import { useAction } from "../hooks";
import type { ScreenProps } from "../navigation";
import type { FoodDiary, MealOccasion } from "../types";
import {
  Button,
  Card,
  Input,
  Notice,
  Screen,
  Txt,
  dayLabel,
  num,
  today,
  confirm,
} from "../ui";

export function AddFoodScreen({ route, navigation }: ScreenProps<"AddFood">) {
  const { date, occasion, replacement } = route.params;
  return (
    <Screen
      title={
        replacement ? 'Replace food' : occasion
          ? `Add to ${occasions.find(([key]) => key === occasion)![1].toLowerCase()}`
          : "Add food"
      }
      subtitle={dayLabel(date)}
      onBack={navigation.goBack}
    >
      {replacement && <Notice text={`Choose a replacement for ${replacement.name}. The original stays until you save the new food.`} />}
      {date > today() && !replacement ? (
        <Notice text="You can view tomorrow’s suggested meals. Log food as eaten on the day itself." />
      ) : (
        <>
          <Button
            title="Scan a barcode"
            icon="scan-outline"
            onPress={() => navigation.navigate("Scan", { date, occasion, replacement })}
          />
          <Button
            title="Search foods"
            icon="search-outline"
            secondary
            onPress={() => navigation.navigate("Search", { date, occasion, replacement })}
          />
          <Button
            title="Enter manually"
            icon="create-outline"
            secondary
            onPress={() =>
              navigation.navigate("ManualFood", { date, occasion, replacement })
            }
          />
          <Txt muted>
            Check your portion and meal occasion before adding food.
          </Txt>
        </>
      )}
    </Screen>
  );
}

export function EditFoodScreen({ route, navigation }: ScreenProps<"EditFood">) {
  const request = useRef(randomUUID());
  const { date, entry } = route.params,
    [occasion, setOccasion] = useState<MealOccasion | null>(entry.occasion),
    [multiplier, setMultiplier] = useState("1"),
    action = useAction();
  const scale = num(multiplier),
    preview =
      Number.isFinite(scale) && scale > 0
        ? (Object.fromEntries(
            Object.entries(entry.totals).map(([key, value]) => [
              key,
              value * scale,
            ]),
          ) as typeof entry.totals)
        : null;
  return (
    <Screen
      title="Edit food"
      subtitle={dayLabel(date)}
      onBack={navigation.goBack}
      footer={
        <>
          <Notice error text={action.error} />
          <Button
            title="Save changes"
            loading={action.busy}
            onPress={() =>
              void action.run(async () => {
                if (!occasion) throw new Error("Choose a meal occasion.");
                if (!multiplier.trim() || !Number.isFinite(scale) || scale <= 0)
                  throw new Error("Enter a positive portion multiplier.");
                await api<FoodDiary>(
                  entry.reference
                    ? "foodDiary/ingredients"
                    : `foodDiary/entries/${entry.id}`,
                  {
                    method: "PUT",
                    body: {
                      ...(entry.reference
                        ? { date, reference: entry.reference }
                        : {}),
                      occasion,
                      portion_multiplier: scale,
                      request_id: request.current,
                      expected_revision: entry.revision || 0,
                    },
                  },
                );
                navigation.goBack();
              })
            }
          />
          <Button
            title="Remove food"
            secondary
            disabled={action.busy}
            onPress={() =>
              confirm(
                "Remove food?",
                `Remove ${entry.name} from this day?`,
                () =>
                  void action.run(async () => {
                    if (entry.reference)
                      await api("foodDiary/ingredients", {
                        method: "PUT",
                        body: {
                          date,
                          reference: entry.reference,
                          expected_revision: entry.revision || 0,
                          remove: true,
                          request_id: randomUUID(),
                        },
                      });
                    else
                      await api(`foodDiary/entries/${entry.id}`, {
                        method: "DELETE",
                      });
                    navigation.goBack();
                  }),
              )
            }
          />
        </>
      }
    >
      <Card>
        <Txt bold size={21}>
          {entry.name}
        </Txt>
        <Txt muted>{entry.quantity || "Logged portion"}</Txt>
        <Input
          label="Multiply this portion by"
          keyboardType="decimal-pad"
          value={multiplier}
          maxLength={8}
          onChangeText={(value) => {
            setMultiplier(value);
            request.current = randomUUID();
          }}
          editable={!action.busy}
        />
        <Txt muted size={12}>
          Use 0.5 for half, 1 for the same amount, or 2 for double. This scales
          the nutrition already saved with this entry.
        </Txt>
        {preview && <Macros totals={preview} />}
      </Card>
      <OccasionPicker
        value={occasion}
        onChange={(value) => {
          setOccasion(value);
          request.current = randomUUID();
        }}
        disabled={action.busy}
      />
    </Screen>
  );
}
