# P01 programme-quality and evaluation-scope correction — 20 December 2026

## Verdict

**PASS: corrected provider-free P01 workflow pilot.** The corrected two-athlete run meets the workflow acceptance criteria below. **Programme quality remains awaiting qualified review** and has no athletic-outcome claim. A 30-athlete expansion can be considered for **workflow reliability only**, subject to separate explicit owner authorisation. No expansion, live provider call, spend, deployment or commit occurred.

The original sealed `PocketPT_P01_12_Week_Pilot_Evidence.zip` remains historical evidence from commit `e7a3cbc7333d5f2a76b69489a33e97be83800f90`. Its SHA-256 remains `8a3a7b1b014a4476d693ed53f567b74fa53491ceaa4b63ae11da8579a888fd2e`. The new run is separately identified as `p01-beginner-quality-v2` under `.training-evaluation/stage12_30athlete_20261219/p01_quality_v2_verified/`; it does not rewrite or replace that archive.

## Authored beginner programme

Both synthetic athletes have the same assessment and the same three-day plan. All three four-week blocks retain the same exercises, order, working sets, rep targets, rests, RIR and unknown prescribed loads. Each block is separately validated, reviewed and explicitly accepted. The block boundary records a deliberate **hold of working dose** pending individual review of dated sets, technique, recovery and limitations; completion alone never increases load or volume. This avoids treating the consistent athlete's synthetic adherence as proof that progression is safe or effective. A future changed prescription would need a new reviewed candidate.

| Day | Ordered work, all at 3 RIR | Modelled time |
| --- | --- | ---: |
| Monday | Hack squat 3; dumbbell shoulder press 3; band row 3; leg extension 2; lying leg curl 2; seated calf raise 2 | 40:24 |
| Wednesday | Barbell Romanian deadlift 3; barbell bench press 3; band pulldown 3; seated leg curl 2; standing calf raise 2; cable lateral raise 2 | 40:24 |
| Friday | Glute bridge 3; dumbbell floor press 3; machine seated row 3; leg extension 2; pec deck 2; machine lateral raise 2 | 38:06 |

The source prescriptions retain the sealed beginner rep ranges, rest periods and separate ramp sets. Each day has 15 working sets and six stations. The 48-hour Monday-to-Wednesday and Wednesday-to-Friday gaps, 72-hour Friday-to-Monday gap, 3 RIR targets and stable dose give a conservative recovery structure for an unknown-load beginner. The exercise mix preserves knee extension, knee flexion, hip extension, horizontal and vertical pulling, pressing and calves. Frozen validation reports weekly direct sets of chest 8, back 9, shoulders 7, quads 7, hamstrings 7, glutes 8 and calves 4. Arms receive supporting work; direct core work is absent. These are contextual review points, not proof of optimal dose. The original blocks had 57 weekly working sets and unexplained changes from block to block; the corrected blocks have 45 and no unsupported substitutions or regional shifts.

All nine block/day templates are below the 45-minute preference and the 54-minute permitted ceiling. There are **no time exceptions** in the model. Actual gym time could be longer because queues, equipment setup and technique instruction were not observed. Reassess timing during real use; do not use the 54-minute ceiling as the target.

## Separate acceptance criteria

**Workflow reliability — PASS for this P01 run.** Required: two isolated synthetic accounts; six independently valid imports and explicit acceptances; 24 dated athlete-week records and 72 session outcomes reconciled with SQLite; reported concerns persist until explicit owned resolution; incomplete work allows only a reviewed exact repeat when later comparable evidence qualifies; no autonomous progression; interruption and repeat execution preserve existing records without duplicate athlete results; zero provider calls and spend; source and archive identity reproducible. The run and focused tests satisfy these checks. A larger workflow evaluation must keep these same gates and record per-invocation as well as merged checkpoint scope.

**Programme quality — PENDING qualified review.** The engineering fixture must retain appropriate beginner pattern coverage, reasonable regional balance, recoverable session distribution, a practical time estimate and a documented reason for each block change or hold. It meets those *fixture* criteria, but qualitative acceptance requires a qualified coach to review the actual nine templates and the week-4/8/12 decisions, including unknown loads, exercise suitability, arm/core omission and whether a stable dose remains useful for the consistent athlete. Synthetic completion and frozen numerical validation cannot establish effective progression, safe technique or individual suitability. Do not report the 30-athlete workflow result as programme-quality validation.

