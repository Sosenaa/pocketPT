# PT-010 local testing cap mode

This backend setting is **off by default**. It changes only the cumulative historical approval count and shared reservation ceiling for a named test account. It does not change the explicit in-app paid job request, the per-job USD 1.19625 reservation, the provider request limit, accounting, concern holds, acceptance, or account ownership. It never treats a zero or invalid budget as unlimited.

## Server settings

- `POCKETPT_TRAINING_TEST_CAP_BYPASS=1` enables the exception.
- `POCKETPT_TRAINING_TEST_CAP_BYPASS_USERNAMES=owner_test_username` is a comma-separated list of exact PocketPT account usernames (case-insensitive). An empty list grants no exception. The account must exist in the shared database and be the authenticated owner of the generation job.
- Keep the existing `POCKETPT_TRAINING_SHARED_APPROVAL=1`, `POCKETPT_TRAINING_TEST_BUDGET_NANO=<positive bounded integer>`, `POCKETPT_TRAINING_PROGRAMMES_ENABLED=1` and `POCKETPT_TRAINING_GENERATION_ENABLED=1` gates. Existing legacy equivalents still apply where defined. A zero, negative, malformed or above-hard-max budget disables paid generation.

The mobile client has no bypass setting or request parameter. Do not enable this mode in production under this mission.

## Later operator verification, only after separate approval

1. Configure the server settings and a dedicated test username. Verify only that username is on the list.
2. Confirm the account is signed in, readiness and concern status are current, and each paid job is explicitly requested in app.
3. Use provider-free synthetic fixtures locally to check the fifth approval, spending beyond the nominal cumulative ceiling, other accounts, zero budget and same-key retries. Inspect the actual provider accounting ledger after any separately authorised deployment test.
4. Disable by setting `POCKETPT_TRAINING_TEST_CAP_BYPASS=0` or removing it, then verify the cumulative gate again. Retain all historical approvals and costs.

No production activation, deployment or paid provider call was performed for this change.
