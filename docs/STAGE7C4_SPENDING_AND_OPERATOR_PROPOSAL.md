# Stage7C.4 — ungranted execution and spending proposal

12 December 2026. **Preparation only: no paid execution authorised.**

| Quantity | Exact conservative reservation |
| --- | ---: |
| One provider request | USD0.598125 |
| Complete draft/check/final pair | USD1.196250 |
| Two attempts per reasoning scope | USD2.392500 |
| Four attempts / eight requests combined | **USD4.785000** |

The USD1.50 target with USD0.75 per configuration cannot reserve the first complete
interaction in either scope. The adapter therefore stops before the first dispatch
under those caps. It does not reduce reservations or assume the first call will be
cheap enough to fund the second. This is a guaranteed-capacity bound, not an
estimate that the API will actually charge USD4.785. Previous observed token costs
are not substituted for the reviewed worst-case reservation.

Each request retains25,000 output tokens including visible output, tool arguments
and reasoning (reasoning counted once). The reviewed bound reserves the full
1,050,000 input context at the higher12-hour cache-write rate, long-input multiplier,
25,000 output at the long-output multiplier, then10% regional upper allowance.
Thus repeated original context, returned reasoning/function-call content, tool
arguments and tool-result tokens are covered independently on request two. No
cache-read discount is assumed. Standard per-million USD input0.10, cached0.01,
30-minute writes0.125,12-hour writes0.25, output0.50; known TTLs must be disjoint and
sum to aggregate writes. Unknown billable dimensions stop with reserve retained.
[Pricing](https://developers.openai.com/api/docs/pricing),
[model bounds/premiums](https://developers.openai.com/api/docs/models/gpt-6-luna),
[reasoning budget](https://developers.openai.com/api/docs/guides/reasoning).

Full paired reservation is durable before request one; each request receives its
own fsynced reservation. Only validated provider usage reconciles dispatched cost.
Unexpected interruption/protocol/accounting failure retains uncertain requests
and unspent pair reservation; no auto-resume/reset. Successful pairs free unused
room through their two reconciliations. Initial and final attempts remain within
the separately granted cap. Scopes cannot transfer money or borrow historical
USD1.25/5 proposals or consumed Stage7C.3 residual allowances.

## Separate proposed scopes — both UNGRANTED

* `stage7c4-tool-revision-low-v1`: original Balanced Low then Lower Low; at most two
  attempts, four provider requests, proposed cap USD2.3925.
* `stage7c4-tool-revision-medium-v1`: original Balanced Medium then Lower Medium;
  same limits, independent proposed cap USD2.3925.

Use Low first; deliberately review its operational disposition before any separately
approved Medium run. No paid runs, revision repairs, third requests or live critique
are authorised by this document. A smaller cohort/cap is a separate owner decision;
do not silently omit or change profiles to fit the target.

Frozen manifests contain exact first requests, strict schemas, historical hashes,
screening receipts, source and environment bindings. The final request cannot have
an honest exact byte hash before a real first response exists: its deterministic
assembly rules, limits and source are frozen now; raw call/result identities and
the actual request hash must be recorded and independently checked before the
authorised second dispatch. No invented call IDs or pre-written model draft is
presented as a frozen live result.

## Operator procedure for future separate approval

1. Review readiness, tool/screening contract, original outputs and this spending
   discrepancy. Obtain explicit owner approval of exact new scopes/caps/identities.
   Current templates remain approved=false and have no usable expiry/attestation.
2. On the execution day, recheck official docs, exact source/environment, original
   responses/authority, canonical journal and absence of active/consumed conflicts.
   Refresh/review dated manifests if the day/environment changes. Never backdate.
3. `python -B -m experiments.stage7c4.cli check --effort low` is read-only; it does
   not check a key or construct a client. Use the reviewed backend virtualenv.
4. Only after approval, provide the key in the process environment without copying
   it into chat/evidence. Explicit `execute --effort ... --approval <approved-file>
   --confirm-paid-execution` claims the one new scope. No automatic Medium switch.
5. Retain exact requests, raw responses, arguments/results, final validation,
   duration/usage/cost/latency and all interrupted/rejected outcomes. Final proposals
   remain unaccepted even if numerical checks pass; incomplete screening blocks
   alpha activation. Never retry/reset a consumed scope.

Linux execution, app integration, owner alpha activation, deployments, migrations,
pushes, model replacement and Expo releases are outside this preparation authority.
