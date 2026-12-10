# Stage 6C.1 — verified offline handover, 10 December 2026

**Implemented and evaluated as an isolated prototype. Not ready for production
integration. The hypertrophy acceptance gate remains CLOSED.** No paid calls,
model changes, shared policy changes, production access, migration, activation,
branch push, deployment, Expo release or new sport implementation occurred.

Authority: [exact retained Stage 6C.1 brief](POCKETPT_STAGE_6C_1_INSTRUCTIONS.txt).
Branch: `codex/stage6c1-coaching-quality`, based on
`fb9d536aa67c2986478ac0eece2a90fc8f7282e2`. Local milestones:
`57ec7dd` (root-cause/refinement prototype), `bc0c6f2` (verified adapters and
restricted-time experiments); the following evidence milestone retains the
complete outputs and documentation. Nothing is pushed.

## Implemented changes and protected boundaries

- Canonical experimental regional focus; contextual rankings separate from
  eligibility; coverage-preserving candidate reduction.
- Joint weekly purpose, exercise and working-set optimisation, explicit singleton
  justifications, contextual complementary-pattern preferences and less fragmented
  dose/distribution objectives.
- Weighted, doubled-weight and staged comparisons; explicitly selected optional
  CP-SAT comparator with incumbent traces/hints, alongside refined HiGHS.
- Separately selected preparation-reuse, existing timing-tolerance and explicit
  exception experiments. No silent target reduction or historical exception reuse.
- Closed offline AI-strategy contract; provider execution is not implemented.

The old Stage 6C optimiser/constructor, 42 protected source dependencies, original
inputs, historical evidence, catalogue identities, workload targets/ceilings,
anchors, history, readiness and independent validators are unchanged. All **48
protected source hashes match**. New code lives in `experiments/stage6c1` and
research-only export code. No production import/requirement/flag is changed.
The master specification is preserved. The owner's existing Stage 6 report edit
and attachment directory are excluded from these commits.

## Actual verification results

| Check | Actual result |
|---|---|
| Existing backend suite | **368 passed, 95.702s**, no failures/errors/skips |
| Original Stage 6C + new prototype suites | **35 passed, 7.814s** (16 original +19 new) |
| Targeted retained-output regressions | **9/9 passed** |
| Independent revalidation of retained candidates | **97 passed; 1 correctly rejected**, all 98 agree with recorded outcomes |
| Original frozen input matrix | **29 runs**: 22 validated proposals, 4 strict-domain infeasible, 1 symptom clarification, 2 existing lifecycle reviews |
| Separately predefined synthetic holdouts | **9 first evaluations**: 6 numerically validated proposals, 3 strict-domain infeasible |
| Qualified-coach assessments / physiological evidence | **0 / none** |
| Paid calls / production changes | **0 / none** |

The 98-candidate revalidation count includes repeated experimental configurations,
budget benchmarks and local worker probes; it is **not 98 independent athletes**.
It excludes cancelled/no-prescription attempts and does not convert numerical
passes into coaching approvals. All results remain synthetic.

The holdouts were written before refined trials, then the final reduced weighted
HiGHS configuration (8s, 100 nodes, strict requested minutes) was frozen before
viewing their outcomes. Follow-up diagnostics retain their original first-pass
outcomes; those profiles are no longer untouched holdouts for future tuning.
No optimiser source was adjusted to their IDs or results.

Tests cover alias/regional intent, forbidden strategy overrides, explicit purposes,
context-dependent bodyweight/band preferences, search-pool coverage, exact tiny
oracle agreement for both solvers, hints/callbacks, bounded timeout distinction,
symptom/no-data holds, unchanged inputs, protected source hashes, preparation
coefficients and exactly-once timing tolerance. The retained original suite also
rechecks original Stage 6/6B failures, mutated loads/doses/time/roles, anchor guards
and roadmap semantics. No validator criterion was weakened.

## Programme changes beyond numerical compliance

