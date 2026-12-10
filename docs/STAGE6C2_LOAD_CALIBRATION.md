# Stage 6C.2 evidence-supported calibration proposal

Implemented only in the offline experiment; independent programme validation and
the existing adaptive progression engine are unchanged. No kg estimate, e1RM,
automatic increment or transfer ratio between exercises is introduced.

## Evidence classes

The existing pure resistance observations contract expands typed warmup/working
targets and matches completed actual sets without counting warmups as tolerance.
The prototype distinguishes:

- No exact-variant observation: unknown or related/unmatched history only.
- Exact name/key with missing typed targets, actuals or completion: incomplete.
- Exact complete but older than 14 days: outdated for this conservative reuse path.
- Exact recent but uncertain recovery/technique or missing actual effort: needs
  context, not assumed usable merely because a checkbox is ticked.
- Complete recent exact variant, compatible targets/effort and confident current
  context: possible same-load reuse after full validation.

Fourteen days is an explicit conservative engineering freshness rule, not a
validated biological expiry of strength. Source dates and reasons remain visible.
Records outside the existing 42-day observation window are not fabricated or
deleted. Related variations do not establish a load for this canonical identity.

## Proposed reuse boundary

Use supported external-kg variants only. Assistance, band tension and bodyweight
setups need their own units/direction contracts; a positive number in such a row
must not be interpreted as lifted external kg. The retained common
`external_load_supported` contract defines this boundary. A diagnostic caught
the initial prototype missing this check; its exact synthetic result is retained
and the correction receives a dedicated negative regression.

For numerical reuse, require complete recent exact-variant working results, known
effort, confident technique, good recovery, no low energy and no recovery phase.
New working count may not exceed the observed exposure. Reused rows must match
the supported rep brackets and not require a closer effort target than observed.
The initial implementation supports a uniform observed working load; mixed-load
sets remain explicit calibration work rather than being flattened to an average.

Copy that load **unchanged**, with the exact recorded name/reference and dated
observation. Required warmups remain unknown/light graded rehearsal; do not fill
their kg from a working load. The whole proposal then passes the unchanged
independent load, identity, progression and workload validators. A source key or
familiarity alone cannot remove uncertain preparation.

## Existing known-load regression

HO_KNOWN_VARIANTS records three completed 35 kg bench sets, but lacks typed planned
targets, resistance kind and actual effort. It is intentionally retained as
incomplete calibration-grade evidence. The new tests add complete synthetic
3×8 bench observations in a 6–10 bracket at recorded RPE 8 with confident current
context, allowing a separately supported unchanged 35 kg proposal where the solved
exercise/count/effort match. This does not retroactively improve the old record.

The existing mobile UI does not require RPE entry. Therefore this strict prototype
cannot reuse every legacy/mobile kg observation yet. Before integration, review
an alternative structured effort/technique assessment using existing exercise
feedback and understandable client prompts; do not silently fabricate RPE or
reintroduce clutter into the app. No UI change is made here.

## Calibration and phase interface

Structured strategy requests record load/reps/effort, verify technique and record
recovery. Phase objectives must match independent assessment: establish baseline,
manage recovery or build with evidence. Per-exercise output includes evidence
class, reference, age, reason, supported kg where applicable and a conditional
calibration instruction. These are reviewable structured guidance, not a finished
long-term strategic roadmap or substitute for a trainer's technique assessment.

Current-prescription maintenance with incomplete results still runs before fresh
construction; no AI call or new prescription is earned by completion alone.
Existing comparable-result progression, workload reduction and anchor guards
remain authoritative. No new automatic weekly progression schedule is introduced.
