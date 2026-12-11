# Stage 6E.6 — controlled Luna Medium live comparison

11 December 2026. Local review branch `codex/stage6e6-luna-medium-comparison`.
Test-only correction milestone `5dc912c`; frozen live engine unchanged.

## Actual result

**Eight independent initial Medium requests completed, producing eight
programmes that passed all existing mandatory pipeline checks on first pass.**
All remain `awaiting_qualitative_review`. No retry, repair, continuation after a
failure, fallback, Low rerun, additional profile or paid critique occurred.
The hypertrophy acceptance gate remains **CLOSED**.

New single-use approval `stage6e2-owner-medium-20261211-01`, cap US$0.50, is
consumed/completed. Its unused allowance is not authorisation for further calls.
Invoice not retrieved. Standard provider-usage-derived expenditure was
**US$0.004876470**, conservative journal accounting **US$0.005364118**.

## Pre-execution verification

The owner first authorised correcting the obsolete historical whole-private-file
hash test. [Correction report](STAGE6E6_LEDGER_REGRESSION_CORRECTION.md) retains
the exact old failed source/result, strengthened historical-prefix/evidence
assertions and 20 adversarial cases. No production or experimental live ledger
implementation was modified, no journal rewritten and no reservation released.

Before paid execution:

| Check | Actual outcome |
| --- | --- |
| Complete prototype suites, including new adversarial cases | 265 passed, 227.884s |
| Existing backend suite with isolated DB/no network transport | 368 passed, 125.592s |
| Exact frozen source and environment | PASS |
| All eight Medium/Low substantive request comparisons | Identical except reasoning effort |
| Original five-event history, 47-event Low checkpoint, old run states/files | Preserved |
| All 95 Stage6E.5 retained evidence files | Byte/hash-identical |
| Same-day official model/pricing documentation | Matched frozen configuration |
| API key presence | Present; value never logged or exported |
| Corrected original 30m cache-write arithmetic | 553050 standard /608355 conservative nanoUSD |
| New approval identity and cap/reservation | Unique; US$0.50 /US$0.309375 per request |

Two failed backend-wrapper runs are preserved separately: each had four harmless
SDK-constructor intercept failures, not application regressions; the first also
failed Windows temporary-directory cleanup because its CWD was inside the
directory. The corrected wrapper allows construction with a dummy key, blocks
HTTP/socket transport, restores CWD and passes the unchanged application tests.
Those failed runs were not relabelled as successes. No application test was edited.

Frozen implementation SHA256:
`06984ae9195f72b335f4c28fc9e21d55c54398a732583c92ac4a1bcf5f791572`.

Fresh corrected Medium manifest SHA256:
`97e3ce16b0746697adecf9e27e4c5b2e76847ad604d9ac94f42026095962f216`.

The authorised test method is outside this frozen implementation/protected set;
its correction does not change the live source identity. New manifest/approval
files were generated; the historical Medium/Low readiness files remain intact.
Environment: Python3.14.8, OpenAI2.28.0, SciPy1.18.1, NumPy2.5.5.

