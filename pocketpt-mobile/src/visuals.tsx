import type { ReactNode } from "react";
import trainingPhoto from '../assets/visuals/training-hero.png';
import equipmentPhoto from '../assets/visuals/gym-equipment.png';
import oatsPhoto from '../assets/visuals/food-oats.png';
import chickenPhoto from '../assets/visuals/food-chicken.png';
import salmonPhoto from '../assets/visuals/food-salmon.png';
import yogurtPhoto from '../assets/visuals/food-yogurt.png';
import {
  Image,
  Pressable,
  StyleSheet,
  View,
  type ImageSourcePropType,
} from "react-native";
import {
  Card,
  Icon,
  Row,
  Txt,
  c,
  dayLabel,
  moveDay,
  today,
  type IconName,
} from "./ui";

export const photos = {
  training: trainingPhoto,
  equipment: equipmentPhoto,
  oats: oatsPhoto,
  chicken: chickenPhoto,
  salmon: salmonPhoto,
  yogurt: yogurtPhoto,
};
export function foodPhoto(name: string): ImageSourcePropType | undefined {
  if (/\b(oats?|porridge)\b/i.test(name)) return photos.oats;
  if (/\bsalmon\b/i.test(name)) return photos.salmon;
  if (/\bchicken\b/i.test(name)) return photos.chicken;
  if (/\b(yog[uh]urt|yoghurt)\b/i.test(name)) return photos.yogurt;
  return undefined;
}
export function Thumbnail({
  source,
  icon = "restaurant-outline",
  size = 64,
}: {
  source?: ImageSourcePropType;
  icon?: IconName;
  size?: number;
}) {
  return source ? (
    <Image
      accessible={false}
      source={source}
      resizeMethod="resize"
      style={{ width: size, height: size, borderRadius: 12 }}
    />
  ) : (
    <View
      style={{
        width: size,
        height: size,
        borderRadius: 12,
        backgroundColor: "#20291b",
        alignItems: "center",
        justifyContent: "center",
      }}
    >
      <Icon name={icon} color={c.muted} size={size * 0.4} />
    </View>
  );
}
export function RoundAction({
  icon,
  label,
  onPress,
}: {
  icon: IconName;
  label: string;
  onPress: () => void;
}) {
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={label}
      onPress={onPress}
      style={({ pressed }) => ({
        width: 44,
        height: 44,
        borderRadius: 22,
        backgroundColor: c.card,
        borderWidth: 1,
        borderColor: c.line,
        alignItems: "center",
        justifyContent: "center",
        opacity: pressed ? 0.6 : 1,
      })}
    >
      <Icon name={icon} size={21} />
    </Pressable>
  );
}
export function WorkoutHero({
  title,
  subtitle,
  eyebrow,
  children,
}: {
  title: string;
  subtitle: string;
  eyebrow?: string;
  children?: ReactNode;
}) {
  return (
    <View
      style={{
        borderRadius: 18,
        overflow: "hidden",
        borderColor: c.line,
        borderWidth: 1,
        backgroundColor: c.card,
      }}
    >
      <Image
        accessible={false}
        source={photos.training}
        resizeMethod="resize"
        style={[
          StyleSheet.absoluteFillObject,
          { width: "100%", height: "100%" },
        ]}
        resizeMode="cover"
      />
      <View
        style={{
          padding: 18,
          gap: 10,
          backgroundColor: "rgba(6,10,6,.28)",
          minHeight: 174,
        }}
      >
        {eyebrow && (
          <Txt bold size={13} style={{ color: c.muted }}>
            {eyebrow}
          </Txt>
        )}
        <View style={{ maxWidth: "83%", gap: 4 }}>
          <Txt bold size={27}>
            {title}
          </Txt>
          <Txt size={13} muted>
            {subtitle}
          </Txt>
        </View>
        {children}
      </View>
    </View>
  );
}
export function QuickAction({
  title,
  icon,
  onPress,
}: {
  title: string;
  icon: IconName;
  onPress: () => void;
}) {
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={title}
      onPress={onPress}
      style={({ pressed }) => ({ flex: 1, opacity: pressed ? 0.65 : 1 })}
    >
      <Card style={{ minHeight: 64, padding: 12 }}>
        <Row>
          <Icon name={icon} size={25} />
          <View style={{ flex: 1 }}>
            <Txt size={14} bold>
              {title}
            </Txt>
          </View>
          <Icon name="chevron-forward" color={c.muted} size={16} />
        </Row>
      </Card>
    </Pressable>
  );
}
export function WeekStrip({
  date,
  onChange,
  completedDates = [],
}: {
  date: string;
  onChange: (date: string) => void;
  completedDates?: string[];
}) {
  const selected = new Date(`${date}T12:00:00`),
    monday = moveDay(date, -((selected.getDay() + 6) % 7));
  return (
    <Card style={{ padding: 7 }}>
      <View style={{ flexDirection: "row", gap: 3 }}>
        {Array.from({ length: 7 }, (_, index) => {
          const day = moveDay(monday, index),
            active = day === date,
            completed = completedDates.includes(day);
          return (
            <Pressable
              key={day}
              accessibilityRole="button"
              accessibilityLabel={dayLabel(day)}
              accessibilityState={{ selected: active }}
              onPress={() => onChange(day)}
              style={{
                flex: 1,
                minWidth: 0,
                minHeight: 86,
                borderWidth: 1,
                borderColor: active ? c.lime : "transparent",
                borderRadius: 12,
                alignItems: "center",
                justifyContent: "center",
                gap: 6,
              }}
            >
              <Txt bold={active} size={12}>
                {["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][index]}
              </Txt>
              <Txt muted size={11}>
                {new Date(`${day}T12:00:00`).getDate()}
              </Txt>
              <Icon
                name={
                  completed
                    ? "checkmark-circle"
                    : day > today()
                      ? "ellipse-outline"
                      : "radio-button-off"
                }
                color={completed || active ? c.lime : c.muted}
                size={20}
              />
            </Pressable>
          );
        })}
      </View>
    </Card>
  );
}
export function NutritionTabs({
  active,
  onDiary,
  onPlan,
}: {
  active: "diary" | "plan";
  onDiary: () => void;
  onPlan: () => void;
}) {
  return (
    <View
      accessibilityRole="tablist"
      style={{
        flexDirection: "row",
        padding: 4,
        gap: 4,
        borderRadius: 14,
        backgroundColor: c.card,
        borderWidth: 1,
        borderColor: c.line,
      }}
    >
      {(
        [
          ["diary", "Food diary", onDiary],
          ["plan", "Meal plan", onPlan],
        ] as const
      ).map(([key, title, onPress]) => (
        <Pressable
          accessibilityRole="tab"
          accessibilityState={{ selected: active === key }}
          key={key}
          onPress={onPress}
          style={{
            flex: 1,
            minHeight: 44,
            borderRadius: 10,
            alignItems: "center",
            justifyContent: "center",
            backgroundColor: active === key ? c.lime : "transparent",
          }}
        >
          <Txt
            bold
            size={14}
            style={{ color: active === key ? c.bg : c.muted }}
          >
            {title}
          </Txt>
        </Pressable>
      ))}
    </View>
  );
}
