# Stage 6C.2 isolated Linux compatibility and resource plan

**Preparation only. No production access, dependency adoption or deployment.**
Preferred experimental solver remains single-thread SciPy/HiGHS. Stage 6C.1
already retained Linux x86-64 wheel availability for CPython 3.12/3.13, SciPy
1.18.1/NumPy 2.5.5 and the repository's Gunicorn 23.0.0; this stage does not claim
that wheel downloads establish actual Linux/runtime compatibility. The actual
intended Render Python/image/tier remain to be checked in an authorised isolated
environment. No usable local Docker/WSL execution was established previously.

## Reproducible non-production image

Build from an owner-reviewed fixed Linux/Python image and explicit source/evidence
allowlist. Provision pinned wheels/hashes in that isolated image; record Python,
glibc, architecture, numerical-library and solver versions. Include licence/SBOM
and native dependency review. Do not COPY a working repository wholesale with
`.env`, credentials or databases. Do not start `backend/app.py` against saved
production configuration. Use synthetic contexts and disposable output volumes.

The experiment remains outside production requirements and app imports. The
prototype-only image can exercise the same Flask/Gunicorn versions using a stub
job endpoint that accepts only frozen synthetic IDs, plus an isolated worker
process. No actual provider task, production connection or schema migration is
needed to measure this seam. Start with outbound network disabled and no secrets.

## Measurement matrix and expected evidence

| Experiment | Record / pass condition |
|---|---|
| Native cold import | Whole process wall and peak RSS, import failures, linked-library versions; no API/DB access |
| Warm repeated proposal | Worker and solver time separately; retained memory growth and full candidate validation |
| One/two/constrained parallel jobs | Actual cgroup/process aggregate peak, not sum of unrelated individual peaks; queue fairness and bounded resource use |
| Solver limit vs outer wall deadline | Distinguish solver exhausted, cancelled and independently invalid; preserve stderr/incumbents |
| Cancellation during native search | Kill/reap isolated job process and descendants, verify no orphan computation or stale job reservation |
| Memory limit failure | Expected bounded failure at an intentionally low test limit; record OOM cause and preserve history/current plan |
| Worker crash/restart | Subsequent job succeeds; idempotency/context checks prevent duplicate application or stale result publication |
| Gunicorn request timeout/disconnect | HTTP handling must not leave uncontrolled solver work; polling/result ownership remains separate |
| Host restart/output failure | Retained attempt status, no partial acceptance, current programme/history unaffected |

Proposed initial **test** limits, not a deployment sizing claim: one CPU and one
solver thread/job; 12-second solver and a separately measured 30-second outer
deadline; test cgroup limits such as 128/256/512 MiB to observe failure/headroom;
bounded queue length and explicit cancellation. Adjust production limits only
from actual target-image measurements with the baseline app/catalogue overhead.
Preload/fork/native-state sharing and thread oversubscription must be measured,
not assumed from Windows results or copy-on-write expectations.

## Orchestration boundary

Authenticated request handling should enqueue an owned idempotent frozen context,
strategy and policy fingerprint. Native optimisation runs outside the web request
worker. Validate constraints, explicit time and contextual quality after the
process returns. Retain revision/conflict/exhaustion with explanations. Saving a
proposal is not acceptance; no partial candidate may be published after timeout.

Use the exact same regression inputs, independent validators, quality contract and
blank review materials. Compare output/constraint invariants rather than requiring
identical wall-limited incumbents across operating systems. Production integration,
actual Linux execution and a controlled owner app journey need separate approval.
