# Stage 5 verification and review handover — 9 December 2026

Implementation is bounded to adaptive hypertrophy and remains disabled in production. [Architecture/policy summary](STAGE5_HYPERTROPHY_LIFECYCLE.md), [live-evaluation proposal](COACHING_V2_EVALUATION_PLAN.md), [safe testing guide](COACHING_V2_TESTING_GUIDE.md), [branch safety record](STAGE5_DEPLOYMENT_SAFETY.md). The original master and measured legacy baseline are preserved unchanged. The supplied Stage 3 document is retained verbatim; later explicit Stage 5 authority permits only this bounded implementation.

## Actual regression results

Environment: Windows PowerShell, existing `backend/.venv` (**Python 3.14.8**, also recorded by the simulation), existing npm lockfiles. No dependency/model upgrade was performed.

| Check | Actual result |
|---|---|
| Baseline before Stage 5 | 303 backend tests passed, 87.498 seconds |
| Final full backend discovery | **337 passed**, 116.645 seconds; zero failures/errors/skips |
| Real API/persistence + observations + lifecycle focused milestone | 28 passed, 5.872 seconds |
| Adversarial independent quality checks | 9 passed, 1.263 seconds; network, SQLite and SDK denied |
| Existing rowing extension flow | 5 passed, 2.284 seconds |
| Deterministic legacy behavioural comparison | **16 unchanged**; original baseline not rewritten |
| Controlled full-week before/after fixtures | 8 complete examples; zero paid calls |
| Stage 3 dry evaluation matrix | **17 completed offline**, zero failed cases; pain deferral/no-actual hold made zero provider tasks |
| Final longitudinal matrix | **12 athletes × 26 weeks = 312 review points passed**, zero failures, all earliest dated prescription/actual checks passed, zero adaptive provider tasks |
| Web | `npm run build` passed; 319 modules transformed; final normal build restored after isolated API preview |
| Native compatibility | `npm test -- --runInBand`: **6 suites / 40 tests passed**, 35.922 seconds; `npm run typecheck` passed |
| Final browser smoke | Disposable account: unknown feedback held; corrected structured report proposed measured changes; explicit acceptance created revision 2; reload preserved both hold and accepted decision history |
| Real device / live model / independent coach | **Not run / not approved / pending** |

Exact commands and isolated setup are in the testing guide; retained stdout and artifact hashes are in `docs/fixtures/stage5`. Test warnings concern deliberately rejected fixtures and Expo Go notification availability; they do not establish native lock-screen behaviour. No Expo build/release was requested or run in Stage 5.

The historical strict source-hash baseline will correctly differ at `training_audit.py`: its two residual four-week index clamps now use the actual previous block length. `training_coach.build_context` also accepts a bounded optional history window, with the original 28-day default retained. These are intentional variable-horizon/context changes, separately documented from the **16-case semantic parity** result. The original Slice D 20-file unchanged proof is historical evidence at its recorded commit; it is not a claim that all later lifecycle development leaves those files byte-identical. Current rowing integration still passes, and no rowing methodology was added to core or another specialist.

## Longitudinal evaluation

The final 12 × 26-week result and exact decision counts are recorded in [the synthetic summary](fixtures/stage5/summary.json) and [readable full programme/roadmap examples](fixtures/stage5/longitudinal-examples.md). All **312** review points passed. Four scenario histories earned anchor revisions from sustained measured workload; others retained their anchors. `longitudinal-complete.json.gz` contains every recorded review and complete retained programme example; timestamped attempt archives preserve unsuccessful runs. The packager verified exact tested-source hashes and retained 22 hashed artifacts (about 4.1 MB; exact sizes in the summary), with readable examples/summary alongside. Text logs use LF for portable hashes; original raw stdout/source hashes remain retained. These are scripted **software challenges**, not estimated muscle growth, real athlete histories or live AI programme samples.

The simulator uses actual Flask APIs, immutable reports, set logging, validators, revisions and explicit future acceptance in fresh disposable SQLite. It blocks live SDK/network calls and asserts no adaptive provider requests. Cases cover successful progression, plateaus, poor recovery, insufficient challenge, missed sessions, reduced availability, equipment changes, changed muscle priority, interruption, conflicting effort, incomplete logs and phase completion. Every scenario must demonstrate its intended response; merely completing the loop is insufficient. Missing/incomplete logs cannot progress, conflicting effort cannot progress, and poor recovery cannot increase demand. Earliest dated prescription and actual snapshots must remain equal; only the API's intentionally computed current-profile-status label is excluded from historical prescription equality.

