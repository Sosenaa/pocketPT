# Four-week continuity and regression disposition — 18 December 2026

This is local verification only. No paid provider request, production migration, deployment, Expo build or branch push was performed.

## Supported continuation

- A completed Stage 8.4 programme is retained with its workouts, actuals and review history. A new programme is requested explicitly after its effective end date; the old one stays active until a separately validated candidate is reviewed and accepted.
- Incomplete performance evidence or a manual-review requirement blocks the next request. A completed workout alone does not imply progression. The existing shared generation reservation and approval controls remain in force.
- An installed client may read a saved legacy workout by past date. A hypertrophy account cannot use that old repeating routine as a current or future programme after its fourth week. The response directs the athlete to Train for a reviewed next phase. Historical dated reads remain available.
- Existing roadmap-linked manual reviews and saved exercise replacements remain usable. Stage 8.4 exercises cannot enter the legacy replacement path, and old hypertrophy programme creation remains blocked.

## Former failures and evidence

- The frozen 8 December coaching baseline was not rewritten. Its original reproduction and all existing result fields matched. The only new fields were four empty priority fields per profile; the test checks those separately and compares the original-schema projection with the frozen file.
- `test_shared_alpha` imported a removed separate-preview dispatcher. It now exercises authentication, account isolation, disabled generation/acceptance and the original app route. The old import path is obsolete under the single-app direction.
- The rowing source-code assertions depended on old renderer text. Registry ownership and a mobile rendered-workout test now cover the observable contract without requiring a particular source expression.
- The saved-routine test now checks both current expiry and historical access. It continues to verify historical set logging and prescription identity.

## Verification and release position

- Full backend discovery after the final expiry guard: **461 tests, 461 passed** in 155.937 seconds. The output is retained locally in `.staging/backend-final-root.txt`. A separate attempt run from `backend/` without the repository root on `PYTHONPATH` produced 12 import errors; that was an invocation error, not an application regression.
- Mobile TypeScript: pass. Mobile Jest: **59/59 tests across 9 suites pass** after the displayed workout and scanner changes. A first full mobile run exposed scanner timing and a Train access rerender regression during lint repairs; both were corrected and the final full run passed.
- Active mobile source lint started at **96 errors and 18 warnings**. `npx eslint src --max-warnings 0` now passes with **zero errors and zero warnings**. The Vite Fast Refresh rule is scoped to the Vite browser app; Expo uses Metro. No hook or TypeScript rule was disabled.
- The root browser `src` lint also passed. The local Android JavaScript export completed with 1,185 modules and the expected image assets. This is a bundle check, not an installable APK or device test.
- A production-equivalent staging endpoint, installed-client update matrix, complete recovery drill, signed Android build and device verification remain outstanding. The private build gate is **NO-GO**. The public coaching acceptance gate remains closed.

Synthetic and mocked tests verify contracts only. They do not establish coaching quality or physical effectiveness.
