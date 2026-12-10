# Stage 6B controlled live protocol — awaiting owner approval

**Subsequent status:** the owner explicitly approved the scope below; [execution stopped on H06's first prescription contract failure](STAGE6B_LIVE_RESULTS_2026-12-10.md). This is the retained proposed protocol, not permission to reuse the stopped approval or run the remaining cases.

Authority: [Stage 6B brief](POCKETPT_STAGE_6B_INSTRUCTIONS.txt). Read the [completed preflight](STAGE6B_PRE_EXECUTION.md) before execution. **This proposal is not paid authorisation. Historical approvals and unused allowances do not apply.**

## Proposed approval scope

**H06 → H02 → H08 → H12, once each, GPT-4o-mini only, maximum US $0.25 for this one process.** No repeats, additional cases, model fallback, paid availability probe, production data, publication, push, deployment or release. A normal supported first pass uses three calls; existing permitted critique repairs allow at most seven calls/profile (maximum 21 for the three model-eligible cases). H12 should use zero. Hard validation stops further dispatch even if almost all budget remains.

Fresh ordered offline estimate: rough first-pass input plus maximum output **$0.024951**; conservative bounded-repair reservation **$0.153729**, within the proposed $0.25 process cap. Estimates are not billing forecasts or new measured tokens. The four-byte/token rough approximation and conservative byte-plus-protocol reservation are retained unchanged. Current [official mini pricing](https://developers.openai.com/api/docs/models/gpt-4o-mini), checked 10 December, is $0.15 input / $0.075 cached input / $0.60 output per million tokens. Actual usage-derived cost must be calculated from returned input/cached/output tokens and distinguished from rounded ledger reservations, uncertain charges and any unreconciled provider invoice.

Only after explicit owner approval, record its actual new reference, verify a clean application-source identity against the manifest, and use a fresh ignored directory:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_coaching_lifecycle.py --live --cases H06 H02 H08 H12 --max-cases 4 --repeats 1 --review-generated --approval-id ACTUAL_NEW_STAGE6B_APPROVAL_REFERENCE --max-cost-usd 0.25 --output .training-evaluation/stage6b-live-NEW
```

Do not execute this command before approval. Do not invent an approval reference, delete a ledger, reuse the old approval or increase a cap. Before dispatch retain execution commit, configuration/source hashes, exact ordered frozen inputs, applicable constraints, command and approval. Keep environment files and keys out of artifacts. Existing root/backend environment loading occurs only inside the opted-in live path. SDK retries remain zero; max operation 110 seconds and output limits 2,200/5,000/1,600 remain unchanged.

## Stop and failure handling

The existing observer aborts on the **first block contract/allocation/materialisation or independent-validation failure**, before a paid repair or critique of that failed draft. Provider/startup failure, timeout, incomplete/malformed response, unexpected model, spending exhaustion, malformed usage or accounting uncertainty also stops the pilot. Save all attempts and reservations. Report the exact last completed stage. A later case not reached is unrun, not successful. Do not restart automatically, change architecture or spend the unused allowance after failure.

If a deterministic-valid programme receives a qualitative `revise`, existing bounded repair may occur within seven calls/deadline/cap. Preserve original critique/draft and distinguish each later attempt. A repair must pass the same constraints and independent critique; it cannot silently replace the first-pass result or accept itself into the application.

After a failure, reproduce from retained raw responses **offline**, with SDK/socket/database denied. Classify the originating assessment, roadmap, allocation correspondence, detailed prescription, independent validation, critique, provider or orchestration component. A request rejected by the provider for schema is different from model arithmetic failure. Save observations before proposing corrective work; do not alter targets, profiles or acceptance criteria to rescue output.

## Stage-by-stage outcome register

Derive results from raw attempts and saved events, rather than treating `first_pass_validated` as every stage's status. Keep `not reached`, `not applicable`, `rejected` and `passed` distinct:

| Measurement | Required source / interpretation |
|---|---|
| Assessment / dispatch | Saved assessment event and attempts; genuine essential question versus optional calibration question is a documented judgement |
| First roadmap contract and support | `roadmap_validated`, actual `feasibility` and questions; valid uncertain roadmap is clarification, not a generated programme |
| First allocation correspondence and adequacy | Raw declared keys/order/working counts versus detailed sets through the unchanged compiler; report group targets/frequency/overlap findings separately, because correspondence can pass while workload adequacy fails. No legacy allocation in original Stage 6 baseline, so its correspondence field is N/A |
| First detailed prescription materialisation | Raw schema/identity/units/sets and `block_proposed` or `block_contract_failed`; do not call a contract failure deterministic programme acceptance |
| First independent validation | Attempt-1 validation event with complete actual group/region/time/fatigue ledgers and original constraints |
| First independent model critique | Actual attempt-1 critique decision/findings; not reached after hard failure, and not professional certification |
| Repairs | Full original/revised inputs and outputs, scoped changes, issue provenance, attempt count and new independent results; repaired success is separate |
| Final pipeline outcome | Proposal / clarification / failed / unrun, and first-pass versus after-repair status; a proposal is never user acceptance/publication |
| Explicit user acceptance | **Not performed by this artifact-only pilot**; zero published programmes |
| Qualified / real-world assessment | Pending until actually performed; blank reviewer forms do not pass |

The four-profile result table must list all four planned profiles, even if only H06 executes. Report programme denominators using actual detailed drafts, never four planned inputs. Include number of roadmaps, clarifications, drafted/validated/reviewed proposals, repairs, hard failures and unrun cases separately. No population reliability percentage or arbitrary quality score.

## Programme assessment and comparison

For every complete or rejected draft retain the entire week and horizon, roadmap criteria, selection reasons, working/warmup counts, per-set reps/rest/effort/load provenance, direct/supporting/equivalent group and regional ledgers, day frequency, neighbouring fatigue, exceptions and calculated/requested duration. Review complementary versus redundant choices, personal priorities, recoverability, exercise ordering and progression suitability. Account for actual history/unknowns rather than treating every threshold as physiological truth. Passing arithmetic is necessary, not proof of appropriate coaching.

Focus H06 review on hamstring 12-target coverage and distribution, core, back, biceps, variable exercise dose and fatigue/time trade-offs against its **unchanged** profile. Focus H02 on whether optional working kg/per-muscle baseline requests are avoided without inventing them or ignoring essential questions. H08 is the original short-session full-gym case, not a new equipment test; H12 is the original symptom clarification case. Do not add broader coverage to this approval.

Compare with frozen Stage 6: H02 one clarification, H06 one validated roadmap and one rejected detailed draft, H08/H12 unrun. Preserve per-task actual tokens/cache usage, latency and cost; compare like stages. Additional structured fields/critique/repairs can change total cost, so report per-stage and total. Output variation and changed ordering prevent a causal or statistical reliability claim. Label observations, developer judgement, independent model critique, qualified human findings and hypotheses separately.

After an approved execution, export neutral packets using the existing builder against the actual timestamp directory and summary:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/build_stage6_review_pack.py --details ACTUAL_LIVE_TIMESTAMP_DIRECTORY --estimate ACTUAL_LIVE_TIMESTAMP_DIRECTORY/summary.json --output .training-evaluation/stage6b-live-review-NEW
```

Keep the mapping separate; do not omit rejected programmes/clarifications or overwrite completed human assessments. The `--review-generated` follow-ups are **seven labelled synthetic scenarios** per pipeline-approved proposal, with zero adaptive model calls; they test software behaviour, not real-athlete adaptation or live adaptive-model coaching.

## Deliverables after approval and recommendation rule

Retain immutable complete raw/parsed successful and rejected outputs, events, provider/request IDs, all attempts, costs/usage/latency, hashes, full programmes and neutral review packets. Write the Stage 6 versus 6B comparative report with the outcome register, full-programme findings, stop reason, remaining limitations and failure reproduction if needed. No result is currently available for Stage 6B.

If a hard failure recurs, recommend the smallest evidence-supported correction **for owner review**, without implementing it or rerunning paid calls automatically. If the diagnostic pilot succeeds, recommend qualified-coach assessment and owner-controlled application testing; repeated live consistency needs its own approved scope/cap. A four-case pilot cannot establish physiological effectiveness. In either case keep the hypertrophy gate **CLOSED**, and do not begin strength or endurance implementation.
