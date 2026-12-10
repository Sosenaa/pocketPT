# Stage 6A verification — 10 December 2026

**Offline implementation complete; live improvement and professional quality remain unverified. The hypertrophy gate stays CLOSED.** Local branch: `codex/stage6a-prescription-intelligence`, based on `da0da7e12acc394fdf00ca479bc5d7321487f7d9`; verified implementation milestone `accddfef9776ade838b88caf759aa24f2800a632`. No push, paid request, production access, migration, activation, deployment, model change or mobile release occurred.

Authority: [retained owner brief](POCKETPT_STAGE_6A_INSTRUCTIONS.txt). Read the [root-cause investigation](STAGE6A_ROOT_CAUSE_2026-12-10.md), [allocation contract and design rationale](STAGE6A_WORKLOAD_ALLOCATION_SPEC.md), [evidence manifest](fixtures/stage6a/summary.json) and [proposed live protocol](STAGE6A_LIVE_VERIFICATION_PROPOSAL.md). The master and earlier evidence are preserved.

## Implemented boundary

The hypertrophy specialist prepares a deterministic worksheet of unchanged weekly targets/ceilings, priority frequency review, available patterns, overlap credits, distribution alternatives, necessary capacity bounds and uncertainty. Its existing prescription call declares ordered exercise/set intent before detailed prescriptions. The new compiler checks exact correspondence and computes direct/supporting/equivalent, regional, frequency and timing accounts. It never fills sets, changes independent targets, selects a universal split or accepts a plan.

Roadmap instructions distinguish essentials from optional history and calibratable working loads. Unknown kg stays null; unresolved safety, facilities, availability or conflicting requirements still clarify. The complete candidate pool now uses a compact explicit column table. No additional AI call or output-budget increase is introduced.

Implementation: `backend/coaching/disciplines/hypertrophy_allocation.py`, specialist prompt/schema/materialisation changes, generic optional prompt-version metadata, and explicit offline fixture transport. New responses require allocation; old raw contracts and stored plans remain readable. Scoped repairs retain unaffected sessions and recompile their effective trace. The trace is historical generation intent, not the adaptive current ledger.

The four independent validator functions (`validate`, `quality_issues`, `validate_exceptions`, `useful_set_fits`) are byte-for-byte unchanged at Python function-source level against the base. The budget policy, structure/timer, audit, legacy coach, provider, registry, roadmaps and frozen profiles are unchanged. All **34** repeated input hashes match frozen Stage 6. The source-invariants artifact records exact hashes; no model/profile/threshold was changed to obtain these results.

## Actual executed results

| Check | Actual result |
|---|---|
| Pre-change full backend baseline | **355 passed, 102.593s** |
| First specialist integration attempt | **14 tests, four errors, 2.080s**, retained |
| Final focused allocation checks | **13 passed, 3.305s** |
| Final full backend discovery | **368 passed, 95.067s**, zero failures/errors/skips |
| Frozen-profile matrix, 17 profiles × two | **34 offline runs, zero failures** |
| Seven derived review scenarios on generated blocks | **196 checks, zero failures, zero adaptive provider tasks** |
| Original semantic comparison | **16 legacy variants unchanged**, eight complete synthetic comparisons |
| Frozen H06 raw and same-dose-with-allocation replays | Both rejected with the **same five issues**, unchanged hamstring target 12 |
| Same-profile / original-roadmap H06 control | Complete fixture passes unchanged validation; **three mock tasks**, not live AI |
| Frozen H02 uncertain roadmap replay | Still uncertain; not rewritten into a supported result |
| Paid API calls during Stage 6A | **0** |

The first four integration errors came from old mutation tests changing detailed sets while retaining newly generated allocation intent. Those tests now explicitly use the supported legacy materialisation contract to reach their original ceiling/fatigue assertions. Their criteria were not relaxed; new adversarial tests separately require strict allocation correspondence. Initial failures and intermediate completed runs are retained, not added to final denominators.

Coverage includes balanced, upper/lower priorities, competing chest/back priorities, short sessions, equipment limits, recovery constraints and unknown loads; direct/supporting accounting agrees with the independent ledger. Invalid numbers, order, identity, days, duplicates and mismatched counts fail. Warmups cannot fill working intent. Unequal reps/rest/effort are preserved. Correct arithmetic cannot waive actual duration or workload ceilings, nor bypass independent qualitative review. A deliberately impossible requirement clarifies without lowering targets. Missing/partial results, recovery, plateau, equipment and preference changes use the existing generated-block review harness. Five rowing workflow tests are included in full discovery; no discipline was expanded.

