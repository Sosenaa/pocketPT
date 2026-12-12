# Stage 7C — qualified-review guide and ungranted live proposal

12 December 2026. Offline preparation only. No paid/live execution is authorised.
The hypertrophy acceptance gate remains CLOSED.

## Genuine qualified review

The same seven neutral P01–P07 packets are retained **byte-for-byte**, including
Stage7B.2 constraint/coverage supplements and blank forms. No new neutral cohort
is generated. All reviewer identities, credentials, findings and acceptance
fields remain empty. Keep the separate engineering/model mapping away from a
reviewer intended to be blinded. Authored responses and automated test outputs
are separate from those folders and must not be presented as professional feedback.

A genuine reviewer can assess the complete programmes and proposed decisions:

1. Confirm the actual athlete objective, experience, constraints and unknowns.
2. Check the cited facts against the full week, not just the cited exercise.
3. Judge whether the interpretation is material, uncertain, a legitimate
   alternative or unsupported. A true fact alone does not establish a good concern.
4. Assess useful dosage, complementary work, sequence, recovery, calibration and
   progression together. Treat credit and demand labels as engineering approximations.
5. Check whether the recommendation is meaningful and expressible through the
   permitted strategy, or needs missing evidence/specialist-policy authority.
6. Compare the entire original/revised week. Look for shifted dose or demanding
   allocations elsewhere, omitted useful work, practical problems and trade-offs.
7. Allow no clear preference, rejection of all candidates or information requests.
   Do not award approval merely because an alternative differs or validates.

Keep supplied feedback verbatim with qualifications, conflicts, uncertainty,
disagreement and alternatives. Do not rewrite dissent to fit engineering
preferences. There is no automatic pass score or professional certification.
Owner acceptance, real-world testing and appropriately reviewed policy changes
remain separate decisions.

## Exact future request specification

