# Stage7C.4 — minimum owner-only hypertrophy alpha

12 December 2026. Static source inspection and focused offline regressions only.
No production access, real-user database read, UI change, migration, hosting
activation or mobile release. This is a proposed owner trial, not public acceptance.

| Area | Existing reusable foundation | Minimum alpha work / check |
| --- | --- | --- |
| Authentication | Flask login decorator, session owner, owned repository queries and mobile token/session integration | Add a server-side owner allowlist on **every** preview generation, review and activation route; a feature flag alone is global, not owner-only. Test guest/other-user denial. |
| Feature isolation | `coaching/feature.py` and `adapters/http.py`: creation/lifecycle default false; configured provider must be explicitly injected | New preview-only mode, off by default. Keep production settings unchanged. Never enable the new experimental path for all authenticated users. |
| Assessment/screening | Existing profile/limitations fields and specialist readiness concerns | Persist an explicit completed/incomplete/restrictions receipt with provenance. Do not interpret an empty limitations field as a passed screen. Unresolved restrictions block activation. New Stage7C.4 receipts are experimental and not persisted to the app. |
| Generation | Injected provider boundary; existing roadmap/assessment/service | Bridge an individually reviewed, independently valid prescription into an isolated proposal. The current service has up to three attempts plus AI critique, and MiniProvider fixes gpt-4o-mini: it must NOT inadvertently run that flow for a two-request Luna tool experiment. No production model replacement. |
| Persistence | `sqlite_store.py`: explicit additive migration, request keys, owner checks, state tokens, proposals, transactions, expected revisions and current roadmap | Use disposable preview DB first; later an explicitly approved owner test store. Preserve legacy training/dated actuals. Tool adapter has no database access and cannot activate. Individual acceptance must remain separate from numerical success. |
| Display | Existing legacy projection, typed targets, `PlanScreens.tsx`, `ExerciseSets.tsx`, web coaching components | Verify exact exercises/order, warmups versus working sets, ranges/rest/RIR cues, dates/current phase and unknown loads on the owner's device. Do not replace functioning navigation to conduct the trial. |
| Actual logging | `training_diary.py`: dated per-set weights/reps/completion, revision checking and snapshots; mobile saves per-set measurements | Actual resistance UI renders weight/reps but not RPE/RIR input, despite a stored rpe field in its local row model. Surface optional actual RIR with explicit semantics or retain explicit effort notes/manual review. Never infer RIR from a tick or blindly convert RPE. Missing effort means hold automatic progression, not block ordinary logging. |
| Units/calibration | Canonical exercise IDs, exact-variant history and existing unit/calibration guards | First owner trial uses a reviewed supported unit convention. Explicit kg for comparable barbell/dumbbell work; assistance, per-hand machines/bodyweight must retain distinct unknown/nonnumeric semantics until supported. UI's “0kg for bodyweight” is not evidence of measured strength. Do not transfer loads between variants. |
| Recovery/limitations | Coach screen feedback; structured resistance reports and lifecycle report repository | Add/use a small owner check-in for recovery/technique/restrictions and “unknown”. New pain/restrictions require review; no automatic load increase. Preserve dated corrections and feedback history. |
| Substitutions | Existing exercise replacement and dated adjustment paths; lifecycle replacement retains history and clears unsupported loads | Exercise replacements in the experimental programme must pass the same eligibility/time/workload checks. Verify dated identity and completion history survive replacement; no unmeasured load transfer. |
| Progression | `training_review_policy.py`, comparable observations and hypertrophy lifecycle: incomplete results hold; measured evidence and recovery drive changes | Keep those guards. Begin with manual review of the owner's observations rather than requiring a complete adaptive-intelligence product. No calendar or completion-only progression; no regeneration of a successful routine without reason. |
| Spending | Provider call/deadline limits exist; research scopes have durable reservations and single-use IDs | Before enabling an owner preview provider, enforce a durable **application** spend limit and idempotent job ownership. Research journal approval is not an app entitlement. Do not reuse consumed scopes or the legacy three-attempt loop. |
| Hosting | Flask/gunicorn dependencies; existing FileMutex has Windows and POSIX implementations | Inspect/package a separate Linux preview environment, run focused tests and freeze its source/environment there. Current experiment imports research modules and pins numpy/scipy metadata; production requirements do not include them. No SciPy deployment or solver is required by this preparation. Linux runtime compatibility is NOT demonstrated here. |
| Rollback | Defaults disabled; legacy compatibility adapter/history readers; owned versioned active roadmaps | Kill switch stops new experimental generation, leaves dated logging/history readable and preserves the prior plan. Test rejection, interrupted jobs and stale acceptance without partial activation. No destructive rollback/migration. |

## Small implementation sequence for separate approval

1. Owner allowlist + off-by-default preview configuration + isolated store and
   immutable screening receipt. Exercise the existing denied/owned/stale paths.
2. Read-only programme preview/import bridge using independently checked and
   individually reviewed prescriptions, with explicit acceptance. Keep generation
   provider off until its model/spending/job controls are separately approved.
3. Reuse workout display/logging, add the minimum effort/unit feedback needed for
   the chosen owner programme, and verify dated actuals, substitutions and recovery.
4. Run an owner journey in the isolated Linux test environment: screen → review
   proposal → accept explicitly → perform/log → substitute if necessary → review
   recovery/results → hold or justify a small change. Demonstrate kill switch and
   rollback before any authorised hosted/private mobile trial.

## Private alpha gate

Owner authentication/allowlist, completed appropriate screening, supported known
constraints/units, independent full validity, individual human review, explicit
acceptance, correct display, reliable dated logging and hold-on-incomplete evidence
are required. A favourable tool result alone satisfies none of the human/activation
gates. An incomplete-screen research draft remains ineligible for client activation.

The first owner trial can use a small reviewed programme and manual weekly review;
it need not wait for every plateau, phase, longitudinal intelligence or automation
capability. Missing actual effort can safely hold progression while logging is
tested. Public/commercial acceptance, qualified assessment and evidence of training
effectiveness remain separate. No owner alpha is activated or declared ready today.
