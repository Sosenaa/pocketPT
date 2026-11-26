import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";

export type DashboardWorkout = {
  id: number; day_name: string; focus: string; exercise_duration: string;
  exercises: { exercise_id: number; name: string; sets: string; reps: string }[];
};
type TrainingPlan = { plan_name: string; workouts: DashboardWorkout[] };
type Profile = { name: string; weight: number | null; goal: string | null };
type DashboardData = {
  training: TrainingPlan | null; profile: Profile | null;
  workoutsCompleted: number | null; weeklyVolume: number | null;
  loading: boolean; errors: string[];
};
class SessionExpired extends Error {}

export function useDashboardData() {
  const navigate = useNavigate();
  const [data, setData] = useState<DashboardData>({
    training: null, profile: null, workoutsCompleted: null, weeklyVolume: null, loading: true, errors: [],
  });
  useEffect(() => {
    const controller = new AbortController();
    async function read<T>(path: string, method = "GET"): Promise<T | null> {
      const response = await fetch(`${API_BASE_URL}/api/${path}`, {
        method, credentials: "include", signal: controller.signal,
      });
      if (response.status === 401) throw new SessionExpired();
      if (response.status === 404) return null;
      if (!response.ok) throw new Error(path);
      return response.json();
    }
    async function load() {
      const results = await Promise.allSettled([
        read<TrainingPlan>("getTrainingPlan"), read<Profile>("dashboardProfile"),
        read<{ result: number }>("getCompletedThisMonth", "POST"), read<{ result: number }>("getWeeklyVolume"),
      ]);
      if (controller.signal.aborted) return;
      if (results.some(result => result.status === "rejected" && result.reason instanceof SessionExpired)) {
        navigate("/Login");
        return;
      }
      const [training, profile, completed, volume] = results;
      const labels = ["training plan", "personal details", "completed workouts", "training volume"];
      setData({
        training: training.status === "fulfilled" ? training.value : null,
        profile: profile.status === "fulfilled" ? profile.value : null,
        workoutsCompleted: completed.status === "fulfilled" ? completed.value?.result ?? null : null,
        weeklyVolume: volume.status === "fulfilled" ? volume.value?.result ?? null : null,
        loading: false,
        errors: results.flatMap((result, index) => result.status === "rejected" ? [labels[index]] : []),
      });
    }
    void load();
    return () => controller.abort();
  }, [navigate]);
  return data;
}
