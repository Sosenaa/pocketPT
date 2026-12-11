# Stage 6E — recommended commands and proposed approval

**Preparation only. No paid execution is currently authorised.** Read the
[readiness report](STAGE6E_READINESS.md), [ledger specification](STAGE6E_LEDGER_SPECIFICATION.md),
[evaluation protocol](STAGE6E_EVALUATION_PROTOCOL.md) and
[model preflight](STAGE6E_MODEL_PREFLIGHT_AND_MIGRATION.md) first.

## Safe inspection now

From the repository root with the existing backend virtualenv:

```powershell
.\backend\.venv\Scripts\python.exe -B -m experiments.stage6e.cli
```

This verifies frozen source, profiles, requests and public-preflight assumptions,
and displays an **ungranted** approval template. It does not create an SDK client,
read the API key, call an endpoint or generate a programme. The retained copy is
`docs/fixtures/stage6e/approval-template.UNGRANTED.json`. Its false approval is
intentional; do not edit it into permission without separate owner authorisation.

## Proposed owner spending request

Authorise, separately and explicitly, **up to US $0.05 total** for one serial run
of the eight frozen initial strategy slots, **GPT-4o-mini only**, in this order:
BALANCED r1/r2 → LOWER r1/r2 → REGIONAL r1/r2 → BEGINNER r1/r2.
No automatic retries, live critique, paid repairs, additional profiles, fallback,
policy/prompt/solver changes, production integration or deployment. The cap and
stop conditions override completion of all eight. All successful prescriptions
remain awaiting qualitative review and unpublished.

This question comes from the [owner's Stage 6E brief](POCKETPT_STAGE_6E_INSTRUCTIONS.txt),
which explicitly says: “Request explicit owner approval before any live API execution.”
The preparation instruction and historical spending permissions do not supply it.

An illustrative eight-call cost at 4,000 input and 900 output tokens is $0.00912.
Those counts are not measured live usage. Worst-case reservation is $0.01974 per
request; eight unresolved/full-context calls would exceed the cap. The runner stops
instead of exceeding $0.05. Critique and repair cost allowances are **zero**.

## Only after separate approval

Retain the owner's explicit instruction. Review current public pricing/retirement
facts again if the date has changed. The runner requires a same-day reviewed
preflight, matching tested environment and unexpired pre-retirement approval.
This does not require a successful remote generation before approval: remote
schema/account acceptance is tested by the first authorised request itself.

Create a new owner-attested approval file under disposable evaluation storage
using the current template, binding its exact manifest/code/environment/preflight
hashes and agreed integer cap. Use a unique identity such as
`stage6e-owner-20261211-01`, with an explicit owner attestation and short expiry.
Do not commit credentials or paste the API key into chat. The CLI reads
`OPENAI_API_KEY` from the local process environment only; it does not load .env.

Recommended command **after** that approval and local file preparation:

```powershell
.\backend\.venv\Scripts\python.exe -B -m experiments.stage6e.cli --execute-live --approval-file .training-evaluation/stage6e-owner-approval.json --approval-id stage6e-owner-20261211-01 --maximum-usd 0.05
```

Both CLI identity/cap must exactly match the granted file. All other scope comes
from the immutable manifest, not CLI overrides. HTTP target is explicitly the
standard OpenAI endpoint, SDK retries zero, HTTP environment proxy settings ignored.
No credentials or authorization headers are written to evidence.

Each slot retains request, complete raw response body, metadata/usage, parsed
strategy, full construction before comparison, final independent/quality result,
roadmap explanation and C2/D/repeat comparisons. No favourable critique is supplied.
Review the complete output and failure classification before any later proposal.

## Failure and restart

Do not rerun the live command, reset/delete the journal, change an approval ID to
continue, or retry a failed slot. Single-use approval and claimed-manifest checks
reject those paths. For read/mark-only crash inspection:

```powershell
.\backend\.venv\Scripts\python.exe -B -m experiments.stage6e.cli --recover-inspect
```

Recovery retains pending reservations and marks interruption without dispatch.
A corrupt/torn journal blocks even recovery parsing and needs explicit manual
review. Any correction or subsequent paid verification needs new owner review
and a separately prepared scope; there is no automatic repair or resume command.

## Outstanding gates

No authenticated remote behaviour has been tested. Output completeness at 900
tokens, availability for the owner's account, schema acceptance and useful live
strategic choices remain unverified. Linux/Render compatibility, regional catalogue,
minimum-dose policy, unsupported load units, qualified review of the unchanged
twelve neutral packets and controlled application acceptance remain outstanding.
The hypertrophy gate stays CLOSED. No new sports, application activation or release.
