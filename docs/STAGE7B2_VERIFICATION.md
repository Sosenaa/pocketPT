# Stage 7B.2 — actual offline verification

12 December 2026. Gate CLOSED. No paid AI, live critique, production access,
model change, migration, branch push, deployment or Expo release.
Branch: `codex/stage7b2-catalogue-contract-alignment`.

## Actual scope and results

Eight contexts and two explicit catalogue interpretations were predeclared before
the first solve. Ordinary seated eligibility shares the balanced context; saved
historical interpretation is tested separately without generating new programmes.
No Stage7B 225-run or Stage7B.1 48-run matrix was repeated. No optimisation-weight
experiment, candidate winner or quality score was introduced.

| Context | Purpose | Legacy | Aligned |
| --- | --- | --- | --- |
| C01 | Full-gym balanced intermediate; no curl preference | awaiting review | awaiting review |
| C02 | Explicit seated-curl preference | awaiting review | awaiting review |
| C03 | Incline familiarity, incomplete actuals | awaiting review | awaiting review |
| C04 | Close-grip push-up preference/suitability | awaiting review | awaiting review |
| C05 | Supinated chin-up preference | awaiting review | awaiting review |
| C06 | Home dumbbells/bench/pull-up bar/bands | finite-domain conflict | finite-domain conflict |
| C07 | Beginner calibration | awaiting review | awaiting review |
| C08 | Close-grip/chin-up preference; seated curl explicitly avoided | awaiting review | awaiting review |

There are **14 complete independently valid programmes and two finite-domain
conflicts**. All 14 complete programmes were freshly materialised/revalidated for
the comparison export; full blocks match the construction result. All seven
complete pairs differ in actual activities/sets/order. This is not a causal claim
that every programme difference improves coaching quality.

All 14 successful solver outcomes have status **1**: a feasible incumbent at the
bounded search limit, **not proven optimal**. Both restricted outcomes have status
2 (finite mathematical domain infeasible). No irreducible conflict explanation or
physiological impossibility is claimed; the unchanged target/policy/equipment
combination in this bounded domain did not produce a programme. There was no
availability relaxation, equipment invention or extra search to force success.

Each construction used the existing weighted C2 objective, 6-second solver limit,
1,000-node limit and fixed standard option domain. Successful end-to-end
constructor time among the final retained records was at most 7.700 seconds;
their source-run constructor durations total 107.399 seconds. These are not sixteen
additional final executions. The four final corrective solves total 30.220 seconds
including construction/validation. Fresh worker wall time also includes imports
and preservation checks;
this is not a mobile or production latency benchmark. Raw solver messages,
telemetry, limits, variables and incumbents are retained in every result.

The compatibility correction reuses the first completed C01 legacy result. The
final reference-cap correction reuses all eight before results, three already
within-cap aligned results and the existing aligned conflict. Only four
over-cap aligned cases are re-solved. Actual attempt history is **20 solver
invocations plus one pre-solver aligned compatibility failure**. Earlier uncapped
outcomes and all source versions remain retained, not overwritten.

The final v2 cap is the independently valid same-input legacy before result's
working-set total. All exact-input historical references would also enter the
minimum; these eight authored dated inputs have no exact historical match,
explicitly verified rather than deleting dates to invent one. Final aligned
totals versus reference: C01 54/54, C02 55/55, C03 55/55, C04 55/55, C05 52/53,
C07 35/35, C08 54/54. C06 has no valid before reference and no new construction.

## Complete comparisons

`.training-evaluation/stage7b2-catalogue-contract/final-review/complete-programmes/`
contains all 14 readable **complete multi-week** programmes: every weekday,
exercise/order, warmups, working sets, repetitions, RIR, rest, unknown loads,
calibration, progression, roadmap and coverage. Exact inputs, compiled strategies,
all prescriptions and audits are retained under `final-runs/`; original and
intermediate failures/outcomes remain under `runs/` and `corrected-runs/`.
`final-review/complete-comparisons.json` includes complete week-one activity tables and
verified unchanged independent budgets and compiled V3 authority for every pair.

Examples from the actual outcomes (not a new quality rubric):

* C04 close-grip work is isolation 2 sets Monday / 2 Thursday under the legacy
  interpretation, and compound 2 / 2 under the final aligned one (secondary after
  Monday bench preparation, primary Thursday). The unchanged
  compound option now uses 6–10 reps, 120-second rest and RIR2; legacy uses 10–15,
  75 seconds, RIR2. The rest of the programme is retained in full, not hidden by a
  successful role-only test. Monday/Thursday total calculated durations change
  from 45/41.5 to 35/45.5 minutes.
* C02 explicitly preferred seated curl is selected in both interpretations:
  3/3 working sets Tuesday/Friday versus 4/4 aligned. Its ordinary eligibility is
  now also present in C01, where prone curl remains a legitimate selected choice.
  There is no rule obliging seated selection or preferring it physiologically.
