# Isolated Stage 5 testing and future device plan

Never enable the development engine against real-user data. Both production defaults remain false: `COACHING_V2_ENABLED` and `COACHING_LIFECYCLE_ENABLED`. No migration runs at application startup. Do not set these flags or run `migrate_lifecycle` on Render/production without separate owner approval.

## Disposable local web preview

Use two PowerShell terminals from the repository root. Existing Python and npm dependencies are assumed installed.

```powershell
# Terminal 1: build the web client against the isolated loopback API.
$env:VITE_API_BASE_URL='http://127.0.0.1:5188'
npm run build
Remove-Item Env:VITE_API_BASE_URL
.\backend\.venv\Scripts\python.exe -B scripts/run_coaching_preview.py --lifecycle --port 5188
```

Open `http://127.0.0.1:5188/Login`, sign in with **coaching-demo / demo-only-local**, then open `/CoachingPreview`. These credentials belong only to the disposable fixture account. The helper creates a fresh temporary database, explicitly rehearses the additive migration there, seeds clearly synthetic historical actuals, uses offline fixture providers, denies outbound provider connections and serves only on loopback. There is no configurable production database option.

1. Read the current roadmap, milestones and provisional phases; follow the scheduled-workouts link to inspect the compatible daily projection.
2. Leave report fields unknown and review: it must hold. Then record good recovery, confident technique, manageable difficulty, good energy, adequate sleep and no limitations. Review comparable seeded performance; inspect each proposed target and explanation.
3. Accept explicitly for upcoming training; verify revision increments. Reload and open previous decisions. Check old dated workouts/actuals remain readable.
4. Correct the report or add an actual before acceptance: the old proposal must be stale. An unresolved limitation must request clarification. A preference change must preserve history and avoid transferring another variant's load.
5. API tests cover duplicate requests/acceptances, cross-user references, rollback gates and dated history. The [longitudinal simulator](../scripts/simulate_hypertrophy_lifecycle.py) supplies complete challenge histories without asking testers to fabricate 26 weeks manually.

Relevant endpoints: `GET /api/coaching/v1/disciplines`, `POST /roadmap-proposals`, `POST /proposals/{id}/accept`, `GET /roadmaps/current`, `POST /review-reports`, `GET /review-reports/current`, `POST /reviews`, `POST /reviews/{id}/accept`, `GET /decisions` (all under `/api/coaching/v1`). Existing `/api/getTrainingPlan`, `/api/trainingDiary` and dated set-logging APIs remain compatible.

Stop the preview with Ctrl+C. Its temporary database is discarded; flags apply only to that process. Restore the normal local frontend build if required:

```powershell
Remove-Item Env:VITE_API_BASE_URL -ErrorAction SilentlyContinue
npm run build
```

Do not delete new training actuals to roll back a later approved deployment. Disable creation/adaptation flags while keeping the additive reader/schema and compatible historical records; an actual production backup/migration/rollout needs a separately reviewed operational procedure.

## Repeatable offline checks

```powershell
$env:PYTHONPATH='backend;.'
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p 'test_*.py'
.\backend\.venv\Scripts\python.exe -B scripts/compare_coaching_programmes.py --output .training-evaluation/stage5-comparisons.json
.\backend\.venv\Scripts\python.exe -B scripts/verify_coaching_quality.py --output .training-evaluation/stage5-adversarial.json
.\backend\.venv\Scripts\python.exe -B scripts/simulate_hypertrophy_lifecycle.py --weeks 26 --output .training-evaluation/stage5-simulation.json
```

The simulator creates isolated users/databases and blocks the live SDK/network. Scripted observations test software decisions, never predicted biological adaptation. Every complete attempt, including failures, is retained. `--cases` replays selected challenges; the complete matrix is required for acceptance. Paid evaluation is separate and remains prohibited without new approval; see [evaluation plan](COACHING_V2_EVALUATION_PLAN.md).

## Device testing prepared, not released

Native application source, Expo configuration and releases are unchanged. Existing native test/type checks provide compatibility evidence, not device or lock-screen certification. Before a separately authorised release, use a disposable staging backend with explicit additive migration/flags, retain the old APK and preserve every new actual during rollback.

Test old and current clients on Honor Magic V2 (folded/unfolded): onboarding, roadmap/current phase, daily session/date selection, per-set variable reps/weights, completion and totals, substitutions, future revision versus completed history, notifications and lock-screen actions, missed sessions, no-log holds, concerns, stale/duplicate acceptance, network timeout/offline/retry and sign-out/ownership. Check that unsupported schemas fail clearly. The current native app uses the compatible daily projection; it does not yet have the new structured lifecycle-review UI or full roadmap/decision view. Those native screens and real device tests require a future bounded implementation/release approval. A successful web build must not be reported as a mobile test or Expo release.
