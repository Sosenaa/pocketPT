# Stage 6B preflight evidence — no new live execution

Read the [pre-execution report](../../STAGE6B_PRE_EXECUTION.md) and [approval-gated protocol](../../STAGE6B_EXECUTION_PROTOCOL.md). The proposed order is H06 → H02 → H08 → H12, once each, unchanged frozen inputs, GPT-4o-mini only. **No paid approval has been given for this stage. No live output or qualified assessment is claimed.**

- `preflight-manifest.json`: exact Stage 6A source commit, branch, 42 canonical LF source hashes (including all 38 previously recorded), four frozen input hashes, actual profiles/assessment/independent constraints, module/prompt/allocation versions, fixed model, operation/output/request bounds, proposed cap, test results and six artifact hashes. H12 correctly has no post-readiness independent constraints because assessment stops for unassessed pain. A false gate flag is intentional.
- `estimate.json.gz`: ordered dry run, three fixture programmes and one pre-dispatch clarification, nine mock tasks, 21 derived scenarios, zero adaptive model tasks or paid calls. Rough first-pass input/maximum output estimate $0.024951, bounded-repair reservation $0.153729, proposed process maximum $0.25. These are not actual new usage or billing. Its historical pricing-check date is unchanged; the report records the fresh public-source check.
- `ordered-OFFLINE-controls-and-reviews.tar.gz`: exact-byte dry-run requests, roadmaps, programmes/events, review inputs and outputs. Every athlete/observation is synthetic. These are not Stage 6B live results or neutral packets from actual new AI generation. Prior Stage 6/6A neutral packets and blank rubrics remain available; export new packets only against actual post-approval artifacts.
- Two test logs: **19 evaluation/guard/export tests in 5.916s**, **13 allocation tests in 3.927s**, both pass. Intentional CLI rejections test missing approvals/caps. They do not represent a failed live invocation. The estimate console log is retained separately.
- `baseline-request-metrics.json`: per-task actual token/cache usage, latency and calculated usage cost extracted from the **earlier** frozen Stage 6 live archive. Three original requests total $0.0037134. These are comparison references, not new calls or a reconciled invoice/account balance. H08/H12 were unrun in that original pilot.

Recreate the dry estimate from the repository without `--live`:

```powershell
.\backend\.venv\Scripts\python.exe -B scripts/evaluate_coaching_lifecycle.py --cases H06 H02 H08 H12 --max-cases 4 --repeats 1 --review-generated --output .training-evaluation/stage6b-preflight-NEW.json
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p 'test_*evaluation*.py'
.\backend\.venv\Scripts\python.exe -B -m unittest discover -s backend -p test_stage6a_allocation.py
```

The retained dry run additionally patched SDK initialization, socket connection and SQLite access to raise. Archive members keep their original working-file bytes and relative POSIX paths; published text normalises LF. Compare manifest source hashes against Git blobs or LF-normalised source, not arbitrary Windows newline bytes. Extract into fresh ignored directories, never over application/user data. No environment files, secrets, databases, real-user exports or owner attachments are included. Prior frozen evidence is unchanged.

Paid execution, result comparison and new live reviewer packets remain pending a **new explicit owner scope/cap approval**. The pilot stops on a hard validation/provider/accounting failure; unrun cases remain unrun. This archive does not justify opening the quality gate, implementing another discipline, pushing, deploying or releasing.
