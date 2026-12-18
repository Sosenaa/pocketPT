import { useEffect, useState } from "react";
import { api } from "../api";
import { useAction, useResource } from "../hooks";
import type { ScreenProps } from "../navigation";
import type { TrackingPreferences } from "../types";
import {
  Button,
  Card,
  Choice,
  Input,
  Loader,
  Notice,
  Screen,
  Txt,
  num,
} from "../ui";

export function WeighInSettings({
  navigation,
}: ScreenProps<"WeighInSettings">) {
  const resource = useResource<TrackingPreferences>("trackingPreferences"),
    action = useAction();
  const [frequency, setFrequency] = useState<"off" | "weekly" | "monthly">(
      "off",
    ),
    [weekday, setWeekday] = useState(0),
    [monthDay, setMonthDay] = useState("1");
  useEffect(() => {
    let active = true;
    void Promise.resolve().then(() => {
      if (active && resource.data) {
        setFrequency(resource.data.weigh_in.frequency);
        setWeekday(resource.data.weigh_in.weekday);
        setMonthDay(String(resource.data.weigh_in.month_day));
      }
    });
    return () => { active = false; };
  }, [resource.data]);
  return (
    <Screen
      title="Weigh-in schedule"
      onBack={navigation.goBack}
      footer={
        <>
          <Notice error text={action.error} />
          <Button
            title="Save schedule"
            loading={action.busy}
            disabled={resource.loading || !!resource.error}
            onPress={() =>
              void action.run(async () => {
                await api("trackingPreferences", {
                  method: "PUT",
                  body: {
                    weigh_in: { frequency, weekday, month_day: num(monthDay) },
                  },
                });
                navigation.goBack();
              })
            }
          />
        </>
      }
    >
      <Loader
        loading={resource.loading}
        error={resource.error}
        retry={resource.refresh}
      />
      <Txt muted>
        Home shows Log weight when your chosen weigh-in is due. It disappears
        after you record a measurement for that date or later.
      </Txt>
      <Card>
        {(
          [
            ["off", "No reminder"],
            ["weekly", "Once a week"],
            ["monthly", "Once a month"],
          ] as const
        ).map(([key, label]) => (
          <Choice
            key={key}
            title={label}
            selected={frequency === key}
            onPress={() => setFrequency(key)}
          />
        ))}
      </Card>
      {frequency === "weekly" && (
        <Card>
          <Txt bold>Which day?</Txt>
          {[
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday",
          ].map((day, index) => (
            <Choice
              key={day}
              title={day}
              selected={weekday === index}
              onPress={() => setWeekday(index)}
            />
          ))}
        </Card>
      )}
      {frequency === "monthly" && (
        <Card>
          <Input
            label="Day of month (1–31)"
            value={monthDay}
            keyboardType="number-pad"
            maxLength={2}
            onChangeText={setMonthDay}
          />
          <Txt muted size={12}>
            Shorter months use their last day.
          </Txt>
        </Card>
      )}
    </Screen>
  );
}
