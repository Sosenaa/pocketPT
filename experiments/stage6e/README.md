# Stage 6E isolated live-pilot readiness

No production imports or registration. Source and exact eight strategy requests
are frozen against Stage 6D. Approved model remains gpt-4o-mini, no fallback.

Safe default (no SDK client or request):

```
python -B -m experiments.stage6e.cli
python -B -m unittest experiments.stage6e.test_readiness -v
python -B scripts/verify_stage6e_regressions.py
python -B -m experiments.stage6e.evaluate_offline --output .training-evaluation/stage6e-my-rehearsal
```

Use a fresh Stage6E output directory. Rehearsal permits only synthetic test
approval and recorded transport. Raw output, simulated usage, prescriptions,
independent findings and matched baseline/repeat comparisons are retained.
Successful candidates have no performed critique and are never accepted/published.

The live command and approval procedure are documented in
`docs/STAGE6E_EXECUTION_GUIDE.md`. **No spending approval is currently granted.**
Do not turn an ungranted template into approval without the owner's separate
explicit instruction. A missing/reused/changed/expired approval, pending/corrupt
journal, insufficient reservation or any strategy/provider/prescription failure
must stop, not retry. Never reset the live ledger to continue.

The journal is a single-host process-crash control, not distributed or account-wide
billing enforcement. Windows tests do not establish Linux/Render compatibility.
Remote schema/account availability and useful live coaching strategy remain
unverified until a separately authorised pilot. Qualified human review and the
hypertrophy acceptance gate remain pending.
