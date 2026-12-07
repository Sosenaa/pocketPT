# Goal-aware training coach — private 0.4 preview

Updated 7 December 2026. Backend and mobile must be deployed together. Actual deployment/build status is recorded separately in the project notes.

## Model and spending policy

PocketPT training calls use **gpt-4o-mini only**, as explicitly required by the owner. `training_models.py` ignores older expensive model environment overrides. A model change or fallback requires the owner's confirmation.

Live evaluation is opt-in and requires a process USD cap including reservations for in-flight requests. A timeout retains its reservation because billing is unknown. These are conservative development counters, not the provider's account balance or an account-wide production spending limit. Failed attempts and prior budgets are retained locally under ignored `.training-evaluation/`.

## New resistance plans

The bounded engine currently covers **strength and hypertrophy**, across beginner, intermediate and advanced profiles. Other goals/sports retain their existing adapters; this is not a claim of specialist-level programming for every sport.

1. Read the separate coaching profile: goal, experience, selected days, time per day, optional priority, baseline, equipment, limitations and event. Weekly availability is derived from selected days and daily time.
2. `resistance_policy.py` chooses an independent workload budget before a plan exists. Specific weekly muscle-set statements inform tolerance; broad per-muscle estimates guide targets without pretending that the client used our exact overlap accounting.
3. `resistance_structure.py` chooses a starting structure and fits working sets, rep ranges, rest and preparation into requested time. Strength compounds use lower-rep practice; hypertrophy uses complementary compound/isolation work. Priority muscles receive deliberate emphasis within feasible capacity. Beginner/calibration and recovery doses can be below ten sets.
4. AI selects one allowed canonical exercise per supplied slot and gives a concise assessment, or asks essential questions. It cannot invent set counts, dates, loads or extra exercises in this contract. Four complete provisional weeks are expanded in code with stable exercises and prescriptions.
5. Code checks identity, duplicates, availability, units, measured same-exercise load evidence, group budgets, continuity and timing. A qualitative AI review checks goal/context/safety interpretation. Invalid drafts do not become active plans.

Unknown loads stay unknown. A demographic or an old weight from a different exercise never becomes measured evidence. Canonical aliases can match the same lift; different variants cannot inherit each other's loads. Warm-up and optional work are excluded from working-set accounting and never fabricated as performed.

### Evidence and product assumptions

Sources and applicability are versioned in `training_evidence.json`:

