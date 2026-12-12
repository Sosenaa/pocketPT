# Stage 7C — qualitative review and bounded strategic revision

12 December 2026. [Owner brief](POCKETPT_STAGE_7C_INSTRUCTIONS.txt).
Isolated implementation under the unchanged [master specification](POCKETPT_MASTER_SPECIFICATION.txt).
Production, shared policy, V3, workload validators and historical comparisons are
unchanged. This is not a general optimiser refinement. Acceptance gate CLOSED.

## Version-aware evidence boundary

`experiments/stage7c/adapter.py` separates **trusted caller-owned Authority** from
untrusted constructor records and reviewer output. The operator freezes exact
synthetic inputs, named day commitments, expected catalogue version per label,
raw/block/roadmap/compilation fingerprints, reference caps and construction scope.
The object is sealed against later mutation. It is an offline authority boundary,
not a new authentication API; a caller able to replace it has operator privileges.

`rebuild` independently repeats athlete assessment, V3 compilation, catalogue
derivation, materialisation, workload audit, contextual findings, preparation/
order/options, duration, calibration and progression checks. It uses the explicit
Stage7B.2 legacy/aligned provider selected by the caller. It does not infer the
version from constructor claims, trust favourable validity flags, or reuse supplied
duration/workload summaries. Supplied catalogue claims must also match the trusted
contract. Wrong context, raw/block/roadmap/compilation hash, candidate substitution
and cross-version claims are rejected. Invalid/nonprogramme outcomes remain visible
and cannot be favoured. All actual weeks, sets and relevant history are retained.

This reuses the experimental private catalogue bindings. They remain experimental;
no production provider interface or registry change is introduced. Older Stage6D
critique and Stage7B.1 comparison code/evidence remain byte-identical.

Independent facts contain complete materialised programmes and raw prescriptions,
roadmaps, workload/region ledgers, metadata, actual order/roles, preparation,
durations, findings, calibration and increase/hold/reduce instructions. Athlete
facts distinguish missing from policy-insufficient actual observations. Named
mathematical model identities are reconstructed without solving; actual programme
duplicates and equivalent models are shown separately from legitimate alternatives.
Engineering K/R/T labels and preferred configurations are not reviewer ground truth.

## Closed qualitative contract

`contract.py` defines a closed, all-required Structured Outputs-compatible schema.
Every actual candidate receives exactly one assessment of each of fifteen areas:
goal, regions, direct/indirect work, dosage, complementary movements, redundancy,
sequence, local/systemic demands, recovery, reps/rest/effort, execution, preparation,
calibration, progression readiness and preference/equipment/time. It returns no
universal quality score. Decisions are:

* `suitable_pending_acceptance` — a suitable proposal, never acceptance.
* `prefer_candidate` — supported relative judgement among actual distinct choices.
* `no_clear_preference` — no forced winner.
* `revision_required` — explicit bound material concerns.
* `all_reconsider` — every candidate needs evidence-supported reconsideration.
* `needs_information` — a specific independently established missing/uncertain item.

Material area concerns must match explicit concerns and disposition; a suitable
candidate cannot conceal material issues. Favouring invalid candidates, conflicting
decisions, duplicate labels, cross-candidate fingerprints and preference based on
duplicate/equivalent models fail. The duplicate-label rule is deliberately
conservative; ranking equivalent groups instead of labels is not implemented.

Facts use a candidate identity, absolute JSON pointer and canonical JSON value.
Values are independently looked up and compared; duplicate/nonfinite fact JSON,
invented pointers, another candidate's facts and stale bundle identities fail.
Local concerns must cite evidence anchored to the actual day/exercise, not merely
an unrelated true workload total. Day-level concerns without an exercise are valid.
Athlete history references must exist; missing-information requests resolve only
to independently identified unknown/incomplete evidence.

