# Stage 6D — isolated hybrid architecture

Owner scope: [retained brief](POCKETPT_STAGE_6D_INSTRUCTIONS.txt). This supersedes
the earlier statement that Stage 6D experimentation was unauthorised; it does not
authorise application integration. Base commit: `e366e3b`. Frozen engine policy:
`hypertrophy-quality-experimental-6c2.1`. No optimiser or shared policy changes.

## Boundaries and sequence

`experiments/stage6d/pipeline.py` deep-copies synthetic inputs, verifies the frozen
source/evidence byte manifest, and calls the existing hypertrophy specialist:

1. Readiness and symptom review.
2. Existing programme lifecycle review (hold or evidence-backed proposal, without
   regenerating a programme or calling either provider).
3. Assessment and independently derived workload constraints. A represented
   regional catalogue conflict stops before the strategy request.
4. Mock strategy adapter: closed wire schema, semantic strategy-v2 validation.
5. Unchanged C2 optimiser: 12-second solver budget, 1,000-node limit, sequenced
   preparation, standard option domain, one solver thread and seed zero.
6. Fresh independent and contextual-quality assessment of the raw prescription,
   regardless of claimed constructor flags.
7. Deterministic roadmap/explanation interface.
8. Mock qualitative critique bound to a prescription fingerprint.
9. Explicit disposition and complete retained evidence.

There is no publication, application registry registration, database integration,
feature flag modification or acceptance method. Every result retains
`accepted=false`, `ready_for_acceptance=false`, `publication=null`. A favourable
mock critique still yields `awaiting_qualitative_review`.

The only provider class accepted is the existing exact `MockProvider` type. Tests
and worker entry points additionally forbid OpenAI client construction, network
connect calls and SQLite access. These guards support isolation testing; they are
not an OS security boundary for arbitrary untrusted code.

## Strategy wire contract and effectiveness

The wire representation uses closed, all-required objects and bounded arrays of
named records instead of dynamic JSON object keys. Duplicate keys/days/identities,
unknown fields, Boolean ranks, unsupported evidence, contradictory priorities,
numeric prescriptions and policy overrides are rejected. The decoded object goes
through the unchanged C2 semantic validator. Provider text is treated as data.

The approved model constant is imported from the existing provider configuration:
`gpt-4o-mini`. Actual Responses request kwargs, input/schema, byte sizes and hashes
are retained, but no SDK client or live sender is created.

See [field analysis](STAGE6D_FIELD_EFFECTIVENESS.md). No claim that all accepted
fields influence the numerical solve is made.

## Critique contract

`critique.py` sends all constructed weeks, exercises, warmups, working targets,
budget, actual timing, calibration, strategy, roadmap and explanation. Ten areas
require explicit rationale: goal alignment, suitability, complementary movements,
session coherence, fatigue/recovery, execution, warmups, reps/rest/effort,
calibration/progression and redundancy. Concerns must appear in explicit issues;
favourable responses cannot conceal concerns or contain unresolved changes.

Decisions are `approve`, `revise` or `needs_information`. Numeric edit fields are
not available. Issues reference an existing exercise/day (or explicitly global
scope); responses must carry the exact programme fingerprint. Complete raw and
parsed synthetic responses and failures are retained.

A review request cannot mutate the candidate. A second, separately supplied mock
strategy can trigger one further deterministic construction followed by full
validation and critique. Two construction rounds is the absolute sandbox limit;
there is no automatic live repair loop. Unsuccessful first attempts remain in
history. Contradictory, invalid, exhausted or materially deficient constructions
never reach a favourable-critique override.

All critiques here are manually authored fixtures, not model or human opinions.
The fixture helper only replaces a declared request-fingerprint placeholder; it
does not derive favourable assessments from the generated numerical programme.

## Roadmap and explanations

`explanations.py` provides a non-mutating structured view of the saved goal and
regions, actual solved purposes, phase objective, conditional progression,
calibration evidence and review criteria. The assessment selects the phase;
strategy labels cannot advance it. Missing actual results retain the prescription.
Review opportunities are not mandatory phase transitions or deload schedules.

Important limitation: the inherited roadmap still uses provisional one/two-week
observation scaffolds. The new explanation does not implement a richer strategic
roadmap or establish coaching effectiveness. Numeric loads remain governed by the
unchanged exact-variant/evidence/unit calibration rules.

## Runtime and future integration boundary

`runtime.py` is a disposable process-queue experiment, not a Flask/Gunicorn service.
It uses synthetic files under a confined evaluation directory, a minimal child
environment, owned process cleanup, bounded workers/queue, idempotency and resource
guards. [Actual runtime findings](STAGE6D_RUNTIME.md) distinguish Windows evidence
from the unverified Linux deployment path.

If later authorised, application integration should introduce a separate queued
service behind a disabled experimental seam. Assessment/history repositories,
strategy provider, deterministic specialist, independent acceptance, review and
publication must remain separate. Publication must be an explicit, version-checked
transaction after owner-approved quality gates, not a side effect of generation.
Do not move hypertrophy dose assumptions into the shared orchestration core.

Research dependency pins are in `experiments/stage6d/research-requirements.txt`.
No production dependency has been added. Native SciPy/HiGHS wheel compatibility,
service RAM, CPU quotas, cancellation and deployment topology require Linux tests
before any production proposal can be accepted.

The baseline guard compares exact original working-tree bytes, including line
endings. A checkout that rewrites line endings can therefore fail the integrity
guard despite equivalent Python text. Reproduce with the retained byte-exact
source archive, or investigate the checkout difference explicitly; do not silently
skip the guard. This is an evidence-portability limitation, not a changed policy.
