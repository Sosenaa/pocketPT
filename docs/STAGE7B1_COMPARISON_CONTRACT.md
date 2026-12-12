# Stage 7B.1 — authored qualitative comparison contract

Current isolated contract `stage7b1-comparison-2`. Authored/mock decisions only;
no provider, live AI critique, new model configuration or automatic acceptance.
Structured validity is not evidence of AI judgment or professional assessment.

## Relationship to the unchanged Stage6D interface

Stage6D critiques one programme fingerprint in ten areas, using approve/revise/
needs-information. It cannot express a preference across multiple prescriptions,
an explicit tie or a whole-candidate-set reconsideration. Its favourable result
never accepts/publishes a programme. The old contract also checks an issue's day
and exercise globally, without binding their relationship.

The new local contract leaves that interface unchanged and prepares an independent
same-context comparison over at most K/R/T. Complete athlete/strategy/prescription
records are rechecked through the original scheduled V3 bridge, materialisation,
block/roadmap/workload/quality and day checks. A stored `independent_valid=True`
flag or plausible materialised block cannot replace fresh independent checking.
The materialised block must match re-materialisation of its raw proposal exactly.

## Input and response

The task binds the exact synthetic context, compiled strategy, candidate and
programme fingerprints, independent eligibility flags, actual revalidated
programme/demand facts, day/exercise membership and duplicate identities. The
public validation operation takes the original candidate records and rebuilds
that task, never trusting a caller-supplied favourable bundle or changed token.

Closed authored response fields are:

- `version`, `bundle_fingerprint`.
- `decision`: `prefer`, `no_clear_preference`, `all_require_reconsideration` or
  `needs_information`.
- `preferred`: a valid candidate label only for `prefer`, otherwise null.
- `evidence`: candidate/path/exact-value tuples bound to actual prescription facts.
- `concerns`: candidate, six-class rubric category, optional day/exercise and
  actual fact-path/value. Day-only, exercise-only and programme-wide concerns
  are possible, but supplied identities must exist and pairs must actually match.
- `questions`: missing input paths and bounded questions. Recorded information
  cannot be falsely labelled missing.
- `interpretation`: a closed authored explanation code consistent with the
  decision; no invented free-text athlete-history or measured-fatigue assertions.

A preference needs evidence for that candidate and cannot name an independently
invalid/incompatible candidate. All-candidate reconsideration needs grounds for
each candidate. Contradictory decision codes, stale facts/tokens, unknown fields,
fabricated exercise identities and mismatched day/exercise references are rejected.
The output can identify `preferred_for_review` but always has `accepted=False`,
`publication=None`, `qualified_approval=None` and `paid_calls=0`.

Only independently rebuilt prescription characteristics are offered as programme
facts. Constructor latency and uncorroborated copied calibration flags are not
independent coaching observations. Exact-variant history status is calculated
from authoritative input and retains its synthetic/measurement uncertainty.
There is no measured fatigue field or scientific ratio to invent a value for.

## Evidence, correction history and limits

The first contract passed19 targeted checks, but six additional adversaries found
gaps: exercise-only membership, legitimate day-only concerns, copied metadata,
all-candidate coverage and contradictory interpretation. The failed run contains
five failures and one error in those six new checks, plus19 repeated old tests
because the initial test module imported their class directly. That discovery
was corrected with module-only imports; no test or validator requirement was
weakened. All sources/logs remain. Contract v2 passes the26-test contract/selection/
reuse suite and the final124-test focused regression suite.

Construction finished under the frozen source snapshot before these comparison
repairs. The comparison adapter was not used to generate those prescriptions.
Current comparison source and the original source-as-constructed are both retained.
A separate metadata repair makes equivalent-model reuse report no fresh solver
call, retaining source attempts separately. Two original reused outcomes keep
their original inherited flags; their explicit `no_new_solve` marker governs the
analysis. No numerical model, objective, prescription or first outcome was altered.

Four saved authored demonstrations cover a preference-for-review, no clear
preference, actual missing observations and all-reconsideration for deliberately
invalid deep-copied fixtures. The last uses synthetic adversarial clones, never
overwritten evaluation candidates. These examples verify expression/guardrails;
they do not assess actual AI or qualified coaching quality. Even true facts do
not establish that a human/AI preference is wise, or that all relevant athlete
information has been collected. Qualified review and the acceptance gate remain
separate and outstanding.
