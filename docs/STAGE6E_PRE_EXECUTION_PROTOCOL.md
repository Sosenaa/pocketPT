# Stage 6E — frozen proposed initial-strategy pilot (NOT authorised)

Prepared 11 December 2026 under Stage 6D authority. No paid call has been made.
The machine-readable protocol is
`docs/fixtures/stage6d/stage6e-frozen-requests.json`; its eight exact request bodies,
schemas, instructions, athlete-input hashes and request hashes are retained.

## Proposed scope and immutable controls

Four synthetic profiles, two independent initial strategies each, in frozen order:
BALANCED (H02) r1/r2, LOWER (H06) r1/r2, REGIONAL (REGIONAL_SIDE) r1/r2, BEGINNER
(H01) r1/r2. Eight initial requests maximum, zero automatic retries. The generation
component is `gpt-4o-mini` only, imported from the approved existing constant.
Do not replace the model, silently use a newer alias, or introduce a fallback.
No live critique or paid repair is included; these require separate explicit scope
and cap approval. Retain every refusal, incomplete response, error, rejected
strategy and resulting numerical/quality disposition. Report first-pass separately.

Each independently generated valid strategy would enter the same frozen C2 engine
and independent validation. A manually mocked qualitative adapter is not live
critique evidence. This proposal does not open the hypertrophy gate or authorise
production publication.

## Public preflight findings and unresolved compatibility

Public documentation checked 11 December; concise observations retained in
`public-preflight.json`. The [GPT-4o-mini model page](https://developers.openai.com/api/docs/models/gpt-4o-mini)
lists Responses and Structured Outputs support, 128,000 context, 16,384 maximum
output, standard text pricing of $0.15/million input and $0.60/million output, and
marks the model deprecated. The [deprecation listing](https://developers.openai.com/api/docs/deprecations)
gives 14 January 2027 for the `gpt-4o-mini-2024-07-18` shutdown. These public listings
do not establish this owner's account access or future availability. A fresh check
is required before any separately approved execution; stop rather than migrate.

The [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs)
informs closed/all-required objects and explicit handling of refusal/incomplete
responses. Locally emitted schema keywords, duplicate detection, semantics and
installed SDK 2.28.0 `Responses.create` keyword compatibility are tested. **Remote
schema acceptance, model availability for this account, actual billable token
counts and complete output within 900 tokens remain unverified.** No authenticated
model-list or Responses request was made. There is no live sender in Stage 6D.

Request JSON sizes (including schema and instructions, excluding HTTP overhead):

| Profile, each repeat | Bytes |
| --- | ---: |
| BALANCED | 17,468 |
| LOWER | 17,518 |
| REGIONAL | 17,517 |
| BEGINNER | 17,239 |

All fit the frozen 30,000-byte client guard. Bytes are not billable tokens. There is
no installed exact tokenizer and no invented conversion is treated as usage.

## Proposed cap and pessimistic reservation

Proposed maximum **US $0.05**, requiring new explicit owner approval. Standard
uncached prices only; no cache/batch discount assumptions. Output cap 900 tokens.
Reserve the entire published 128,000-token input context per in-flight request,
plus capped output: `128000 × .15/1e6 + 900 × .60/1e6 = $0.01974`.
This deliberately over-reserves even the context/output overlap. Integer
nanodollars and a lock prevent rounding/concurrency overruns.

At most two such requests fit in flight ($0.03948). Eight unreconciled worst-case
reservations would cost $0.15792 and are **not permitted**. Reconcile actual input
and output usage against the original reservation before releasing unused funds.
The cap may stop the pilot before eight calls; completing the matrix never
justifies exceeding it. Serial execution is recommended for evidence inspection.
An illustration at 4,000 input +900 output tokens per call is $0.00114 each and
$0.00912 for eight. Those counts are explicitly simulated, not measured or promised.

The sandbox ledger exercises these rules with mocks only and has no API sender.
A later authorised runner must share one durable process ledger across all slots,
record request IDs/usage, disable SDK retries, reserve before sending, recover
pending reservations after crashes, and reject mismatches against this frozen
manifest. Process-local lock accounting alone is not cross-process durable billing
enforcement; do not deploy or execute it as though that infrastructure exists.

## Stop and retention rules

Stop on invalid/contradictory strategy, refusal, incomplete/truncated response,
provider failure, mandatory independent validation failure, unreviewed material
quality issue, inability to reconcile usage, insufficient reserve, changed pricing
or model assumptions. Never retry automatically or spend on critique/repair.
Keep failed/unreconciled reservations at their worst-case value and mark the
process stopped. Stop before creating a client if approval, model availability,
schema assumptions or exact request hashes are unresolved. Re-check current
pricing and explicit cap immediately before any approved run.

No paid execution is authorised by preparing this protocol. Separate owner scope
and numeric cap approval is necessary, followed by a bounded live-runner review.
Qualified programme assessment and controlled application testing remain separate
requirements even if all eight strategies pass deterministic checks.
