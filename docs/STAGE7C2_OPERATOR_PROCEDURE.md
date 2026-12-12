# Stage 7C.2 — operator procedure and exact proposed scope

12 December 2026. **No paid execution is authorised. Acceptance gate CLOSED.**

This supersedes the Stage 7C.1 initial USD5 proposal with two independent initial
scopes: Luna Low USD0.75 and Luna Medium USD0.75, combined maximum USD1.50.
Each is BALANCED → LOWER → REGIONAL → BEGINNER, once each, serially, with matched
working-set caps 53/56/56/34. Low then Medium is the proposed operational order;
each requires its own exact frozen manifest and explicit owner approval. There is
no automatic second effort, repeat, repair, critique, fallback or continuation.
The USD1.25 qualitative pilot and USD5 revision proposal remain ungranted.

The full **USD0.598125** must be reserved durably before each request. With a
USD0.75 cap, the next request can start only if previously reconciled upper costs
total at most USD0.151875. Four requests are a maximum, not a completion promise.
Insufficient reserve terminates the scope, preserving remaining slots as UNRUN.
Never reduce the reserve to fit slots or reuse unused budget after a stop.

1. Review the requirements audit, actual tests, exact eight request JSON files,
   frozen identities, source versions and retained four fresh A controls. This is
   a matched, one-per-profile initial benchmark, not repeat-reliability evidence.
2. Obtain separate explicit owner scope/model/effort/cap approval. Only then fill
   that scope's UNGRANTED approval template with `approved=true`, a new Stage7C2
   approval ID, exact owner attestation and a timezone-aware short expiry. Keep
   all pinned manifest/source/preflight identities unchanged. Templates alone
   are never authority. Revision grants cannot be used in an initial scope.
3. Recheck the official public docs on the execution day. The frozen preflight is
   dated 12 December. A later day requires an explicit refreshed, reviewed and
   newly frozen preflight/manifest; do not change clocks or backdate approval.
4. Use the reviewed backend virtual environment. `check` verifies source,
   environment, authority, requests and historical preservation without reading
   a key or contacting the provider:

   ```powershell
   .\backend\.venv\Scripts\python.exe -B -m experiments.stage7c2.cli check --effort low
   .\backend\.venv\Scripts\python.exe -B -m experiments.stage7c2.cli check --effort medium
   ```

5. At separately authorised execution only, make OPENAI_API_KEY available in the
   process environment. Do not paste it into chat or a tracked file. The CLI
   checks only its availability Boolean before claiming approval; no .env loading.
   Public availability is documented, but project access is not queried in this
   stage. First remote acceptance remains an observation on the approved request.
6. Inspect the separate canonical journal. Never delete, rename or reset it:

   ```powershell
   .\backend\.venv\Scripts\python.exe -B -m experiments.stage7c2.cli inspect
   ```

7. **Only after approval**, execute one selected scope using its reviewed approval
   path. The following is an operator template, not an instruction to execute now:

   ```powershell
   .\backend\.venv\Scripts\python.exe -B -m experiments.stage7c2.cli execute --effort low --approval <approved-json-path> --confirm-paid-execution
   ```

8. Keep raw HTTP bytes, provider metadata/usage, exact prescription text, all
   independent results, complete materialised programmes, fingerprints, timing,
   rejection diagnostics and journals. All programmes remain unaccepted and
   unpublished. Valid provider completion + reconciled usage + ordinary candidate
   rejection permits the next frozen initial; operational failures terminate the
   affected scope. No numerical success may hide shared strict rejection or an
   unresolved contextual concern.
9. After a crash, `recover` records terminal interruption, retaining all pending
   reservations. It cannot dispatch, release an unresolved reserve, resume or
   authorise repetition. Inspect evidence and ask the owner to review any next
   scope; do not retry the old one.

Live journal: `.training-evaluation/stage7c2-live-ledger/ledger.jsonl`.
Transport-free tests use a distinctly confined simulated-ledgers directory and
RecordedFactory only. Readiness preparation creates no live journal or approval.

Use unchanged production model/app/API/history. No deployment, push, migration,
Expo release or training-discipline expansion is part of this procedure.