The candidate is still **`gpt-6-luna`, reasoning `low`**, using Responses and strict
`text.format` JSON Schema; production configuration is unchanged. Public docs
list this identifier, low reasoning, Structured Outputs and a1,050,000-token
context. Account/project access was **not** queried. [Official model reference](https://developers.openai.com/api/docs/models/gpt-6-luna).

`experiments/stage7c/pilot.py` prepares exact requests and accepts **only** an
explicit `MockProvider`. It has no SDK client, credential lookup or live sender.
Each request includes complete independently rebuilt facts, every programme week,
eligible versioned metadata, workload/regions, order/preparation/time, calibration,
progression, history/unknowns and duplicate/equivalent model identities. Trusted
authority and bundle/programme/catalogue fingerprints bind the response. K/R/T
engineering labels and preferences are not supplied as ground truth.

The exact prompt is `pilot.INSTRUCTIONS`; exact inputs, schemas, options and
request fingerprints are retained in `pilot/*-prepared-request.json`. The prompt
distinguishes typed observations from unverified contextual interpretations,
requires all fifteen areas, uncertainty and legitimate alternatives, permits all
six outcomes, and prohibits numerical prescription/constraint changes. Local
validation still independently verifies facts, semantics/authority and supported
recommendations. Structured Outputs constrains schema, not coaching correctness;
refusals, incomplete responses and errors still require handling.
[Official Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs).

Options: `store=false`, `service_tier=default`, `tools=[]`, `tool_choice=none`,
no automatic retry/fallback, and **25,000 max output tokens including reasoning**.
This retains the existing candidate output allowance. Authored visible responses
are16.4–23.4KB (roughly4.1–5.8K characters/4 estimates, not tokenizer counts), leaving
room for unknown reasoning use. Real token usage and latency remain unmeasured.
Reasoning shares the output budget and incomplete responses can occur before
visible JSON; the official guide recommends an initial25K allowance for experiments.
No automatic increase or paid repair is proposed.
[Reasoning/output-budget guide](https://developers.openai.com/api/docs/guides/reasoning).

## Proposed small pilot — separate owner approval required

Four **initial review requests only**, serially, one each:

| Slot | Exact retained input | Request UTF8 bytes | Conservative input-token bound* | Authored response bytes |
| --- | --- | ---: | ---: | ---: |
| P01 | Balanced retained K/R/T alternatives | 560,216 | 564,312 | 22,980 |
| A01 | Same-input legacy/aligned balanced programmes | 421,033 | 425,129 | 16,399 |
| P04 | Regional rear-delt alternatives and dosage uncertainty | 584,834 | 588,930 | 23,358 |
| P05 | Beginner calibration/legitimate omissions | 457,115 | 461,211 | 21,902 |

*A conservative UTF8-byte bound plus4,096 framing allowance, not measured API
tokenisation. No tokenizer was installed. All complete evidence is retained;
there is no hidden truncation. Requests are sizeable because they include full
multi-week programmes and independently reconstructed facts. Context deduplication
or compression is not introduced silently to alter these proposed inputs.

This pilot first tests genuine qualitative/factual reliability over retained
programmes. Review of the actual revised A01/A03 pairs is a subsequent scope
decision, not an automatic fifth request or paid revision. Their complete
comparisons and authored followups are already available for human assessment.

## Separate spending proposal — **USD1.25 maximum, UNGRANTED**

Use the existing Luna accounting functions unchanged. Reserve **USD0.309375 before
each request** (1.05M input at worst reviewed cache-write/long-context rates,
25K output at the reviewed long-context premium, plus the existing conservative
regional allowance). Four full reservations totalUSD1.2375; proposed capUSD1.25
would cover all four even at that conservative bound. It is a spending ceiling,
not a target, price quote or actual token bill. Do not assume cache hits or cheap
visible JSON guarantee low total reasoning expenditure.

The public standard rates reviewed12 December are inputUSD0.10, cachedUSD0.01,
30-minute cache-writeUSD0.125 and outputUSD0.50 per million tokens. Long-context
and regional premiums are included in reservation; invoice/region remain unknown.
These match the retained accounting assumptions, not a production model change.
[Official pricing](https://developers.openai.com/api/docs/pricing),
[model-specific premium details](https://developers.openai.com/api/docs/models/gpt-6-luna).

`pilot/ungranted-proposal.json` is **approved:false**, bound to the exact four
request hashes, with no paid revisions, retries, critique loops or fallback.
Historical approvals/unused allowances are not reusable. Fresh owner approval
must bind numeric cap, scope, model/effort, exact source/requests/environment,
expiry and same-day public preflight. Key access must be secret-safe and separately
authorised at execution time. None was needed or checked here.

`budget.py` demonstrates the existing durable concepts in a confined **transport-free
simulation**: exclusive lock, hash-chained durable events, single-use claim,
pre-dispatch reservation, serial order, pending-request protection and retained
reservation/terminal stop for invalid usage. Every simulated paid value is zero;
reported mock usage is labelled simulated. Original operational journals are
untouched. It is not a live ledger adapter; sender, scope-manifest integration
and comprehensive terminal-stop wiring need separately reviewed execution scope.
The old eight-slot live ledger cannot be pointed at these new four review slots.

## Mandatory future stop/retention protocol

Before sending, verify fresh approval, source/environment/request hashes,
same-day public docs, secret-safe key availability, model/effort and complete
worst-case reserve. Failure means **no request**. After sending, retain raw request,
full provider response/status/refusal/incomplete content, usage, latency, account
reservation and reconciliation, parsed output and every validation rejection.

Stop the whole scope on provider failure/timeout/refusal/incomplete output,
unknown/inconsistent usage, budget failure, changed source/model/input/hash,
forged context/version/fingerprint, wrong fact/candidate/day, unsupported or
contradictory recommendation, physiological certainty or any independent
validation failure. Ambiguous remote completion retains the reservation. No
automatic retry, repair, resume, paid followup or alternative model. A positive
review remains pending qualitative/owner acceptance and cannot publish.

## Remaining questions before any gate can open

Authored/mock responses prove contract/action plumbing, not Luna's judgement.
Narrative correctness, materiality, review consistency, prompt injection resistance
beyond tested cases, useful prescriptions, real request costs/latency and robust
live execution remain unestablished. Conservative text guards can both miss
implications and reject legitimate phrasing. No independent qualified feedback
or real-world physiological response exists for these synthetic cases.

The two revisions show actionable effects and non-local trade-offs, not established
improvement. Obtain genuine feedback on the seven packets and actual full revised
programmes, preserve disagreement, then decide whether to authorise this specific
bounded live pilot or request a smaller targeted contract repair. Do not initiate
another optimiser-weight experiment to force a favourable coaching conclusion.