Same-day official [model documentation](https://developers.openai.com/api/docs/models/gpt-6-luna)
and [pricing](https://developers.openai.com/api/docs/pricing) were reviewed. The
frozen model, Medium reasoning support, Responses/Structured Outputs support,
text/cache rates, context/output ceilings and premiums matched. No access probe
or extra paid compatibility call was made. Original prompt/schema/athletes/domains,
commitments, catalogue, optimiser, workload and independent quality rules stayed
unchanged. Removing only `reasoning` makes every paired request body equal.

## Slot results and numerical search

All eight: exact requested/reported model `gpt-6-luna`, requested effort `medium`,
default tier, completed provider status; schema and semantics PASS; independent
validation PASS; contextual issue list empty; exact committed days PASS; no
acceptance/publication. Structural success is separate from qualitative review.
Successful first passes8; repaired outcomes0; provider failures/rejections,
infeasible, clarification and UNRUN dispositions0.

| Slot | Weekly working sets | Active-day calculated minutes | Constructor s | Solver termination | Relative gap |
| --- | ---: | --- | ---: | --- | ---: |
| BALANCED r1 | 55 | 42.5 /38 /44.5 /32.25 | 13.0889 | Time limit | 0.118277 |
| BALANCED r2 | 55 | 42.5 /38 /44.5 /32.25 | 12.1926 | Time limit | 0.118277 |
| LOWER r1 | 58 | 47 /34.75 /47 /35 | 12.1794 | Time limit | 0.074127 |
| LOWER r2 | 58 | 47 /37.5 /47 /30.75 | 11.9972 | Solution limit; see below | 0.048967 |
| REGIONAL r1 | 59 | 48.5 /47.5 /39 /31.5 | 12.1387 | Time limit | 0.092042 |
| REGIONAL r2 | 59 | 48.5 /47.5 /39 /31.5 | 12.1726 | Time limit | 0.092042 |
| BEGINNER r1 | 35 | 37.85 /41.1 /33.7 | 12.1347 | Time limit | 0.191300 |
| BEGINNER r2 | 35 | 37.85 /41.1 /33.7 | 12.1328 | Time limit | 0.191300 |

Intermediate: Mon/Tue/Thu/Fri, hard60min. Beginner: Mon/Wed/Fri, hard45min.
No tolerance waived hard availability. All calculated times are within limits;
they are not measured gym durations. Spare time does not itself justify more sets.

Every construction retained one actual solver attempt with a feasible incumbent
and independent validation. Seven report SciPy raw_status1/HiGHS13 (time limit).
LOWER r2 reports **raw_status4**, message “The HiGHS status code was not recognized.
(HiGHS Status16: Solution limit reached)”. The unchanged engine accepts an existing
candidate only through its normal independent/contextual revalidation; that
candidate passed. No status was edited, no rerun occurred, and no new waiver was
added. The wrapper's unrecognised terminal-code presentation remains a runtime
review concern. **None of the eight searches proves mathematical optimality.**
Gaps are solver bounds, not coaching-quality or physiological-effectiveness scores.

## Actual tokens, spending and latency

All input categories are disjoint; cache writes are not an extra additive fee.
Reasoning is included in output totals and is never double billed. Every request
had a durable US$0.309375 reservation before dispatch. Reconciled standard cost
uses the reviewed per-million ordinary/read/30m-write/output rates
US$0.10/0.01/0.125/0.50; conservative accounting adds10% and rounds each request up.
No 12h write occurred. Actual invoice/regional billing is unverified.

| Slot | Input | Cache read | 30m write | Output total | Included reasoning | Standard USD | Conservative USD | Response-path s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BALANCED r1 | 3649 | 0 | 3646 | 379 | 170 | 0.000645550 | 0.000710105 | 7.2078 |
| BALANCED r2 | 3649 | 3646 | 0 | 641 | 401 | 0.000357260 | 0.000392986 | 6.5825 |
| LOWER r1 | 3670 | 0 | 3667 | 702 | 360 | 0.000809675 | 0.000890643 | 7.1738 |
| LOWER r2 | 3670 | 3667 | 0 | 1184 | 782 | 0.000628970 | 0.000691867 | 10.8514 |
| REGIONAL r1 | 3683 | 0 | 3680 | 746 | 478 | 0.000833300 | 0.000916630 | 6.9048 |
| REGIONAL r2 | 3683 | 3680 | 0 | 644 | 372 | 0.000359100 | 0.000395010 | 6.8918 |
| BEGINNER r1 | 3592 | 0 | 3589 | 879 | 663 | 0.000888425 | 0.000977268 | 8.5412 |
| BEGINNER r2 | 3592 | 3589 | 0 | 636 | 410 | 0.000354190 | 0.000389609 | 7.4383 |
| **Total** | **29188** | **14582** | **14582** | **5811** | **3636** | **0.004876470** | **0.005364118** | |

24 ordinary input tokens; 2,175 non-reasoning output-token remainder; 34,999 total
tokens. Only usage totals were analysed; private reasoning was not reconstructed
or interpreted. Frozen output limit25,000 includes reasoning, not visible text
alone. The observed maximum1,184 is not proof of a future worst-case ceiling.

| Paired pilot measurement | Low | Medium |
| --- | ---: | ---: |
| Initial calls /first-pass programmes | 8 /8 | 8 /8 |
| Input /cache-read /cache-write | 29188 /14582 /14582 | 29188 /14582 /14582 |
| Total output | 3485 | 5811 |
| Included reasoning | 853 | 3636 |
| Non-reasoning remainder | 2632 | 2175 |
| Standard usage-derived USD | 0.003713470 | 0.004876470 |
| Conservative accounted USD | 0.004084818 | 0.005364118 |
| Average response-path seconds | 5.9294 | 7.6990 |
| Average constructor seconds | 12.2752 | 12.2546 |
| Complete operator elapsed seconds | 211.245938 | 223.815399 |

Medium's observed standard cost is31.32% higher and average response-path latency
29.84% higher in these eight calls, with about4.26× reported reasoning tokens.
These small sequential pilots are not a population latency/reliability estimate.
Response-path time includes client setup/local guards, not just provider latency;
operator time also includes compilation, revalidation and durable evidence writes.
Cost does not determine the preferred reasoning level; see the coaching analysis.

## Post-run integrity and evidence

The canonical journal now contains89 events: the sealed47-event Low checkpoint
plus42 new Medium events. The original five-event bytes and47-event bytes are
exact prefixes; both prior run states/folders and the old unresolved reservation
are unchanged. The mini journal and all retained Low evidence hashes are unchanged.
No frozen source or test-only helper drift occurred during execution.

After the Medium append, **47 accounting/history tests passed in15.780s**, and
**12 evidence consistency checks passed in7.583s**. These read-only checks block
SDK/network/DB/new solves and verify exact requests, raw hashes, strategy
recompilation, independent Decimal cost/cap, day/time checks, complete typed-set
rendering, paired packet identities, source scope and closed acceptance state.
Preflight265/368 results and all earlier failed sources/logs remain separately
identified. No test failure or failed attempt has been removed.

All eight complete readable Medium programmes, matching Low/manual programmes,
workload/regions, compiled choices, raw envelopes, attempts/gaps and full independent
findings are retained in `docs/fixtures/stage6e6-medium-live-2026-12-11/` and the
standalone ZIP. Eight A/B neutral comparison packets contain complete prescriptions
and athlete requirements, with the mapping separate and qualified-review fields
unfilled. No paid critique or fabricated professional assessment occurred.

## Recommendation and restrictions

[Matched coaching comparison](STAGE6E6_LOW_MEDIUM_COACHING_COMPARISON.md) finds
coherent structure in both configurations and more identical repeat programmes
with Medium, but no demonstrated overall coaching-quality improvement. Recommend
**Low as the provisional development/evaluation preference**, pending genuine
qualified comparison. This is not a production model/configuration change or a
claim that Low is universally superior. Medium's extra reasoning did not resolve
the Python-owned regional, order, unit and roadmap questions.

[Prioritised proposals](STAGE6E6_REVIEW_PROPOSALS.md) are review material only.
No optimiser, prompt/schema, policy, catalogue, progression or acceptance threshold
was changed in response to these programmes. No production integration/model
replacement, deployment/push, database migration, Expo release or additional sport
occurred. Future work/spending requires separate owner scope; gate CLOSED.
