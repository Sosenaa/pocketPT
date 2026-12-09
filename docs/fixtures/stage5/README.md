# Retained Stage 5 evidence

All athlete inputs, measurements and programmes here are **synthetic software fixtures**. No live AI calls, real athlete results, qualified-coach approval or physiological predictions are represented.

- `summary.json`: final matrix counts, per-scenario decisions, history checks, source hashes and archive hashes/sizes.
- `longitudinal-examples.md`: readable complete initial weeks and first accepted programme for each demonstrated action, including roadmap purposes/horizons/milestones.
- `longitudinal-complete.json.gz`: every final weekly coaching decision, before/after targets, references and complete retained programme examples/ledgers.
- `stage5-attempt-*.json.gz`: original timestamped full attempts, including failures and earlier-source passes. Keep their individual status/provenance; never add their review counts to the final run or relabel them as final-source results.
- `dry-programme-examples.json.gz`: full outcomes for the 17-profile **offline fixture** evaluation. Mock critique approval is not independent professional judgement.
- `stage5-comparisons.md` / `.json.gz`: eight controlled full-week before/after examples and the 16-case legacy semantic-parity result. Exact original user reproduction remains unavailable.
- `stage5-*-verified.txt`, other test/build logs and estimate files: actual checks, failures and later passes. Earlier failed focused checks remain retained.
- `stage5-availability-debug2.json.gz`: the rejected proposal/context and original strict validation trace behind the load-context correction. No validator was relaxed to accept it.

Large JSON is gzip-compressed to keep the repository reviewable. This is ordinary lossless JSON, not a custom format.

Text artifacts normalise line endings to LF and terminal empty lines to one final newline for portable Git hash/whitespace checks; original raw stdout remains in the ignored results directory. Scoped Git attributes preserve LF on fresh Windows checkouts. The summary records original source hashes as well as archived artifact hashes. No test result or error content is removed.

Recreate the package after a complete successful run with:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/package_coaching_lifecycle_evidence.py --simulation .training-evaluation/stage5-simulation-verified.json
```

The packager checks synthetic labels, all 12 scenarios, at least 24 weeks, passing matrix status and exact tested-source hashes. It refuses a changed source checkout. To inspect the complete final JSON locally:

```powershell
@'
import gzip
from pathlib import Path
out = Path('.training-evaluation/stage5-unpacked.json')
out.parent.mkdir(exist_ok=True)
out.write_bytes(gzip.decompress(Path('docs/fixtures/stage5/longitudinal-complete.json.gz').read_bytes()))
print(out)
'@ | .\backend\.venv\Scripts\python.exe -B -
```

[Verification report](../../COACHING_V2_VERIFICATION.md) · [Policy and limits](../../STAGE5_HYPERTROPHY_LIFECYCLE.md) · [Testing guide](../../COACHING_V2_TESTING_GUIDE.md) · [Unapproved live pilot](../../COACHING_V2_EVALUATION_PLAN.md)
