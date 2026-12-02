import { Link, useLocation, useNavigate } from "react-router-dom";
import { useEffect, useState } from "react";
import { API_BASE_URL } from "../api";
import UiIcon from "./UiIcon";
import type { UiIconName } from "./UiIcon";

const links: { to: string; label: string; icon: UiIconName; aliases?: string[] }[] = [
  { to: "/Dashboard", label: "Dashboard", icon: "home" },
  { to: "/Plan", label: "Training", icon: "dumbbell", aliases: ["/trainingplan"] },
  { to: "/DietPlan", label: "Diet", icon: "utensils" },
  { to: "/Progress", label: "Progress", icon: "chart" },
  { to: "/ShoppingList", label: "Shopping", icon: "bag" },
  { to: "/UserForm", label: "Create plan", icon: "calendar" },
];

export default function Nav() {
  const navigate = useNavigate();
  const { pathname } = useLocation();
  const [menuOpen, setMenuOpen] = useState(false);
  const [authenticated, setAuthenticated] = useState(false);
  useEffect(() => { window.scrollTo({ top: 0, left: 0, behavior: "auto" }); }, [pathname]);
  useEffect(() => {
    const controller = new AbortController();
    fetch(`${API_BASE_URL}/api/checkAuth`, { credentials: "include", signal: controller.signal })
      .then(response => { if (!controller.signal.aborted) setAuthenticated(response.ok); })
      .catch(() => { if (!controller.signal.aborted) setAuthenticated(false); });
    return () => controller.abort();
  }, [pathname]);

  async function handleLogOut() {
    const response = await fetch(`${API_BASE_URL}/api/logout`, { method: "POST", credentials: "include" });
    if (response.ok) {
      setAuthenticated(false);
      setMenuOpen(false);
      navigate("/Login");
    }
  }

  return <header className="pt-topbar">
    <nav className="pt-nav" aria-label="Main navigation">
      <Link to={authenticated ? "/Dashboard" : "/Login"} className="pt-brand" onClick={() => setMenuOpen(false)}>
        <img src="/brand/pocketpt-logo.png" alt="PocketPT" width={160} height={107} />
      </Link>
      <div id="pt-main-navigation" className={`pt-nav-links${menuOpen ? " is-open" : ""}`}>
        {links.map(link => {
          const active = pathname.toLowerCase() === link.to.toLowerCase() || link.aliases?.includes(pathname.toLowerCase());
          return <Link key={link.to} to={link.to} className={`pt-nav-link${active ? " is-active" : ""}`}
            aria-current={active ? "page" : undefined} onClick={() => setMenuOpen(false)}>
            <UiIcon name={link.icon} /><span>{link.label}</span>
          </Link>;
        })}
      </div>
      <div className="pt-nav-actions">
        <Link to="/UserForm" className={`pt-account-link${pathname.toLowerCase() === "/userform" ? " is-active" : ""}`}
          aria-label="Personal details and create a plan" title="Personal details and create a plan" onClick={() => setMenuOpen(false)}>
          <UiIcon name="user" /><span>Personal details</span>
        </Link>
        {authenticated
          ? <button type="button" className="pt-session-button" onClick={() => void handleLogOut()}><UiIcon name="logout" size={17} /><span>Log out</span></button>
          : <Link to="/Login" className="pt-session-button">Log in</Link>}
        <button type="button" className="pt-menu-toggle" aria-label={menuOpen ? "Close navigation" : "Open navigation"}
          aria-expanded={menuOpen} aria-controls="pt-main-navigation" onClick={() => setMenuOpen(open => !open)}>
          <UiIcon name={menuOpen ? "close" : "menu"} />
        </button>
      </div>
    </nav>
  </header>;
}
