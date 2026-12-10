# Stage 6 live pilot — 10 December 2026

**Stopped after a rejected first programme. Gate remains CLOSED.** This is real GPT-4o-mini API execution with synthetic athlete inputs, not a fixture result or professional/physiological validation. No programme was accepted/published, production data accessed, model changed, branch pushed or application released.

## Authority, configuration and spend

The owner replied **“I approve”** to the four-profile H02/H06/H08/H12 pilot with a **$0.25 maximum**. Execution used the committed Stage 6 harness at `46ca2e6`, fixed requested model `gpt-4o-mini`, no SDK retry/fallback, seven-call/profile and 110-second operation bounds, artifact-only repository and stop-on-validation-failure observer.

The first startup failed before dispatch: the harness looked for `backend/.env`, whereas the existing app uses the repository root `.env`. Its summary records zero requests, zero pending reservations and $0.00. After verifying those facts and absence of any transport attempt, execution continued under the **same owner approval and total $0.25 cap**, loading the existing root configuration without displaying secrets. The original approval ledger/startup report were retained, not deleted or reused; the derived continuation reference and parent relationship are retained. This was not a retry of a dispatched/paid request or an additional spending grant. No continuation followed the actual validation failure.

The harness now loads root configuration first with the optional backend file as a non-overriding fallback, matching the app. No key/environment file was changed or committed. Provider-initialisation failure retention remains tested.

| Measurement | Actual result |
|---|---|
| Planned profiles | H02, H06, H08, H12, once each |
| Attempted / not run | H02 and H06 / H08 and H12 |
| API requests / provider errors after dispatch | 3 / 0 |
| Requested / reported response model | `gpt-4o-mini` / `gpt-4o-mini-2024-07-18` on all three calls |
| Input / output / cached input tokens | 12,052 / 3,176 / 0 |
| Cost computed from reported token usage | **$0.0037134**, approximately **0.37134 US cents** |
| Final budget ledger / pending | $0.003713 rounded / $0 pending |
| Sum of request latencies | 39.5793 seconds; only three observations, not a latency service estimate |
| Repairs / independent model critiques / accepted programmes | 0 / 0 / 0 |
| Generated-programme adaptive probes | Not run: there was no accepted generation outcome |

