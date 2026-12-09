# Retained Stage 6 evidence

Every profile, observation, measurement and programme here is **synthetic**. Offline fixture approval is not live AI performance, independent professional assessment or physiological effectiveness. See the [verification report](../../STAGE6_VERIFICATION.md) and [closed acceptance gate](../../STAGE6_ACCEPTANCE_GATE.md).

- `summary.json`: final 14 × 26 replay, 364 review points, 34 offline runs / 196 generated-block follow-ups, decision counts, history result, canonical LF source hashes and archive byte hashes/sizes.
- `longitudinal-complete.json.gz` / `longitudinal-examples.md`: final full exported decisions, before/after edits, references, complete retained programme/roadmap examples and readable initial/action weeks. Earliest dated prescriptions/actuals are asserted unchanged; only the deliberately dynamic current-profile-status label is excluded. Synthetic changes do not predict human outcomes.
- `stage6-attempt-*.json.gz` and earlier `stage6-longitudinal.json.gz`: immutable/earlier-source passes retain their own provenance. The 338-review earlier pass is distinct from the final 364, never added to it. The interrupted final-longitudinal console log has no completed result/JSON and is not a passing run.
- `repeated-generated-programmes-and-reviews.tar.gz`: complete exact-byte inputs, drafts/events, validated roadmaps/blocks, outcomes and all seven derived review scenarios from the final 34-run matrix. Identical fixture repeats cannot measure stochastic consistency.
- `retained-failed-derived-review-attempts.tar.gz`: timestamped failed H08 preference-substitution attempts with inputs/rejected review evidence, before duplicate selection was corrected. Other early focused failures are in the retained `.txt` logs. The first H11 failure log remains, but a pre-repair shared-directory overwrite means its complete original context is not claimed preserved.
- `qualified-coach-reviewer-packet.tar.gz`: 34 neutral programme packets, full draft/validation history and scenario feedback/decisions, plus blank categorical assessment forms and readable complete-week index. **Zero qualified assessments, zero live AI runs**. Give this archive's contents to an owner-selected qualified reviewer; do not include the separate mapping.
- `coach-mapping-keep-separate.json.gz`: audit mapping and original exact outcome hashes, separate from blinded review. Masking is best-effort, not guaranteed. `descriptive-metrics.json.gz` contains bookkeeping counts, not quality scores.
- `before-after-programmes.md` / `stage6-comparisons.json.gz`: eight full synthetic comparisons and 16 unchanged legacy semantic cases. Exact original screenshot reproduction remains unavailable.
- `pilot-estimate.json.gz`: fresh fixed-mini H02/H06/H08/H12 cost estimate and proposed $0.25 process cap, **not approval or actual spending**.
- Backend/mobile/build/focused test logs and `stage6-browser-smoke.json.gz`: actual results and stated untested boundaries. Warnings in the full suite include intentional mocked rejection/failure cases; use the actual final unittest result, not individual warning lines, as the regression outcome.
- `stage6-rowing.txt`: five test passes followed by an exit-1 historical Slice-C byte-immutability check. The original assertion is preserved and explicitly not a current-source pass; Stage 5 intentionally changed that generic adapter. Core registry/contracts/planning, provider and rowing source remain unchanged during Stage 6.

Archives contain no application databases, environment files, credentials, real user exports or owner attachments. No paid requests or outside messages were sent. Source fixtures remain versioned in `../stage5-live-profile-manifest.json`; the earlier Stage 5 evidence/baseline is untouched.

Recreate after completing the actual successful final replay and reports:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/package_stage6_evidence.py
```

The packager asserts all 14 labelled scenarios, 364 reviews, success, exact tested **working-copy byte hashes**, and the 34-run/196-review counts before packaging. Replays preserve original Windows byte fingerprints. `summary.json` additionally records canonical **LF** source hashes for comparison to Git blobs/fresh checkouts. Plain logs/Markdown normalise LF and terminal blank lines without removing any error/result text; original stdout remains in ignored evaluation results. Gzip JSON reports normalise LF, while tar members preserve their original bytes (including line endings) so the outcome hashes in the mapping are directly verifiable. Scoped attributes keep published plain text LF on Windows. Archive hashes cover the actual committed bytes.

The mapping's source references were generated as Windows paths; normalise `\\` to `/` before looking up a tar member. An initial manual verifier omitted that conversion and stopped at a missing-member KeyError; the retained diagnostic distinguishes this lookup error from a hash mismatch. Exact source/outcome byte criteria are unchanged.

Extract only into a fresh ignored review directory. Standard gzip/tar/JSON readers suffice; no custom viewer or provider access is needed. Keep any completed human assessments as new immutable review artifacts; the packet builder refuses to overwrite an existing packet directory. No assessment is inferred from blank forms or software passes.
