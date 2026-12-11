# Stage6E.4 narrow offline replay

Support validated30-minute cache writes only; nonzero12-hour writes and unknown or
inconsistent metadata remain rejected. All rates, reserves, provider/model/prompt,
V3/compiler, deterministic engine, policies and validators are unchanged.

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/verify_stage6e4_regressions.py
```

The replay command requires the retained local pre-correction journal proof under
.training-evaluation/stage6e4-baseline. It checks those existing private journals
read-only and uses a NEW disposable recorded-response journal. In the authorised
workspace use a new unique output directory with `python -B -m
experiments.stage6e4.replay --out <new isolated directory>`. Never restore/reset a
real journal or copy synthetic approvals into live authority to run a review.
The evidence package supplies the actual executed replay, source and fresh result
for inspection without requiring any operational journal or API key.

No actual SDK client, network/DNS, dotenv or database access. Real C2 construction
runs once on the original raw recorded strategy; no baseline is injected. The
result is OFFLINE replay, not a successful uninterrupted live pilot. Original
approval stays stopped; no new call is authorised. See docs/STAGE6E4_* reports.
