# Stage9 — local preview, reviewed import and rollback

Run from the repository root. These commands are local only. Do not use production
credentials, users.db, Render, Vercel or Expo. All data stays in a dedicated ignored
`.private-alpha/<preview>/alpha.sqlite3` store. No startup schema migrations occur.

## Preview for the owner's in-app assessment

Stage9.1 adds a one-command launcher for a **normal local terminal**:

```powershell
node scripts/start-private-alpha.mjs
```

It prompts for a separate preview login if needed and checks backend, frontend and
proxy HTTP responses before printing the URL. Keep its terminal open; Ctrl+C stops
its own preview processes. See STAGE91_LOCAL_VERIFICATION.md for the outstanding
tool-environment connectivity issue. Generation and owner activation stay locked.

The equivalent separate-terminal commands are retained below.

Create an empty real-owner preview explicitly (does not activate anything):

```powershell
$env:PYTHONPATH = (Resolve-Path backend).Path
.\backend\.venv\Scripts\python.exe -B -m coaching.private_alpha.cli init --store .private-alpha/owner-preview/alpha.sqlite3
```

Enter a separate preview username and password at the prompts. No personal training
preferences or screening answers are prepopulated. The synthetic browser-test store
is separate; do not enter personal information there or convert it to an owner store.

In a dedicated terminal, set a random per-preview secret without printing it:

```powershell
$env:POCKETPT_ALPHA_SECRET = & .\backend\.venv\Scripts\python.exe -B -c "import secrets; print(secrets.token_urlsafe(48))"
$env:POCKETPT_PRIVATE_ALPHA_ENABLED = '1'
.\backend\.venv\Scripts\python.exe -B -m coaching.private_alpha.cli serve --store .private-alpha/owner-preview/alpha.sqlite3
```

In another terminal:

```powershell
$env:POCKETPT_ALPHA_PROXY = '1'
npm run dev -- --host 127.0.0.1
```

Open `http://127.0.0.1:5173/PrivateAlpha`. Login uses only the new isolated account.
Assessment and readiness are completed inside the app. Saving either creates no
programme. **Acceptance and generation stay locked** in the owner preview CLI.
Both services must remain on loopback; the development servers are not suitable
for public hosting. Browser connectivity is currently unverified in this environment;
do not disable firewalls/protections to make it work.

## Prepare the first individually reviewed programme

1. Save actual assessment and readiness in the app, including selected training
   days and any strict day limits. Do not substitute the retained synthetic profile.
   Unknown readiness is not clearance; reported concerns need appropriate review.
2. A reviewer supplies an actual supported roadmap and future start date. In
   Programme & review, expand “Prepare a provider-free request”, enter these and
   download the exact assessment authority, catalogue, schema and Stage8.4 brief.
   This is a local schema/context export, not a model request or generation.
3. Prepare a complete individual prescription for that authority, using only exact
   catalogue IDs/roles and prescribed warmups/work/rep ranges/rest/RIR. Starting
   loads remain unknown unless compatible actual evidence exists. The JSON must
   satisfy the downloaded schema and binding fingerprints; no validator bypass.
4. Wrap it in `alpha.reviewed-import.v1`:

```json
{
  "version": "alpha.reviewed-import.v1",
  "policy_version": "pocketpt.private-alpha.stage84.v1",
  "assessment_token": "<from saved authority>",
  "start_date": "<reviewed future YYYY-MM-DD>",
  "roadmap": "<replace with exact reviewed roadmap object>",
  "prescription": "<replace with complete downloaded-schema prescription object>",
  "units": {"<each exact exercise key>": "<reviewed supported unit>"},
  "provenance": {"kind": "individual_programme", "reference": "<individual review source>"}
}
```

