# P01 corrected pilot readiness review — 20 December 2026

Superseded for the new, separately identified quality-v2 P01 run by [P01 quality and scope correction readiness](P01_QUALITY_SCOPE_CORRECTION_READINESS.md). This report remains the pre-correction baseline.

**Overall: FAIL for 30-athlete expansion.** The three targeted correction areas and retained synthetic evidence pass the checks below. Expansion remains blocked because the prior independent review's programme-quality and evaluation-scope decisions have not been resolved, and the corrected P-F03 runner is local ignored source without a versioned source receipt. This is a provider-free synthetic workflow result, not evidence of training effectiveness or live AI quality.

## Checks

| Area | Result | Evidence |
| --- | --- | --- |
| P01 incomplete-block continuation | PASS | 17 focused tests: A01 can queue an exact, provider-free repeat after comparable later evidence; A02's insufficient evidence holds. Duplicate requests deduplicate, old partial/unknown/skipped records remain distinct, and unreviewed, stale or changed-dose acceptance fails. |
| P-F02 concern resolution | PASS | Focused tests cover persistent concern holds, explicit owned resolution of every flagged field, superseded evidence reopening the concern, and new concerns blocking candidate acceptance. Source `concerns.py` and service entry/review/acceptance gates agree. |
| P-F03 checkpoint and recovery | PASS with one untested platform case | 16/17 tests passed; one hard-link protection test skipped because this sandbox disallows creating hard links. Sequential and repeat invocations merge the two athletes, interruption/retry restores one receipt, corrupted index/detail fails closed, and concurrent invocation is refused. All tests used disposable work directories. |
| 24 athlete-week checkpoints | PASS | Independently matched all 24 checkpoint identifiers, dates, review fields, log counts and report counts to the sealed weekly exports and read-only SQLite snapshots. All 24 decisions were `hold`, with zero provider calls and no automatic progression. |
| 72 session outcomes | PASS | The P-F03 test compared every checkpoint outcome with the SQLite completion and exercise-log rows. Independent archive audit reconciled 72 materialised sessions and their duration calculations. A01: 35 complete, 1 partial, 0 unlogged; A02: 25 complete, 5 partial, 6 unlogged. The last category is an absence of records, not proof of nonattendance. |
| Archive and source provenance | PASS with qualification | Archive SHA-256 `8a3a7b1b014a4476d693ed53f567b74fa53491ceaa4b63ae11da8579a888fd2e`; 145/145 manifest members matched archive and extracted files. Both snapshots passed SQLite `quick_check`. The sealed pilot names historical commit `e7a3cbc`, while current tracked P01/P-F02 corrections are `df7f769` and `e9f5a78` (HEAD). The P-F03 runner SHA-256 is `230ca2130419a77aab284dc529d78a53aad644744041ade542a5974097301dc2`; it and its tests live under ignored `.training-evaluation/`. The sealed pilot itself predates all corrections. Frozen authority verification passed. |
| Regression tests | PASS | Focused P01: 17/17. P-F03: 16 passed, 1 skipped. Private alpha, mobile alpha and cohort suites: 68/68. No cohort simulation or live provider dispatch ran. |

## Expansion blockers and instructions

1. **Set the evaluation objective.** The independent pilot review found that the three authored beginner blocks change major exercises and regional volume without a recorded progression criterion, and all nine session templates exceed the 45-minute preference within the permitted 54-minute ceiling. Decide whether the 30-athlete run measures only fixture workflow reliability. If it is intended to measure coaching quality or normal adaptive continuation, revise the fixtures and review criteria first, then repeat P01 verification on the new sealed inputs.
2. **Version the corrected runner before using it for a larger run.** Record the exact ignored P-F03 runner/test source hash and review it as a controlled local source artifact, or place it in version control in a separately authorised change. Do not label the old pilot archive as evidence produced by the corrected source. Preserve its original commit and hash.
3. **Close the remaining platform verification gap.** Re-run the hard-link protection test in an environment that permits creating hard links, or document an equivalent filesystem-level check before relying on that protection for expansion.
4. **Keep progression gated.** The pilot's 10 progress and 14 maintain proposals were notes only: 24/24 were unapplied. An exact repeat requires comparable later evidence, resolved concerns, normal review and explicit acceptance. Missing logs or a benign follow-up cannot by themselves authorise progression. Any broader progression policy needs its own review and tests.

The 30-athlete expansion is **not ready for explicit authorisation** until these review and provenance items are resolved. No additional athletes were run. Retained evidence, archive and database snapshots were read only; no deployment, commit, paid call or spending occurred.
