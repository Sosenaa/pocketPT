# Stage 6A retained offline evidence

This increment uses **synthetic profiles and deterministic fixtures** plus replays of previously paid, frozen H02/H06 outputs. It contains **zero new paid requests, qualified assessments or physiological outcomes**. Read the [verification report](../../STAGE6A_VERIFICATION.md) and [closed gate](../../STAGE6_ACCEPTANCE_GATE.md).

- `summary.json`: final actual counts, input/source hashes, artifact hashes/sizes and local implementation commit. Source hashes use canonical LF; tar members preserve exact working-file bytes. These distinguish software reproducibility from programme quality.
- `frozen-comparison.json.gz`: complete new fixture control, original failure replay results, worksheet, candidate table, schema/instructions, unchanged budget assertion, original timer/token observations and H02 uncertainty. Its frozen source archive hash refers to untouched `../stage6-live-2026-12-10/exact-live-attempts-and-approval.tar.gz`. No claim of a repaired live result.
- `earlier-expanded-request-comparison.json.gz`: earlier design's 50,264-byte request, retained alongside the final 37,115-byte request versus original 39,230. Bytes are not measured new provider tokens.
- `complete-programmes-and-derived-reviews.tar.gz`: full exact inputs, proposals/events, roadmaps, outcomes and seven derived scenarios for the final 34-run fixture matrix. `matrix.json.gz` records per-run results/paths/estimates. Identical fixture repeats do not measure stochastic consistency. Some runs are clarifications or adaptive review inputs, not complete generated programmes; see summary outcome denominators.
- `prepared-coach-review-packet.tar.gz`: 34 neutral packets, complete weeks/roadmaps, original review evidence, retained drafts and blank categorical assessment forms. **Zero qualified reviews**. Give only this packet's contents to an owner-selected qualified reviewer; keep `coach-mapping-keep-separate.json.gz` separate. `descriptive-metrics.json.gz` is bookkeeping, not a quality score. Masking is best effort.
- `legacy-comparisons.json.gz` / `before-after-synthetic-programmes.md`: 16 unchanged legacy semantic variants and eight complete controlled comparisons. The original screenshot cannot be exactly reconstructed without the original authorised saved profile/provenance.
- `stage6a-baseline.txt`: 355-test pre-change baseline. `stage6a-first-specialist.txt`: initial four correspondence errors, **not a pass**. Subsequent logs retain their own denominators; final `stage6a-release-backend.txt` is **368 passed / 95.067s**, final focused log is **13 passed / 3.305s**. Intermediate passes are not additional independent evidence. Warnings/CLI errors from intentional negative tests do not override the final unittest outcome.
- `source-invariants.json`: exact unchanged independent validator function hashes, protected source files and frozen input identities. No threshold/target/profile was weakened to make the control pass.
- `pilot-estimate.json.gz`: proposed new four-case mini-only scope, rough first-pass maximum-output estimate $0.024951, bounded-repair reservation $0.153729, proposed cap $0.25. **Not approval or actual new spend.** Full matrix estimates apply to a different scope and do not authorise it.

Archives exclude environment files, credentials, user databases and owner attachments. They contain no production-user exports. Paths inside archives are relative; external working-directory references in reports describe original provenance only. Do not extract over application/user storage.

The packager reads only named offline artifacts and source files, asserts final counts, unchanged frozen hashes and protected validators, and records the implementation checkout:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/package_stage6a_evidence.py
```

Use fresh ignored directories for new runs/packets. Do not overwrite completed human reviews or historical failed evidence. The earlier Stage 5, Stage 6 and real pilot evidence remains untouched. Local commits only; no Stage 6A branch push is authorised.
