# Separate model migration proposal — NOT execution approval

Public documentation checked 11 December 2026. Configuration remains gpt-4o-mini;
no alternative model was configured, called, installed as fallback or benchmarked.

The official [deprecations table](https://developers.openai.com/api/docs/deprecations)
lists GPT-4o-mini's API shutdown on 14 January 2027 and recommends GPT-6 Luna.
Public listing does not establish this account's access, future availability or
actual v3 server-schema acceptance.

| Standard text pricing per million tokens | GPT-4o-mini | Proposed GPT-6 Luna |
| --- | ---: | ---: |
| Input | $0.15 | $0.10 |
| Cached input | $0.075 | $0.01 |
| Cache writes | Not separately listed | $0.125 |
| Output | $0.60 | $0.50 |
| Context / max output | 128,000 / 16,384 | 1,050,000 / 128,000 |

Both model pages list Responses and Structured Outputs support. Luna is listed as
the efficient focused-task candidate, not an established superior coach. Its
documented reasoning effort can be set to `none` for a bounded strategy comparison;
mini has no such added parameter. Disclose this model-specific difference rather
than pretending requests are byte-identical. Sources:
[mini model](https://developers.openai.com/api/docs/models/gpt-4o-mini),
[Luna model](https://developers.openai.com/api/docs/models/gpt-6-luna).

## Proposed controlled comparison

After separate owner model/scope/spending approval, use the exact four retained
athletes, v3 decisions, authoritative domain, 900-token output cap, no tools,
unchanged C2 config and independent checks. Two serial initial strategies each per
profile/model: 16 maximum calls, subordinate to the cost cap and stop conditions.
Freeze inputs, schemas, sources and model-specific request options before approval;
use neutral presentation with mapping kept separately. No retries, fallback,
critique or repair. A first hard failure stops execution; unrun requests stay unrun.
Assess first-pass schema/semantic quality, actual programming, supported decisions,
consistency, latency and usage. Qualified review remains necessary; no automatic
model selection from a numeric score.

Planning example only: at 5,000 input and 900 output tokens, mini would be $0.00129
per call; Luna at the higher cache-write rate would be $0.001075. Eight each would
total about $0.01892. These are scenarios, NOT measured tokens or an invoice.

Proposed total cap: **$0.50**, not granted by this document. Full-context conservative
reservation differs materially: mini $0.01974; Luna must include long-context
premiums (above 272K input: 2x input/cache and 1.5x output for the full request),
worst listed cache-write rate, and applicable 10% regional premium. At full listed
context and output cap900, Luna reserve is $0.263175, or $0.2894925 with regional
premium. This is conservative and may stop the comparison before 16 calls. Valid
usage can release only the reconciled difference. Alternatively prepare and verify
a smaller trustworthy token upper bound in a separately reviewed runner; byte size
alone is not an exact token count. No existing mini-priced ledger may account for
Luna. Unknown rates/usage/provider status retain reservation and stop.

Account access, current aliases, rates, shutdown dates, schema support, billing
dimensions and regional settings must be checked again immediately before any
approved run. Historical approvals are consumed or unrelated. Implementing a future
runner/accounting change also requires bounded review; this proposal adds none.