The matrix exercises production planning/review code with an explicitly injected deterministic fixture and artifact repository. It is **not stochastic consistency, new live generation, professional assessment or physiological evidence**. Existing longitudinal evidence remains separate; Stage 6A did not rerun a new 24/26-week athlete study. Web/native source was not changed and their builds/device tests were not rerun in this stage.

Matrix denominators: **28 programme proposals, two clarifications, four adaptation proposals**. The 196 derived checks produced 88 maintain, 20 progress, 24 reduce, 54 substitute, eight transition and two revise-roadmap actions. These are scripted scenario outcomes, not estimates of how often real athletes should receive each decision. All 33 packaged artifact hashes, 38 source hashes and 34 exact neutral-packet source mappings were verified; the raw programme/review archive contains 542 JSON members.

## Frozen failure versus control

The original H06 model selected three working sets for all 16 exercises. Adding an honest allocation table to those exact doses does not fix them. The same issues remain: back 9 vs 10, hamstrings 3 vs 12, hamstring direct frequency one, biceps 4.5 vs 6, core 0 vs 6. Its completed response used 2,228 output tokens of 5,000; it was not truncated. Existing calculated active-session times were 35.2 / 38.0 / 36.2 / 38.0 minutes against requested 60.

The **fixture control**, under the same profile, original live roadmap and independent budget, uses variable 2–5 working sets and two direct hamstring days. It has back 13, hamstrings 12, biceps 8.5 and core 6 equivalent sets. Glute credit reaches 18; passing bookkeeping is not evidence that this is an individual optimum or a professionally endorsed week. Complete exercises, doses, regions, timing, phase criteria, exceptions and review history are available in the retained JSON and neutral packet. The control existed to show the unchanged constraints are satisfiable; it is not a repaired live result or evidence that the new prompt can generate it.

The H06 serialized request changed from **39,230 to 37,115 UTF-8 bytes**, about 5.4% smaller despite the new worksheet. An earlier expanded implementation measured 50,264 bytes and is retained. These are actual request-byte measurements, not provider token savings or causal quality proof. H02 prompt compliance, candidate-table interpretation and output-limit adequacy still require new live evaluation.

## Reproduce safely

Run from the repository in an existing development Python environment, without live arguments:

```powershell
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p test_stage6a_allocation.py
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_stage6a_prescription.py --output .training-evaluation/stage6a-local-frozen.json
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_coaching_lifecycle.py --cases ALL --max-cases 17 --repeats 2 --review-generated --output .training-evaluation/stage6a-local-matrix.json
.\backend\.venv\Scripts\python.exe -B scripts/compare_coaching_programmes.py --output .training-evaluation/stage6a-local-comparisons.json
```

The dedicated frozen evaluator and focused orchestration test deny SDK, socket and SQLite access. The wider regression suite uses isolated test databases/mocks and does not publish production changes. Extract review archives into a fresh ignored directory; do not point the application at real user storage. Production creation/lifecycle flags remain default off. No new application journey or production activation is required to inspect this specialist contract.

## Outstanding limitations and decisions

- The representation exposes reasoning and arithmetic; it cannot guarantee the model makes a coherent allocation. No paid test of the new instructions has occurred. Further hard failures must trigger diagnosis, not target relaxation or silent set-filling.
- Necessary capacity bounds are deliberately optimistic, per group, and not jointly sufficient. They address hitting unmodified targets under the response contract, not whether any useful lower-dose programme is possible. Equipment exceptions retain independent review. Realistic timing and adjacent fatigue still rely on full validation and qualified assessment.
- Existing stimulus credits, fatigue classifications, workload envelopes and timing estimates remain engineering policies requiring professional calibration. No new scientific dosing claim is introduced.
- Unknown load calibration is explained, not measured. Essential symptom/restriction screening is retained; richer contextual assessment remains future work.
- Candidate-table schema adherence, repeated live quality, cost/latency distribution, qualified-coach assessments, owner application acceptance and consented real-world effectiveness remain outstanding. Prepared forms are blank; zero professional assessments are claimed.
- No strength specialist/endurance expansion, automatic acceptance, production/data migration or native changes were made. The [acceptance register](STAGE6_ACCEPTANCE_GATE.md) remains closed. The proposed $0.25 mini-only pilot is **not approved** by this implementation or by earlier spending permissions.
