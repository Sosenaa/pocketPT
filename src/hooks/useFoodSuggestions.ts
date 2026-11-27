import { useEffect, useRef, useState } from "react";
import { useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import type { FoodSearchItem, FoodSearchResults, FoodSearchSource } from "../types/foodSearch";

export function useFoodSuggestions(query: string, enabled: boolean, source: FoodSearchSource = "open_food_facts") {
  const navigate = useNavigate();
  const term = query.trim().toLowerCase();
  const key = `${source}:${term}`;
  const eligible = enabled && term.length >= 3;
  const [state, setState] = useState<{ term: string; foods: FoodSearchItem[]; error: string }>({ term: "", foods: [], error: "" });
  const cache = useRef(new Map<string, { expires: number; foods: FoodSearchItem[] }>());
  const retryAfter = useRef(0);

  useEffect(() => {
    if (!eligible) return;
    const controller = new AbortController();
    const timer = window.setTimeout(() => {
      async function suggest() {
        const cached = cache.current.get(key);
        if (cached && cached.expires > Date.now()) {
          setState({ term: key, foods: cached.foods, error: "" });
          return;
        }
        if (source === "open_food_facts" && retryAfter.current > Date.now()) {
          setState({ term: key, foods: [], error: "Suggestions are busy. Please wait a minute or use Everyday foods." });
          return;
        }
        try {
          const response = await fetch(`${API_BASE_URL}/api/foodSearch?query=${encodeURIComponent(term)}&suggest=1&source=${source}`, { credentials: "include", signal: controller.signal });
          if (response.status === 401) { navigate("/Login"); return; }
          const data = await response.json();
          if (response.status === 429 && source === "open_food_facts") retryAfter.current = Date.now() + 60000;
          if (!response.ok) throw new Error(data.error || "Suggestions are unavailable. Try Search or enter food manually.");
          if (controller.signal.aborted) return;
          const foods = (data as FoodSearchResults).foods.slice(0, 8);
          cache.current.delete(key);
          cache.current.set(key, { expires: Date.now() + 300000, foods });
          if (cache.current.size > 30) cache.current.delete(cache.current.keys().next().value!);
          setState({ term: key, foods, error: "" });
        } catch (err) {
          if (!controller.signal.aborted) setState({ term: key, foods: [], error: err instanceof Error ? err.message : "Suggestions are unavailable. Try Search." });
        }
      }
      void suggest();
    }, source === "cofid" ? 200 : 600);
    return () => { window.clearTimeout(timer); controller.abort(); };
  }, [term, key, source, eligible, navigate]);

  return { foods: eligible && state.term === key ? state.foods : [],
    loading: eligible && state.term !== key, error: eligible && state.term === key ? state.error : "" };
}
