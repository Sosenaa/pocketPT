# Stage 6C.1 — isolated coaching-quality investigation

Offline experimental overlay on the **unchanged** Stage 6C integer model and
construction seam. This package is never imported or registered by the app.
No production dependency, policy, catalogue, validator, model or data changes.

`focus.py` canonicalises existing supported anatomy; `suitability.py` ranks
eligible variants; `strategy.py` validates bounded strategy and enumerates weekly
purposes; `optimizer.py` jointly chooses purpose, exercise and work; `solver.py`
provides explicitly selected HiGHS and isolated CP-SAT comparators.

`benchmark_baseline.py` runs the frozen Stage 6C at several budgets before the
new objective. `evaluate.py` uses fresh workers, blocks provider/socket/SQLite
access and retains every outcome and source/input hashes. `holdouts.json` was
defined before refined runs; development cases and holdout results stay separate.

Run from the repository root with the existing backend interpreter:

```
.\backend\.venv\Scripts\python.exe -B -m unittest experiments.stage6c1.test_refinement -v
.\backend\.venv\Scripts\python.exe -B experiments/stage6c1/evaluate.py --output .training-evaluation/my-new-run --engine highs --seconds 8
```

The CP-SAT comparator is **optional and deliberately isolated**. It requires
OR-Tools 9.15.6755 in `.training-evaluation/stage6c1-cpsat`, not the application
environment. No automatic solver fallback. Public PyPI research installation:

```
.\backend\.venv\Scripts\python.exe -B -m pip --isolated install --only-binary=:all: --index-url https://pypi.org/simple --target .training-evaluation/stage6c1-cpsat ortools==9.15.6755
```

Use unique output paths; the harness refuses overwriting. Default final comparison
is bounded, single-worker, seed 0; wall-clock limits do not guarantee identical
solutions. Passing deterministic validation is not qualified coaching approval,
physiological evidence, acceptance or authorisation to deploy. Shared regional
semantics and exception-policy changes require separate owner review.
