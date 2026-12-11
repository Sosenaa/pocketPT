# Stage 6E — approval and spending journal

This is an isolated single-host evaluation ledger, not an application database or
an account-wide billing limit. Historical `EvaluationBudget` and `EvaluationTransport`
were reviewed: their reserve-before-dispatch, fixed mini, retry suppression and
failure retention are useful, but their process-local locks and replaceable JSON
snapshots do not provide the requested crash-safe authority. They remain unchanged.
Stage 6E reuses those principles and the Stage 6D prices/full-context reservation,
with an OS-locked, append-only, fsynced journal.

## Approval boundary

No granted approval is created by this implementation. The preflight command emits
an explicitly ungranted template. A later owner-authorised attestation binds a
single-use identity, exact manifest hash, implementation fingerprint, tested package
versions, public-preflight hash/date, integer cap and timezone-aware expiry.
Offline-test approvals use a different mode and cannot authorise live execution.
An offline session accepts only an exact recorded-transport factory; it cannot
construct an arbitrary SDK factory. Mode/cap/approval are pinned after claim and
expiry is checked again at every dispatch boundary, including after client setup.
The template's false status and this specification are not spending permission.

The approval file is an operator attestation of explicit owner permission, not a
cryptographic proof that ChatGPT received that permission. The responsible operator
must obtain and retain that separate instruction before creating a granted file.
Local filesystem/code ownership is trusted; arbitrary malicious code or a person
forging/replacing the ledger cannot be prevented by this experiment.

Live code accepts one canonical root:
`.training-evaluation/stage6e-live-ledger`. Custom roots are permitted only in the
transport-free test mode. Do not delete/copy/reset that root to bypass consumption.
An already-claimed manifest cannot execute again, even with a new approval ID.

## Durable state machine

An OS byte/file lock is held for the entire serial pilot. Windows uses msvcrt;
POSIX uses flock. A competing process fails without dispatch. Critical updates
append a sequence-numbered, hash-chained complete state to `ledger.jsonl`, flush
and fsync before proceeding. Raw request/response/result files use exclusive-create
and fsync; existing evidence cannot be silently overwritten.

Order:

1. Verify frozen source/request scope, approval, environment, dates and cap.
2. Consume approval and persist its receipt before any client construction.
3. Verify next exact slot/order/hash and available reserve. Persist the exact
   request and worst-case reservation before constructing/sending through the SDK.
4. Write complete raw HTTP body before parsing; then append provider metadata.
5. Reject unapproved response model. Validate reported usage before releasing
   unused reserve. Refusal/incomplete/invalid strategy still stop the pilot.
6. Decode closed wire and unchanged semantic contract. Construct/revalidate using
   unchanged C2. Save all outcomes. Successful slots end at awaiting qualitative
   review, not acceptance. No critique or repair dispatch exists.
7. Only an entirely completed slot permits the next frozen initial slot. Any
   error, rejection, quality concern, exhaustion or budget stop ends execution.

If a process exits unexpectedly, OS lock ownership ends but durable approval,
reservation and slot evidence remain. `--recover-inspect` marks an active journal
interrupted and performs no request. No automatic continuation, timeout retry or
approval reuse is possible. A partial/corrupted journal tail or broken hash chain
blocks all dispatch; it is never automatically truncated or treated as empty.
Explicit review is required for uncertain provider charges and any future scope.

## Accounting

All amounts use integer nanodollars. Proposed cap: 50,000,000 ($0.05). Per request:
128,000 input tokens at 150 nanodollars plus 900 output at 600 = 19,740,000
($0.01974). No optimistic tokenizer conversion or cache discount is used for
reservation. Only serial requests execute. Maximum eight calls remains subordinate
to the cap; two worst-case completed calls can prevent the third.

Reconciliation accepts bounded integer input/output tokens, consistent total and
valid cached-input details. Usage-derived standard pricing uses 150 uncached,
75 cached, 600 output nanodollars/token. It is a provider-usage calculation, not an
independently verified invoice. Invalid/missing usage or unexpected model retains
the full reservation and stops. Failed responses with valid usage retain their
known cost and still stop. Transport-free records label usage simulated and actual
paid spend zero. Actual provider IDs, raw body hash and latency remain separate.

## Limits

The journal is crash-safe for tested process termination on this local filesystem;
full power-loss/storage-controller durability is not certified. Directory metadata
fsync behaviour differs across Windows/POSIX. OneDrive/network/distributed replicas
are not a cross-device locking or account-wide ledger. Cloning/resetting the
repository could bypass a local authority boundary and must not be used to rerun.
There is no automatic recovery from disk corruption or disputed provider billing.
Linux locking/runtime remains unverified, not inferred from Windows tests.

Only non-secret response content and selected identifiers are logged; authorization
headers/API keys are never serialized. Raw future provider error text should be
reviewed before external export in case a provider echoes sensitive information.
All current observations are transport-free synthetic records.
