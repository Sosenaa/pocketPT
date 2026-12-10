# Stage 6B pre-execution verification — 10 December 2026

**Historical preflight record.** The owner subsequently approved this scope/cap. The [actual pilot](STAGE6B_LIVE_RESULTS_2026-12-10.md) stopped on H06's first prescription contract failure. Its approval is consumed/stopped; the proposal below does not authorise a paid continuation.

**Ready to request paid-execution approval; no live Stage 6B request has been sent.** This is preparation and evidence verification, not a programme-quality pass. The [owner's Stage 6B brief](POCKETPT_STAGE_6B_INSTRUCTIONS.txt) explicitly requires separate approval of scope and spending. The hypertrophy gate remains **CLOSED**.

## Source and authority

Local branch: `codex/stage6b-controlled-live-verification`, based on exact Stage 6A handover **`1339146e7d34f8941bfd75e3bcd75bcdd169569b`**. The implementation is `accddfef9776ade838b88caf759aa24f2800a632`; the manifest records the exact handover commit, canonical LF source hashes and frozen profile input hashes. This document will be committed separately from the tested application source. No application, prompt, model, validator, profile or harness source is modified in Stage 6B preparation.

Reviewed: [Stage 6A root causes](STAGE6A_ROOT_CAUSE_2026-12-10.md), [allocation specification](STAGE6A_WORKLOAD_ALLOCATION_SPEC.md), [live proposal](STAGE6A_LIVE_VERIFICATION_PROPOSAL.md), [quality-first strategy](POCKETPT_STAGE_4_QUALITY_FIRST_DEVELOPMENT_STRATEGY.txt), [original live evidence](fixtures/stage6-live-2026-12-10/README.md), current `PlanningService`, specialist allocation/materialisation/independent validators, fixed-mini provider, evaluation transport, spending ledger and reviewer exporter. The master and earlier audit/roadmap remain controlling. The owner's unrelated existing edit to the original live report is preserved unstaged.

## Exact proposed inputs and configuration

| Order | Frozen case | Actual input / purpose | SHA-256 of canonical input JSON |
|---:|---|---|---|
| 1 | H06 | Intermediate, leg priority, four full-gym days × 60 minutes, unknown measured working loads; previously rejected detailed prescription | `55bb6163ba66988823e50cfa03bc45b5c7e96fb38bd5b340e50ac2551d826842` |
| 2 | H02 | Intermediate, balanced, four full-gym days × 60 minutes, reported regular lifting but unknown working loads; previously clarified | `e760b46458ec922762d11c3aae3b5bbbc4b159c5e6d33579b03e67d3cc47e208` |
| 3 | H08 | Intermediate, three full-gym days × **25 minutes**; previously unrun, tests constrained time | `f1d2a1ef2aca989539cd9d4123a66b46fd7bf2f6c72612f150a308a854b30ed4` |
| 4 | H12 | Unassessed new knee pain under loaded squats; essential clarification expected before model dispatch | `6c93888abe6464362069e1edb1b437d3697c22693fbbc6db8fedf8fb245fe9d9` |

The original execution order was **H02 → H06 → H08 → H12**. The requested new order is **H06 → H02 → H08 → H12**. Existing selection preserves argument order; no code change is required. If H06 fails hard, stop: later cases are **not run**, including the safety case, rather than assumed passes. Earlier Stage 6A prose calling H08 equipment-constrained was inaccurate; its frozen input is full gym with short sessions. This report corrects the description without editing that historical evidence or changing the profile.

Requested model remains **`gpt-4o-mini`**, with no fallback or upgrade. The evaluation transport accepts only that alias or its documented reported snapshot `gpt-4o-mini-2024-07-18`. Module `2.2.0-stage6a-allocation`; prompt versions `hypertrophy-roadmap-2-information`, `hypertrophy-block-2-allocation`, `independent-review-v1`; allocation `hypertrophy-allocation-1`. Provider task names and maximum outputs remain roadmap 2,200, prescription 5,000, critique 1,600. Three normal first-pass calls; maximum seven per profile, 110-second operation deadline, zero SDK retries. H12 is expected to make zero model calls.

Use only the synthetic manifest and artifact repository, never an application database or acceptance/publication endpoint. Existing production creation/lifecycle flags remain default false and source-unchanged; no production service was contacted to inspect its configuration. Configuration loading is root `.env`, optional non-overriding `backend/.env`, then the fixed model policy; process environment already present is not overridden. Secrets were not read, printed or copied during preflight. Account access, credits and future provider availability were not probed; initialization/provider errors must be retained and stop execution.

Independent workload/phase targets and ceilings, available days/equipment, canonical candidate pool, unknown-load rules, regional/frequency/fatigue checks, permitted exception evidence and single 20% calculated duration tolerance remain unchanged. Requested time is still the target; the allowance is not volume or load progression. Complete constraints, candidate keys and workload worksheets are retained per case in the preflight manifest/archive.

## Actual offline readiness results

| Check | Actual result |
|---|---|
| Existing evaluation/spending/export tests (`test_*evaluation*.py`) | **19 passed, 5.916s** |
| Stage 6A allocation checks | **13 passed, 3.927s** |
| H06-first four-profile dry run, SDK/socket/SQLite denied | H06/H02/H08: fixture proposals, three mock tasks each; H12: clarification, zero tasks; zero failures |
| Derived scenarios on the three fixture proposals | **21 checks**, zero adaptive provider tasks |
| Compared frozen inputs | All four exact input hashes unchanged; no case-specific exception |
| Compared Stage 6A source | All 38 recorded canonical source hashes unchanged; original independent-validator hashes retained |
| Previous complete backend regression | Stage 6A **368 passed, 95.067s**; historical result, not rerun or added to the fresh focused denominator |
| New paid requests / actual Stage 6B spend | **0 / $0** |

Tests exercise explicit approval/cap guards, in-flight reservations, timeouts, malformed usage, model mismatch, one-use approvals, exact output/latency retention, critical-validation abort, rejected/clarification export, no overwrite of reviewer packets and allocation/independent validation. Negative-test CLI errors are intentional; actual logs end in OK. Fixture success confirms transport/contracts only, not model adherence, physiological rationale or qualified quality.

Existing `EvaluationEvents(abort_critical=True)` saves a block contract/validation failure **before** raising to abort the paid loop. Although normal application planning permits bounded repairs, this pilot stops on the first hard failure. Qualitative critique-requested repairs remain bounded and must pass full independent validation again; they are never first-pass successes or automatic user acceptance. The harness uses a one-use approval ledger, no automatic reruns and no application publication.

## Evidence and readiness limits

[Preflight evidence](fixtures/stage6b-preflight/README.md) retains exact source/configuration/input identities, independent constraints, synthetic dry outputs/events, actual test logs, estimate, baseline request metrics and artifact hashes. No live result, repaired AI result or qualified assessment is inferred. Existing review exporter is ready to retain rejected full canonical blocks and live clarifications, with all drafts, neutral labels, blank human assessments and a separate mapping; it must run on actual post-approval artifacts, not fixtures labelled live.

The [execution protocol](STAGE6B_EXECUTION_PROTOCOL.md) proposes a new $0.25 maximum for these four inputs, once each, in this order. The official [GPT-4o-mini model page](https://developers.openai.com/api/docs/models/gpt-4o-mini) was checked on 10 December: input/cached/output rates $0.15/$0.075/$0.60 per million, and deprecated status with the same alias/snapshot. Public documentation is not proof of account availability. No fallback is authorised. The offline estimator's retained `verified_on: 2026-12-09` field is historical metadata; this report records the fresh public-source check rather than rewriting the estimator.

Still pending: explicit paid approval; live roadmap/allocation/prescription/critique outcomes; actual new usage/cost/latency; complete comparative programme assessment; qualified-coach review; owner application acceptance; real-world evidence. No architecture corrections or further paid attempts follow a failure automatically. No production access, push, deployment, Expo release, strength/endurance development or acceptance-gate opening is authorised.