Narrative is a **contextual hypothesis/uncertainty/legitimate alternative**, with
explicit uncertainty and alternative interpretation for concerns. Numeric claims
belong in typed observations rather than narrative prescriptions. Additional
English-language guards reject obvious physiological certainty, invented assertive
athlete reports, numerical prose and load prescriptions. These guards are
conservative and not a complete semantic/NLP truth system. Correct citations do
not establish relevance, materiality, professional judgement or physiological
effect. Nuanced unsupported implications, multilingual evasion and false positives
remain live-review questions. No output may claim measured fatigue, guaranteed
growth, demonstrated individual tolerance, credentials or automatic activation.

## Recommendations and their real authority

| Kind | Permitted effect | Boundary |
| --- | --- | --- |
| `prefer_exercise` | Existing V3 option's bounded integer rank | Must be both version-eligible and already offered by unchanged V3. |
| `reconsider_overlap` | Negative rank for an offered option | No new ban, redundancy penalty or set override. |
| `prefer_family` | Existing preferred movement family | Existing strategy effect only, no new cost weight. |
| `reconsider_purpose` | Offered purpose on an already committed day | Cannot change day subset, frequency, time or objective. |
| `review_regional_coverage` | Unresolved specialist-review request | Cannot manufacture regional quotas or useful-dose thresholds. |
| `ask_information` | Specific actual unknown/incomplete item | No invented client facts or new programme from missing data. |
| `specialist_policy_review` | Unresolved request outside current authority | No hidden translation into dosage/policy changes. |
| `explain_tradeoff` | Explanatory metadata only | Same mathematical model means no solve or new alternative. |

Recommendations explicitly mean **automated expert recommendations, not recorded
client preferences**. Saved inputs/preferences/history never change. Duplicate or
contradictory recommendations fail rather than taking the last value. Irrelevant
fields fail. Working sets, reps, RIR, load, rest, workload budgets, thresholds,
equipment and immutable commitments cannot be overwritten by reviewer fields.

An aligned seated curl can be independently eligible but absent from the frozen
V3 option domain. It cannot be silently inserted by the reviewer; the adapter
rejects that option and the reviewer must explicitly request specialist/interface
review. This remaining representational limitation is tested, not waived.

## Single-revision implementation

`revision.py` revalidates the review, translates only supported recommendations,
recompiles through unchanged V3 and compares named mathematical models. Missing
evidence/unrepresentable requests return unresolved. Metadata-only/equivalent
choices do not construct. The operator predeclares A01/A03 as the only two
construction contexts. Each may consume one exclusive persistent marker **before**
constructor invocation, surviving failure; another call is rejected. There is no
recursive repair, automatic retry, fallback, loop or extra candidate cohort.

Reference cap = minimum of all independently valid before totals and trusted
existing before caps for that same context. This existing v2 cap is added to
unchanged deterministic construction and independently checked at the adapter
boundary. Constructor flags/cap claims cannot override it. All original targets,
ceilings, hard availability, selected days, roadmap, calibration and progression
guards remain. The result's raw/block/strategy/version are independently checked
again. An unresolved attempt keeps the original. Even a valid different programme
remains awaiting qualitative/owner review: `improvement_established=false`, original
retained, accepted false, publication null. No application writes exist here.

The historical wire may be a dictionary or retained JSON string. Translation now
parses it through the unchanged V3 schema without rewriting source history. The
first failed string probe, generation source snapshot and exact compiled/model
equality witness for already constructed dictionary controls are retained.

## Boundaries still requiring assessment

Rank/family effects cannot directly redistribute sets, enforce useful regional
dosage, prohibit pairs or alter exercise order. Such desired changes remain
explicit specialist-policy requests. A local recommendation can change other
parts of the complete programme; both actual revisions demonstrate that risk.
The prototype has no stale concurrent activation or production approval service,
because activation is absent. Synthetic reviews/observations are not evidence of
physiological effectiveness, AI coaching reliability or professional competence.
