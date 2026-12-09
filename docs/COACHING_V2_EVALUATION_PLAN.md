# Controlled hypertrophy evaluation — prepared, not authorised to run live

Scope follows the retained [Stage 3 brief](POCKETPT_STAGE_3_VERIFICATION_AND_EVALUATION.txt) and bounded [Stage 5 authority](POCKETPT_STAGE_5_SCOPE.md). **No paid calls were run.** The historical December 7 spending permissions do not authorise this pilot. No live legacy comparator, repeated stochastic samples, new model, publication or deployment is included.

## Inputs and production-equivalent path

The versioned [17-profile manifest](fixtures/stage5-live-profile-manifest.json) contains H01–H12, matched time/priority/recovery counterfactuals and no-actuals/comparable-actuals reviews. All inputs and observed results are explicitly synthetic. H02 approximates the original demographics; it is not an exact historical replay. H12 must defer the unassessed pain concern with no provider tasks. A stable plan without new actuals must hold with zero provider tasks. Comparability and sufficient evidence are tested independently of completion.

`scripts/evaluate_coaching_lifecycle.py` uses the application's `PlanningService`, registry, hypertrophy module, independent constraints, actual block validators and `MiniProvider`. It substitutes an isolated artifact-only repository and never opens an application database or publishes a plan. Default mode runs offline fixture providers; SDK construction occurs only after `--live`, an explicit new approval reference and a finite positive numeric process cap. An exclusive repository-local approval ledger prevents accidental replay via a different output folder. It is an operator audit guard, not independent authentication of owner consent or an account-wide quota.

```powershell
# Offline: no credentials, provider SDK construction or paid requests.
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_coaching_lifecycle.py --max-cases 17 --cases ALL --output .training-evaluation/stage5-dry-matrix.json
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_coaching_lifecycle.py --output .training-evaluation/stage5-pilot-estimate.json
```

## Proposed first pilot and costs

**Request only after this implementation/programme review:** H02 balanced intermediate, H06 leg priority, H08 short sessions and H12 pain deferral. Expected first pass is three model tasks per supported profile (roadmap, prescription, independent critique), **nine total**, with H12 zero. The actual service allows a maximum of three detailed draft attempts and critiques after one roadmap: seven task calls per supported profile, at most **21 total**. SDK retries are disabled, with a per-case 110-second provider deadline. A critical deterministic contract/constraint failure stops the paid evaluation immediately; normal independent critique can request a bounded correction. No automatic paid replay follows a failure.

| Profile | Rough first-pass input / maximum output estimate | Conservative first-pass reservation | Bounded repair planning ceiling |
|---|---:|---:|---:|
| H02 | $0.008304 | $0.019219 | $0.051455 |
| H06 | $0.008305 | $0.019222 | $0.051464 |
| H08 | $0.008443 | $0.019776 | $0.053130 |
| H12 | $0 | $0 | $0 |
| Total | **$0.025052** | **$0.058217** | **$0.156049** |

Proposed hard process cap: **$0.25, NOT APPROVED**. Output limits: roadmap 2,200 tokens; prescription 5,000; critique 1,600. Planning estimates use UTF-8 byte size / four for rough input and UTF-8 bytes plus 4,096 protocol allowance for conservative reservation, uncached input rates and maximum outputs. Repair prompts can grow; actual pre-dispatch reservation is recomputed each time and the process stops before a request that would exceed its cap. Thus the planning ceiling is not a billing guarantee. Prices verified 9 December 2026: GPT-4o-mini $0.15 input, $0.075 cached input, $0.60 output per million tokens. [Official pricing](https://developers.openai.com/api/docs/pricing). Model availability must be rechecked before an approved run; unavailability stops evaluation and never authorises an upgrade/fallback.

The official [GPT-4o-mini model page](https://developers.openai.com/api/docs/models/gpt-4o-mini) confirms these token rates and currently marks the model deprecated. This is an availability concern for a future approved pilot, not permission to change models. No paid availability probe was run; unavailability must stop the run without an upgrade/fallback.

The shared thread-safe budget reserves worst-case cost before dispatch, includes in-flight requests and retains uncertain timeout reservations. Transport artifacts retain request/options, raw response, usage, latency, failure type and budget state. The observer retains parsed proposals, independent constraints, validation failures, critiques and repairs. Do not describe conservative reserved totals as verified provider billing. Further profiles or stochastic repeats need separate approval after inspecting the pilot.

The following command is a **proposal only; do not run until separately approved**. Replace the approval placeholder with the specific new owner authorisation reference:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_coaching_lifecycle.py --live --approval-id NEW-OWNER-APPROVAL-REQUIRED --max-cost-usd 0.25 --max-cases 4 --cases H02 H06 H08 H12 --output .training-evaluation/stage5-approved-pilot
```

## Review rubric fixed before paid evaluation

Use the [independent coach worksheet](COACHING_COACH_REVIEW_WORKSHEET.md), complete weeks and retained failed drafts. For **each dimension**, record one of **pass / needs explanation / revise / critical failure / not applicable**, with affected session/group/goal, evidence reference, rationale, proposed correction, reviewer/date and policy/source version. Unassessed entries remain pending; no invented credentials or aggregate quality score.

1. Goal and discipline/phase alignment.
2. Baseline interpretation and conditional progression.
3. Personalisation and justified assumptions.
4. Roadmap feasibility, horizons, milestones and review gates.
5. Complementary exercise selection and alternatives.
6. Direct/supporting/regional weekly dose and distribution.
7. Sets, reps, effort, rest and load provenance.
8. Fatigue, recovery and duration.
9. Equipment, preferences, practicality and adherence.
10. Meaningful explanation and uncertainty handling.

Report first-pass deterministic validity separately from final bounded acceptance, repair counts, unresolved defects, correct clarification/deferral, cost and latency. Hard safety, ownership, integrity or workload failures always block use. An AI critique or a small synthetic sample is not qualified-coach approval, physiological evidence or a population reliability estimate. Record independent reviewer disagreements and adjudication rather than erasing them. Later consented real-world testing must separately assess usability, adherence, comparable performance, recovery and concerns.

**Go/no-go:** go for independent source/fixture review and isolated local testing. No-go for paid pilot until approved; no-go for production activation or claims of hypertrophy mastery until live programme/adaptive-behaviour quality, qualified assessment and real-world tests are completed.
