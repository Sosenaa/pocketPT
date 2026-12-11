# Stage 6D runtime investigation

This is local Windows research, not Linux/Render deployment certification. Actual
measurements and job-level checks are in `docs/fixtures/stage6d/summary.json` and
the complete evidence archive. No production credentials or databases are used.

## Environment and isolation

Observed CPython 3.14.8, Windows 11, SciPy 1.18.1, NumPy 2.5.5 and OpenAI SDK
2.28.0. Exact research pins are separate from unchanged production requirements.
Each solver remains one HiGHS thread with seed zero; queue capacity is explicit,
with at most two workers and at most sixteen pending/running jobs. The evaluation
uses capacity three. A job has a separate outer deadline (up to ninety seconds)
and the normal frozen twelve-second native solve budget. A tiny 0.001-second,
one-node fault probe is explicitly separate from normal configuration.

Child environments are allowlisted; API/database/service credentials are not
inherited. Workers forbid SDK client construction, sockets and SQLite, and only
accept explicitly synthetic disposable payloads. Raw results are never published.
Idempotent keys with changed payloads are rejected. Result parsing rejects any
acceptance/publication flags. Failure leaves the synthetic existing-state hash
unchanged; no application database is opened to test that invariant.

## Failures retained and targeted repairs

The first runtime probe did **not** pass. A separate `taskkill` process did not
stop an owned worker before `wait(10)` timed out. The controller also removed its
active handle before termination succeeded, making cleanup retry unsafe. The
original folder and an explicit failure observation are retained separately.
Restricted CIM discovery was unavailable; do not claim the exact OS denial reason
was diagnosed beyond the observed failed termination path.

The repair uses an owned Windows nested job object with kill-on-close and
`TerminateJobObject`, rather than relying on another process to obtain termination
rights. Cleanup retains handles on failure and attempts all jobs on close.
Native job affinity constrains descendants as well as the launcher. The normal
exit path closes the owned job so descendants cannot silently outlive it.

A second probe passed its assertions but exposed inadequate memory measurement:
the Windows virtualenv launcher had a small footprint while the actual Python
interpreter ran in a descendant. Its original launcher-only RSS numbers are
retained but **superseded**, not used as whole-process/service sizing evidence.
The correction queries the owned job's complete PID list and sums simultaneous
RSS across those processes. Windows kernel peak job commit is recorded separately;
committed memory is not described as RSS. Linux has a separate `/proc` tree path
which still needs actual Linux execution. No optimiser settings were changed.

## Final probe coverage and interpretation

The final evaluation checks real concurrent generation, affinity, queue bounds,
duplicate protection, intentional crash/recovery, cold import and warm generation,
outer deadline, explicit cancellation with descendant termination, deliberately
low polled memory limit, actual tiny-budget native search exhaustion, aggregate
memory observation and preserved existing state. Exact pass/fail results and
timings are reported in the verification report, not inferred from this checklist.

Cold import excludes interpreter startup and imports used to install test guards.
First and warm executions each include actual assessment, construction and
validation; warm execution is a second complete call in the same process.
Simultaneous RSS samples are taken about every 50 ms. This can miss brief peaks;
it is not a kernel-enforced RAM ceiling. Kernel commit peaks provide a separate
measurement. Native objective incumbents under wall limits need not be identical
across runs or operating systems. These are resource observations, not a service
capacity guarantee or a professionally validated programme benchmark.

## Linux blocker and next test path

Discovery retained in `linux-discovery.json`: Docker and Podman unavailable; WSL
enumeration exits 1 with “The file cannot be accessed by the system.” No suitable
Linux execution facility is available. **Linux wheel resolution, cold import,
Gunicorn behaviour, cgroups, actual Render RAM and CPU limits, restart recovery
and deployment compatibility remain unverified.** Windows results are not
substitutes for those checks.

With separately authorised suitable disposable Linux infrastructure, create a
CPython 3.14.8 isolated environment, resolve the research pins, retain wheel/native
versions, run the same focused tests and runtime probe, then test one/two job
concurrency within measured cgroup CPU/RAM limits. Check PID-group termination and
interpreter/native children, service disconnects and process restarts. The existing
[C2 deployment plan](STAGE6C2_DEPLOYMENT_PLAN.md) remains the unimplemented web
integration plan. No container, server, production migration or deployment is
created or authorised here.
