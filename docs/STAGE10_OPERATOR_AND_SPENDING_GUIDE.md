# Stage 10 — Isolated preview operator guide and first-owner spending proposal

## Provisioning (requires separate hosting and data-transfer approval)

Use only `deploy/private-alpha/render.yaml` to create the NEW
`pocketpt-private-alpha` service. Never change the existing `pocketPT` service.
The proposed branch is `codex/stage9-private-alpha-foundation`, not `main`.
Disable Vercel preview deployment for this branch before an authorised push;
check that production Render remains bound to main. No push has been performed.

Use the existing repository requirements, Python 3.12.9 and Gunicorn. A disk must
be mounted at `/var/data`; an ephemeral free service does not preserve the SQLite
spending ledger or workout history across service restarts.

The optional operator export command reads the actual isolated preview, creates
a NEW private environment file inside that store directory, prints no secrets and
refuses to overwrite an existing destination:

```powershell
$env:PYTHONPATH = 'backend'
.\backend\.venv\Scripts\python.exe -B -m coaching.private_alpha.bootstrap export-environment --store .private-alpha/owner-preview/alpha.sqlite3 --output .private-alpha/owner-preview/render-owner.env
```

Do not execute the export/upload until approved. The file contains the existing
login hash and actual saved assessment/readiness; it belongs only in the new
service's private environment, never Git, Expo, chat or a technical review ZIP.
The exporter generates independent session/operator secrets. Generation and
acceptance initially remain disabled. Do not copy production environment groups,
production databases or production session secrets.

After verified initial bootstrap, remove only the bootstrap assessment/screening
environment values from the new service; the persisted store is authoritative.
Do not remove the actual disk or reset journals. Subsequent startup preserves the
existing store and stops uncertain in-flight jobs without resuming them.

## Verify before mobile publication

Run the focused alpha tests under Linux with network/SDK blocked by the test
fixtures. Verify authenticated ownership, HTTPS enforcement, anonymous health,
server-side generation/acceptance locks, a restart with persisted synthetic facts,
and the synthetic complete app journey. Use a disposable synthetic store, not the
owner store. Do not claim a local Windows test as Linux verification.

The server starts using `bash deploy/private-alpha/start.sh`. Exactly one worker
is required. An abnormal restart retains uncertain reservations for review.
Record the actual deployed source commit and health response. No paid request is
needed to verify connectivity or login. Check production service identity remains
unchanged.

Only after the isolated backend is verified, configure the private Expo profile
with its actual origin in `EXPO_PUBLIC_ALPHA_API_URL`. This variable is public;
no API key, hash or operator secret belongs in any `EXPO_PUBLIC_*` value.

```powershell
cd pocketpt-mobile
$env:EXPO_PUBLIC_PRIVATE_ALPHA = '1'
$env:EXPO_PUBLIC_ALPHA_API_URL = 'https://THE-VERIFIED-ALPHA-SERVICE.onrender.com'
npx --yes eas-cli@28 build:inspect --platform android --stage archive --profile private_alpha --output ../.training-evaluation/stage10/final-upload-inspection
# Inspect every upload filename before submitting the authorised internal build.
npx --yes eas-cli@28 build --platform android --profile private_alpha
```

Persist the same nonsecret backend origin in the EAS `preview` environment for
remote config evaluation. The alpha flag exists only in the `private_alpha`
profile. Never submit this variant to a public store, change the original preview
API URL or publish onto its release channel. Verify free build allowance again
before dispatch. If additional charges are required, stop for approval.

## First actual owner programme: proposal, NOT spending authority

- Model: **gpt-6-luna**, low reasoning only.
- New prepared owner job from actual saved assessment, dated readiness and future
  start; exact assessment/history token and input digest.
- At most **three** provider requests: strategic roadmap, diagnostic draft,
  final prescription. At most **25,000 reasoning/output tokens per request**.
- Reserve **USD0.598125 per request**, **USD1.794375 total** before starting.
- Proposed new owner cap: **USD1.794375 maximum**, no residual approval reuse.
- No retry, repair, fallback, critique call, extra tool or automatic activation.
- The complete raw responses and any failed attempts remain private in the store.
- Actual usage accounting includes cached and cache-write detail and the reviewed
  conservative premium. These are usage-derived estimates, not provider invoices.

The old Stage 8.4 paired cap cannot be reused. The additional roadmap-first
request is explicit here. Actual cost depends on input/output/reasoning usage;
the reserve is a ceiling, not a prediction. Official model/accounting reference:
[Luna model documentation](https://developers.openai.com/api/docs/models/gpt-6-luna).
Verify current official prices and request compatibility again before new approval.

Once the owner separately authorises this exact cost/scope:

1. Owner prepares the request in the app. Preparation itself never pays.
2. Operator reads `/api/private-alpha/operator/jobs` with the separate backend-only
   `X-Alpha-Operator` header, verifies job digest/actual source and current public
   API documentation, and records the real owner authorisation reference.
3. Operator posts `/api/private-alpha/operator/approve` with that exact job ID,
   unique new approval ID, cap `1794375000` nanoUSD, expiry within 24 hours and
   authorisation reference. Never print its secret header or reuse a consumed ID.
4. Enable generation ONLY on the isolated service, then the owner explicitly
   confirms **Generate my programme**. No background start occurs on prepare/grant.
5. Review the complete proposal, unresolved questions/concerns, measurement units
   and current readiness. Unblock acceptance only after environment verification;
   the owner must record individual review and explicitly accept. A failed or
   incomplete outcome does not automatically retry.

## Pause, rollback and history

The app's **Pause private alpha** persists the kill switch. History remains
readable; no new edits or requests are accepted. Operator re-enabling requires
explicitly restoring the private service flag and paused state through the existing
operator workflow, never clearing spending journals or consumed approvals.

The history screen can route back to an earlier accepted programme. It preserves
dated actuals, prescriptions and review events; it does not restore old database
bytes over newer workout history. For incident recovery, use the store snapshot
utility and restore to a NEW destination first, review the history and retained
spending reservations, and only then change the isolated service's routing.

Never delete a volume, overwrite the real owner store with a synthetic fixture,
reset approval tables or activate a benchmark programme as an owner programme.
