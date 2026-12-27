# Stage 12 — 30-athlete provider-free workflow simulation

**Workflow verdict: PASS for the final, separately identified synthetic run.** Programme quality remains **unreviewed**. The run used `p01-beginner-quality-v2` for the P01 pair A01/A02 and the existing Stage 12 local deterministic fixture builder for A03–A30, whose different assessments include intermediate and advanced profiles. This is a 12-week workflow simulation, not live coaching or evidence of athletic effectiveness.

## Final run and SQLite reconciliation

| Check | Result |
| --- | ---: |
| Synthetic athletes / weeks each | 30 / 12 |
| Behaviour groups | 15 consistent, 10 variable, 5 low adherence |
| Accepted programme versions | 90, each with scripted review and explicit acceptance |
| Athlete-week checkpoints reconciled | 360 / 360 |
| Scheduled session outcomes reconciled | 1,344 / 1,344 |
| Completed / partial / missing-log sessions | 920 / 134 / 290 |
| Weekly hold / manual-review-required decisions | 353 / 7 |
| Unapplied adjustment proposals | 360 / 360 |
| SQLite snapshot `quick_check` | 30 / 30 `ok` |
| Live provider calls / accounted spend | 0 / £0 |

The independent verifier compared every checkpoint with dated report and exercise-log counts, and every session outcome with the predeclared behaviour seed and the SQLite completion rows. It also compared each logged exercise's prescribed and completed working sets with its saved snapshot; warm-up sets stayed separate and uncompleted. A missing-log session means no stored exercise or completed-workout row, **not** proof that the athlete did not attend. All six P01 imports retained the corrected stable exercise and working-dose prescription and its modelled time within 45 minutes.

The final run's first invocation recorded 9,228 journal events. A second invocation returned `already_complete_skipped` for all 30, preserved every one of the 30 final SQLite snapshot hashes and all 360 checkpoint and 1,344 outcome counts, and added only its start/finish journal receipts (9,230 events total). P-F03 interruption, index-recovery, duplicate-receipt and concurrent-invocation tests passed in disposable directories.

## Safeguards and scope

A16's poor-recovery report and A26's poor-recovery and unsure-technique reports produced the seven `manual_review_required` weekly outcomes. None was cleared by an unrelated benign report. Three explicit, account-owned synthetic review receipts linked each original concern to a later report before the next block was accepted. A26 also has a separately labelled Sunday recovery follow-up after its Saturday week-4 concern; that account therefore has 13 reports for 12 weekly checkpoints. The original concern reports remain stored. These are **scripted workflow attestations**, not a qualified clinician's clearance or evidence that overnight recovery occurred in a real athlete.

No weekly proposal applied or changed a prescription. New block versions used the provider-free fixture import, scripted review and explicit acceptance path. The normal P01 incomplete-block exact-repeat route and P-F02 concern controls remain separately covered by focused regressions; the 30-athlete fixture imports do not demonstrate normal provider generation or autonomous adaptation. Training progression remains subject to adequate evidence, review and explicit acceptance.

Fresh tests after the runner changes: P01/P-F02 **17/17 passed**; P-F03 **16 passed, 1 skipped** because actual hard-link creation is denied by this Windows sandbox; private alpha, mobile alpha and hypertrophy cohort **68/68 passed**. The current runner's `st_nlink=2` rejection branch was verified with an equivalent injected filesystem result and the disposable source bytes stayed unchanged. A real hard-link filesystem check remains an operational limit.

## Failed attempts and provenance

The first 30-athlete attempt stopped at A16 when its unresolved poor-recovery report correctly blocked acceptance. A focused A16/A26 run then exposed that a same-day A26 follow-up could not meet the service's future-start rule. Both failure records and the interrupted exploratory rerun remain in separate disposable directories. The final fixture dates A26's synthetic concern on Saturday and records the follow-up and explicit review on Sunday before Monday's new block. The final run completed without relaxing the product gate. No failed attempt involved a provider call or spending.

The final source commit is `e9f5a78e80aceb576dfbeae8641fe4fe556e9e3f`; the ignored local evaluation runner SHA-256 recorded in both invocation receipts is `c1ab2100efb3d0690cf7bee71febb0806fb43a5e284298b697044ce55e3f6195`. The exported `source_provenance.json` lists hashes for the runner, fixtures, verifier, exporter, relevant backend sources and tests, and `source/` contains their exact bytes. The original sealed P01 archive remains at SHA-256 `8a3a7b1b014a4476d693ed53f567b74fa53491ceaa4b63ae11da8579a888fd2e`; its historical commit and contents were not relabelled. Its two SQLite snapshot hashes also matched the retained values.

## Independent-review export

The evidence package is [Stage12_30_Athlete_Workflow_Evidence_v2.zip](../.training-evaluation/stage12_30athlete_20261219/Stage12_30_Athlete_Workflow_Evidence_v2.zip). It contains each athlete's profile and behaviour plan, all programme versions and validation/review/acceptance artifacts, dated logs, reports, decisions, the isolated SQLite snapshot, all 360 weekly checkpoints, the execution journal, source bytes and hashes, a per-athlete summary, and the before/after repeat-verification receipts. The ZIP manifest verified all 1,260 listed members. **ZIP SHA-256: `48e3901bb25ff150438999fb381c5da6a6c7a57fc9bc44377945a2ee6918743e`.**

No deployment, production access/change, paid call or commit occurred. Comprehensive programme-quality review is deliberately deferred for the owner's review of all 30 athletes.