This is explanatory, deliberately not a dispatchable/passing programme. Unit
choices: kg_total, kg_per_hand, kg_stack, kg_assistance, kg_added, bodyweight or
band_setup, constrained by the exact variant. A human must resolve the convention,
especially per-hand dumbbell and machine stack loads. Never transfer measured loads
across variants or equate assistance with weight lifted.

5. Upload/paste the file in the app and use a stable unique import key. Inspect all
   independent findings and the complete ordered workout tables. A rejection is
   retained and never activates. A genuinely corrected import uses a new key;
   changing the same key's content is refused.
6. Record a genuine individual human review of the exact candidate. Do not attest
   to a qualified assessment that has not happened. Changed assessment, screening,
   actuals or reports make the candidate stale; prepare/review afresh.
7. Stop at activation locked. Separate owner approval, actual screening/review and
   environment verification are required before any real-owner acceptance. There
   is no Stage9 CLI option to activate it. Do not edit the database/flag to bypass it.

Autonomous model generation remains disabled. A future authorised generation step
can consume the same exact authority/schema; it is not implemented or tested here.

## Workout logging and manual review

The synthetic integration tests exercise explicit acceptance, future read-only
preview and actual day logging. Select the training date; each row preserves exact
exercise variant, unit, warmup/work type, target reps/rest/planned RIR. Record actual
measurements before ticking Done. Save partial results without ticking if unfinished.
Actual RIR may be blank (unknown); 0 means no further repetitions. Band setup is
text, bodyweight has no fake zero kg. Dates and revisions are server validated.
Corrections preserve old snapshots. The manual review screen records recovery,
technique and restrictions with unknown allowed. It never calls AI or progresses.

Substitution currently requires a new reviewed whole-programme import; it does not
rewrite completed exercises. A single exercise refresh UI is deferred rather than
silently reusing incompatible loads or bypassing the week-level review.

## Pause, snapshot and rollback

Pause private alpha in the app. This persists across restart, denies new writes and
keeps dated history readable. Changing an environment flag alone does not undo it.
No resume button or undocumented unpause command is provided; resumption needs
operator review. You can also stop both local processes. Default feature/activation
flags are false when creating a fresh server.

Before an authorised trial or routing change:

```powershell
.\backend\.venv\Scripts\python.exe -B -m coaching.private_alpha.cli backup --store .private-alpha/owner-preview/alpha.sqlite3
```

To remove active routing while retaining all history (no activation):

```powershell
.\backend\.venv\Scripts\python.exe -B -m coaching.private_alpha.cli deactivate --store .private-alpha/owner-preview/alpha.sqlite3
```

Restoring a prior accepted version through the app also needs the activation gate;
stale assessment/screening or newly reported concerns block restoration. No dated
record is overwritten. Restore a snapshot only into a **new**, isolated destination:

```powershell
.\backend\.venv\Scripts\python.exe -B -m coaching.private_alpha.cli restore --store .private-alpha/restore-check/alpha.sqlite3 --snapshot .private-alpha/owner-preview/<snapshot-name>.sqlite3
```

Keep original stores, snapshots, review decisions and consumed paid journals. Never
delete/reset historical journals to make a test pass. Production rollback is simply
not activating this isolated pathway; production routes/configuration are unchanged.

## Repeat focused verification

```powershell
.\backend\.venv\Scripts\python.exe -B backend/test_private_alpha.py <new-receipt-name>
.\backend\.venv\Scripts\python.exe -B scripts/stage9_verify.py <new-receipt-name>
npm run build
npx eslint src/components/PrivateAlpha.tsx src/components/CoachedExerciseRow.tsx src/components/TrainingExerciseRow.tsx src/types/tracking.ts vite.config.ts
```

Receipt filenames are write-once. Tests use temporary synthetic stores and block
provider/network calls. The optional `stage9_synthetic_preview.py` harness accepts
only its explicitly synthetic store, never an owner store; `--test-acceptance` is
for synthetic browser verification only. It has not achieved a successful browser
journey here. Test-only date fixtures are not real observations or owner history.
