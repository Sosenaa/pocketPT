# Stage 7A offline coaching-quality investigation

Unregistered research tools; not imported by the application or coaching engine.
They inspect frozen synthetic evidence and run predeclared contexts through the
unchanged experimental C2 engine, with SDK/network/SQLite blocked. They do not
install the proposed coaching specification or make professional judgments.

Read `docs/POCKETPT_STAGE_7A_INSTRUCTIONS.txt`, `STAGE7A_FINDINGS.md`, the coaching
specification and `STAGE7A_VERIFICATION.md`. `baseline.py` seals/verifies old files
and spending journals; `audit.py` observes all historical programmes/candidates;
`holdouts.py` freezes then constructs new offline cases; `finalize.py` exports
readable programmes and preserves neutral packets; `test_review.py` checks actual
evidence and invariants without new solves. `package.py` builds a write-once review
archive from audited evidence and the existing Stage6E6 source archive.

Run only the read-only tests against the completed original checkout:

```powershell
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7a.test_review
.\backend\.venv\Scripts\python.exe -B -m experiments.stage7a.baseline verify
```

Write-once preparation/construction/export steps already ran. Do not erase or
rerun them against their occupied output directories. No API key is needed. No
application dependencies change; research uses the already installed experiment
environment. All original failures and neutral unassessed packets remain.
Gate CLOSED; Stage7B and further paid testing require new authority.