Rates were rechecked on 10 December: input $0.15, cached input $0.075, output $0.60 per million tokens. The [official GPT-4o-mini page](https://developers.openai.com/api/docs/models/gpt-4o-mini) also lists the same alias/snapshot relationship and deprecated status. Actual successful responses establish access for these requests, not guaranteed future availability. Usage-derived cost is not an independently reconciled provider invoice or account balance. The unused cap is not spent, transferred to other profiles or permission for an automatic paid rerun after the stop condition.

## Results and complete programme assessment boundary

**H02 — clarification, not a generated programme.** One roadmap request (1,554 input / 551 output tokens, 11.0543s) asked about starting workloads, recent history and tolerance. The input already said regular four-day lifting, while measured loads and per-muscle baseline volume were unknown. The supplied policy explicitly permits explained calibration with unknown loads. This may be excessive onboarding friction, but a qualified reviewer must assess which questions are essential; do not label all clarification unsafe or invent missing measurements. No detailed programme or first-pass programme acceptance occurred.

**H06 — validated roadmap, rejected first detailed draft.** Roadmap: 1,557 input / 397 output tokens, 7.7882s. Prescription: 8,941 input / 2,228 output tokens, 20.7368s. The leg-priority budget and catalogue were present in the retained request. The draft claimed sufficient leg allocation but assigned only three working hamstring sets (one leg-curl occurrence), no core work, and an uneven distribution. Every selected exercise received three working sets; that is an observed draft pattern, not a claim that three sets are inherently wrong.

The unchanged independent validator rejected these issues:

| Issue | Proposed | Reference / required response |
|---|---:|---|
| Back coverage | 9 equivalent sets | 10; redistribute or justify a specific permissible exception |
| Hamstring coverage | 3 | 12 |
| Hamstring priority distribution | One three-set occurrence | Review feasible frequency/distribution |
| Biceps coverage | 4.5 equivalent sets | 6 |
| Core coverage | 0 | 6 |

The rejected complete first week (warmups also retained in the full data):

| Day | Working prescription |
|---|---|
| Monday | Dumbbell floor press 3; machine chest press 3; assisted pull-up 3; dumbbell row 3 |
| Tuesday | Hack squat 3; leg extension 3; lying leg curl 3; seated calf raise 3 |
| Thursday | Barbell bench press 3; machine seated row 3; dumbbell shoulder press 3; cable chest fly 3 |
| Friday | Dumbbell split squat 3; leg press 3; glute bridge 3; standing calf raise 3 |

All expanded weeks, each warmup/working rep bracket, rest, effort, unknown load, selection explanation, roadmap, exact raw outputs and validation findings remain in the source archive and neutral packet. Declared 60-minute sessions are not confirmed real durations; rejection happened before complete programme acceptance. These targets are internal context-specific guardrails, not universal per-muscle scientific minima.

**First-pass denominator:** one detailed programme draft, zero validated; one other profile clarified before drafting. Do not report two failed programme drafts, repaired quality, successful professional assessment or a population reliability percentage. H08/H12 are **not run**, not passes. The stop occurred on the first deterministic block-validation failure, before any repair or model critique. No adverse draft reached an application/user account.

## Root-cause checks and bounded corrections

1. **Configuration:** root environment was omitted by the development harness. Corrected without changing app configuration, credentials or production.
2. **Generation:** H06 received the budget, overlap/warmup rules and suitable candidates; this is an observed failure to allocate the supplied workload, not evidence of missing credentials, missing catalogue access or an impossible declared budget. It does not establish that GPT-4o-mini cannot perform the task.
3. **Independent offline replay:** with SDK, socket and SQLite connections explicitly denied, the exact retained roadmap/draft reproduced the same five failures. A labelled fixture control using the **same profile, live roadmap and independent constraints** passed. This establishes feasibility and reproducibility, not live model quality or a recommended programme. No validator was weakened, set target raised or blanket dose imposed.
4. **Review exporter:** the first implementation skipped a failed run with no `outcome.json` and could mislabel a live clarification as a fixture because it lacked `provider_mode`. The corrected exporter includes rejected canonical blocks from retained events, preserves all validation history, uses actual transport/report provenance, leaves unavailable accepted ledgers empty, keeps blank human judgements and includes both attempted profiles. A simulated-metadata unit regression covers rejection and clarification; that unit test is not itself live evidence.

Next quality work should make essential baseline questions distinct from optional calibration measurements, and make weekly allocation/coverage more explicit before final exercise prescription. Retain independent arithmetic, regional/fatigue/time constraints and unknown-load handling. Compare a revised approach against this original failed draft offline before proposing a separately authorised paid verification. Do not respond by making every exercise four sets, lowering targets to fit this output, changing the approved model, or removing the stop/acceptance checks.

## Verification, artifacts and remaining gates

The focused exporter suite passed **seven tests, 3.297s**. The final complete backend suite passed **355 tests, 104.811s**, with no failures/errors/skips; it includes the corrected root-first environment lookup and rejected/live-clarification packet regression. An earlier exporter-only full run passed 355 tests in 104.013s. Core coaching policy, validators, native source, production flags and the frozen 9 December evidence remain unchanged. Qualified-coach assessment, owner acceptance, repeated live consistency and real-world testing remain outstanding; no strength/endurance implementation is authorised.

Artifacts: `fixtures/stage6-live-2026-12-10/`. Raw startup/execution records, full rejected programme, inputs/outputs/token usage and failed evidence are retained with exact-byte archive hashes. The two neutral reviewer packets have zero completed independent assessments; keep their mapping separate when sharing. No environment/database/credential or real-user files are included. No paid request after H06's rejection has run.
