# Stage7C.1 — ungranted execution proposal and blind comparison protocol

12 December 2026. OFFLINE preparation only. No model change, paid call, live
sender, production integration or acceptance is authorised. Prior Stage7C USD1.25
qualitative pilot is deferred; its original proposal/evidence remains untouched.

## Verified public configuration and output allowance

Official identifier: `gpt-6-luna`, with independent `reasoning.effort=low` and
`medium` configurations on Responses. Public docs list Structured Outputs,
1,050,000 context and128,000 maximum output tokens. Account/project access and
key availability were **not** queried. Production remains unchanged.
[Official model reference](https://developers.openai.com/api/docs/models/gpt-6-luna).

Prepared calls use `text.format` strict JSON Schema, `store=false`, default service,
no tools, no automatic retry/fallback and25,000 total output tokens. Completed
schema output still needs independent business/coaching validation; refusal,
incomplete and provider errors remain separate operational failures.
[Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs).

Reasoning shares the output budget and can consume it before visible JSON; the
official guide recommends an initial25K allowance for experiments. The compact
weekly wire avoids repeated athlete facts, macro totals and repeated identical
weeks; Python expands the independently selected current-phase horizon. Existing
25K is retained for both efforts, not reduced based on a strategy-response estimate.
[Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning).

| Profile | Low / Medium request UTF8 bytes | Authored complete response bytes | Characters/4 rough visible-token estimate |
| --- | ---: | ---: | ---: |
| Balanced | 41,781 /41,784 | 5,991 | 1,498 |
| Lower priority | 41,831 /41,834 | 6,249 | 1,562 |
| Regional shoulders | 41,913 /41,916 | 6,503 | 1,626 |
| Beginner | 39,776 /39,779 | 5,054 | 1,264 |

These are exact byte measurements and a **rough nonbillable character estimate**,
not tokenizer/provider token counts. Actual reasoning, request billing, latency
and whether25K is sufficient remain unmeasured. Conservative context fit uses
UTF8 bytes plus framing allowance; actual cost reservation uses the full model
context bound rather than treating bytes as observed billed tokens. No hidden
truncation or silent output-limit increase.

## Separate proposed scopes — neither approved

**Initial benchmark: maximum USD5.00 total**, split into independent LowUSD2.50
and MediumUSD2.50 scopes. Each has BALANCED→LOWER→REGIONAL→BEGINNER, one initial
complete prescription each: maximum eight initial requests. No C revision is
funded by an initial scope. Exact requests and source/environment bindings:

* `pilot/initial-low-frozen.json`, `pilot/initial-medium-frozen.json`.
* `pilot/*-initial.json` — exact options, instructions, authority, schema and hashes.
* `pilot/complete-measurements.json` — sizes/output allowance, with no fabricated usage.

The only request difference between paired efforts is `reasoning.effort`.
No temperature, hidden fallback, new model, prompt advantage or extra repeat.
One generation/profile is not a population success-rate or repeat-consistency
estimate. Any reliability repeats must be a later bounded extension.

**Optional revision benchmark: separate maximum USD5.00 proposal**, up to eight
requests, one per retained initial only where material actionable rejection or
bound coaching concern justifies it. Low/Medium remain separate operation/effort
accounting scopes. `revision-template.json` is deliberately **non-dispatchable**:
actual initial hashes, feedback, selected subset and exact revision request hashes
do not exist until the initial live results exist. New owner scope/cap approval
must follow review of those results. No automatic repair or reuse of unused
initial allowance. Combined proposals are not a present USD10 authorisation.

## Conservative reservations and cache compatibility

Reviewed public per-million standard rates: ordinary inputUSD0.10, cachedUSD0.01,
30-minute writesUSD0.125,12-hour writesUSD0.25, outputUSD0.50. Long-context and
regional premiums are accounted conservatively.
[Official pricing](https://developers.openai.com/api/docs/pricing),
[model premium details](https://developers.openai.com/api/docs/models/gpt-6-luna).

Per request reservation: **USD0.598125** = full1.05M input at the higher reviewed
12-hour write rate ×2 long-context premium, plus25K output ×1.5 long-context
premium, then the retained10% regional upper allowance. Eight full reservations
totalUSD4.785. ProposedUSD5 is a ceiling, not a spending target or invoice estimate.
Actual requests are far smaller; cached discounts are not assumed. Reasoning is
already in output total and is never charged twice.

`pilot.cost` is a separate benchmark accounting implementation. It explicitly
validates ordinary/cached/disjoint30-minute and12-hour write totals, consistent
integer totals and reasoning included in output. Unknown dimensions or conflicts
stop reconciliation and retain the reserve. Recognised zero-write TTL omission
is supported; nonzero missing breakdown is rejected. Existing operational
accounting functions and journals are not changed to add12-hour support.

`budget.Journal` uses existing exclusive-lock/durable-file primitives in a confined
**transport-free simulation**, with hash-chained events, separate manifest-bound
operation/effort claims, single-use scope, pre-dispatch reserve, exact order,
pending-request protection, reconciliation and terminal operational failures.
There is no SDK/key lookup/live sender. Simulated approvals/usage are labelled
transport-free and cannot act as live approval. Live transport, canonical approval
identity and source/preflight/key checks must be separately reviewed and authorised
before real execution; preparation does not grant execution authority.

## Expected candidate outcomes versus operational stop conditions

After valid provider completion, verified request/authority identity and accepted
usage accounting, an ordinary prescription rejection is an intended benchmark
result: retain it, mark the slot complete and proceed only to the next authorised
initial slot. Wrong exercise, role, dose, rep/rest/RIR domain, mandatory workload,
priority, hard time, duplicate accounting or omitted day are such candidate errors.
Clarification, no-suitable-proposal and unresolved qualitative findings are also
explicit outcomes, never silently repaired into successful prescriptions.

Stop the **scope** on provider timeout/error/refusal/incomplete response, ambiguous
remote completion, malformed/duplicate/nonfinite JSON, request/authority/catalogue
integrity mismatch, unexpected implementation error, unknown/inconsistent usage,
insufficient full reservation, changed source/environment/model/effort, reordered
or repeated slot, unapproved revision or pending-request violation. Preserve raw
responses, failures and reserved spend; no automatic retry/resume/fallback or
ledger reset. This ordinary-rejection distinction applies only to this newly
proposed benchmark, not to historical stopped pilots or their consumed grants.

Fresh explicit owner approval must bind numeric cap, operation, effort, slots,
exact source/requests/environment, expiry and same-day public preflight. Existing
allowances and deferred qualitative-pilot proposals are not reusable. Retain exact
requests, raw responses/status/refusal/incomplete content, usage, costs, latency,
all independent findings and each C initial/feedback/revision separately.

## Neutral whole-programme review

Use `review/blind-final/F01..F04` for the four **authored fixture-pair demonstrations**;
these are not live model results. Nonclinical source assessment/rationale text
is masked consistently; `blinding-audit-SEPARATE.json` verifies every clinical
week/set/order remains exact. Keep mapping and architecture/model/effort labels
separate until judgements are recorded. Original full artefacts remain retained.
Seven existing prioritised packets remain byte-identical under `retained-seven/`.

For actual future live results, blind complete A/B/C programmes where practical.
C initial must be B's exact proposal; C first-pass success is a B alias, not an
independent third choice. Assess rejected initials and revisions separately from
initial first-pass quality. Never compare an expanded B domain against restricted
A as proof of intelligence, or mistake a finite A failure for impossibility.

Assess goal/individualisation, selection/regions, direct/indirect useful working
doses, complementary movements, sequence, reps/rest/effort, local/systemic demands,
recovery, practical execution, calibration and progression compatibility. Report
first-pass outcomes, correction effectiveness, repeats only when actually tested,
cost and generation/validation latency separately. There is no certification score.
Allow no clear preference or all unsuitable. Keep credentials, feedback, conflicts,
disagreement and uncertainty empty unless genuine qualified feedback is supplied.

Free-form rationales remain unverified model text, not athlete history; typed
unsupported weights/observations cannot enter authority. Semantic truth and
implicit unsupported claims still need genuine assessment. Qualified review and
real-athlete application remain separate acceptance prerequisites.

## Current decision

Offline interface and matched-domain benchmark preparation are implemented. No
architecture/model superiority is established. Expanded numbers and live quality
remain untested; request/model access and actual expenditure remain unverified.
Review the [audit](STAGE7C1_ARCHITECTURES_AND_VALIDATION_AUDIT.md), full examples,
retained defects and [results](STAGE7C1_BENCHMARK_RESULTS.md) before considering
separate initial-scope approval. Gate remains CLOSED; no activation or deployment.
