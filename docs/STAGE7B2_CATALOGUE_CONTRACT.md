# Stage 7B.2 — isolated catalogue contract

12 December 2026. Owner scope: [brief](POCKETPT_STAGE_7B_2_INSTRUCTIONS.txt).
This is a bounded interpretation experiment under the unchanged
[master specification](POCKETPT_MASTER_SPECIFICATION.txt), not production registration.
Acceptance gate CLOSED; no model, workload policy or application changes.

## Implemented boundary

`experiments/stage7b2/catalogue.py` recognises exactly two versions:

* `hypertrophy-candidates-2026-12-09.1`: original provider, with exact legacy
  candidate ordering, deduplication and metadata, delegated without alteration.
* `hypertrophy-catalogue-stage7b2.1`: the four authorised interpretation changes.

The explicit contract binds version, complete assessed-context hash, independently
derived candidate hash and canonical catalogue hash. Unknown versions, changed
context, changed hashes, extra favourable flags and cross-version envelopes fail.
The **caller-owned evaluation manifest**, not the generated raw prescription,
selects the expected version. Revalidation cannot downgrade that choice by
reading a constructor's claimed version. Raw prescription schema stays closed.

`materialisation.py` creates private function bindings from the original
`hypertrophy_programming` **code objects**, changing only catalogue provider/version
dependencies and references among those privately bound functions. It does not
edit source, replace registry entries, patch shared module globals, change
`sys.modules`, rewrite source strings, or translate a compound back to isolation.
Original relative allocation/readiness imports remain original. Tests compare
function-code identity and verify that original module dependencies remain intact.

Independent materialisation regenerates candidates from the trusted version and
assessed context, checks permitted roles, and independently calculates workloads.
It receives **no constructor eligibility list, role list, workload totals or
favourable validity flag**. The original generic programme validator, numeric
workload audit, allocation compiler, exception validation and progression guards
still run. The version is recorded as the block's `candidate_policy`.

An existing internal C1 ranking translation also imported the original candidate
provider inside its function. The first aligned construction stopped there.
`strategy_v1.py` now contains that bounded internal validator with the candidate
dependency explicit; a source-diff test allows only its signature/provider change.
Its closed fields, integer ranking bounds, purpose guards and returned authority
are unchanged. The external V3 domain, compiler and selected strategy are unchanged
and revalidated before construction. Newly eligible ordinary seated curls receive
no invented AI preference or extra strategy authority.

`engine.py` invokes the unchanged C2 build code in a private dependency namespace.
The only bindings are the internal ranking validator and local policy dependency.
The local policy is an exact C2 copy except import relocation and the previously
stale weekly-pattern lookup: it now uses versioned entries, like the rest of that
policy. A source-diff regression verifies this. Independent assessment rebuilds
the entries itself before findings; it does not trust the model's search pool.
All objective coefficients, dose envelopes, timing rules and numerical constraints
are inherited. The existing v2 matched volume-reference cap is applied unchanged
to aligned comparison candidates and independently rechecked. This is not a new
muscle-dose quota. There is no K/R/T promotion, new weight, quota or penalty.

## Exact semantic differences

| Identity | Legacy | Aligned | Preserved / limits |
| --- | --- | --- | --- |
| `close_grip_push_up` | elbow-extension programming pattern; isolation/accessory; 10–15 / 75 s build example | horizontal-push programming pattern; primary/secondary compound; 6–10 / 120 s inherited compound example | ID/name/equipment and triceps direct, chest/front-delts supporting credits unchanged. Anatomical elbow extension and shoulder horizontal adduction are separate from programming role and emphasis. |
| `chin_up` | grip labelled neutral | grip supinated | Same vertical-pull pattern, muscles, equipment and calibration restrictions. No new neutral-grip pull-up identity is invented. |
| `seated_leg_curl`, `lying_leg_curl` | identical deduplication signature can discard ordinary seated choice | distinct seated/hip-flexed and prone/hip-near-neutral execution-position signature | Same knee-flexion pattern, roles, grouped hamstring credits and generic machine eligibility; no new regional hamstring-dose assertion. |
| Existing incline press identities | angle field and equipment distinction already exist | preserved | No new incline angle, muscle-credit difference or interchangeability claim. Incline push-up and incline bench angle labels do not establish identical regional stimulus or load units. |

All other canonical identities and primary/supporting/equipment fields are exact.
Existing categorical demand/skill/stability labels are inherited engineering
heuristics, not newly measured fatigue or physiological classifications.
For exercises outside CAT01, anatomical actions are explicitly not expanded.

## Consumer verification

`final-review/metadata-and-consumer-differences.json` retains complete before/after
metadata and component probes for seven affected identities. Component probes
are clearly labelled **not full programmes**. Complete matched programmes and
their full independent validation are separate.

| Consumer | Verification / effect |
| --- | --- |
| Equipment | Original `exercise_catalogue.available`; avoided variants remain excluded. Home context cannot obtain either machine curl. Generic `leg_curl_machine` still cannot distinguish which physical machine a particular gym owns. |
| Candidate availability | Fresh versioned deduplication; ordinary seated/prone alternatives both eligible. Existing search reduction plus existing incline retention is reused; only the demonstrated curl pair is retained additionally. Retention does not require selection. |
| Roles | Independent materialiser accepts corrected CAT01 compound and rejects its obsolete isolation role. Legacy version does the reverse and preserves saved prescriptions. |
| Session purpose | C2 construction and independent findings both use versioned programming patterns. CAT01 can satisfy a major-push purpose; it cannot become a pulling or lower-body activity. |
| Set options / dosage | Same option function and C2 contextual envelopes, evaluated with corrected semantics; no new bands. CAT01 uses existing compound examples. Curl and chin-up numeric policies remain unchanged. |
| Preparation / order | Original reservation, sequencing and shared-preparation rules. Independent assessment recomputes actual reservations/reuse and allowed options from eligible metadata, checks ordering and warmup targets. Unknown CAT01 reserves two ramps versus one in the historical isolation interpretation; actual reuse depends on preceding work. |
| Duration | Original `session_seconds` recomputes materialised warmups, work, rest and transitions. Hard availability and every selected day remain binding. No new tolerance or shortened rest. |
| Workload | Original canonical direct/supporting credit functions and independent grouped/regional audit. No weight, target, ceiling or anchor change. |
| Units / history | Original exact-variant observation and `reuse` contracts. No seated-to-prone, flat-to-incline, or supinated-to-an-invented-neutral load transfer. Bodyweight/assistance records do not become external kg. |

Legacy complete materialisation is byte-for-byte equal for all 21 programmes in
the seven existing packets. Nothing rewrites historical raw outputs or blocks.
Old descriptions retain their old version rather than being relabelled correct.

## Isolation limitations

The explicit private binding is a small experimental compatibility mechanism,
**not** a proposed production dependency-injection API. It depends on retained
Python function implementations and on their known dependency graph; newly
introduced inside-function catalogue imports would need review and fresh tests.
There is no shared production change required for the completed isolated path.
Any production integration needs separate approval and a deliberately explicit
catalogue-provider/version argument across the specialist materialiser, exception
validator and internal ranking adapter, with backward-compatible default legacy
behaviour. This stage does not implement that API or activate the new version.

The original Stage7B.1 comparison adapter remains tied to legacy materialisation.
It must not be fed aligned candidates while claiming aligned revalidation. See
[review gate](STAGE7B2_REVIEW_GATE.md) for the precise remaining comparison boundary.
