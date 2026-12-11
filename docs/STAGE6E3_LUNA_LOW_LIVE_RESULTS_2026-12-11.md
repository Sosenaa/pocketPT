# Stage 6E.3 Luna Low live pilot — stopped at usage accounting

11 December 2026. Scope `stage6e2-luna-low-v1`, maximum approved USD0.50.
One initial request completed; seven UNRUN. No retry, repair, continuation,
fallback, Medium call or numerical construction. Hypertrophy gate CLOSED.

## Observed execution

Same-day official model/pricing/API/Structured Outputs documentation matched the
frozen preflight. Source digest
`fdc1eae1392465d1441e929b806a6d17a43a6dae858efb961111f11cb2410078`, manifest
`fad0a9222dc81c56e2eb3268753d80afb2b92b166c1172ccae9747af68bed6b5`, Python3.14.8,
OpenAI SDK2.28.0, SciPy1.18.1 and NumPy2.5.5 verified. Key presence checked without
disclosure. The new live journal did not exist before consumption. The owner brief,
fresh public/local checks and exact operator invocation are retained.

Approval `stage6e2-owner-low-20261211-01` was consumed once by the existing frozen
adapter/CLI. BALANCED r1 returned HTTP200, model `gpt-6-luna`, completed status,
requested/reported reasoning effort low, default service tier and a V3 strategy.
The exact response/request and five-event durable journal are retained. No frozen
implementation, prompt, schema, workload policy, optimiser or validator was changed.

| Slot | Disposition | Construction |
| --- | --- | --- |
| BALANCED r1 | Provider completed; frozen usage accounting rejected | Not reached |
| BALANCED r2 | UNRUN | Not reached |
| LOWER r1 | UNRUN | Not reached |
| LOWER r2 | UNRUN | Not reached |
| REGIONAL r1 | UNRUN | Not reached |
| REGIONAL r2 | UNRUN | Not reached |
| BEGINNER r1 | UNRUN | Not reached |
| BEGINNER r2 | UNRUN | Not reached |

## Failure layer and root cause

`experiments/stage6e2/config.py:usage_cost` rejects any nonzero value in
`cache_write_tokens_details`. The provider reported3,646 valid30-minute cache-write
tokens and zero12-hour tokens. The first error was
`usage_invalid: Nonzero/unknown cache TTL billing needs separate pricing review.`
The strict guard ran before strategy text parsing/compilation and construction.
It stopped the scope and retained the full reservation exactly as reviewed.

Post-stop official documentation confirms default30-minute cache writes cost1.25x
ordinary input; write pricing replaces the uncached rate rather than adding a fee.
The observed nonzero TTL breakdown is documented normal provider data, not evidence
of malformed tokens or bad coaching.
[Official prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching).

This exposes a preparation coverage gap. Successful recorded fixtures used cache
write counts but omitted a nonzero TTL breakdown; they did not demonstrate live
compatibility with the normal30-minute usage shape. Existing guard behaviour was
not changed or bypassed, and no accounting reconciliation was forced after failure.
Future compatibility work requires separately authorised offline review/regressions.

## Actual reported tokens, timing and cost

| Measure | Observed value |
| --- | ---: |
| Input tokens |3,649 |
| Ordinary input tokens after disjoint cache shares |3 |
| Cached input/read tokens |0 |
| Cache-write tokens |3,646 |
|30-minute /12-hour writes |3,646 /0 |
| Total output tokens |194 |
| Reasoning tokens included in output |0 |
| Nonreasoning output remainder |194 |
| Provider total tokens |3,843 |
| Output allowance |25,000 |
| Dispatch-to-response interval, including local guards/client setup |6.910819s |
| Frozen adapter failure execution interval |7.692439s |
| Whole operator interval |12.296686s |
| Numerical construction time |Not reached |

