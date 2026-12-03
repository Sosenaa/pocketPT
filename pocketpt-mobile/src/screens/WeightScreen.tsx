import { useState } from "react";
import { api } from "../api";
import { useAction, useSelectedDate } from "../hooks";
import type { ScreenProps } from "../navigation";
import {
  Button,
  Card,
  DateSelector,
  Input,
  Notice,
  Screen,
  Txt,
  num,
} from "../ui";

export function WeightScreen({ navigation }: ScreenProps<"LogWeight">) {
  const [date, setDate] = useSelectedDate(),
    [weight, setWeight] = useState(""),
    action = useAction();
  return (
    <Screen
      title="Log your weight"
      subtitle="One measurement at a time."
      onBack={navigation.goBack}
      footer={
        <>
          <Notice error text={action.error} />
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
                  body: { date, weight_kg: num(weight) },
                });
                navigation.goBack();
              })
            }
          />
        </>
      }
    >
      <Card>
        <DateSelector
          value={date}
          maxToday
          disabled={action.busy}
          onChange={setDate}
        />
        <Input
          label="Weight (kg)"
          autoFocus
          keyboardType="decimal-pad"
          maxLength={8}
          value={weight}
          onChangeText={setWeight}
          editable={!action.busy}
        />
        <Txt muted size={12}>
          Saving a second measurement for the same date updates that day’s
          weigh-in.
        </Txt>
      </Card>
      <Notice text="Your trend is based on recorded weigh-ins. Nutrition targets stay saved until you review them." />
    </Screen>
  );
}
