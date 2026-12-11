# Stage 6D isolated hybrid sandbox

No application entry point imports this namespace. It consumes the unchanged C2
engine, its independently derived workload policy, and existing specialist
lifecycle safeguards. All provider responses are manually authored synthetic
fixtures delivered by the existing `MockProvider`; no live sender exists here.

Run from the repository root with the backend virtualenv:

```
python -B -m unittest experiments.stage6d.test_sandbox -v
python -B -m experiments.stage6d.evaluate --output .training-evaluation/stage6d-my-matrix
python -B -m experiments.stage6d.runtime_evaluate --output .training-evaluation/stage6d-my-runtime
python -B -m experiments.stage6d.field_effects
python -B -m experiments.stage6d.field_solve --output .training-evaluation/stage6d-my-matched
```

Use fresh output directories. The runtime queue only permits disposable directories
under `.training-evaluation` whose basename starts with `stage6d`. It is a local
process investigation, not a production job system. Its polled RSS limit is not a
kernel-enforced memory ceiling. Linux results must be established separately.

Every candidate remains unaccepted and unpublished, including favourable mock
critiques. Required human review, owner acceptance, production integration and paid
evaluation are not authorised by this sandbox. The prepared Stage 6E request
manifest is not an execution permission or an API client.
