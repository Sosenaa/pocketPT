# Stage 6E.1: offline strategic interface v3

Unregistered prototype. No live sender, production changes or optimiser tuning.
See `docs/STAGE6E1_AUTHORITY_SPECIFICATION.md` and verification report. All authored
responses are synthetic fixtures, not successful live AI outputs.

From repository root using the isolated development environment:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/verify_stage6e1_regressions.py
.\backend\.venv\Scripts\python.exe -B -m experiments.stage6e1.evaluate --out .training-evaluation/stage6e1-NEW-UNIQUE-RUN
```

Evaluation refuses existing destinations, blocks SDK/network/SQLite and runs serial
fresh subprocesses with 100-second outer bounds and unchanged C2 12s/1000nodes.
Expected non-success outcomes are retained; never weaken policy to turn them green.
No normal route or background job imports this namespace. Paid calls require new
scope/cap approval and a separately reviewed runner. Model remains gpt-4o-mini.
All programmes require qualitative review; gate CLOSED.
