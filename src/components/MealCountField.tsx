import { useId } from "react";

export default function MealCountField({ value, onChange, disabled = false }: {
  value: number;
  onChange: (value: number) => void;
  disabled?: boolean;
}) {
  const id = useId();
  return (
    <div className="mb-5 text-slate-100">
      <label htmlFor={id} className="mb-2 block font-medium">
        How many meals a day would you like?
      </label>
      <select id={id} value={value} disabled={disabled}
        aria-describedby={`${id}-help`}
        onChange={(event) => onChange(Number(event.target.value))}
        className="w-full rounded-sm border border-[#555] bg-[#0e0e0e] px-3 py-3 text-slate-100 disabled:opacity-50">
        <option value={2}>2 — lunch and dinner</option>
        <option value={3}>3 — breakfast, lunch and dinner</option>
        <option value={4}>4 — three main meals and one snack</option>
        <option value={5}>5 — three main meals and two snacks</option>
      </select>
      <p id={`${id}-help`} className="mt-2 text-sm text-slate-300">
        Snacks count toward this total. Your daily calorie and macro targets stay the same.
      </p>
    </div>
  );
}
