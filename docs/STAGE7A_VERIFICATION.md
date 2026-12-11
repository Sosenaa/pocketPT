# Stage 7A — actual offline verification and limitations

11 December 2026. Branch `codex/stage7a-hypertrophy-quality-specification`.
Starting commit `c927f0b`. Only research documents, isolated review tools and
synthetic evidence are added. AGENTS/roadmap are updated as development records;
the master specification is unchanged. The owner's pre-existing edit to
`STAGE6_LIVE_PILOT_2026-12-10.md` and untracked attachments are preserved and
excluded from Stage7A commits.

## Fresh work performed

| Check | Actual result |
| --- | --- |
| Baseline seal | SHA256 for 1,199 existing tracked files and both operational spending journals; unchanged after investigation/evaluation |
| Historical programme audit | 16 live + 5 authored controls; 37 materialised weeks, one unique prescription week per programme; full exports retained |
| Catalogue and candidate tracing | All 63 canonical/enriched entries; Balanced eligibility/reduction 63 → 61 → 40 |
| Frozen new contexts | 16 declared before execution, exact inputs bound by SHA256 |
| First offline construction outcomes | 11 awaiting qualitative review, 3 finite-model conflicts, 1 essential-information outcome, 1 existing-plan hold |
| New evidence regression suite | 16 tests passed in 2.804s on the second invocation; no solve/provider/database use in tests |
| Original review packets | 40 Low/Medium A/B files and original C2 archive byte-preserved; professional forms unfilled |
| New paid requests / production changes | Zero; spending journal hashes unchanged |

Commands actually used (from repository root, existing backend virtual environment):

```powershell
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7a.baseline prepare
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7a.audit
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7a.holdouts prepare
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7a.holdouts run
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7a.finalize
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7a.test_review
```

Preparation, construction and finalisation use write-once outputs under
`.training-evaluation/stage7a-quality-specification`; do not rerun those commands
against the occupied evidence directory. The read-only tests and
`baseline verify` can be rerun without API calls, database access or new solves.
The baseline check requires the original local checkout and operational journal
paths. An archive reviewer can inspect the sealed bytes/manifests without
restoring consumed approvals or executing historical operators.

First holdout construction wall time total was 147.059s, maximum 14.488s per
context including assessment/construction/validation overhead. The solver limits
were 12s/1,000 nodes per case; total wrapper wall time is not the solver limit.
These are local observations, not a production latency guarantee. No fresh peak
memory profiling or comparison of solver algorithms was required/performed.
Raw statuses, attempts, gaps and durations are retained per case.

## Failed and unresolved evidence retained

The first new test invocation ran zero tests: setup could not import the engine
dependency because the test entry point lacked the backend source path. The
original test file and `review-tests-first.log` remain. The fix adds the same
explicit source paths used by the review tools; no assertion, validation target,
application import or coaching policy was weakened. The second invocation passes
all sixteen substantive evidence checks. The initial source-index lookup also
used two nonexistent placeholder paths; both diagnostics remain and v2 identifies
the real lifecycle/wire files. This was corrected as traceability, not reported
as absent lifecycle implementation.

Q09/Q10/Q14 retain raw solver status 2, finite chosen-model infeasibility. No
minimal infeasible subset, alternate-strategy proof or physiological conclusion
was obtained. No outputs were repaired, inputs retuned, hard limits waived or
targets reduced to obtain passes. Q15 and Q16 stopped before strategy/solve.
All eleven constructed proposals remain unaccepted and awaiting review.

Existing Stage6E.6 results (265 prototype + 368 backend preflight passes and
post-run 47 ledger/accounting + 12 evidence passes) remain **historical**. They
were not rerun or relabelled as fresh Stage7A results. Since no old application,
policy or validation source changed, fresh verification focuses on the new
offline evidence tooling, exact preservation and whole-programme calculations.

## Scientific and acceptance limits

The eighteen-source register is a targeted primary-literature/professional-source
investigation, not a new systematic review. It records publication identifiers,
access limits and what each source does not establish. Abstract-only sources were
not represented as full-text reviews. No article is reproduced in full.

The specification is proposed policy. No experiment implemented it, so there is
no measured corrective before/after benefit, physiological effectiveness,
qualified assessment or real-world validation. Broad metadata credits, fatigue,
phase thresholds and timing remain engineering approximations. The new holdouts
expose generality questions and conflicts, not population representativeness.
Owner/qualified decisions listed in the Stage7B proposal remain unresolved.

## Export and safe review

The standalone package includes all fourteen requested deliverables, complete
historical/new synthetic programmes and exact inputs, failed evidence, source
dependencies, original neutral packets and blank review forms. Its START_HERE
document explains reading order and blind mapping separation. SHA256SUMS covers
every other member; archive CRC and each checksum must pass. The adjacent
`.zip.sha256` and fixture `export-integrity.json` record the actual completed
export. The receipt is written after packaging and intentionally excluded from
its own payload, avoiding circular hashing.

No keys, credentials, environment files, application databases or real athlete
records are intentionally included. Export checks inspect member paths and
recursively inspect retained compressed evidence for disallowed file types and
secret patterns; synthetic provenance is traced to known fixture inputs. This
is not a general-purpose data-loss-prevention guarantee.

Do not run historical live operators, reuse approvals, call APIs or activate any
programme while reviewing. No push, deployment, migration, release, model change
or new discipline occurred. Stage7B remains a proposal and the hypertrophy
acceptance gate remains **CLOSED**.