| Case | Frozen Stage 6C | Main Stage 6C.1 result |
|---|---|---|
| H02 | 5/4/5/1 exercises per active day; eight-set fly session | 5/5/3/2; maximum five working sets per exercise; no isolated curl day |
| H03 | 9/1/5/5/3; isolated cable-crunch day | 4/5/3/4/2, upper/lower template; no isolated abdominal day |
| H06 | Seven bodyweight squat sets; twelve curl sets; no hinge/row | No bodyweight squat; seven curl +five deadlift sets; horizontal row and vertical pull present |
| H11 | 1/5/5/3; isolated squat day | 4/4/4/3; no isolated squat day |
| CF_PRIORITY | 10/6/10/6 exercise rows | 3/3/4/3; remaining per-exercise dose max six |
| Side versus rear priority | Identical prescriptions, no direct side work | Side case: four direct side sets, zero direct front/rear. Rear case: four direct rear sets, zero direct front/side |

These are observable improvements, not proof the new whole weeks are professionally
adequate. H06 now has hamstrings 12, back 10, chest 10, glutes 10, quads 12.5,
shoulders 7, biceps 7, triceps 6, calves 6 and core 6 equivalent sets under the
**unchanged** credit model. Its active-day calculated times are 27 /59.5 /40.75 /
37.75 minutes. Its adjacent minimum-credit sum falls 18→5; that is descriptive
bookkeeping, not a measured biological fatigue reduction. Five deadlift sets,
non-major band choices, uneven appointment lengths and a two-exercise day still
deserve qualified review. Non-priority triceps work is entirely supporting credit;
numeric coverage does not prove an ideal triceps prescription.

[Complete before-and-after weeks](fixtures/stage6c1/complete-before-after-programmes.md)
include exercises, explicit warmup/working sets, reps, RIR, rests, unknown loads,
whole roadmaps, progression/hold policy, workload distribution and all outcomes.
Exact synthetic inputs and complete multi-week blocks are in the archives.

## Solver, restricted time and generalisation findings

The unchanged baseline was benchmarked **before objective refinement**: six
development cases ×three budgets (2s/20 nodes, 8s/100, 20s/1000), all retained.
A supplemental 18-run repeat instruments objective/bound values without changing
the old model. Eighteen refined sensitivity/comparator runs retain every objective
configuration and complete candidate. See [full benchmark tables](STAGE6C1_SOLVER_BENCHMARKS.md).

More time improves several old singleton/dose examples; absent regional intent
cannot be recovered by search. Weighted reduced HiGHS performed best on the small
matched development comparison and avoids an additional CP-SAT dependency.
That does not prove universal solver superiority or professional optimality.
No final full quality optimum was established in the frozen main matrix. Callback
"preferred" time is only an engineering structural screen; exact first-feasible
and preferred timings for SciPy/HiGHS remain unavailable through its public API.

The two main repeat cases returned identical hashes, observed on this single
machine. Wall-clock truncation and different platforms/versions can change
incumbents. Tiny exact oracle tests establish software agreement only.

[Restricted-time evidence](STAGE6C1_RESTRICTED_TIME.md) distinguishes strict
infeasibility, broader preparation/timing domains, search exhaustion and explicit
exception policy. H08, SHORT_BUILD and SHORT_CALIBRATION produce separately
validated exception candidates; **CF_TIME remains independently rejected** because
useful work still fits. Those are not replacements for the four main infeasible
outcomes, and a heavily excepted week is not automatically a useful coaching plan.

Holdout failures are material:

1. **HO_POSTERIOR_3DAY** passes numerical checks but has 10 deadlift, 11 bench and
   10 row sets concentrated in individual sessions and misses contextual pull/
   knee-flexion complements. The same strict formulation at 20s/1000 nodes still
   produces these flags. More search alone did not resolve it. A separate combined
   preparation-reuse +20% timing-domain experiment at that budget returns an
   unflagged candidate. This identifies a domain/coherence trade-off; the combined
   experiment does not isolate which broadening caused the improvement.
2. **HO_LATS_HOME** has no eligible catalogue entry with primary lats metadata;
   available chest-supported/dumbbell rows only provide supporting lats credits.
   Requested direct regional emphasis is therefore impossible in this domain.
   This is a catalogue/goal representation conflict, **not** a claim that lats
   cannot be trained at home. Shared catalogue/assessment policy needs review.
3. **HO_NEW_CHEST**, two 40-minute beginner appointments, remains strictly
   infeasible at 20s/1000 nodes. Combined sequencing-aware preparation/tolerance
   yields a numerically validated proposal without exceptions. Hard availability
   versus the permitted overrun must remain explicit.
