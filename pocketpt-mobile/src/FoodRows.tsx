import { ActivityIndicator, Pressable, View, useWindowDimensions } from "react-native";
import type { FoodEntry, MealOccasion } from "./types";
import { occasions } from "./foodOccasions";
import { Card, Icon, Row, Txt, c, fmt } from "./ui";
import { zero } from "./components";

const columns = ["protein_g", "carbohydrates_g", "fat_g"] as const;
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
  refreshingReference,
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
  refreshingReference?: string | null;
}) {
  const narrow = useWindowDimensions().width < 360;
  const columnStyle = { width: narrow ? 24 : 30, textAlign: 'right' as const };
  const actionWidth = narrow ? 32 : 40;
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
              <View style={{ flexShrink: 0 }}>
                <Txt bold size={16}>
                  {label}
                </Txt>
              </View>
              <Txt bold size={12} numberOfLines={1} adjustsFontSizeToFit minimumFontScale={0.7} style={{ flex: 1, textAlign: 'right' }}>
                {`${fmt(totals.energy_kcal)} kcal  P ${fmt(totals.protein_g, 1)}  C ${fmt(totals.carbohydrates_g, 1)}  F ${fmt(totals.fat_g, 1)}`}
              </Txt>
            </Row>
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
                    alignSelf: 'flex-start',
                  }}
                >
                  <Txt bold size={13} style={{ color: c.lime }}>
                    + Add food
                  </Txt>
                </Pressable>
              )}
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
                  Food
                </Txt>
                {["Protein", "Carbs", "Fat"].map((label) => (
                  <Txt key={label} muted size={10} style={columnStyle}>
                    {label[0]}
                  </Txt>
                ))}
                {hasActions && <View style={{ width: (onReplace ? actionWidth : 0) + (onRemove ? actionWidth : 0) }} />}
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
                    width: narrow ? 24 : 28,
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
                  disabled={busy}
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
                  <Txt key={key} size={narrow ? 10 : 12} numberOfLines={1} adjustsFontSizeToFit minimumFontScale={0.8} style={columnStyle}>
                    {fmt(row.totals[key], 1)}
                  </Txt>
                ))}
              {hasActions && <View style={{ flexDirection: 'row' }}>
                {onReplace && <Pressable accessibilityRole="button" accessibilityLabel={`Replace ${row.name}`} accessibilityHint="Automatically chooses a suitable alternative" disabled={busy} onPress={() => onReplace(row)} style={{ width: actionWidth, minHeight: 48, alignItems: 'flex-end', paddingRight: 2, justifyContent: 'center' }}>
                  {refreshingReference === row.reference ? <ActivityIndicator size="small" color={c.lime} /> : <Icon name="refresh-outline" size={19} color={c.lime} />}
                </Pressable>}
                {onRemove && <Pressable accessibilityRole="button" accessibilityLabel={`Remove ${row.name}`} disabled={busy} onPress={() => onRemove(row)} style={{ width: actionWidth, minHeight: 48, alignItems: 'flex-start', paddingLeft: 2, justifyContent: 'center' }}>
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
