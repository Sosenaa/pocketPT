import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import type { WeeklyDiet, DietPlanSettings, SavedWeeklyDiet } from "../types/diet";
import { dateKey } from "../utils/dates";

export function useWeeklyDiet(selectedDate = dateKey()) {
  const navigate = useNavigate();
  const [diet, setDiet] = useState<WeeklyDiet | null>(null);
  const [planId, setPlanId] = useState<number | null>(null);
  const [loading, setLoading] = useState(true);
  const [loadedDate, setLoadedDate] = useState("");
  const [scheduled, setScheduled] = useState<{ id: number; effective_from: string } | null>(null);
  const [planSettings, setPlanSettings] = useState<DietPlanSettings | null>(null);
  const [error, setError] = useState("");

  function acceptSavedPlan(saved: SavedWeeklyDiet, day = selectedDate) {
    setDiet(saved.plan); setPlanId(saved.id); setLoadedDate(day);
    // Mutations replace the entire saved-plan state, including a superseded schedule.
    setScheduled(saved.scheduled ?? null);
    setPlanSettings(saved.plan_settings ?? {
      plan_id: saved.id, meals_per_day: saved.plan.meals_per_day ?? 3,
      targets: saved.plan.targets, effective_from: saved.plan.effective_from,
      target_calculation: saved.plan.target_calculation ?? { mode: "manual" },
    });
  }
  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setError("");
    async function load() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/weeklyDietPlan?date=${selectedDate}`, {
          credentials: "include", signal: controller.signal,
        });
        if (response.status === 401) { navigate("/Login"); return; }
        if (response.status === 404) {
          const missing: { plan_settings?: DietPlanSettings } = await response.json();
          if (!controller.signal.aborted) {
            setDiet(null); setPlanId(null); setScheduled(null);
            setPlanSettings(missing.plan_settings ?? null); setLoadedDate(selectedDate);
          }
          return;
        }
        if (!response.ok) throw new Error("Could not load your weekly meal plan");
        const data: SavedWeeklyDiet = await response.json();
        if (!controller.signal.aborted) {
          setDiet(data.plan);
          setPlanId(data.id);
          setLoadedDate(selectedDate);
          setScheduled(data.scheduled ?? null);
          setPlanSettings(data.plan_settings ?? {
            plan_id: data.id, meals_per_day: data.plan.meals_per_day ?? 3,
            targets: data.plan.targets, effective_from: data.plan.effective_from,
            target_calculation: data.plan.target_calculation ?? { mode: "manual" },
          });
        }
      } catch (err) {
        if (!controller.signal.aborted) {
          setDiet(null); setPlanId(null); setScheduled(null); setPlanSettings(null); setLoadedDate(selectedDate);
          setError(err instanceof Error ? err.message : "Could not load your plan");
        }
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }
    void load();
    return () => controller.abort();
  }, [navigate, selectedDate]);
  return { diet: loadedDate === selectedDate ? diet : null, acceptSavedPlan,
    planId: loadedDate === selectedDate ? planId : null,
    planSettings: loadedDate === selectedDate ? planSettings : null,
    scheduled: loadedDate === selectedDate ? scheduled : null,
    loading: loading || loadedDate !== selectedDate, error, setError };
}
