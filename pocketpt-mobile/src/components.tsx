import { View } from "react-native";
import Svg, { Circle, Polyline } from "react-native-svg";
import type { FoodDiary, Nutrition } from "./types";
import { Card, Row, Txt, c, fmt } from "./ui";
export const nutrients: [keyof Nutrition, string, string][] = [
  ["energy_kcal", "Calories", "kcal"],
  ["protein_g", "Protein", "g"],
  ["carbohydrates_g", "Carbs", "g"],
  ["fat_g", "Fat", "g"],
];
export const zero: Nutrition = {
  energy_kcal: 0,
  protein_g: 0,
  carbohydrates_g: 0,
  fat_g: 0,
};
export function Bar({ fraction }: { fraction: number }) {
  return (
    <View
      style={{
        height: 7,
        backgroundColor: c.line,
        borderRadius: 5,
        overflow: "hidden",
      }}
    >
      <View
        style={{
          height: 7,
          backgroundColor: c.lime,
          width: `${Math.max(0, Math.min(1, fraction)) * 100}%`,
        }}
      />
    </View>
  );
}
export function NutritionCard({ diary }: { diary: FoodDiary }) {
  const fraction = diary.targets
    ? diary.totals.energy_kcal / diary.targets.energy_kcal
    : 0;
  return (
    <Card>
      <Row>
        <View
          style={{
            width: 112,
            height: 112,
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          <Svg width={112} height={112} style={{ position: "absolute" }}>
            <Circle
              cx={56}
              cy={56}
              r={49}
              stroke={c.line}
              strokeWidth={9}
              fill="none"
            />
            <Circle
              cx={56}
              cy={56}
              r={49}
              stroke={c.lime}
              strokeWidth={9}
              fill="none"
              strokeDasharray={`${Math.min(1, fraction) * 308} 308`}
              strokeLinecap="round"
              rotation={-90}
              origin="56,56"
            />
          </Svg>
          <Txt bold size={25}>
            {fmt(diary.totals.energy_kcal)}
          </Txt>
          <Txt muted size={12}>
            kcal eaten
          </Txt>
        </View>
        <View style={{ flex: 1, gap: 9 }}>
          <Txt muted size={12}>
            Daily calorie target
          </Txt>
          <Txt bold size={24}>
            {fmt(diary.targets?.energy_kcal)}
          </Txt>
          <Txt muted size={12}>
            {diary.remaining
              ? `${fmt(Math.abs(diary.remaining.energy_kcal))} kcal ${diary.remaining.energy_kcal < 0 ? "over target" : "remaining"}`
              : "Set your targets in More"}
          </Txt>
        </View>
      </Row>
      {nutrients.slice(1).map(([key, label]) => (
        <View key={key} style={{ gap: 6 }}>
          <Row>
            <View style={{ flex: 1 }}>
              <Txt size={13}>{label}</Txt>
            </View>
            <Txt muted size={12}>
              {fmt(diary.totals[key], 1)} / {fmt(diary.targets?.[key])} g
            </Txt>
          </Row>
          <Bar
            fraction={
              diary.targets ? diary.totals[key] / diary.targets[key] : 0
            }
          />
        </View>
      ))}
    </Card>
  );
}
export function Macros({ totals }: { totals: Nutrition }) {
  return (
    <Txt muted size={12}>
      {fmt(totals.energy_kcal)} kcal · P {fmt(totals.protein_g, 1)} · C{" "}
      {fmt(totals.carbohydrates_g, 1)} · F {fmt(totals.fat_g, 1)} g
    </Txt>
  );
}
export function Trend({
  values,
}: {
  values: { date: string; value: number }[];
}) {
  if (values.length < 2)
    return (
      <Txt muted size={13}>
        Log at least two weigh-ins to see your trend.
      </Txt>
    );
  const min = Math.min(...values.map((v) => v.value)) - 0.3,
    range = Math.max(...values.map((v) => v.value)) + 0.3 - min;
  const start = new Date(values[0].date).valueOf(),
    duration = new Date(values[values.length - 1].date).valueOf() - start || 1;
  const points = values
    .map(
      (v) =>
        `${8 + ((new Date(v.date).valueOf() - start) / duration) * 284},${96 - ((v.value - min) / range) * 80}`,
    )
    .join(" ");
  return (
    <View
      accessibilityLabel={`Weight trend from ${values[0].value} to ${values[values.length - 1].value} kilograms`}
    >
      <Svg width="100%" height={112} viewBox="0 0 300 112">
        <Polyline points={points} stroke={c.lime} strokeWidth={3} fill="none" />
      </Svg>
      <Row>
        <View style={{ flex: 1 }}>
          <Txt muted size={12}>
            {values[0].date}
          </Txt>
        </View>
        <Txt muted size={12}>
          {values[values.length - 1].date}
        </Txt>
      </Row>
    </View>
  );
}