No private reasoning was requested, retrieved or reconstructed. Reported zero
reasoning tokens is an observation for this response, not proof that low reasoning
always uses zero tokens or that reasoning quality is known.

At the documented default standard rates, the post-stop arithmetic is:

`3 ×$0.10/M +3,646 ×$0.125/M +194 ×$0.50/M = $0.00055305`.

This is a provider-usage/public-rate calculation, NOT a reconciliation accepted by
the frozen ledger and NOT an invoice. A10% regional-premium arithmetic upper quote
would be$0.000608355; actual regional billing was not queried.
[Official Luna pricing](https://developers.openai.com/api/docs/models/gpt-6-luna).

The ledger therefore still accounts **$0.309375 as the retained conservative
reservation**, not as actual expenditure. Accepted ledger usage-derived cost is
null. Headroom against that retained reservation is$0.190625. Nominal remaining
allowance against the standard-rate calculation is$0.49944695, but neither amount
is spendable under this stopped single-use approval. No unused allowance transfers
to Medium or another run. Actual invoice expenditure is unconfirmed.

The194 output tokens are far below the25K allowance: this was not output exhaustion.
Historical mini pilot usage was3,926 input +387 output at$0.0008211. Different
requests, interfaces and output lengths prevent a controlled model-cost conclusion.
No actual repeat or Medium comparison exists; recorded/mock token examples are not
included as real expenditure. Cost alone cannot select a model.

## Strategy quality and limits of assessment

The original live response proposes upper/lower/upper/lower on the four committed
days, with empty optional exercise/family preferences and concise generic rationale.
It does not repeat independent priority/maintenance facts or invent calibration
references. The split is coherent as a possible structure for the frozen balanced
intermediate profile; one generic response does not establish individualised
exercise selection or superior coaching.

After the stop, an explicitly labelled OFFLINE audit replayed the exact original
text through unchanged schema/semantic/compiler checks: valid, with no correction.
SDK/network/database/optimiser access was blocked. This was NOT a live first-pass
validation milestone and did not resume execution. Its complete compiled strategy
is retained as `post-stop-offline-audit.json`, not a completed live prescription.

Live structural/semantic processing, numerical construction, committed-day outcome,
independent prescription checks and contextual quality assessment were NOT REACHED.
No live workload distribution, exercise doses, fatigue balance, timing, warmups,
RIR/rest, calibration loads or roadmap quality can be judged. No successful live
workout exists to render. Readable retained baselines are marked NOT LIVE.

The AI's day-purpose choices differ from the retained lower-first baseline and
would influence construction constraints; empty preference arrays add no AI ranking
or family influence. Dose, phase, eligibility, recovery and workload authority stay
with Python. The post-stop compiled v2 equals a retained authored upper-first
control, but that historical programme cannot substitute for a new live result.
See [detailed comparison](STAGE6E3_LUNA_LOW_COMPARISON_2026-12-11.md).

## Evidence, integrity and recommendation

Complete raw response/request, exact athlete, source/environment/preflight identities,
consumed approval, journal, operator scripts/markers, slot outcomes, audit,
comparisons, complete retained baselines and blank strategy-only reviewer packet
are retained under `docs/fixtures/stage6e3-low-live-2026-12-11` and in the standalone
technical review ZIP. Original twelve C2 packets remain byte-identical/unassessed.
No professional review or physiological effectiveness is claimed. Prior368 backend
and218 prototype regression results remain historical readiness evidence; a new
full regression suite was not rerun for this unchanged frozen execution.

**Defer Luna Medium.** First review the documented default-cache usage compatibility
gap offline, preserving conservative accounting and stop conditions. Any source
correction or further paid run needs separate owner authorisation and new evidence.
Do not resume this approval, spend its remainder or automatically run another model.
Programme quality, repeated-profile consistency and qualified-coach assessment
remain untested. No production integration/replacement, branch push, deployment,
database migration, Expo release or new discipline occurred. Gate CLOSED.
