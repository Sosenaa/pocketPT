import { useCallback, useEffect, useRef, useState } from "react";
import { AppState } from "react-native";
import { today } from "./ui";
import { useFocusEffect } from "@react-navigation/native";
import { api, ApiError } from "./api";

export function useResource<T>(path: string, optional = false, enabled = true) {
  const [state, setState] = useState<{
    path: string;
    data: T | null;
    error: string;
    loading: boolean;
  }>({ path, data: null, error: "", loading: true });
  const pending = useRef<AbortController | null>(null);
  const currentPath = useRef(path);
  currentPath.current = path;
  const refresh = useCallback(async () => {
    if (!enabled || currentPath.current !== path) return;
    pending.current?.abort();
    const current = new AbortController();
    pending.current = current;
    setState((previous) => ({
      path,
      data: previous.path === path ? previous.data : null,
      error: "",
      loading: true,
    }));
    try {
      const data = await api<T>(path, { signal: current.signal });
      if (!current.signal.aborted)
        setState({ path, data, loading: false, error: "" });
    } catch (error) {
      if (!current.signal.aborted)
        setState((previous) => ({
          path,
          data: previous.path === path ? previous.data : null,
          loading: false,
          error:
            optional && error instanceof ApiError && error.status === 404
              ? ""
              : error instanceof Error
                ? error.message
                : "Could not load this screen.",
        }));
    }
  }, [path, optional, enabled]);
  useFocusEffect(
    useCallback(() => {
      void refresh();
      const subscription = AppState.addEventListener("change", (state) => {
        if (state === "active") void refresh();
      });
      return () => {
        subscription.remove();
        pending.current?.abort();
      };
    }, [refresh]),
  );
  return {
    data: state.path === path ? state.data : null,
    error: state.path === path ? state.error : "",
    loading: enabled && (state.path !== path || state.loading),
    refresh,
    setData: (data: T) => {
      if (currentPath.current !== path) return;
      pending.current?.abort();
      setState({ path, data, error: "", loading: false });
    },
  };
}

export function useToday() {
  const [day, setDay] = useState(today());
  useEffect(() => {
    const update = () => setDay(today());
    const subscription = AppState.addEventListener("change", (state) => {
      if (state === "active") update();
    });
    const timer = setInterval(update, 60000);
    return () => {
      subscription.remove();
      clearInterval(timer);
    };
  }, []);
  return day;
}
export function useSelectedDate() {
  const current = useToday(),
    previous = useRef(current),
    [day, setDay] = useState(current);
  useEffect(() => {
    if (current !== previous.current) {
      const old = previous.current;
      previous.current = current;
      setDay((value) => (value === old ? current : value));
    }
  }, [current]);
  return [day, setDay] as const;
}

export function useAction() {
  const lock = useRef(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  async function run(work: () => Promise<void>) {
    if (lock.current) return;
    lock.current = true;
    setBusy(true);
    setError("");
    setMessage("");
    try {
      await work();
    } catch (error) {
      setError(
        error instanceof Error ? error.message : "Could not save. Try again.",
      );
    } finally {
      lock.current = false;
      setBusy(false);
    }
  }
  return { busy, error, message, setMessage, setError, run };
}
