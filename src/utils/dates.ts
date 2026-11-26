export const weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
export function dateKey(value = new Date()) {
  return `${value.getFullYear()}-${String(value.getMonth() + 1).padStart(2, "0")}-${String(value.getDate()).padStart(2, "0")}`;
}
export function parseDate(value: string) {
  const [year, month, day] = value.split("-").map(Number);
  return new Date(year, month - 1, day);
}
export function validDateKey(value: string | null): value is string {
  return Boolean(value && /^\d{4}-\d{2}-\d{2}$/.test(value) && dateKey(parseDate(value)) === value);
}
export function weekdayDate(name: string) {
  const value = new Date();
  value.setDate(value.getDate() - ((value.getDay() + 6) % 7) + weekdays.indexOf(name));
  return dateKey(value);
}
export function moveDate(value: string, direction: number) {
  const next = parseDate(value); next.setDate(next.getDate() + direction); return dateKey(next);
}
