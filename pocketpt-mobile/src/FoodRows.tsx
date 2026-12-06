import { Pressable, View, useWindowDimensions } from "react-native";
import type { FoodEntry, MealOccasion } from "./types";
import { occasions } from "./foodOccasions";
import { Card, Icon, Row, Txt, c, fmt } from "./ui";
import { zero } from "./components";

const columns = ["protein_g", "carbohydrates_g", "fat_g"] as const;
const columnStyle = { width: 30, textAlign: "right" as const };
function displayName(row: FoodEntry) {
  if (row.kind !== "planned_ingredient") return row.name;
  // Catalogue preparation/measurement details remain in the edit view.
  const name = row.name
    .replace(/\s*\([^)]*\)/g, "")
    .split(",")[0]
    .trim();
  return name === "Whole chicken egg" ? "Egg" : name;
}

export function FoodRows({
  rows,
  busy,
  loading,
  canLog,
  onAdd,
  onToggle,
  onEdit,
  onReplace,
  onRemove,
}: {
  rows: FoodEntry[];
  busy: boolean;
  loading: boolean;
  canLog: boolean;
  onAdd: (occasion: MealOccasion) => void;
  onToggle: (row: FoodEntry) => void;
  onEdit: (row: FoodEntry) => void;
  onReplace?: (row: FoodEntry) => void;
  onRemove?: (row: FoodEntry) => void;
}) {
  const compact = useWindowDimensions().width < 380;
  const hasActions = !!(onReplace || onRemove);
  const groups: [MealOccasion | null, string][] = [
    ...occasions,
    ...(rows.some((row) => !row.occasion)
      ? [[null, "Unassigned food"] as [null, string]]
      : []),
  ];
  return (
    <View style={{ gap: 8 }}>
      {groups.map(([occasion, label]) => {
        const foods = rows.filter((row) => row.occasion === occasion);
        const totals = foods
          .filter((row) => row.eaten !== false)
          .reduce(
            (sum, row) => ({
              energy_kcal: sum.energy_kcal + row.totals.energy_kcal,
              protein_g: sum.protein_g + row.totals.protein_g,
              carbohydrates_g: sum.carbohydrates_g + row.totals.carbohydrates_g,
              fat_g: sum.fat_g + row.totals.fat_g,
            }),
            { ...zero },
          );
        return (
          <Card
            key={occasion || "unassigned"}
            style={{ padding: 10, gap: 4 }}
          >
            <Row>
              <View style={{ flex: 1 }}>
                <Txt bold size={18}>
                  {label}
                </Txt>
              </View>
              {occasion && canLog && (
                <Pressable
                  accessibilityRole="button"
                  accessibilityLabel={`Add food to ${label.toLowerCase()}`}
                  disabled={busy}
                  onPress={() => onAdd(occasion)}
                  style={{
                    minHeight: 44,
                    justifyContent: "center",
                    paddingLeft: 8,
                  }}
                >
                  <Txt bold size={13} style={{ color: c.lime }}>
                    + Add food
                  </Txt>
                </Pressable>
              )}
            </Row>
            <View
              accessibilityLabel={`${label} eaten totals`}
              style={{ flexDirection: "row", alignItems: "center", gap: 3 }}
            >
              <Txt muted size={11} style={{ flex: 1, textAlign: "right" }}>
                {fmt(totals.energy_kcal)} kcal eaten
              </Txt>
              {columns.map((key, index) => (
                <Txt key={key} bold size={11} style={columnStyle}>
                  {["P", "C", "F"][index]} {fmt(totals[key], 1)}
                </Txt>
              ))}
            </View>
            {!!foods.length && !compact && (
              <View
                style={{
                  flexDirection: "row",
                  gap: 3,
                  paddingVertical: 5,
                  borderTopWidth: 1,
                  borderColor: c.line,
                }}
              >
                <Txt muted size={11} style={{ flex: 1 }}>
                  Food / amount
                </Txt>
                {["Protein", "Carbs", "Fat"].map((label) => (
                  <Txt key={label} muted size={10} style={columnStyle}>
                    {label[0]}
                    {"\n"}(g)
                  </Txt>
                ))}
                {hasActions && <View style={{ width: (onReplace ? 44 : 0) + (onRemove ? 44 : 0) }} />}
              </View>
            )}
            {foods.map((row) => (
              <View
                key={row.reference || row.id}
                style={{
                  flexDirection: "row",
                  alignItems: "center",
                  gap: 3,
                  minHeight: 56,
                  borderTopWidth: 1,
                  borderColor: c.line,
                }}
              >
                <Pressable
                  accessibilityRole="checkbox"
                  accessibilityLabel={`${row.name}, eaten`}
                  accessibilityState={{
                    checked: row.eaten !== false,
                    disabled: busy || !canLog,
                  }}
                  disabled={busy || !canLog}
                  onPress={() => onToggle(row)}
                  style={{
                    width: 28,
                    minHeight: 48,
                    justifyContent: "center",
                    alignItems: "flex-start",
                  }}
                >
                  <Icon
                    name={
                      row.eaten !== false
                        ? "checkmark-circle"
                        : "ellipse-outline"
                    }
                    color={row.eaten !== false ? c.lime : c.muted}
                    size={25}
                  />
                </Pressable>
                <Pressable
                  accessibilityRole="button"
                  accessibilityLabel={`Edit ${row.name}`}
                  disabled={busy || !canLog}
                  onPress={() => onEdit(row)}
                  style={{
                    flex: 1,
                    minHeight: 48,
                    justifyContent: "center",
                    paddingVertical: 4,
                  }}
                >
                  <Txt bold size={13}>
                    {displayName(row)}
                  </Txt>
                  <Txt muted size={10}>
                    {row.quantity}
                    {row.eaten === false ? " · Planned" : ""}
                  </Txt>
                  {compact && <Txt muted size={10} style={{ marginTop: 3 }}>
                    P {fmt(row.totals.protein_g, 1)} · C {fmt(row.totals.carbohydrates_g, 1)} · F {fmt(row.totals.fat_g, 1)}
                  </Txt>}
                </Pressable>
                {!compact && columns.map((key) => (
                  <Txt key={key} size={12} style={columnStyle}>
                    {fmt(row.totals[key], 1)}
                  </Txt>
                ))}
              {hasActions && <View style={{ flexDirection: 'row' }}>
                {onReplace && <Pressable accessibilityRole="button" accessibilityLabel={`Replace ${row.name}`} disabled={busy} onPress={() => onReplace(row)} style={{ width: 44, minHeight: 48, alignItems: 'center', justifyContent: 'center' }}>
                  <Icon name="refresh-outline" size={19} color={c.lime} />
                </Pressable>}
                {onRemove && <Pressable accessibilityRole="button" accessibilityLabel={`Remove ${row.name}`} disabled={busy} onPress={() => onRemove(row)} style={{ width: 44, minHeight: 48, alignItems: 'center', justifyContent: 'center' }}>
                  <Icon name="trash-outline" size={19} color={c.muted} />
                </Pressable>}
              </View>}
              </View>
            ))}
            {!foods.length && (
              <Txt
                muted
                size={12}
                style={{ paddingVertical: 7, fontStyle: "italic" }}
              >
                {loading ? "Loading…" : "No food logged yet"}
              </Txt>
            )}
          </Card>
        );
      })}
    </View>
  );
}
