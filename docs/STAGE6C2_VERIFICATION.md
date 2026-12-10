# Stage 6C.2 offline verification — 10 December 2026

**Implemented and verified as an isolated prototype. Production integration is
not recommended yet. The hypertrophy acceptance gate remains CLOSED.**

Authority: [owner brief](POCKETPT_STAGE_6C_2_INSTRUCTIONS.txt). Local branch
`codex/stage6c2-coaching-policy`, based on `8398540`. Local implementation
milestones: `9de6a9b` (quality/strategy/disposition layer) and `eb7c4f9`
(calibration guards and policy documentation); a separate evidence milestone
retains this report and complete results. No branch push is authorised or performed.

## What is implemented

The new [specialist-owned quality policy](STAGE6C2_COACHING_POLICY.md) separates
mandatory unchanged safeguards, context-dependent prescription requirements,
athlete preferences, fixed mathematical preferences and qualified review. It
addresses exercise-dose concentration, shared demands, real session purpose,
practical fragmentation and explicit hard availability without a universal
exercise-set maximum or fabricated fatigue score.

[Strategic inputs/dispositions](STAGE6C2_STRATEGY_AND_DISPOSITION.md) are closed
and typed. Day purposes are jointly chosen per actual available day, not merely
labelled with a repeating split sequence. A numerically valid but materially
concerning candidate is revision-required, retained and never ready for acceptance.
A historical candidate can receive at most one explicit bounded re-optimisation.
No greedy allocator or unrestricted AI numerical prescription is used.

[Load calibration](STAGE6C2_LOAD_CALIBRATION.md) can reuse compatible, recent,
complete exact-variant kg evidence unchanged; uncertain, conflicting, unsupported-
unit or outdated evidence stays unknown. Conditional progression, existing anchors,
missing-log holds and the existing lifecycle remain intact. No model is called.

## Actual checks and first-evaluation outcomes

| Check | Result |
|---|---|
| Existing backend suite | **368 passed, 94.892s**, no failures/errors/skips |
| Combined prototype suite | **59 passed, 8.674s**: original 16 +Stage 6C.1 19 +new 24 |
| Original frozen matrix | **29**: 22 quality-conforming construction candidates; 1 existing evidence-supported lifecycle proposal awaiting review; 4 policy conflicts; 1 symptom clarification; 1 existing programme maintained |
| Previous nine holdouts, now regressions | **6 awaiting review; 3 conflicts**; one already acceptable retained candidate is held without re-optimisation |
| Manual strategy/load comparisons | **16**: 12 awaiting review; 2 conflicts; 1 search exhaustion; 1 independent rejection retained |
| Unsafe/unsupported strategy controls | **6/6 require information**, no solver/dose override |
| Eight fresh predeclared holdouts | **6 awaiting review; 2 policy conflicts** |
| Retained candidate independent/disposition replay | **47 consistent**: 46 numerical/quality passes and the same independent rejection |
| Final-source compatibility | **45 exact incumbent/model/envelope/calibration replays**, plus one valid retained candidate without a new vector; rejected identity case corrected separately |
| Neutral qualified review | **12 representative packets, all forms blank; zero qualified assessments** |
| Paid calls / production changes | **0 / none** |

These are **68 first-evaluation outcomes**, not 68 accepted programmes or distinct
athletes. Paired strategies, repeats, lifecycle routes, invalid inputs and conflicts
are separate denominators. The three post-correction load reruns and two later
posterior-domain experiments remain separate and do not erase the initial failure.
All observations are synthetic; no physiological effectiveness is established.

The fresh eight profiles were defined before policy experiments/final selection;
the final 12s/1000-node, standard-option, sequencing-aware configuration was frozen
before viewing those results. They span novice/intermediate/advanced status,
regional/lower/general aims, home facilities, strict short time and poor recovery.
No model/policy branches on their IDs. Their outcomes were not used to retune the
policy. They are no longer untouched holdouts for a future iteration.

## Findings beyond numerical validity

The [extreme-dose investigation](STAGE6C2_EXTREME_DOSE_AND_HYBRID_FINDINGS.md)
retains the original 10-deadlift/11-bench/10-row week, an early ten-fragment/day
construction, the improved strict-time candidate and conservative/wider-domain
outcomes. New standard posterior sessions calculate **48.75 /49.75 /48.5 minutes**
inside the original three 50-minute limits, with unchanged workload targets and
no timing tolerance or coverage exception. They await qualitative review.

Meaningfully different manual strategies produce different full numerical weeks
for balanced, lower-priority, calibration and established-history contexts. A
prespecified regional split exhausts search, and both severely restricted-time
strategies conflict. These are useful negative findings, not reason to weaken
validation or declare a preferred split universally superior.

HO_LATS_HOME now stops before search with a specific catalogue/region-semantic
conflict: rows have supporting lats credits but no primary-lats entry in that
eligible pool. This **does not mean lats cannot be trained at home**.
[Shared-region/time proposals](STAGE6C2_REGIONAL_AND_TIME_PROPOSALS.md) are separate
review items; no artificial primary classification or hidden minimum-dose policy
is introduced. HO_NEW_CHEST and HO_SHIFT_2DAY remain conflicts under the current
strict quality/target domain. The fresh N_HOME_BACK and N_HARD_2 also conflict;
this is not a universal physiological impossibility result.

