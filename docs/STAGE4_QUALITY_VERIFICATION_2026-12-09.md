# Stage 4 verification — 9 December 2026

The owner authorised proceeding with repository adoption and the current A–D verification stage. The [Stage 4 strategy](POCKETPT_STAGE_4_QUALITY_FIRST_DEVELOPMENT_STRATEGY.txt) was copied unchanged from the supplied file (SHA-256 `fbc5b92387fdd29990c81fc71e4fc0f3c58715bf6eaa7d56769bc4bf5231b563`) and linked from AGENTS.md. The [master specification](POCKETPT_MASTER_SPECIFICATION.txt) and retained baseline remain unchanged. Implementation priority is now hypertrophy → general strength → powerlifting, with independent goal-specific policies. Existing endurance functionality is preserved; new endurance development waits for the stated quality gate.

Work is on **`codex/stage4-quality-verification`**, not merged to main. No paid AI calls, production migrations/data access, activation, deployments, model changes, pushes or Expo releases. This increment is a bounded A–D verification/repair, not authorisation to start the later feature roadmap. There was no second agent or qualified human reviewer; “independent” here means new adversarial outcome assertions beyond the construction/parity tests, not independent professional certification.

## What the extra checks found

The unchanged existing suite first passed **292 tests in 82.568 s**. That did not establish that every coaching-policy edge case was handled correctly. New synthetic adversarial checks exposed the following defects in the gated pathway:

| Defect | Reproduced before correction | Bounded correction |
|---|---|---|
| Uninterpreted movement restrictions treated as ready | Knee discomfort under load, surgery restrictions, advised overhead restriction and a recent shoulder injury were all marked ready | Nonempty limitations outside a bounded explicit “none” set defer for clarification; this preview has no validated restriction-to-prescription mapping |
| Symptom review could accept an AI hold | A deliberately wrong mock response returned hold despite a reported symptom | Deterministic readiness preflight returns needs-information before the provider, with no prescription mutation |
| Known limitation bypassed by missing-log shortcut | An unchanged profile with an unresolved limitation returned hold before specialist readiness was inspected | Shared orchestration invokes an **optional typed readiness capability** before no-evidence optimisation; no sport-specific branch |
| Negative baseline wording counted as tolerance | “Poor recovery; cannot tolerate” and “not recovering well” satisfied the old word-presence checks | Require an explicit positive reported tolerance phrase and reject contradictory reports; never interpret the mere presence of “recover” as good recovery |
| Old tolerance overrode current recovery concerns | Historical good recovery could justify a demanding combination despite a current poor-recovery check-in | Current low energy, poor recovery or unsure technique prevents that tolerance exception |
| Sparse actuals bypassed calibration | One completed exercise with no reported starting baseline switched the new context to build | Missing baseline remains calibration unless the existing full recent-results evidence contract is satisfied |
| Complete logs confused with permission to progress | A 25 → 27 kg proposal passed with complete results but unsure technique or hard-session feedback | Necessary progression evidence also requires confident technique, good recovery and manageable/easy reported difficulty; coverage alone does not earn progression |

This introduces no new set minimum, numerical fatigue formula or model. Existing independent workload ceilings, 20% timing tolerance, canonical IDs, dated snapshots and legacy algorithms remain intact. A necessary evidence check is not a rule that automatically increases load. Unknown loads still require calibration or null targets.

The free-text guards are **conservative engineering safeguards**, not clinical assessment, diagnostic rules or medical clearance. They can ask unnecessary clarification and cannot understand all possible language. Structured limitations/clearance, robust interpretation and independent specialist review remain outstanding. Positive self-report is still self-report, not a verified physiological measurement. The system must not be described as professionally validated because these checks pass.

## Actual verification evidence

The failure reports are preserved rather than replaced by the passing report:

- [Initial adversarial run](fixtures/stage4-adversarial-before.json): seven test methods, **11 failed subchecks**, zero errors. Two methods passed. No live provider or database access.
- [Shortcut-order reproduction](fixtures/stage4-review-shortcut-before.json): eight methods, one failure, after the first fixes; this exposed the separate shared-shortcut issue.
- [Complete-log reproduction](fixtures/stage4-complete-log-before.json): nine methods, two failed subchecks for unsure technique and hard sessions, after the earlier fixes.
- [Final adversarial run](fixtures/stage4-adversarial-after.json): **nine methods passed**, zero failures/errors/skips. Includes 26 successive weekly missing-log reviews with zero provider calls and no prescription mutation, plus explicit benign controls so the fix is not “reject everybody.” It records normalized current source hashes.
- The focused hypertrophy specialist suite passed **14 tests** and the current rowing flow suite passed **five tests** after the readiness/exception corrections. Two additional API integration tests verify initial restriction deferral and symptom review with retained active/detailed plans and zero extra provider tasks.
- The comparison runner revalidated all **16 retained legacy variants**. Its eight controlled new-path programme/roadmap/ledger results were compared to the committed Slice C fixtures and were **exactly unchanged**. Original files were not overwritten.

Final broad regression: **303 tests passed in 81.332 s**, no skips reported (`.training-evaluation/stage4-final-tests.txt`). The earlier intermediate run passed 302 tests before the complete-log adversarial case and its correction were added. `git diff --check` passed. Existing food, diary, shopping, progress, migration, ownership and training compatibility tests remain part of the full suite. Web/mobile source was unchanged; builds/device interaction were not repeated in this backend/documentation increment and no new device verification is claimed.

Reproduce from the repository root:

```powershell
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p 'test_*.py'
.\backend\.venv\Scripts\python.exe -B scripts/verify_coaching_quality.py --output .training-evaluation/quality-current.json
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p test_rowing_extension.py
.\backend\.venv\Scripts\python.exe -B scripts/compare_coaching_programmes.py --output .training-evaluation/comparisons-current.json
```

The policy verification runner denies network sockets, SQLite connections and OpenAI construction. The API integration tests use the existing isolated disposable database fixtures. All observations are synthetic and labelled. The 26-week hold test checks state continuity and zero spending; it does **not** model physical response, successful progression, plateaus or a physiological training outcome.

The original [Slice D proof](fixtures/rowing-extension-proof.json) is intentionally historical: it proves the rowing addition did not change the 20 then-existing files at the Slice C baseline. Subsequent explicit readiness fixes legitimately change some of those files. Its original strict hash runner should flag those changes on this branch; do not rewrite that historical proof or weaken its hash criterion. Use the current five rowing flow tests for present compatibility and the original committed source revision for reproducing the historical no-core-change assertion.

## Quality gate and remaining scope

**The Stage 4 product-quality acceptance gate remains open.** Passing the new regression checks repairs concrete software defects; it does not satisfy independent qualified-coach assessment or successful real-world application testing. No production activation is approved.

| Requirement | Current evidence / status |
|---|---|
| Modular foundation and extension | A–D offline evidence retained; current rowing lifecycle remains compatible |
| Roadmap-first creation | Implemented and tested for one ongoing hypertrophy objective; no blanket four-week default |
| Diverse programme quality / personalisation | Eight controlled complete-week cases and versioned rubric available; **no live model-output quality evaluation or independent coach approval** |
| Performance-based adaptation | Holds, deferrals, future-phase revision and bounded evidence guards work; mature current-block progression/reduction, earned anchor reset and phase completion remain incomplete |
| Longitudinal lifecycle regression | Existing tests plus 26 no-log weeks; full successful/plateau/recovery/interruptions/availability/equipment/objective/conflicting-feedback simulation environment is **not yet implemented** |
| Independent coach assessment | Pending; [review worksheet](COACHING_COACH_REVIEW_WORKSHEET.md) prepared using retained complete-week fixtures, with no fabricated reviewer judgments |
| Real-world application testing | Pending explicit testing/rollout scope; no new phone build or deployment |
| Strength / powerlifting specialists | Next priorities after hypertrophy quality; existing legacy behaviour preserved, no claim they are already migrated or mastered |
| Endurance expansion | Deferred behind the resistance-quality acceptance gate; existing functionality retained |

The next approval should concern the evidence and remaining bounded hypertrophy-quality work, not a broad multi-sport expansion. Qualified review must inspect actual programme outputs; reviewing the deterministic fixtures alone cannot establish live mini behaviour. Any live evaluation still needs explicit model-fixed spending authorisation and a process cap. No historical test budget carries forward automatically.
