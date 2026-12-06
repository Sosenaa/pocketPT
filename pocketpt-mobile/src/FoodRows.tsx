import { Pressable, View } from "react-native";
import type { FoodEntry, MealOccasion } from "./types";
import { occasions } from "./foodOccasions";
import { Icon, Row, Txt, c, fmt } from "./ui";
import { zero } from "./components";

const columns = ["protein_g", "carbohydrates_g", "fat_g"] as const;
const columnStyle = { width: 44, textAlign: "right" as const };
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
          <View
            key={occasion || "unassigned"}
            style={{ paddingVertical: 12, gap: 4 }}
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
            {!!foods.length && (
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
                    {label}
                    {"\n"}(g)
                  </Txt>
                ))}
              </View>
            )}
            {foods.map((row) => (
              <View key={row.reference || row.id}>
              <View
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
                    width: 44,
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
                </Pressable>
                {columns.map((key) => (
                  <Txt key={key} size={13} style={columnStyle}>
                    {fmt(row.totals[key], 1)}
                  </Txt>
                ))}
              </View>
              {(onReplace || onRemove) && <View style={{ flexDirection: 'row', justifyContent: 'flex-end', gap: 10 }}>
                {onReplace && <Pressable accessibilityRole="button" accessibilityLabel={`Replace ${row.name}`} disabled={busy} onPress={() => onReplace(row)} style={{ minHeight: 44, paddingHorizontal: 8, flexDirection: 'row', alignItems: 'center', gap: 5 }}>
                  <Icon name="swap-horizontal-outline" size={16} color={c.lime} /><Txt size={12} style={{ color: c.lime }}>Replace</Txt>
                </Pressable>}
                {onRemove && <Pressable accessibilityRole="button" accessibilityLabel={`Remove ${row.name}`} disabled={busy} onPress={() => onRemove(row)} style={{ minHeight: 44, paddingHorizontal: 8, flexDirection: 'row', alignItems: 'center', gap: 5 }}>
                  <Icon name="trash-outline" size={16} color={c.muted} /><Txt muted size={12}>Remove</Txt>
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
          </View>
        );
      })}
    </View>
  );
}
