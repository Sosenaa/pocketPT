import { Pressable, View } from "react-native";
import Svg, { Circle, Polyline } from "react-native-svg";
import type { FoodDiary, Nutrition } from "./types";
import { Card, Icon, Row, Txt, c, fmt } from "./ui";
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
export function NutritionCard({
  diary,
  compact = false,
  onScan,
  borderless = false,
}: {
  diary: FoodDiary;
  compact?: boolean;
  onScan?: () => void;
  borderless?: boolean;
}) {
  const fraction = diary.targets
    ? diary.totals.energy_kcal / diary.targets.energy_kcal
    : 0;
  const size = compact ? 90 : 112,
    stroke = compact ? 8 : 10,
    centre = size / 2,
    radius = centre - stroke,
    circumference = 2 * Math.PI * radius;
  return (
    <Card style={{ ...(compact ? { padding: 12, gap: 8 } : {}), ...(borderless ? { borderWidth: 0, backgroundColor: 'transparent', paddingHorizontal: 0 } : {}) }}>
      {(!compact || onScan) && (
        <Row>
          <View style={{ flex: 1 }}>
            <Txt size={compact ? 18 : 20} bold>
              Today’s nutrition
            </Txt>
          </View>
          {onScan && (
            <Pressable
              accessibilityRole="button"
              accessibilityLabel="Scan food barcode"
              onPress={onScan}
              style={({ pressed }) => ({
                minWidth: 48,
                minHeight: 48,
                borderRadius: 13,
                backgroundColor: c.lime,
                alignItems: "center",
                justifyContent: "center",
                opacity: pressed ? 0.65 : 1,
              })}
            >
              <Icon name="barcode-outline" color={c.bg} size={26} />
            </Pressable>
          )}
        </Row>
      )}
      <Row>
        <View
          style={{
            width: size,
            height: size,
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          <Svg width={size} height={size} style={{ position: "absolute" }}>
            <Circle
              cx={centre}
              cy={centre}
              r={radius}
              stroke={c.line}
              strokeWidth={stroke}
              fill="none"
            />
            {fraction > 0 && (
              <Circle
                cx={centre}
                cy={centre}
                r={radius}
                stroke={c.lime}
                strokeWidth={stroke}
                fill="none"
                strokeDasharray={`${Math.min(1, fraction) * circumference} ${circumference}`}
                strokeLinecap="round"
                rotation={-90}
                origin={`${centre},${centre}`}
              />
            )}
          </Svg>
          <Txt bold size={compact ? 23 : 28}>
            {diary.targets ? `${fmt(fraction * 100)}%` : "—"}
          </Txt>
          <Txt muted size={10}>
            of calorie target
          </Txt>
        </View>
        <View style={{ flex: 1, gap: compact ? 5 : 10 }}>
          <View>
            <Txt bold size={compact ? 17 : 18}>
              {fmt(diary.totals.energy_kcal)}{" "}
              <Txt muted size={12}>
                / {fmt(diary.targets?.energy_kcal)} kcal
              </Txt>
            </Txt>
            <Txt size={12} style={{ color: c.muted }}>
              {diary.remaining
                ? `${fmt(Math.abs(diary.remaining.energy_kcal))} kcal ${diary.remaining.energy_kcal < 0 ? "over target" : "remaining"}`
                : "Set your targets in More"}
            </Txt>
          </View>
          {nutrients.slice(1).map(([key, label]) => (
            <View key={key} style={{ gap: 4 }}>
              <Row>
                <View style={{ flex: 1 }}>
                  <Txt size={12}>{label}</Txt>
                </View>
                <Txt muted size={10}>
                  {fmt(diary.totals[key])} / {fmt(diary.targets?.[key])} g
                </Txt>
              </Row>
              <Bar
                fraction={
                  diary.targets ? diary.totals[key] / diary.targets[key] : 0
                }
              />
            </View>
          ))}
        </View>
      </Row>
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
