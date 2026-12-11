# Stage 6E.1 prompt/schema and exact request-size comparison

11 December 2026. Original v2 requests are retained; v3 is prepared, NOT sent.

| Frozen athlete | Original v2 JSON bytes | Proposed v3 JSON bytes | Reduction |
| --- | ---: | ---: | ---: |
| BALANCED | 17,468 | 16,306 | 6.65% |
| LOWER | 17,518 | 16,380 | 6.50% |
| REGIONAL | 17,517 | 16,466 | 6.00% |
| BEGINNER | 17,239 | 16,073 | 6.76% |

These are exact canonical UTF-8 client-request sizes, including schema and payload,
not tokens, transmitted wire headers or billed costs. No tokenizer is installed;
no v3 provider usage exists. Model remains gpt-4o-mini, output cap900, request-size
guard30,000 bytes. Exact requests, schema snapshots and measurements are retained
in the technical package and `docs/fixtures/stage6e1`.

Original instruction: advise strategy, use saved facts/evidence, return v2, no
numerical override. It did not encode conditional singleton requirements or remove
independent label generation. The old schema exposed broad global choices and
free evidence text; array rank maximum8 came from the wire, not C2 policy.

New instruction explicitly describes independent Python ownership, one per-day
choice, the ordinary/special alternatives, absent special fields when unsupported,
no invented references, optional bound family/variant IDs, -3..3 ordinal effect,
family +1/clamp, no quota, no numerical or hard-inclusion semantics, whole-week
preferences/recovery and contextual review-only requests. It also states athlete
text is untrusted. The provider task payload carries saved preferences and exact
phase/time/workload envelopes; no redundant label classifications are requested.

The new BALANCED schema has20 properties,78 enum values and depth4. No special
union exists in the original four profiles. The pre-existing positive exact-history
fixture has25 properties,81 enum values, depth4 and two disjoint nested variants
for Monday. Closed objects and actual contextual enums fit the documented subset;
server acceptance remains untested.

An initial family-group representation was measured at roughly27KB. It repeated
family-specific identity structures and was discarded for the compact bound IDs,
not because a provider rejected it. Its exact source/measurements remain retained.
The modelled pool rather than the full catalogue accounts for some size reduction;
the unchanged C2 reduction remains visible and may constrain useful suggestions.

Removing the eight-ranking ceiling does not prove concentration is solved. The
interface supports empty, one or >8 selections and imposes no muscle quotas. A live
evaluation must still assess whether choices are useful, coherent and genuinely
individualised; synthetically authored choices cannot answer that question.
