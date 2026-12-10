# Stage 6A proposed live verification — NOT AUTHORISED

The [Stage 6A brief](POCKETPT_STAGE_6A_INSTRUCTIONS.txt) authorises offline development only. The earlier pilot stopped on a hard failure; unused historical allowance is not permission to resume. **No paid Stage 6A request has been sent.** This proposal requires a new explicit owner approval with a numeric cap and scope.

## Bounded scope

Propose **H02, H06, H08 and H12, once each, GPT-4o-mini only**, with a new **$0.25 process cap**. Preserve their exact frozen input hashes. H02 tests optional baseline calibration, H06 lower-body allocation, H08 constrained equipment, and H12 essential/safety clarification without model dispatch. No repeats, extra cases, changed targets, model fallback, publication, production data, deployment or acceptance-gate opening are included.

The retained offline estimate is [pilot-estimate.json.gz](fixtures/stage6a/pilot-estimate.json.gz): rough first-pass input plus maximum output **$0.024951**; conservative bounded-repair reservation **$0.153729**. These are planning estimates using $0.15 input / $0.075 cached input / $0.60 output per million tokens, not actual new token use or an account balance. The estimator assumes four UTF-8 bytes/token for the rough input estimate; reservations use serialized bytes plus protocol allowance. Recheck current published rates before approval/execution. This document does not authorise a paid availability probe; stop if the approved model is unavailable.

The existing workflow remains roadmap (2,200 output tokens), prescription (5,000), independent critique (1,600), at most three prescription/critique attempts: **maximum seven calls/profile**, operation deadline 110 seconds. H12 should use zero. A normal supported first pass is three calls; the new allocation layer adds none. Reservations cover in-flight calls and retain uncertain billing. Client-side reservations cannot guarantee provider-side billing anomalies away.

## Execution and stop rules

Only after that new approval, record its actual reference and use a fresh output directory:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_coaching_lifecycle.py --live --cases H02 H06 H08 H12 --max-cases 4 --review-generated --approval-id ACTUAL_NEW_OWNER_APPROVAL_REFERENCE --max-cost-usd 0.25 --output .training-evaluation/stage6a-live-NEW
```

The placeholder is not approval. Do not run this command now. Existing guards require live opt-in, approval reference, process cap, mini-only provider and a one-use approval ledger. Never remove a ledger to retry. The harness uses artifacts, not an application database, and never publishes a programme. No SDK retries or automatic paid reruns.

Stop further dispatch on the first hard schema/allocation/independent-validation failure, provider error, unavailable/unexpected model, accounting uncertainty or exhausted cap. A qualitative request for a bounded repair is distinct from a hard rejection; retain both initial and repaired outputs. Do not spend remaining allowance on investigation after a stop. Review the evidence and obtain new authorisation before any further paid work.

## Questions the pilot must actually answer

- Does H02 avoid clarification solely for optional kg/per-muscle baseline, while retaining unknown loads and legitimate questions?
- Does H06 translate unchanged group targets into exercise-specific working counts, direct frequency, complementary selection and honest overlap arithmetic? Does declared allocation match every detailed set?
- Are full-week regional coverage, adjacent fatigue, effort, reps, rest, justified exceptions and calculated duration coherent? Available minutes are a target, not a reason to fill time or consume the 20% allowance.
- Can the approved model follow the compact candidate table and expanded response within unchanged output limits? A completed but inadequate draft and a truncated draft have different causes.
- Do H08 restrictions and H12 safety behaviour remain intact? Do synthetic derived reviews preserve history and hold with incomplete logs?

Retain exact requests, raw drafts, allocation, rejected and materialised prescriptions, independent ledgers, validation/critique events, repairs, provider status/model, latency, input/cached/output tokens, billed-cost estimates/reservations and source/input hashes. Report first-pass and post-repair denominators separately, including clarification and unrun cases. The seven derived follow-up scenarios are synthetic software checks with no adaptive model calls; they are not biological outcomes or live adaptive-model evidence.

Assess full programmes using the existing categorical rubric and neutral qualified-coach packet builder. Do not count fixture approvals, AI critique or developer judgement as independent professional assessment. This four-case pilot would be diagnostic, not a reliability or physiological-effectiveness study. Stochastic repeats, qualified review, owner application acceptance and real-world testing remain separate requirements. The gate remains **CLOSED** regardless of a small pilot's result until those requirements are satisfied.
