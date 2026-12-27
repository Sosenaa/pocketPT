# Initial hypertrophy generator simplification

**Status: provider-free PASS; live programme quality pending one separately approved run.** Changes are in the existing PocketPT initial generator. No progression logic, deployed service, production database, saved programme or sealed Stage 8.4 evidence was changed.

## Simplified

- One structured Responses request now returns both roadmap and initial prescription. A second request is possible only after a **substantive independent Python mandatory validation failure**, carries the exact findings, and must retain the original roadmap. No automatic further retry, repair loop or acceptance was added.
- The request sends one compact copy of athlete facts, screening, eligible exercise metadata, session purposes/times and workload ceilings. The brief and schema are no longer duplicated inside the prompt input. The prepared initial request is **36,038 bytes**, versus **101,233 bytes** for the former draft request in the prior isolated run. The comparison is request size, not a measured token or quality improvement.
- New initial generation exposes **all 63 equipment-eligible exercises** in the prepared full-gym case, subject to explicit avoids; the old model-facing pool had 42. Canonical catalogue metadata supplies each selected exercise's role before the unchanged `assess` validator runs. The model still owns exercise identity, order and working dose.
- The instruction now targets preferred session minutes and requires a concrete explanation for use of authorised flexibility. The existing 20% hard ceiling remains independent. No volume minimum or artificial total cap was introduced. Better duration adherence is **not established** until the next actual output is reviewed.
- New approvals reserve at most **two × USD 0.598125 = USD 1.19625**; one request is expected when the first prescription validates. Per-request accounting, unknown-dispatch reservation, stop-on-protocol-failure, explicit approval, recorded raw responses and separate acceptance remain. Candidate and accepted-plan provenance record contract `initial-prescription.2` and the actual one or two request IDs/count. Historical three-request candidates keep their old catalogue and provenance interpretation.

## Deleted or retained for compatibility

- Deleted from the active generator: the separate roadmap call, forced diagnostic tool call, unconditional final call, roadmap-only prompt/schema constants, and their three-request accounting assumptions. The former tool check is replaced by the same independent Python `assess` on the first complete proposal.
- Retained the sealed `frozen.py`, `catalogue.py`, `suitability.py` and `coaching_brief.txt` bytes and their manifest. Their historical catalogue path remains callable for stored candidates and exact replay; the current initial generator no longer calls its candidate reducer or old brief. The authority export is still used by an existing API route, so it was kept.

## Focused verification

- **PASS:** 24/24 provider-free mobile generation tests, including combined input, one-request success, one bounded correction, role derivation, no grant/no dispatch, unknown reservation, duplicate provider ID, readiness concern and explicit acceptance.
- **PASS:** 10/10 previously affected shared-account and budget regressions after updating the request-count and grant expectations; historical four-output frozen parity and current acceptance were retested successfully. `test_shared_alpha` also passed 4/4. Final source compilation and `git diff --check` passed.
- **Limit:** Mocked responses prove contract and persistence behavior, not the coaching quality of a new real programme. Preferred-duration adherence and exercise selection require the single prepared live run and qualified review. The 20% flexibility and existing human review gate remain.

## One prepared follow-up, no dispatch

An isolated synthetic intermediate profile has exactly one [prepared job](../.training-evaluation/initial_simplified_20261221/prepared-summary.json) and its [complete proposed initial request](../.training-evaluation/initial_simplified_20261221/prepared-request.json). Start date: **22 December 2026**. Model: `gpt-6-luna` Low. Maximum: **two paid requests, USD 1.19625 total reservation**. Current state: `awaiting_authorisation`, **zero approvals and zero provider calls**. The request and changed source hashes are recorded in the prepared summary. A fresh explicit spending approval for this exact scope is required before execution; no historical allowance is reused.
