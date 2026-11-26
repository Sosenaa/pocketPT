import type { CSSProperties } from "react";
import type { Nutrition } from "../types/diet";

const format = (value: number) => new Intl.NumberFormat("en-GB", { maximumFractionDigits: 0 }).format(value);

export default function PlanNutrition({ totals, targets, mode = "planned" }: { totals: Nutrition; targets: Nutrition; mode?: "planned" | "consumed" }) {
  const percent = targets.energy_kcal > 0 ? totals.energy_kcal / targets.energy_kcal * 100 : 0;
  const style = { "--pt-ring-progress": `${Math.max(0, Math.min(100, percent)) * 3.6}deg` } as CSSProperties;
  const macros: [keyof Nutrition, string][] = [["protein_g", "Protein"], ["carbohydrates_g", "Carbs"], ["fat_g", "Fat"]];
  return <div className="pt-nutrition-content">
    <div className="pt-energy-ring" style={style} role="img" aria-label={`${Math.round(percent)} percent of the calorie target is ${mode}`}>
      <div><strong>{Math.round(percent)}<span>%</span></strong><span>of calorie target</span></div>
    </div>
    <div className="pt-macros">{macros.map(([key, label]) => {
      const progress = targets[key] > 0 ? Math.max(0, Math.min(100, totals[key] / targets[key] * 100)) : 0;
      return <div className="pt-macro" key={key}>
        <div className="pt-macro-label"><span>{label}</span><span><strong>{format(totals[key])}</strong> / {format(targets[key])} g</span></div>
        <div className="pt-macro-track" role="progressbar" aria-label={`${label} ${mode} against target`} aria-valuemin={0} aria-valuemax={100}
          aria-valuenow={Math.round(progress)} aria-valuetext={`${format(totals[key])} grams ${mode}, target ${format(targets[key])} grams`}>
          <span style={{ width: `${progress}%` }} />
        </div>
      </div>;
    })}</div>
  </div>;
}
