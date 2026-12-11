# Stage6E.4 targeted accounting correction

11 December2026. Source milestone f4e70fe. Offline only; zero new API spend.

Stage6E.3 returned a valid complete V3 response but stopped before interpretation
because the old guard rejected every nonzero TTL detail. Successful mock responses
had write aggregates without their normal TTL breakdown. The original rejection,
approval and $0.309375 held reservation remain unchanged in the original journal.

Official documentation confirms30-minute writes cost1.25x ordinary input,12-hour
writes cost2.5x, and the two counts are disjoint and sum to aggregate writes. Both
known TTL fields are returned, including zero. Reads exclude charged writes.
[Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching).
Luna's standard rates remain$0.10 input,$0.01 cached,$0.125 default writes and$0.50
output per million tokens; long-context and regional premiums are unchanged.
[Luna model](https://developers.openai.com/api/docs/models/gpt-6-luna).

## Narrow change

`experiments/stage6e2/config.py::usage_cost` now requires exactly the recognised TTL
identities, nonnegative INTEGER counts (booleans rejected), and TTL sum equal to
aggregate writes. Cached+write shares cannot exceed input; ordinary tokens are the
remainder. Nonzero12-hour writes remain unsupported and fail even when sums agree.
They are never billed at the30-minute rate. Unknown fields fail even if zero.

When aggregate writes are zero, an absent OPTIONAL TTL object means zero writes.
A supplied malformed/incomplete object still fails. Nonzero writes require an
explicit consistent breakdown: no duration inference from missing metadata.
The formula, output/reasoning accounting, context/output bounds, existing long-input
premiums,10% protective upper bound and$0.309375 reservation are unchanged.

The only other existing source edit is the representative test fixture: it now
includes its correct30-minute/zero12-hour split. Original fixture/source bytes and
historical journals are retained, not rewritten. No model, prompt, schema, compiler,
adapter, scheduling, optimiser, workload, validator, application or database changed.

## Independently verified exact case

| Category | Tokens | Rate per million | Cost nanoUSD |
| --- | ---: | ---: | ---: |
| Ordinary input |3 |$0.10 |300 |
| Cached reads |0 |$0.01 |0 |
|30-minute writes |3,646 |$0.125 |455,750 |
| Total output, including0reasoning |194 |$0.50 |97,000 |
| Standard total | | |553,050 |
| Protective10% upper bound | | |608,355 |

Independent Decimal arithmetic matches the corrected implementation. Output
reasoning is included once; nonreasoning remainder194. This accepted calculation
belongs ONLY to a new disposable OFFLINE replay journal. It is not a retroactive
reconciliation of the real stopped pilot and not a new provider charge/invoice.

## Verification and retained failures

27 new accounting/full-envelope checks plus all218 prior prototype tests:245 pass
in193.002s. Backend:368 pass in108.891s. Tests cover ordinary/cached/write/mixed/zero
input, explicit breakdowns, bad types/sums/identities, nonzero12-hour rejection,
reasoning, long-context premiums and exact worst-case reservation equality.

The first245-test run retained one error in a new deliberately no-solve probe:
it returned raw=null; the actual unsolved C2 result omits raw. The probe was corrected
to the actual constructor shape. No production/adapter guard was changed to pass.
Historical-journal regression now always checks versioned archived evidence and,
when present, the owner's operational journal. First source/log/journal remain.

The first readable exporter requested RIR from legacy targets; actual typed sets
own that field. The renderer now reads typed_prescription.sets. Failed exporter
source/log are retained. No prescription content or numerical construction changed.

The entire ORIGINAL raw response passed the unchanged model identity, default tier,
completeness, output-item, closed V3, semantic/compiler, numerical, independent,
contextual and committed-day checks through a recorded-response adapter. One fresh
solve ran13.601886s; no baseline constructor was injected. See the verification and
complete programme. This is OFFLINE replay of a genuine recorded strategy, not an
uninterrupted successful live pilot. All programmes remain unaccepted; gate CLOSED.
