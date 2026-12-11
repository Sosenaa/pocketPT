# Stage6E.2 isolated Luna readiness

Owner authorised offline adapter/contract preparation only. The new scopes select
gpt-6-luna low/medium; production and original mini fixtures remain untouched.
V3 schema/compiler and C2 engine/policies are unchanged. Missing committed days
still conflict. No production import, automatic fallback or activation.

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/verify_stage6e2_regressions.py
.\backend\.venv\Scripts\python.exe -B -m experiments.stage6e2.prepare --out .training-evaluation/stage6e2-NEW-UNIQUE-PREPARATION
.\backend\.venv\Scripts\python.exe -B -m experiments.stage6e2.cli verify --manifest docs/fixtures/stage6e2/low-manifest.json
```

Preparation does not create a client or read a key. Verify mode does not execute.
Output directories are write-once. `evaluate_offline` uses exact recorded transport
and retained C2 constructors for16 paths, plus one targeted fresh schedule solve;
these are not successful live Luna generations. SDK/network/database guards apply.

The live operator entry exists for later separately authorised execution only. It
requires a newly reviewed scope/cap/manifest-bound approval, current same-day public
preflight, exact local environment and key presence before consuming approval.
The delivered approval templates are UNGRANTED and cannot dispatch. Never edit a
template into spending authority without the owner's explicit approval. The CLI
handles one scope and never starts the other automatically. No paid critique or
repair. SDK retries0, timeout180s, Standard endpoint only. Unknown snapshot/tier or
billing dimensions stop. Original Stage6E ledger is never reused or reset.

See docs/STAGE6E2_READINESS.md for actual results, proposed costs and open risks.
Gate CLOSED; no qualified-coach or physical effectiveness claims.
