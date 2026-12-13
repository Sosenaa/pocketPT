# Stage 10 — Functional mobile alpha implementation

13 December 2026. Local implementation verified; remote hosting and APK publication pending.

Local milestones: `e78f3eb` (backend/generation safeguards) and `8eeed49`
(mobile journey, configuration and upload isolation). Neither commit was pushed.

## Actual behaviour

The existing Expo SDK 54 application has a separate private-alpha variant. The
normal app configuration and production API URL remain unchanged. The alpha uses
the existing visual components, exercise table, muscle diagram and progress face.
It adds owner login, a blank three-step assessment, current readiness answers,
programme preparation/status, complete ordered programme review, explicit human
review and acceptance, weekly workouts, actual set logging, history, recovery
feedback, manual adjustment proposals, pause and previous-version routing.

No previous app training history, JSON editing or existing programme is required.
Saved assessment forms remain mounted during navigation so unsaved answers are
not discarded by moving between screens. Android back navigates assessment steps.

Warmups and working sets remain distinct. Planned repetitions, RIR and rest are
shown; actual load, repetitions and optional RIR start unknown. A checked set must
have the required actual observations. Optional RIR preserves null and zero.
Before human review, supported measurement conventions can be changed through the
app. That creates a new independently checked candidate and preserves the old
candidate, rather than rewriting an accepted programme or its history.

## Generation and safeguards

The dedicated service does not import `backend/app.py`. It scopes the reused
database, token authentication, training diary and lifecycle services to its own
`.private-alpha` SQLite store. Native sessions are revocable and stored using a
separate SecureStore key. Cookie clients retain same-origin/CSRF requirements.
HTTPS is required for private routes. Anonymous health is available for Render's
internal health check. Login failures are throttled within the required single
server process; this is not a general multi-instance rate-limit service.

Preparing a request makes **zero provider calls**. A fresh operator grant binds to
the saved assessment/history and exact prepared job. The generation switch is
off by default. With separate spending approval and explicit user confirmation,
the finite path is:

1. A strategic roadmap from actual saved facts, with questions where needed.
2. One complete draft using the preserved Stage 8.4 coaching brief and catalogue.
3. Exactly one Python diagnostic, returned unchanged to the model.
4. One final prescription and independent assessment under the versioned policy.
5. A proposal awaiting individual review; no automatic acceptance or activation.

All three Responses requests are `gpt-6-luna`, low reasoning, at most 25,000
reasoning/output tokens. There is no retry, fallback, repair loop, optimizer or
score. Complete request/response evidence, reservations, accounting and latency
are retained in the isolated store. SDK exception messages are not exposed to the
device because they may contain credential fragments or private request text.
Uncertain dispatch retains its full reservation. Restart stops in-flight jobs;
it does not automatically resume them. New client keys cannot duplicate the same
pending input. Changed actual facts stop subsequent provider calls.

The original extracted diagnostic needed its missing `NAME` constant restored.
No extracted policy function body, duration rule or validator was changed.
Four retained Stage 8.4 outputs still reproduce their independent assessment.
The five historical paid journals remain byte-identical.

Manual proposals snapshot existing training/recovery observations and remain
unapplied, awaiting individual review. They cannot progress an incomplete evidence
window or unresolved reported concern. This is human-authored proposal capture,
not an autonomous coach or a numeric adjustment engine. Applying a new prescription
still requires individual review and independent validation. Whole-week regeneration
does not run in response to workout completion or missing logs.

## Actual verification

Focused receipts are retained under `.training-evaluation/stage10` and included in
the review export. Initial failures and corrected outcomes are separate.

- Private-alpha foundation: 28 tests passed, including four-output policy parity,
  owner isolation, screening, logging, warmups/units, stale evidence, pause,
  snapshot restoration and previous-version history.
- Mobile/backend tests: 19 passed. The
  finite three-request journey uses authored mock responses and synthetic facts.
  It is application verification, not live AI quality or physiological evidence.
- Existing backend regressions: 43 passed. The runner blocks outbound networking,
  SDK creation and research/solver imports; legacy tests use temporary databases.
- Mobile: 47 tests passed across eight suites; TypeScript check passed.
- Android JavaScript export succeeded. This is not a native APK or device test.
- Corrected EAS upload inspection: 65 files; no Git metadata, backend, research,
  private store, environment files, credentials or databases in the upload tree.

Retained failed checks include two initial backend test-harness issues (clock and
HTTP method), Jest factory scope, Expo/Jest environment inlining and a later
synthetic-clock mismatch. The underlying production safeguards were not weakened.
The first upload inspection additionally exposed a real exclusion issue: EAS
checks `.git` without a trailing slash. Its pattern was corrected and research
sources explicitly excluded. No upload was submitted from the failed inspection.

## Hosting and release status

Read-only Render inspection found the existing production service on `main`,
Starter plan, without a disk. It has not been changed. The proposed separate
service is described in `deploy/private-alpha/render.yaml`, with a 1 GB persistent
disk, Frankfurt, HTTPS, one Gunicorn worker/four threads, no automatic deploys,
generation disabled and acceptance initially locked. Its start script bootstraps
only the explicitly isolated store and never starts Flask's public dev server.

Render's published Starter price is USD7/month and disk price USD0.25/GB/month:
[compute example](https://render.com/articles/set-up-self-hosted-github-actions-runners-on-render),
[disk pricing](https://render.com/pricing). Proposed base total: USD7.25/month,
before tax or additional usage. New charge approval has been requested and is
required before provisioning. The owner must also approve copying the actual
private-preview login hash and saved assessment/readiness to that separate service.
No actual owner environment export or remote data transfer has been performed.

Expo's authenticated dashboard shows the existing Free plan, 15 included Android
builds and 8 used for December. No upgrade, new build or update has been submitted.
The new package is `com.sosenaa.pocketpt.alpha`, version 0.5.0, runtime
`private-alpha-stage10-v1`, internal APK profile `private_alpha`. The old 0.4.0 APK
is not this release. The backend origin is intentionally unset until the isolated
service is genuinely available and verified; the build fails closed otherwise.

## Remaining genuine blockers and limitations

1. Hosting expenditure/data-transfer approval, then creation and verification of
   the isolated persistent HTTPS backend. Branch publication also awaits approval.
2. Real Linux execution. Docker/Podman are absent locally; WSL is not an available
   verified Linux environment. Linux service execution has **not** been claimed.
3. Build with the actual isolated backend, then physical Honor Magic V2 testing of
   installation, secure sessions, Android date picker, keyboard, back navigation,
   network interruption, app restart and persisted workout history.
4. Separate approval for the first actual owner programme's bounded provider cost.
   There are no real owner generations yet. No screening, working weight or
   recovery observation has been invented.
5. Individual programme review and environment verification before acceptance is
   unlocked. Both current acceptance gates remain CLOSED; professional validation
   and real-world effectiveness have not been established.
6. Numeric automatic adaptation, offline editing, alpha lock-screen controls,
   multi-owner hosting and general-strength/endurance specialists are not implemented
   here. Manual proposal capture does not pretend to apply coaching adjustments.

Existing production data, main branch, public app, Expo production profile and
historical experimental evidence remain untouched. No paid AI calls were made.