4. **HO_SHIFT_2DAY**, two adjacent 20-minute appointments, remains infeasible even
   in that broader domain. Review practical time, priorities and independent
   workload policy with the athlete; do not silently reduce targets.

The six first-pass holdout numerical passes thus comprise **five without the
defined flags and one requiring quality revision**. Zero flags still do not imply
professional acceptance.

## Runtime and deployment

Across the 26 solver-called frozen cases, median measured worker wall time is
6.825s before versus **10.475s after**; this includes infeasible outcomes and is
not the feasible-only median. Whole-worker maximum peaks are 166,785,024 versus
**170,151,936 bytes**. Holdout solver-called median is 10.282s, maximum peak
165,945,344 bytes. Native solver time caps exclude building and validation;
interpreter launch is excluded from ordinary worker timers.

[Deployment investigation](STAGE6C1_DEPLOYMENT_FEASIBILITY.md) records actual Windows
concurrency, cancellation/recovery, first/warm calls, package sizes and Linux
3.12/3.13 wheel availability. No Linux/Gunicorn/Render runtime was tested. No
deployment tier capacity or production compatibility is established.

## Retained failures and limitations

- First four probes and the regional refinement probe remain separate from final
  denominators. Early exploratory source was not fully hash-frozen; do not claim
  byte-for-byte reproduction of every intermediate source iteration.
- The second unit run failed because a test compared newly inserted preparation
  rows against unrelated later template rows by index. It was corrected to check
  the original protected prefix and unchanged working/rest coefficients. The
  failed test source/log remain. The independent criterion was not removed.
- Regional emphasis is an experimental direct-count rule; production audit/budget
  alias semantics remain defective until separately reviewed. Exact within-region
  dose, mixed priorities and free-text alias coverage are not professionally settled.
- A full-body purpose currently permits a small upper/lower pairing, and lower
  accessories can fulfil the broad lower family. Two-exercise days and superficial
  purpose labels can therefore still pass. Restricted-time and full-body templates
  currently share a signature. Hybrid structures are generic, not a complete
  athlete-specific strategic planner. These need review rather than a claim of
  finished session intelligence.
- Suitability and fatigue metadata/weights are categorical engineering heuristics,
  not clinically verified scores. No true strength test, individual recovery model
  or load suggestion is invented. Exact-variant familiarity affects search and
  preparation; suggested kg remain null, including known-load examples.
- Existing one/two-week observation roadmaps and generic effort/selection text
  remain scaffolds. A longer personalised strategic AI roadmap, rich technique
  assessment and controlled application journey are not implemented here.
- Finite rest/rep/candidate domains, conservative preparation and a soft quality
  objective can still yield unacceptable but numerically valid incumbents. No
  generic "zero flags" score can certify a professional programme.

## Stage 6D readiness recommendation

**Do not integrate or activate yet.** Review the [regional shared-policy proposal](STAGE6C1_ROOT_CAUSE.md),
[suitability/coherence/weights](STAGE6C1_COACHING_SPECIFICATION.md),
[architecture and offline strategy contract](STAGE6C1_ARCHITECTURE_AND_STRATEGY.md),
remaining holdout failures, exception compromises and complete weeks with a
qualified coach. Define acceptable session-purpose and domain behaviour without
profile-specific exceptions or a universal volume cap. Test the intended Linux
image and resource limits. Then seek separate owner approval for a bounded
integration/application journey and any live mini-only evaluation/spending.

Prepared neutral packets contain **38 athlete review forms**, all blank, with
source mapping separately retained. No qualified assessment, live strategy-model
quality result, real-world test or acceptance has been supplied. Strength,
powerlifting and endurance remain deferred; historical spending approval cannot
be reused for new calls.

## Reproduce and inspect safely

Use [prototype commands](../experiments/stage6c1/README.md) with a fresh unique
`.training-evaluation` output folder. No database, service startup or `.env` copy
is needed. Use `--engine highs` with the research SciPy environment; CP-SAT needs
its separate optional development target. Keep the new engine unregistered.
Read the source/input proof, full programmes, independent findings and neutral
packets before any integration decision. [Evidence index](fixtures/stage6c1/README.md)
maps all retained runs and failures.