The unchanged CF_TIME exception still independently fails useful-work feasibility.
H08 and short-session exception controls remain numerically valid but now require
coaching revision for explicit workload compromises, purpose/dose or hard-time
issues. Numerous approved exceptions are not treated as proof of a worthwhile week.
Hard availability does not automatically receive the old timing tolerance.

## Failures, corrections and provenance

1. The first posterior probe exchanged concentrated work for ten exercise changes
   per appointment. Its exact source/output remain. Practical change-count and
   same core/calf setup rules were added; reassessment marks it revision-required.
2. The first retained-nonprescription probe assumed every prior result had `raw`
   and raised a KeyError. Its source was reconstructed from the exact change and
   **verified against recorded hashes** before retention. The fix preserves
   no-programme outcomes explicitly, with a dedicated regression; no validator
   criterion was removed.
3. The broad first matrix independently rejects LOAD_RELATED's conflicting ID/name
   kg transfer. A separate synthetic diagnostic catches assistance units treated
   as external kg. New guards reject both before suggestion and check complete
   rep/effort compatibility. Three targeted same-input reruns pass, retaining the
   original rejected programme and reasons separately.
4. Main-generation source hashes and a complete source snapshot are retained.
   Final-source replay distinguishes unchanged valid outputs from the one
   corrected invalid identity case. No claim that later code was the original
   generator is made. Existing regression sources/evidence remain byte/canonical-
   hash protected.

## Architecture and runtime limits

All new behaviour is under `experiments/stage6c2`. Original Stage 6C/6C.1 code,
production catalogue, independent validators, workload policy/anchors, model
configuration, API/data/history and master specification are unchanged. The
coaching-core registry and production flags remain untouched. New strategy types
and quality requirements remain hypertrophy-owned, not universal resistance or
endurance assumptions.

The model reuses frozen integer credit arithmetic and objective coefficients,
removes only the prior experiment's named template layer, and adds purpose/quality
constraints. Protected-base-row tests retain independent rows; preparation-domain
changes are explicit and validated. Incomplete source history cannot reduce
uncertain preparation merely by containing a kg value.

Fresh Windows worker median wall times: frozen matrix **14.426s**, old-holdout
regressions **14.480s**, hybrid **14.401s**, fresh holdouts **14.435s**. Invalid
strategy controls median **1.262s** and avoid the solver. Whole-worker maximum
peak is **194,215,936 bytes** in the frozen suite. These include construction,
imports and validation inside the worker; they exclude interpreter launch and
are not solver-only allocations. Twelve-second solve bounds do not mean a
twelve-second end-to-end API response. No full global quality optimum is claimed.

[Linux/resource testing plan](STAGE6C2_DEPLOYMENT_PLAN.md) covers the intended
Flask/Gunicorn boundary, native dependencies, process isolation, actual aggregate
memory, concurrency, cancellation, timeouts and failure recovery. **Linux execution,
actual Render compatibility, service sizing and application integration are not
tested or authorised here.** Preferred experimental solver stays HiGHS.

## Remaining limitations and integration recommendation

**Do not activate or integrate into production yet.** Review the exact contextual
bands, session requirements and retained complete weeks with a qualified coach.
They are engineering review defaults, not scientifically established individual
maximums. The posterior candidate still warrants review of same-day hinge work,
six-set core/calf concentration and regional priority ordering. Zero implemented
issues is not a complete professional quality assessment.

Regional metadata/parent-budget aliases, minimal-dose/time compromises, mixed-load
or assistance/bodyweight units, incomplete/mobile effort evidence, real technique
assessment, rich personalised roadmaps and client-facing explanations remain
limited. Current one/two-week observation scaffolds are not a completed strategic
coaching lifecycle presentation. No threshold is labelled certification.

Suitable next **review**: inspect the 12 neutral packets, decide which quality and
shared-policy changes are defensible, then authorise a bounded isolated Linux/app
journey if appropriate. No such integration starts automatically. The
[proposed live mini-only protocol](STAGE6C2_PROPOSED_LIVE_PROTOCOL.md) estimates a
small text cost and proposes a $0.05 cap; **neither that cap nor paid execution is
approved**. Any future run needs new explicit scope/cap approval and adapter review.

No paid calls, model change, production access/integration, database migration,
branch push, deployment, Expo release, strength/powerlifting/endurance development
or gate opening occurred. The owner's pre-existing report edit and attachments
remain outside the staged milestones.

## Review and reproduction

[Evidence index](fixtures/stage6c2/README.md) maps complete inputs/prescriptions,
all failures, source snapshots, disposition replays, metrics and neutral forms.
[Prototype commands](../experiments/stage6c2/README.md) use disposable output paths
and block provider/socket/SQLite access. No production service, credentials or
database copy is needed. Do not rerun the matrix into retained output folders.
