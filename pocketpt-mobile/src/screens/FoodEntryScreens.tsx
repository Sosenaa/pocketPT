import { useRef, useState } from "react";
import { randomUUID } from "expo-crypto";
import { api } from "../api";
import { Macros } from "../components";
import { OccasionPicker, occasions } from "../foodOccasions";
import { useAction } from "../hooks";
import type { ScreenProps } from "../navigation";
import type { FoodDiary, FoodEntry, MealOccasion } from "../types";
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

export function editableFoodAmount(entry: FoodEntry): { amount: number; unit: 'g' | 'ml' | 'serving' } {
  if (entry.amount && entry.unit) return { amount: entry.amount, unit: entry.unit };
  const match = entry.quantity.match(/^\s*(\d+(?:[.,]\d+)?)\s*(kg|g|ml|l)\b/i);
  if (match && Number(match[1].replace(',', '.')) > 0) {
    const unit = match[2].toLowerCase();
    return {amount: Number(match[1].replace(',', '.')) * (unit === 'kg' || unit === 'l' ? 1000 : 1), unit: unit === 'ml' || unit === 'l' ? 'ml' : 'g'};
  }
  return {amount: 1, unit: 'serving'};
}

export function EditFoodScreen({ route, navigation }: ScreenProps<"EditFood">) {
  const request = useRef(randomUUID());
  const { date, entry } = route.params,
    base = editableFoodAmount(entry),
    [occasion, setOccasion] = useState<MealOccasion | null>(entry.occasion),
    [amount, setAmount] = useState(String(base.amount)),
    action = useAction();
  const scale = num(amount) / base.amount,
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
                if (!amount.trim() || !Number.isFinite(scale) || scale <= 0)
                  throw new Error("Enter a positive food amount.");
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
                      amount: num(amount),
                      unit: base.unit,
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
          label={base.unit === 'g' ? 'Amount (g)' : base.unit === 'ml' ? 'Amount (ml)' : 'Number of portions'}
          keyboardType="decimal-pad"
          value={amount}
          maxLength={8}
          onChangeText={(value) => {
            setAmount(value);
            request.current = randomUUID();
          }}
          editable={!action.busy}
        />
        <Txt muted size={12}>
          {base.unit === 'serving' ? 'One portion is the amount originally logged. Nutrition updates as you change the number of portions.' : 'Nutrition updates as you change the amount.'}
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
