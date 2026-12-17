import { api } from './api';

// Experimental hypertrophy endpoints are part of the PocketPT API and use the
// same account token, host, session expiry handling and transport as other app features.
export function coachingApi<T>(path: string, method='GET', body?: unknown, signal?:AbortSignal): Promise<T> {
  return api<T>(`coaching/hypertrophy/${path}`, {
    method,
    ...(body === undefined ? {} : { body }),
    timeout: 65000,
    signal,
  });
}
