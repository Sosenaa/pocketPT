import {
  createContext,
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

type State = {
  member: Member | null;
  loading: boolean;
  error: string;
  needsSetup: boolean;
  restore: () => Promise<void>;
  login: (username: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  finishSetup: () => void;
};
const Context = createContext<State | null>(null);
export function SessionProvider({ children }: { children: ReactNode }) {
  const [member, setMember] = useState<Member | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [needsSetup, setNeedsSetup] = useState(false);
  async function clear() {
    await storeToken(null);
    setMember(null);
    setNeedsSetup(false);
  }
  async function restore() {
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
  }
  useEffect(() => {
    onSessionExpired(() => {
      void clear();
    });
    void restore();
  }, []);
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
        finishSetup: () => setNeedsSetup(false),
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