- [ACSM 2026](https://acsm.org/resistance-training-guidelines-update-2026/): goal-specific resistance training and individualisation in healthy adults.
- [IUSCA hypertrophy position stand](https://journal.iusca.org/index.php/Journal/article/view/81): recoverable volume, distribution and gradual individualisation.
- [Baz-Valle 2022 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8884877/): the suggested 12–20 weekly-set range concerned young trained men, not every client or muscle subdivision.
- [Pelland dose-response review](https://pubmed.ncbi.nlm.nih.gov/41343037/): direct/supporting work and diminishing returns; fractional counting is a model, not measured biological stimulus.
- [Robinson proximity-to-failure review](https://pubmed.ncbi.nlm.nih.gov/38970765/): effort matters, with uncertainty about precise individual optima.
- [2023 deloading Delphi consensus](https://doi.org/10.1186/s40798-023-00633-0): lower training stress and familiar exercises can support recovery. This is expert consensus, not an efficacy trial for our preset.

Starting defaults, muscle mappings, 0.5 supporting-set credit, workload ceilings, rep/rest choices and time estimates are **product assumptions informed by evidence**. They are not scientifically established personal optima. Back and shoulder regions share group budgets so regional bookkeeping cannot multiply the intended dose.

A four-week volume anchor prevents repeated weekly reviews from compounding a 20% volume allowance. That is a conservative product guard informed by limited evidence, never automatic permission to progress.

Separately, the owner approved **20% calculated timing overrun** temporarily. Requested minutes remain the planning target; tolerance is applied once to the smallest labelled/user/day limit. It does not relax load or volume rules. Resistance estimates include rep time, rest, preparation and transitions; estimates are not a stopwatch prediction.

## Reviews and continuity

- **Incomplete results alone: keep the current prescription, no AI call and no new programme version.** A schedule or completion tick is not measured performance. Optional sessions do not create missing required results.
- An explicit concern or changed constraint can justify review. Unknown substantive feedback is not silently discarded. Missing evidence still cannot justify progression.
- Successful routine reviews use a small keep/target-change/question contract. Exercise identities, split and order remain fixed. A keep response creates no replacement plan.
- For resistance recovery concerns, AI chooses repeat, a bounded recovery reduction, or essential questions. The reduction preserves exercises/reps/rest, removes one working set where more than one exists, and gives an easier effort cue. Known suggestions are capped by recent same-lift evidence; unknown or insufficient evidence leaves the load unspecified. Review response after one week before increasing work. This exact preset is a product default, not a universal deload prescription.
- New pain/illness or essential safety uncertainty requires questions. There is no automatic week-four deload.
- Equipment-only changes replace affected exercises within available matching purposes, clear variant loads and preserve unrelated exercises/targets. Missing equipment for a specific barbell-lift goal requires clarification. Older exact names can receive canonical accounting; ambiguous choices ask for the actual variant instead of guessing.
- Apply accepted changes from tomorrow with ownership and stale-state checks. Earlier plans, dated replacements and actual snapshots remain intact.
- New ordinary stable resistance routines remain loggable after four weeks by repeating the existing prescription until review. This introduces no progression. Event-specific and legacy programmes retain their expiry semantics; race/taper weeks do not repeat indefinitely.

## Mobile interaction

Daily set logging remains the main Training interaction. Technique/effort, sources and workload detail are collapsed. About-this-block summaries show grouped direct/supporting/estimated sets and days, with timing and progress/hold/reduce guidance.

The approved Professor PocketPT asset is stored in the mobile project. Gentle native movement respects reduced motion and pauses in background. Generation messages follow authenticated server snapshots rather than elapsed-time milestones. Success/navigation still depends on the actual request response; a failed/unavailable progress poll does not fail generation. Gunicorn uses four threads so it can answer progress polls while generation waits for a model.

Optional workout controls prepare entered actuals before enabling Android notification actions. Preparation does not log work. A completion action writes only prepared actual values with ownership/revision/idempotency checks. Notifications/reminders are opt-in. Honor Magic V2 lock-screen/background behaviour still needs physical-device testing; this is not an Android media session or universal unlock bypass.

## Evaluation and limits

Current aggregate results are in `training_evaluation_summary.json`. Twenty synthetic clients cover strength, hypertrophy, limited equipment/time, recovery, calibration, endurance and essential blockers. Their two weekly reviews include success, missed sessions, poor recovery, plateau, uncertain technique, pain, equipment changes, missing logs, availability changes and returning after missed training.

The retained results reached **20/20 expected initial outcomes** and **40/40 expected check-in responses after fixes and targeted retries**. These are not first-pass rates or a reliability estimate. The first full initial run had 19 structurally valid/17 expected outcomes; the first weekly run had 39 structurally valid/38 expected. Failed drafts and budget stops remain retained. A stopped spending cap is reported separately from a model validation failure.

Offline contracts also create 20 isolated stored resistance clients and use production logging/check-in helpers. Mocked decisions verify history, continuity, non-progression and storage; they do not validate model judgement. Simulations cannot establish hypertrophy, strength gains, injury risk or race outcomes. Qualified-coach review and longitudinal user testing remain pending, particularly for specialist competition/endurance use.

## Reproduce

```powershell
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p 'test_*.py'
```

Paid evaluations require explicit authorisation and a cap. The example below is a command shape, not permission to spend:

```powershell
.\backend\.venv\Scripts\python.exe -B backend/evaluate_training_coach.py --live --suite upgrade20 --checkins --max-cost-usd 0.10 --output .training-evaluation/new-run
```

`--resume` retains expected validated outputs and retries failures. `--replay-file <saved-case.json>` replays an isolated saved context without changing its database. The longitudinal simulator uses its own disabled synthetic accounts/database, never production users.