## Reconciliation and regressions

The read-only `verify_p01_quality_v2.py` reconciled all 24 week checkpoints with dated report and exercise-log counts, all 72 session outcomes with SQLite completed-workout and exercise rows, six valid imports, unchanged working prescription across blocks, 18 athlete/block/day time measurements, two `quick_check=ok` snapshots, and the original archive hash. A01: 35 complete, 1 partial; A02: 25 complete, 5 partial, 6 without logs. The last category does not prove nonattendance. All 24 weekly reviews held; all 24 adjustment notes remained unapplied. No provider calls occurred.

Re-invoking the final run returned `already_complete_skipped` for both athletes. It kept exactly 24 weekly files, 24 weekly observation events, 24 review events and 24 proposal events. A01/A02 final snapshot SHA-256 values stayed `83332d56e204dbc9dd5035d322981d7cb1248049db6df9ae2b8abc316051ca01` / `9f6932f6ead11973758b406fc7e57d6b6ff7375123a5960247792b9c84562963`. The two invocations added only their start/finish journal receipts on the second pass.

Fresh regressions: P01/P-F02 focused **17/17 passed**; P-F03 **16 passed, 1 skipped**; private alpha, mobile alpha and hypertrophy cohort **68/68 passed**. The skipped P-F03 test attempted an actual hard link, which Windows sandbox permissions denied. An equivalent check injected `st_nlink=2` for a disposable file: `check_work_path` rejected it before mutation and the source bytes remained intact. An actual hard-link attempt within the workspace also returned `WinError 5`; therefore real hard-link filesystem behaviour remains untested here. The corrected runner additionally rejects linked files during its pre-write directory walk. No cohort simulation ran.

## Reproducible provenance

Current tracked source HEAD is `e9f5a78e80aceb576dfbeae8641fe4fe556e9e3f` (P01 and P-F02 commits `df7f769` / `e9f5a78`). The Stage 12 runner and fixture are ignored local evaluation source, identified by exact bytes below; they were not committed. The runner checkpoint also records the fixture ID and fixture source hash. The new fixture reads two SHA-256 checked wires from the historical sealed package, then applies the explicitly authored stable selection and current authority/catalogue fingerprints. It does not claim that the historical archive was produced by the corrected source.

| Source | SHA-256 |
| --- | --- |
| `scripts/run_simulation.py` | `994525e0e32b701e00e648d3de1f08c498203cde800abd2457c9e243c669388a` |
| `scripts/p01_quality_wire.py` | `318b5afd6dc34db46c1257a165c6527fdb90dcd159e90cefb0b0221b080943cd` |
| `scripts/verify_p01_quality_v2.py` | `d72c8304050919a0f3a61ca6481b68bd3a8f0015fed1d47b795e26bb35a93e06` |
| `scripts/test_p_f03_checkpoint.py` | `c15939a17043449f739688c04c5450ded4119ec0095a05ab2efac76fcfa4977c` |
| `backend/test_p01_continuation.py` | `ed7235b347192588a5f00a30f7d004886d6ce226ad52c4a0d06b4366656d0c2e` |
| Historical block-1 / block-2 source wires | `bd7326b1179174e9a3d2e5864f77d53bd7b64db877944e267712067eb0944ac7` / `90dc425a9e144ebe745c0dd3959ca97c8a7a09fd0e886fdf34b32c8067974c07` |

Reproduce in an environment with `backend/.venv` dependencies installed using `python -B scripts/run_simulation.py --mode pilot --athletes A01,A02 --fixture-id p01-beginner-quality-v2 --work-dir <new-disposable-directory>`, with paths relative to the Stage 12 evaluation root. Then run `python -B scripts/verify_p01_quality_v2.py <new-disposable-directory>`. The runner strips provider and production database environment variables and limits pilot mode to A01/A02. Use a fresh directory: prior exploratory failures are retained under separate `p01_quality_v2_*` paths and are not part of this final result.

**Remaining decision:** the owner must explicitly authorise any 30-athlete workflow expansion and retain its workflow-only label. Qualified programme review remains open. Actual hard-link creation should be tested on a supported filesystem before relying on that specific defence operationally; the equivalent branch verification passed here.
