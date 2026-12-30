# PT-010 global private-alpha testing mode

`POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE=1` is an explicit, server-side testing switch. It is off by default. While enabled, every authenticated PocketPT account, including an account registered after the switch is enabled, can request a bounded generation job without an account allowlist or an account-specific operator grant. Historical approval slots and cumulative shared spending are not generation blockers in this mode. The old `POCKETPT_TRAINING_TEST_CAP_BYPASS` and `POCKETPT_TRAINING_TEST_CAP_BYPASS_USERNAMES` settings have no effect.

The operator must still set the global `POCKETPT_TRAINING_PROGRAMMES_ENABLED=1`, `POCKETPT_TRAINING_GENERATION_ENABLED=1` and `POCKETPT_TRAINING_SHARED_APPROVAL=1` gates. Testing mode does not require `POCKETPT_TRAINING_TEST_BUDGET_NANO`; the normal positive, bounded budget becomes mandatory again when testing mode is disabled. Acceptance remains separately gated by `POCKETPT_TRAINING_ACCEPTANCE_ENABLED`. All modes require an authenticated account, current assessment and readiness, resolved concerns, and an explicit in-app generation request.

Each initial job still creates a durable, account-owned approval with exactly `1196250000` nano-USD reserved for at most two provider requests. Per-request reservation and accounted cost, model constraints, request-key replay, active-job concurrency, safety holds, independent candidate validation and explicit acceptance are unchanged. No historical approvals or costs are deleted when the switch changes state. While the mode is on, cumulative spending has no software ceiling, so the operator must monitor usage and turn the switch off to restore normal restrictions.

## Operator procedure

1. In the Render service's Environment page, set `POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE=1` and retain the three global gates above only for an authorised testing period. Remove the obsolete username bypass variables. Do not put a username or testing-mode parameter in the mobile client.
2. Check that each new account can register, complete its own readiness flow and request a programme. No per-account operator setup is required. Check a second account, same-key retry and parallel requests against the account-owned job ledger. Use mocked providers for local verification.
3. To end testing, set `POCKETPT_TRAINING_PRIVATE_ALPHA_TEST_MODE=0` or remove it. Normal historical approval slots and the positive `POCKETPT_TRAINING_TEST_BUDGET_NANO` cumulative ceiling apply again. Keep all prior approvals, costs and logs.

No production environment setting, paid provider request or deployment was made for this correction.