* C03 incomplete incline-dumbbell familiarity retains that identity in both
  programmes with **no fabricated starting load**. Its selected weekly sets change
  from 3+4 to 4+4 alongside other activity changes.
* C05 chin-up remains selected with 4+4 working sets in both programmes, while
  its grip metadata changes from the incorrect neutral label to supinated.
* C07 calibration keeps unknown loads, existing effort/dosage boundaries and all
  three committed days; minor exercise distribution changes do not establish
  superior beginner coaching.

## Failures and corrections retained

1. Initial unit run: 26 tests, 25 passed, one **test-fixture error**. The test tried
   `allocation.days`; the retained allocation is keyed by weekday. Corrected only
   the fixture access, added three guards, then 29 tests passed. Original output
   remains in `tests/initial-contract.json`.
2. First construction: C01 legacy completed. C01 aligned stopped before solving
   because an internal C1 ranking translator imported legacy eligibility and
   rejected the newly eligible seated identity. No validator was weakened.
   `source-first-attempt/`, original manifest/result and worker log are retained.
3. Explicit local ranking dependency alignment added; its exact source difference
   and rejection guards are tested. 31 contract tests then passed. `manifest-v2`
   freezes the corrected sources and the **same** athlete contexts and limits.
   Fifteen remaining attempts ran; the first completed legacy solve was reused.
4. Final reference-contract audit found an omission in the new local wrapper:
   paired comparisons were not constrained by the retained v2 reference total.
   Four aligned results exceeded their valid before reference (57>54, 56>55,
   60>55, 59>54). This was a wrapper defect despite passing numerical workload
   validators, not evidence of useful extra volume. Uncapped outcomes, the175-test
   receipt and exact source snapshot remain visible. `manifest-v3.json` freezes
   the same eight inputs and restored cap; only four over-cap candidates are
   re-solved. No weight, target, ceiling or validation criterion changed.
   Independent assessment rejects the original over-cap programme under the
   trusted reference. Reused telemetry is explicitly identified as source telemetry.
5. The final178-test run exposed a mistaken all-primary role expectation in the
   test: after Monday bench preparation, the unchanged sequencing contract assigns
   the corrected close-grip activity `secondary_compound`; Thursday is primary.
   The test now asserts those exact day-specific roles. Its failed receipt and
   exact generation source remain; only the test and new receipt filename changed.
   `post-construction-test-correction.json` binds those two post-construction hashes.

## Actual regression and preservation receipts

* **Final result:178 passed, zero failures/errors/skips**; unittest execution
  42.627 seconds and total runner elapsed44.324 seconds. Complete output is
  retained in the final receipt. These cover relevant C2, Stage7A, Stage7B,
  Stage7B.1 and Stage7B.2. The intermediate run passed175 tests in46.201 runner
  seconds before the final
  reference-cap correction. Its receipt remains separate. The final178-test suite
  includes three additional cap/preservation guards; actual final per-test results
  and suite names are in `tests/final-regressions-v4.json`.
* These include 31 contract tests and 23 outcome tests: identity/version integrity,
  independent role/equipment rejection, ordinary seated availability, grip/incline,
  changed allocation/workload rejection, unchanged commitments, warmup/time
  recalculation, unsupported units, exact-variant history and forged/downgraded
  catalogue rejection. Existing hold/progression/quality and comparison adversaries
  run unchanged. These are offline software checks, not live AI/coaching evidence.
* **21 historical programmes** across the **same seven** packets re-materialise
  byte-for-byte under legacy interpretation. Original packet files/forms are copied
  byte-identically and supplemented with independently derived constraints/coverage.
* **1,435 prior tracked-file hashes, 244 prior working-evidence hashes and both
  operating spending journals** verified unchanged. The owner's unrelated modified
  `docs/STAGE6_LIVE_PILOT_2026-12-10.md` was sealed as found and excluded from commits.
  `.codex-attachments/` is untouched. Master specification unchanged.
* AGENTS and roadmap receive only a separately documented stage index entry;
  they were explicitly excluded from the source-preservation boundary beforehand.
* Historical backend368/prototype265 passes remain historical. A full backend or
  broad historic construction rerun is **not** relabelled a fresh Stage7B.2 result.

No SDK/network/database access was used in the focused runs or regression harness.
Export explicitly blocks solving as well as network/SDK/database. The isolated
prototype adds no production dependency and imports no application database.

## Safe review

Read [contract](STAGE7B2_CATALOGUE_CONTRACT.md) and
[review gate](STAGE7B2_REVIEW_GATE.md), then the archive's `START_HERE.txt`.
Read-only local preservation check:

```powershell
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7b2.evidence verify
```

Do not rerun write-once constructors/export into occupied paths, erase failed
evidence or reuse approvals. Tests can be run using `python -B -m unittest
experiments.stage7b2.test_contract experiments.stage7b2.test_outcomes -v` in the
existing development environment; do not execute historical live senders.
The isolated experiment has no production UI or live provider route.

Archive integrity is recorded separately after ZIP creation to avoid circular
hashes; full evidence also receives a version-controlled retention archive.
