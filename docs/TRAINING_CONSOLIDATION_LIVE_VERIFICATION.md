# Training consolidation - live AI verification

28 December 2026

## Scope and authorisation

- Maximum reservation: **USD 2.3925** (two jobs at USD 1.19625 each).
- Maximum provider requests: **4**, including corrections.
- Two isolated synthetic athletes only; **gpt-6-luna**, low reasoning effort.
- Generated through the normal `/api/training/programmes` lifecycle in an isolated SQLite database.
- No production changes or application-code changes.

## Recovery of the interrupted run

The Antigravity task limit interrupted the agent after the first athlete and several pre-dispatch validation retries for the second athlete.

- `run_live_verification.py --athlete strength` had **completed** (task `task-153`, exit code 0, 14 seconds): job `20147a3ffccb4b2798d44fb4f16ac7cf`, one provider request, candidate 1 accepted and plan 1 active. The existing `strength_result.json` was recovered rather than regenerated.
- The first half-marathon attempts never reached readiness, screening or generation. They failed while saving personal details because the scratch script sent the invalid enum `trainingEnvironment: "home"`; the application correctly returned HTTP 422. No half-marathon job, approval or provider request existed before continuation.
- No script process was still running and no job was `queued`, `running` or `stopped`.
- Only the scratch verification script was corrected (`trainingEnvironment` changed to `home_gym`). No application files or spending protections were changed.

## Final live execution

| Athlete | Plan | Job | Request | Validation | Acceptance |
| --- | --- | --- | --- | --- | --- |
| Strength | `Strength` (id 1, active, 2026-12-29 to 2027-01-25) | `20147a3ffccb4b2798d44fb4f16ac7cf`, `awaiting_review` / `complete` | `f11bc0e7307847e49c08857b3546cfa9`, initial, `accounted` | `valid_awaiting_qualitative_review`, 0 mandatory failures | Candidate 1 `accepted` |
| Half-marathon | `Half-Marathon Aerobic Base — Four-Week Block` (id 2, active, 2026-12-29 to 2027-01-25) | `4691f0437bb24aeba3ee96d436c64afb`, `awaiting_review` / `complete` | `2b759bafa12543b484b08b3246b61007`, initial, `accounted` | `valid_awaiting_qualitative_review`, 0 mandatory failures | Candidate 2 `accepted` |

The second athlete's half-marathon event is **2027-03-28** (89 days from the 2026-12-29 start). The generated roadmap has four contiguous phases: `running_base` (2026-12-29 to 2027-01-25, 4 weeks), `endurance_development` (2027-01-26 to 2027-03-14, 7 weeks, provisional), `taper_and_event` (2027-03-15 to 2027-03-28, 2 weeks), and `post_event_recovery` (2027-03-29 to 2027-04-11, 2 weeks).

The complete roadmaps and every dated workout, exercise, set, rep, rest, effort and duration are exported in [TRAINING_CONSOLIDATION_LIVE_WORKOUTS.md](TRAINING_CONSOLIDATION_LIVE_WORKOUTS.md).

## Final state and accounting

- Generation jobs: 2 total, both complete; **0 queued, running or stopped**.
- Provider requests: **2 total, both initial, 0 retries, 0 unaccounted**; both have response IDs and recorded costs.
- Candidates: 2, both `accepted`; plans: 2, both active in the isolated database.
- Approvals: 2, both status `complete`, each cap USD 1.19625, total committed cap USD 2.3925.

| Metric | Strength | Half-marathon | Total |
| --- | ---: | ---: | ---: |
| Provider requests | 1 | 1 | **2** |
| Input tokens | 7,426 | 5,540 | **12,966** |
| Output tokens | 1,477 | 3,643 | **5,120** |
| Reasoning tokens | 171 | 482 | **653** |
| Latency (seconds) | 11.09 | 21.50 | - |
| Standard usage-derived USD | 0.001666675 | 0.002513925 | **0.004180600** |
| Conservative accounted upper USD | 0.001833343 | 0.002765318 | **0.004598661** |

The token and cost figures are usage-derived accounting calculations, **not invoices**. Both approvals remain committed against the USD 2.3925 shared reservation ceiling, so reported **unused reservation capacity is USD 0.000000**. Although the original ceiling allowed up to four provider requests, no further request is authorised or dispatchable without a new approval; none was made.

## Review status

Both programmes passed the current technical validation and were explicitly accepted into the isolated accounts. The checks verify contract and lifecycle behaviour only. **Specialist qualitative review of both live programmes remains outstanding**, and these outputs are not evidence of coaching effectiveness or physical outcomes. The overall release remains blocked on that review, deployed-route/flag verification and signed Android device verification.
