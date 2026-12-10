# Stage 6 controlled live evaluation — original proposal and execution record

The owner requires a separate numeric spending authorisation. **On 10 December the owner approved this four-profile $0.25 pilot. It stopped after H06's first rejected draft; reported usage cost was $0.0037134. H08/H12 were not run.** See the [actual execution report](STAGE6_LIVE_PILOT_2026-12-10.md), including the zero-dispatch configuration failure and its unspent continuation. This does not approve a further paid run after the stop condition. The original proposed scope/estimates below remain an audit record, not actual results. Use **gpt-4o-mini only**, no fallback; stop if unavailable. The [official model page](https://developers.openai.com/api/docs/models/gpt-4o-mini) marks it deprecated; these three responses used its documented snapshot. Listed rates were rechecked 10 December: input/output $0.15/$0.60 per million, cached input $0.075.

## Concrete first pilot

Scope: **H02, H06, H08, H12, once each**, as versioned in `fixtures/stage5-live-profile-manifest.json`. These cover intermediate balanced training, leg priority, limited time and an unresolved safety concern expected to defer. The broader 17-profile matrix also covers beginner/advanced, recovery, return from interruption, equipment/preferences, matched time/priority counterfactuals and hold/comparable-result controls. It is ready offline; this first pilot does not cover it all or establish stochastic consistency.

The current dry estimate is retained in `fixtures/stage6/pilot-estimate.json.gz`: rough first-pass inputs plus maximum output cost approximately **$0.0251**; conservative bounded repair reservation approximately **$0.1561**. Proposed hard process cap **$0.25**, limited to this pilot. These are estimates, not actual usage or an account billing balance. Input approximation is four UTF-8 bytes/token; pre-dispatch reservation conservatively uses serialized UTF-8 bytes plus protocol allowance. A provider billing anomaly cannot be guaranteed away by a client-side cap.

Each supported creation uses roadmap (2,200 output tokens maximum), prescription (5,000), structured critique (1,600); up to three prescription/critique attempts, **maximum seven requests/profile** and 110-second operation deadline. H12 should make zero calls. Unexpected model, hard contract/constraint failure, provider failure, cap exhaustion or malformed billing evidence stops further dispatch; uncertain/time-out billing retains the reservation. No SDK retries, duplicate approval reuse or automatic paid reruns. Valid critique-requested repairs are retained separately. Process caps do not constitute a production-wide quota.

Exact command, **only after new owner approval referencing this scope and cap**:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_coaching_lifecycle.py --live --cases H02 H06 H08 H12 --max-cases 4 --review-generated --approval-id OWNER_APPROVAL_REFERENCE --max-cost-usd 0.25 --output .training-evaluation/stage6-live-pilot
```

The reference must identify a real approval, not a placeholder invented by an operator. The one-use repository-local approval ledger prevents reusing it with another output directory. Failed attempts require review and new approval, not deleting the ledger. The harness reads the existing backend environment only after all live opt-in guards; never paste keys into chat, commits or coach packets. It uses artifacts only, no application database or publication.

## Evaluation and follow-on sequence

Retain raw/parsed drafts, all validation/critique events, rejected outputs, repairs, provider/request IDs and response model, per-call latency, token/cache usage, estimated billed cost/reservation and accounting uncertainty. Report first-pass validity separately from final accepted-after-repair. A safety clarification is not an invalid programme or a quality pass. Expose failures rather than selecting only accepted programmes. Stop and classify assessment/catalogue/policy/validation/orchestration/prompt-model roots before another run.

`--review-generated` derives seven labelled synthetic follow-up reviews from each **actual generated block**: no actuals, favourable results, poor recovery, partial actuals, plateau, equipment change and exercise preference change. These execute real specialist review and validation with **zero adaptive model tasks**. Their synthetic observations are not physiological effectiveness evidence. The separate 26-week real-API replay tests cumulative publication/history. Neither substitutes for a qualified review of actual live outputs.

After pilot review, propose a separately capped **remaining-profile** and **selected identical-profile repeat** scope (`--repeats 2` or `3`, maximum three). No cap for a different/repeated scope is implied by $0.25. Compare within-profile constraints, complete-week selection/dose/coverage/fatigue, rationale, review decisions, repairs, cost and latency using the same categorical rubric. Different valid exercise lists are permitted. Hash-identical offline fixtures prove bookkeeping, not stochastic model consistency. Do not make population reliability claims from this small sample.

Build a new neutral coach packet from each retained run; do not overwrite old assessments:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/build_stage6_review_pack.py --details PATH_TO_LIVE_TIMESTAMP_DIRECTORY --estimate PATH_TO_ITS_SUMMARY_JSON --output .training-evaluation/stage6-live-coach-pack-NEW
```

Give only its `reviewer` directory to an owner-selected qualified resistance-training coach. Keep mapping separately; source text may still reveal provenance, so perfect blinding is not claimed. Verify credentials independently, retain disagreement/re-review and assess all material defects before acceptance. Live evaluations, qualified assessment, owner-controlled application testing and real-world application remain pending. The [acceptance gate](STAGE6_ACCEPTANCE_GATE.md) stays closed.
