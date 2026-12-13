# Stage9.1 — local private-alpha verification

13 December 2026. Bounded local fixes; no coaching architecture expansion.

## Implemented and tested

`units_for()` now explicitly recognises bodyweight-based canonical variants even
when their equipment lists include a bar, support or sliders. Pull-up, chin-up,
inverted row and hanging leg raise support `bodyweight` or `kg_added`. Assisted
pull-ups remain `kg_assistance`; machines, per-hand/total dumbbells and bands keep
their distinct conventions. No existing prescriptions or actuals are rewritten.
Pending imports are rechecked at acceptance so an obsolete total-kg convention
cannot activate without a fresh import/review. Stage8.4 programming, workload,
timing and frozen validation sources are unchanged.

**28/28 focused alpha tests pass**, 24.436 seconds, using synthetic temporary
stores with provider construction and outbound connections blocked. These include
login/ownership, blank assessment lifecycle, screening, independently validated
reviewed import, explicit synthetic acceptance, ordered workout projection,
warmups/work, actual weight/reps/optional RIR (including zero), history/corrections,
pause/restart, rollback/restore and incomplete-evidence holds. New tests verify
apparatus-based bodyweight mapping, real persisted bodyweight/added-kg chin-up
logging/volume, preserved assistance/machine/dumbbell/band conventions and rejection
of obsolete pending units. Body mass is not invented as lifted kilograms; added
resistance contributes only its recorded external load. The four Stage8.4 retained
draft/final parity checks still pass. These are service tests, not browser tests.

`node --check scripts/start-private-alpha.mjs` passes. No frontend component changed,
so the earlier Stage9 build/lint evidence is historical rather than a fresh build.

## Local startup and connectivity — owner-side check pending

Tool-launched Flask and Vite both report ready on 127.0.0.1 ports5009/5173, but
cross-process HTTP requests time out and no matching listeners are visible to a
separate netstat process. This persists with PTYs, persistent tool execution,
hidden Start-Process and a persistent Node child. A minimal Node HTTP server and a
Flask/Werkzeug server each return actual HTTP200 to clients in the same process.
This narrows the problem to tool/cross-process reachability; it does not establish
the precise OS/sandbox cause. No firewall or security settings were changed.
The in-app browser still timed out. Diagnostic test servers were stopped.

A small local launcher is now available:

```powershell
cd C:\Users\Kryst\OneDrive\pocketPT
node scripts/start-private-alpha.mjs
```

Run in a normal owner terminal, outside the agent's tool-launched environment.
It checks that the two ports are free; refuses to kill unrelated services; prompts
for a separate preview login if the dedicated owner store does not exist; starts
the existing locked CLI and Vite on loopback; and requires actual HTTP200 from the
backend health, frontend PrivateAlpha HTML and proxied backend health before
printing the URL. Password/session secret are not printed or stored in source.
Logs are local under `.private-alpha/owner-preview/runtime`. Keep the terminal open;
Ctrl+C stops only this launcher's own children. It makes no security-setting change.

**Do not call connectivity or the browser journey verified until this succeeds and
the actual page is observed.** The owner has been asked to report the launch result.
The owner can then enter actual assessment through the app; no preferences are
hardcoded. Owner programme generation and activation remain locked, as do automatic
progression and paid autonomous generation. Synthetic fixtures are not owner plans.

## Unavailable checks

Linux execution is **not verified**: no Docker/Podman command is available and
`wsl --list --quiet` exits1: “The file cannot be accessed by the system.” No system
software was installed. Full browser synthetic journey and physical-device testing
remain pending successful connectivity. Windows/service results do not replace
those checks. The existing isolated Linux recipe remains available.

No paid calls, production services/database changes, deployment, push or Expo.
Both acceptance gates remain CLOSED. Historical Stage9/Stage8.4 reports, failed
evidence, original programme sources and consumed spending journals are retained.

## Follow-up — Windows connectivity resolved

After the owner created the separate preview login, the launcher reached Flask
but its proxied health check exceeded the original one-second request deadline.
The frontend log also showed Babel processing optimised React from the custom
cache outside `node_modules`. The alpha-only cache now lives at
`.private-alpha/node_modules/.vite`, keeping prebundled dependencies under the
normal transform exclusion. Startup requests have a five-second deadline and
30-second overall window, and report the last HTTP/network error on failure.
No success condition was removed: all three endpoints must still return HTTP200.
The private-alpha component's incorrectly decoded UTF-8 punctuation was corrected.

The existing owner store was reused without reading credentials or athlete records.
An elevated local launcher completed successfully. Independently observed HTTP:

| Endpoint | Status | Observed response time |
| --- | --- | --- |
| 127.0.0.1:5009/api/private-alpha/health | 200 | 0.022s |
| 127.0.0.1:5173/PrivateAlpha | 200 | 0.008s |
| 127.0.0.1:5173/api/private-alpha/health | 200 | 0.003s |

Both health responses explicitly report generation disabled and the public gate
CLOSED. The owner login screen was visibly rendered in local Opera at the exact
PrivateAlpha URL. No owner login was performed by the agent; no assessment answers,
screening clearance or programme were supplied/activated. The in-app browser still
timed out, so use a normal local browser. The preview was left running on loopback
ports5009/5173 for the owner. Do not launch a duplicate while these are running.

Fresh scoped ESLint and TypeScript/Vite build pass (322modules,15.38s build).
The earlier28 alpha checks remain the latest backend evidence; no new backend code
changed in this follow-up. Full synthetic browser assessment-to-logging verification
and Linux/physical-device checks remain outstanding; a login-screen observation
does not establish those results. Both acceptance gates remain CLOSED.
