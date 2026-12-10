# Stage 6C offline constraint prototype

Authorised scope: [owner brief](../../docs/POCKETPT_STAGE_6C_INSTRUCTIONS.txt). [Architecture](../../docs/STAGE6C_ARCHITECTURE_DECISION.md), [constraints/objectives](../../docs/STAGE6C_CONSTRAINT_SPECIFICATION.md), [source investigation](../../docs/STAGE6C_SOURCE_INVESTIGATION.md), [actual verification](../../docs/STAGE6C_VERIFICATION.md).

This package is **not registered or imported by the application**, and no production dependency, route, storage schema or flag is changed. It does not call AI or a database. It returns offline proposals with `accepted: false`; passing its arithmetic is never acceptance. Existing independent validation and future qualitative/owner gates remain controlling.

The prototype requires SciPy/NumPy in a development environment. Measured environment: Python 3.14.8, SciPy 1.18.1, NumPy 2.5.5, Windows. These were already installed; no production requirements file was updated. No automatic dependency installation or fallback occurs. Do not assume these native packages are deployed or compatible with a hosting image without separate checks.

Run from the repository root, using a fresh ignored output directory:

```powershell
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s experiments/stage6c -p test_optimizer.py
.\backend\.venv\Scripts\python.exe -B experiments/stage6c/evaluate.py --output .training-evaluation/stage6c-YOUR-FRESH-RUN --seconds 8 --nodes 100
```

The evaluator refuses to overwrite a run, starts one fresh worker/process per case, and denies SDK initialization, sockets and SQLite. Complete inputs/results, worker logs, runtime/native peak RSS, raw solver statuses/gaps, source hashes and programme hashes remain on disk. Two special determinism cases use 20 nodes/30-second wall guards; they are extra offline repeats, not independent athletes. No `--live` option exists.

Files:

- `optimizer.py`: joint binary exercise/prescription selection and integer dose model; incumbent checks, deterministic role construction, preparation and unchanged independent full validation.
- `roadmap.py`: prototype structured horizon/evidence/calibration criteria and immutable annotation contract. Example horizons are offline measurement scaffolding, not universal programming schedules.
- `bounded_search.py`: exact tiny finite-model oracle, not a silent full-profile fallback.
- `evaluate.py`: frozen cases, separately labelled adversarial cases, existing lifecycle-review cases, isolated processes and measured performance.
- `test_optimizer.py`: independent mutation/historical rejection, integer accounting, safety/hold/anchors, ordering/determinism, semantic and annotation checks.

The model intentionally represents a bounded realistic option domain and no generated exceptions. Infeasibility is only within that domain. Some cases require reviewed exceptions or different option/policy decisions; no targets are silently lowered. A valid time/node-limited incumbent is feasible, not optimal. Scores and overlap credits are engineering descriptions, not measured biology or professional certification. The current role/candidate policy remains unchanged, including its limitations.

Do not connect this to production, run paid verification, push, deploy, migrate, release mobile code or expand disciplines under this stage. All earlier rejected evidence and owner changes must remain intact. The hypertrophy acceptance gate remains closed.
