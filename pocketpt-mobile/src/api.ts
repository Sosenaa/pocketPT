import { Platform } from "react-native";
import * as SecureStore from "expo-secure-store";

export const API_URL = (
  process.env.EXPO_PUBLIC_API_BASE_URL || "https://pocketpt.onrender.com"
).replace(/\/$/, "");
export const API_BASE_URL_CONFIGURED = Boolean(process.env.EXPO_PUBLIC_API_BASE_URL?.trim());
const TOKEN_KEY = "pocketpt.device-session";
let token: string | null = null;
let expired: (() => void) | undefined;
export function authorizationHeader() {
  return token ? `Bearer ${token}` : undefined;
}
export function onSessionExpired(callback: () => void) {
  expired = callback;
}
export async function restoreToken() {
  token =
    Platform.OS === "web"
      ? sessionStorage.getItem(TOKEN_KEY)
      : await SecureStore.getItemAsync(TOKEN_KEY);
  return token;
}
export async function storeToken(value: string | null) {
  token = value;
  if (Platform.OS === "web") {
    if (value) sessionStorage.setItem(TOKEN_KEY, value);
    else sessionStorage.removeItem(TOKEN_KEY);
  } else if (value) await SecureStore.setItemAsync(TOKEN_KEY, value);
  else await SecureStore.deleteItemAsync(TOKEN_KEY);
}
export class ApiError extends Error {
  constructor(
    message: string,
    public status: number,
  ) {
    super(message);
  }
}
export async function api<T>(
  path: string,
  options: {
    method?: string;
    body?: unknown;
    signal?: AbortSignal;
    anonymous?: boolean;
    timeout?: number;
    generationId?: string;
  } = {},
): Promise<T> {
  const controller = new AbortController();
  const abort = () => controller.abort();
  options.signal?.addEventListener("abort", abort);
  if (options.signal?.aborted) controller.abort();
  const timer = setTimeout(abort, options.timeout ?? 65000);
  const sentToken = token;
  try {
    const response = await fetch(`${API_URL}/api/${path}`, {
      method: options.method ?? "GET",
      signal: controller.signal,
      credentials: "omit",
      headers: {
        Accept: "application/json",
        ...(options.body !== undefined
          ? { "Content-Type": "application/json" }
          : {}),
        ...(!options.anonymous && sentToken
          ? { Authorization: `Bearer ${sentToken}` }
          : {}),
        ...(options.generationId ? { 'X-PocketPT-Generation': options.generationId } : {}),
      },
      ...(options.body !== undefined
        ? { body: JSON.stringify(options.body) }
        : {}),
    });
    const data = await response.json().catch(() => null);
    if (!options.anonymous && sentToken !== token)
      throw new ApiError('Your account changed. Reopen this screen.', 0);
    if (response.status === 401 && !options.anonymous && token === sentToken)
      expired?.();
    if (!response.ok)
      throw new ApiError(
        data?.error ||
          data?.message ||
          "The server could not complete this request. Try again.",
        response.status,
      );
    return data as T;
  } catch (error) {
    if (error instanceof ApiError) throw error;
    if (options.signal?.aborted) throw error;
    throw new ApiError(
      controller.signal.aborted
        ? "The server took too long to respond. Please try again."
        : "Could not connect. Check your internet connection and try again.",
      0,
    );
  } finally {
    clearTimeout(timer);
    options.signal?.removeEventListener("abort", abort);
  }
}
