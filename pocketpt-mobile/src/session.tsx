import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useState,
  type ReactNode,
} from "react";
import {
  api,
  ApiError,
  onSessionExpired,
  restoreToken,
  storeToken,
} from "./api";
import type { Member } from "./types";
import { AppState, Platform } from 'react-native';
import * as Notifications from 'expo-notifications';
import { handleWorkoutAction } from './workoutNotifications';
import {clearWorkoutRest} from './WorkoutRestTimer';
import {clearWorkoutDrafts} from './workoutDrafts';
import { clearDeviceNotifications, refreshReminders } from './reminders';

type State = {
  member: Member | null;
  loading: boolean;
  error: string;
  needsSetup: boolean;
  setupJustCompleted?: boolean;
  restore: () => Promise<void>;
  login: (username: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  clearLocalSession: () => Promise<void>;
  finishSetup: () => void;
};
const Context = createContext<State | null>(null);
export function SessionProvider({ children }: { children: ReactNode }) {
  const [member, setMember] = useState<Member | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [setupJustCompleted,setSetupJustCompleted]=useState(false);
  const [needsSetup, setNeedsSetup] = useState(false);
  const clear = useCallback(async () => {
    setMember(null);
    setSetupJustCompleted(false);
    setNeedsSetup(false);
    await storeToken(null);
    await clearDeviceNotifications().catch(() => {});
    await clearWorkoutRest();
    await clearWorkoutDrafts().catch(()=>{});
  }, []);
  const restore = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      if (await restoreToken()) {
        const result = await api<{
          user: Member;
          has_profile: boolean;
          setup_pending?: boolean;
        }>("mobile/me");
        setMember(result.user);
        setNeedsSetup(!result.has_profile || !!result.setup_pending);
      }
    } catch (err) {
      if (err instanceof ApiError && err.status === 401) await clear();
      else
        setError(
          err instanceof Error
            ? err.message
            : "Could not restore your session.",
        );
    } finally {
      setLoading(false);
    }
  }, [clear]);
  useEffect(() => {
    onSessionExpired(() => {
      void clear();
    });
    void restore();
  }, [clear, restore]);
  useEffect(() => {
    if (!member || needsSetup) return;
    const refresh = () => { void refreshReminders(member.id).catch(() => {}); };
    refresh();
    const app = AppState.addEventListener('change', state => { if (state === 'active') refresh(); });
    const actions = Platform.OS === 'web' ? undefined : Notifications.addNotificationResponseReceivedListener(response => { void handleWorkoutAction(response); });
    if (Platform.OS !== 'web') void Notifications.getLastNotificationResponseAsync().then(response => { if (response) void handleWorkoutAction(response); }).catch(() => {});
    return () => { app.remove(); actions?.remove(); };
  }, [member, needsSetup]);
  async function login(username: string, password: string) {
    const result = await api<{
      token: string;
      user: Member;
      has_profile: boolean;
      setup_pending?: boolean;
    }>("mobile/login", {
      method: "POST",
      anonymous: true,
      body: { username, password },
    });
    await storeToken(result.token);
    setNeedsSetup(!result.has_profile || !!result.setup_pending);
    setMember(result.user);
    setError("");
  }
  async function logout() {
    // Server revocation must succeed before forgetting the device session.
    await api("logout", { method: "POST", body: {} });
    await clear();
  }
  return (
    <Context.Provider
      value={{
        member,
        loading,
        error,
        needsSetup,
        restore,
        login,
        logout,
        clearLocalSession:clear,
        setupJustCompleted,
        finishSetup: () => { setSetupJustCompleted(true); setNeedsSetup(false); },
      }}
    >
      {children}
    </Context.Provider>
  );
}
export function useSession() {
  const value = useContext(Context);
  if (!value) throw new Error("Session provider missing");
  return value;
}
