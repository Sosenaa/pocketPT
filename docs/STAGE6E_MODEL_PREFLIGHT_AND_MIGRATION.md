# Stage 6E — model preflight and future migration proposal

Public documentation reviewed 11 December 2026; exact observations are retained in
`docs/fixtures/stage6e/public-preflight.json`. The approved model stays
**gpt-4o-mini**, with only its documented 2024-07-18 response snapshot accepted.

The [model page](https://developers.openai.com/api/docs/models/gpt-4o-mini) lists
Responses/Structured Outputs support, 128,000 context and 16,384 maximum output.
Standard rates are $0.15/M input, $0.075/M cached input and $0.60/M output.
The [retirement listing](https://developers.openai.com/api/docs/deprecations)
continues to schedule shutdown on **14 January 2027**. There is no model change
or fallback in this work.

The [schema guidance](https://developers.openai.com/api/docs/guides/structured-outputs)
supports the frozen closed/all-required objects, enums and bounded properties for
standard models; fine-tuned-model restrictions are not permission to change this
contract. Local schema size/keyword and SDK checks are retained. SDK 2.28.0 exposes
the Responses raw HTTP wrapper and existing request keyword signature. Its default
two retries are explicitly replaced with zero; no paid constructor was invoked.
Frozen output cap stays 900; request JSON remains 17,239–17,518 bytes.

Account availability, remote schema acceptance, real billable tokens, output
completeness at that cap and semantic strategy quality are **unverified remote
behaviour**. They are observations for the first separately authorised request,
not requirements to secretly run a successful request before asking permission.
Refusal, schema rejection, truncation or unexpected model stops with evidence.
Fresh reviewed public preflight and unchanged tested versions are required before
any future approved dispatch.

## Proposed migration, not implementation

Before retirement, the owner should review the then-current official alternatives
and approve a separate comparison scope/cap. The retirement page's replacement
recommendation is a discovery lead, not an adopted configuration. No alternative
model is added to this runner or evaluated here.

Freeze the same eight inputs, closed strategic contract, numerical engine,
independent policies and review rubric for any approved comparison. Use separate
request manifests, approved response identities, pricing/reservations, ledger
approval IDs and evidence directories. Assess first-pass schema/semantic validity,
useful strategic choices, programme quality, repeated-profile coherence, refusal/
truncation/failure rates, latency and measured costs. Include qualified coaching
assessment; a larger model or lower token cost alone is not an acceptance result.

The provider boundary should permit a future separately reviewed adapter while
the deterministic prescription/validation engine stays unchanged. Model-specific
schema/parameter differences require explicit contract review, never silent
fallback, altered workloads or relaxed validation. A new model needs owner approval,
offline regressions and bounded live evidence before any production consideration.
No model comparison, production integration or gate opening is authorised now.
