import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import type { Nutrition } from "../types/diet";
import type { FoodDiary, TrainingDiary, ExercisePerformance } from "../types/tracking";

function useDatedResource<T>(path: string, reloadKey: number | null = null) {
  const navigate = useNavigate();
  const [revision, setRevision] = useState(0);
  const key = `${path}:${reloadKey}:${revision}`;
  const [state, setState] = useState<{ key: string; data: T | null; error: string }>({ key: "", data: null, error: "" });
  const [pending, setPending] = useState<{ key: string; label: string } | null>(null);
  const mutation = useRef<AbortController | null>(null);
  useEffect(() => {
    const controller = new AbortController();
    async function load() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/${path}`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        if (!response.ok) throw new Error("Could not load this day's records. Please try again.");
        const data: T = await response.json();
        if (!controller.signal.aborted) setState({ key, data, error: "" });
      } catch (error) {
        if (!controller.signal.aborted) setState({ key, data: null, error: error instanceof Error ? error.message : "Could not load your records." });
      }
    }
    void load();
    return () => { controller.abort(); mutation.current?.abort(); };
  }, [path, key, navigate]);

  async function change(endpoint: string, method: "POST" | "PUT" | "DELETE", label: string, body?: object) {
    if (mutation.current && !mutation.current.signal.aborted) return false;
    const controller = new AbortController();
    mutation.current = controller;
    setPending({ key, label });
    try {
      const response = await fetch(`${API_BASE_URL}/api/${endpoint}`, { method, credentials: "include", signal: controller.signal,
        ...(body ? { headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {}) });
      if (response.status === 401) { navigate("/Login"); return false; }
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Could not save this change. Please try again.");
      if (controller.signal.aborted) return false;
      setState({ key, data: data as T, error: "" });
      return true;
    } catch (error) {
      if (!controller.signal.aborted) setState(previous => ({ key, data: previous.key === key ? previous.data : null, error: error instanceof Error ? error.message : "Could not save this change." }));
      return false;
    } finally {
      if (mutation.current === controller) mutation.current = null;
      if (!controller.signal.aborted) setPending(null);
    }
  }
  return { data: state.key === key ? state.data : null, loading: state.key !== key,
    error: state.key === key ? state.error : "", busy: pending?.key === key ? pending.label : null,
    refresh: () => setRevision(value => value + 1), change };
}

export function useFoodDiary(day: string, planId: number | null = null) {
  const resource = useDatedResource<FoodDiary>(`foodDiary?date=${day}`, planId);
  return { ...resource,
    logMeal: (plan_id: number, day_name: string, slot_id: string) => resource.change("foodDiary/meal", "POST", slot_id, { date: day, plan_id, day_name, slot_id }),
    logManual: (name: string, quantity: string, totals: Nutrition, request_id: string) => resource.change("foodDiary/manual", "POST", "manual", { date: day, name, quantity, totals, request_id }),
    logFood: (selection_token: string, amount: number, unit: string, request_id: string) => resource.change("foodDiary/food", "POST", "searched", { date: day, selection_token, amount, unit, request_id }),
    remove: (id: number) => resource.change(`foodDiary/entries/${id}`, "DELETE", `remove:${id}`),
  };
}
export type FoodDiaryController = ReturnType<typeof useFoodDiary>;

export function useTrainingDiary(day: string, workoutId?: number) {
  const resource = useDatedResource<TrainingDiary>(`trainingDiary?date=${day}${workoutId ? `&workout_id=${workoutId}` : ""}`);
  return { ...resource,
    completeExercise: (id: number, performance?: ExercisePerformance) => resource.change(`trainingDiary/exercises/${id}`, "PUT", `exercise:${id}`, { date: day, ...performance }),
    undoExercise: (id: number) => resource.change(`trainingDiary/exercises/${id}?date=${day}`, "DELETE", `exercise:${id}`),
    completeWorkout: (id: number) => resource.change(`trainingDiary/workouts/${id}`, "PUT", "workout", { date: day }),
  };
}
