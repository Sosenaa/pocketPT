# Stage 6C.1 deployment feasibility investigation

No production access, integration, environment change, migration or deployment.
The repository still pins Gunicorn 23.0.0 and does not add SciPy or OR-Tools to
production requirements. Model policy remains GPT-4o-mini; no paid call occurred.

## Actual compatibility evidence and its limits

Public binary wheels were successfully downloaded without installation for
Linux x86-64 / CPython **3.12 and 3.13**: SciPy 1.18.1, NumPy 2.5.5 and OR-Tools
9.15.6755. Python 3.13 research also downloaded the repository's pinned Gunicorn
23.0.0 wheel. The earlier 3.12 probe downloaded current Gunicorn 27.0.1; that is
not a proposed application upgrade. Logs preserve both versions. Wheels require
compatible manylinux/glibc/architecture and all transitive native dependencies;
their availability is not proof of compatibility with the owner's actual image.

This machine runs Windows. Docker is unavailable and WSL listing fails; no usable
local Linux runtime was established. **Flask/Gunicorn/Render execution, native
import behaviour on Linux, fork/preload safety, service-tier memory limits and
actual deployed Python version remain unverified.** No Render infrastructure was
accessed. Do not infer a production capacity or Linux benchmark from this work.

Exact wheel byte sizes, interpreter/platform, isolated comparator disk footprint
and local worker measurements are retained in `fixtures/stage6c1` research
evidence. Downloaded wheels and installed comparator packages are excluded from
version control and review archives; no binary dependency is shipped with the
prototype. NumPy/SciPy and their bundled numerical libraries require a proper
licence/SBOM/security review before adoption; OR-Tools adds its own dependency
tree. Wheel size and installed disk size are different measurements.

## Local measurements

`deployment_probe.py` tests two simultaneous isolated **Windows** solver workers,
terminates a still-running bounded worker process, then launches another worker
to check failure isolation/recovery. It retains full results, return codes and
console logs. A separate fresh process makes two sequential identical bounded
calls to distinguish first native solver import from a warm in-process call.
This is not an HTTP client-disconnect test or Gunicorn worker cancellation.

The ordinary evaluation starts a fresh process per case and records whole-process
peak working set, peak before solver import, and increase in peak after that
point. The increase is not solver-only allocation; retained Python objects and
validation contribute. Worker timing begins inside the worker after script-level
imports and excludes interpreter launch. The concurrency parent wall time
includes launching processes. Summing individual peak working sets is an upper
bound on possible combined peaks, not a measured simultaneous RSS sample.

Single-solver benchmarks run sequentially. The concurrency probe is separate;
do not use contended results as if they were single-worker benchmarks. All solver
threads/search workers are explicitly bounded to one in these experiments.

Actual local probe: both concurrent H06 workers returned validated proposals,
in 5.691s / 5.664s of measured worker time, with peaks **149,000,192 /
146,681,856 bytes**; parent wall time was 6.420s. Sum of individual peaks is
295,682,048 bytes (not simultaneous RSS). A worker was still running at the
five-second cancellation point, was killed/reaped, and the subsequent fresh
worker exited successfully. First/warm two-second-budget calls took 3.130s /
2.066s, with process peaks 146,395,136 / 154,816,512 bytes. A warm process can
retain more memory even when startup is faster. The isolated OR-Tools target
occupies **219,798,325 bytes**, including its installed dependencies. Python 3.13
Linux wheels total about 35.3 MB SciPy +15.7 MB NumPy +29.8 MB OR-Tools, before
transitive dependencies; compressed download size is not installed RSS/disk size.

## Proposed integration boundary, not implemented

Keep Flask/Gunicorn request handling separate from native optimisation. Submit an
owned, idempotent job with a frozen context/strategy/policy fingerprint to a
bounded process worker queue. Set independent queue expiry, solver CPU/node/time,
outer wall deadline and OS/container memory limits. Limit concurrency from
measured tier headroom; include baseline app memory, catalogue, validation and
transient serialised results. Do not assume copy-on-write will share native state.

Use process termination for cancellation/failure containment; an HTTP timeout
alone does not stop native computation. Retain cancelled/unsolved attempts and
clear their ownership/reservations. A fresh worker must remain able to run after
failure. Validate exact constraints and unchanged specialist policy outside the
solver process before saving a reviewable proposal. Never publish a partial
candidate merely because the worker exits or numerical constraints pass.

Before a production proposal, test the **actual intended Linux image and pinned
Python/dependencies** in an isolated non-production environment: imports,
Gunicorn worker lifecycle, cancellation, memory pressure, bounded concurrency,
queue failure recovery and deployment cold starts. Review install footprint,
licences and supply chain; measure realistic multi-user loads. Those tests and
owner integration approval remain outstanding.