## Failed evidence and corrective actions

Failures were investigated with retained internal validation traces and full rejected proposal/context evidence; hard validators were not weakened.

| Finding | Correction / current evidence |
|---|---|
| Variable-horizon continuation indexed a fourth week that did not exist | Use actual previous-block length; variable-horizon policy tests plus full legacy parity pass. |
| Reduced availability claimed time-limited shortfalls even though a useful direct set fitted | Bounded redistribution after trimming, inside requested minutes, original weekly set count and unchanged independent caps; real validator still blocks unjustified exceptions. |
| Two same-variant sessions had different latest loads; an older known prescription exceeded the latest measured review bound | Retain the strict bound and explicitly clear unsupported load targets for context-specific recalibration; do not transfer another variant's load or silently clip weights. |
| Leaving recovery/calibration restored build-dose expectations before current evidence justified them | Retain the accepted manageable target envelope; post-recovery transition targets current demonstrated work. Later volume trials need new evidence and unchanged caps. |
| Reports with contradictory high actual effort could otherwise qualify for a strategic milestone/anchor | Check contradiction before phase advancement; high effort vetoes anchor evidence. |
| Same observations could potentially be reused after acceptance | Persist consumed progression references and require current prescription/phase/set/load/rep comparability. |
| Assistance/band/bodyweight kg meaning was ambiguous; per-set measurements could be flattened | No automatic kg changes for ambiguous variants; preserve individual set load vectors and each set's effort/RIR. |
| Computed current-profile status differed after equipment changed | Preserve full dated prescription/actual comparison; exclude only that dynamic nonhistorical label. |
| Offline fixture draft failed material coverage with useful work/time still available | Fix the labelled offline fixture builder rather than relaxing production acceptance; full 17-case dry path passes. |

Initial full longitudinal attempts completed **235** and **263** review points before their respective failures; they remain failures and are not combined into the final success count. Additional diagnostic/earlier-source attempts are retained with their own status/provenance. Targeted replay across recovery, availability and interruption then passed 42 review points before the final complete run. Failed focused checks and the first dry-manifest failure log are retained as well.

## Limits and decision

No actual live AI sample has been graded, and no qualified-coach or real-world outcome assessment has occurred. Numeric exposure/effort/phase gates are versioned engineering review heuristics. This is not proof of hypertrophy mastery or an individual optimal dose. Muscle-priority changes currently revise strategic emphasis while later workload edits still need evidence; nutrition questions do not establish the cause of a plateau. Assisted/band/bodyweight numerical progression needs a richer unit/direction contract. State-fingerprint/history queries remain an identified scaling concern; the 26-week harness is a correctness check, not a production load benchmark. Native lifecycle-report/roadmap UI and device testing remain future work; compatible daily projection is preserved.

**Go:** independent source/programme review and isolated testing. **No-go:** production activation, main merge, paid pilot without new approval, production migration/deployment or Expo release. The separate pilot proposal is gpt-4o-mini only with a proposed $0.25 hard process cap; it has not been run.

The official model catalogue currently marks GPT-4o-mini deprecated. Future live availability is unverified; no paid probe or model change was made. See the evaluation plan's primary source and stop policy.

## Commit and review references

- `b06242b` — comparable resistance observations and versioned reports.
- `24aaf34` — measured lifecycle policy, preserved constraints and owned future publication.
- `a132c3e` — review interface, disposable preview and gated mini-only evaluation preparation.
- `be8c337` — complete simulation/evidence package and branch deployment guard.
- A final artifact-portability follow-up normalises log line endings and pins scoped LF attributes; no training behaviour changes. Verify the remote head against the SHA supplied in the completion response.

Development branch: [codex/stage5-hypertrophy-lifecycle](https://github.com/Sosenaa/pocketPT/tree/codex/stage5-hypertrophy-lifecycle). No PR is opened because cloud PR preview creation is outside the authorised non-deployment scope.
