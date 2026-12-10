# Stage 6C.2 — OFFLINE coaching policy and hybrid strategy

This research package is never imported/registered by the app. Production,
shared policy, catalogue, validators, budgets/anchors and model settings remain
unchanged. No provider or database connection is needed or allowed.

- `policy.py`: versioned contextual review envelopes, purposeful composition,
  complementary requirements, practical execution and independent quality findings.
- `strategy.py`: closed manually-authored strategic contract; explicit hard time
  belongs to assessment, not AI. No numerical prescription/acceptance overrides.
- `calibration.py`: recent complete exact-variant, supported-unit evidence only;
  preserve unknowns and existing progression holds.
- `engine.py`: fixed Stage 6C.1 weighted objective, joint per-day purposes,
  exact integer constraints, unchanged independent validation, separate disposition
  and at most one bounded historical-candidate refinement.
- `cases.py`, `holdouts.json`, `evaluate.py`, `test_policy.py`: preserved inputs,
  manual paired strategies, eight new predeclared holdouts, fresh offline workers,
  retained failures and targeted contract/counterexample tests.

From the repository root, using the existing research environment:

```powershell
.\backend\.venv\Scripts\python.exe -B -m unittest experiments.stage6c2.test_policy -v
.\backend\.venv\Scripts\python.exe -B experiments/stage6c2/evaluate.py --output .training-evaluation/new-6c2-run --suite frozen --seconds 12 --nodes 1000
.\backend\.venv\Scripts\python.exe -B experiments/stage6c2/evaluate.py --output .training-evaluation/new-6c2-history --suite regression --retained --seconds 12 --nodes 1000
```

Use unique paths; the harness refuses overwriting results. Every worker blocks
OpenAI construction, sockets and SQLite. The original 29 cases and prior nine
holdouts remain frozen; new holdouts were defined before final selection.
`--preparation conservative` and `--options supported_variation` are explicit
separate experiments, not automatic relaxed fallbacks. Rest is not shortened and
the 20% time allowance is not used without explicit assessment flexibility.

The 24 new tests do not require CP-SAT. Re-running the combined earlier-stage
59-test suite also requires the isolated prior Stage 6C.1 CP-SAT comparator target;
it is not a new application dependency. SciPy/HiGHS remain experimental only.

Read [the verification report](../../docs/STAGE6C2_VERIFICATION.md) and
[policy](../../docs/STAGE6C2_COACHING_POLICY.md). A numerical pass with zero
implemented issues is `awaiting_qualitative_review`, **never ready for acceptance**.
Current conflicts, prototype roadmaps, coarse regional metadata and unreviewed
quality bands prevent production readiness. No live strategy calls or activation
are authorised; qualified review and owner acceptance remain pending.
