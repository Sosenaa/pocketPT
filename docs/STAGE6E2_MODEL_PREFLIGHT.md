# Stage6E.2 public model/API preflight

Verified11 December2026 against official public documentation. No credential read,
SDK client, account-model query, token-count API or paid request was performed.

`gpt-6-luna` is the current official API identifier, publicly listed as Latest.
The model lists Responses and Structured Outputs support, low and medium reasoning,
1,050,000 context and128,000 maximum output. Standard per-million text rates are
$0.10 input, $0.01 cached input, $0.125 cache writes and $0.50 output. Above272K
input, the whole request has2x input/cache and1.5x output rates; regional processing
adds10%. These facts are public availability, not confirmation of this account's
entitlements, rate limits, remote schema acceptance or reported model snapshot.
[Official Luna model](https://developers.openai.com/api/docs/models/gpt-6-luna).

New scopes use Responses `reasoning: {effort: low|medium}`, `text.format` with
strict closed V3 JSON schema, no tools, Standard/default service tier, store=false,
and max_output_tokens25000. No temperature, hidden chain-of-thought request,
previous_response_id, background job or extra model is configured. Local SDK2.28.0
has the required request parameters; this does not establish remote acceptance.
[Responses reference](https://developers.openai.com/api/reference/resources/responses/methods/create).

Reasoning consumes the same output cap as visible JSON and is billed within output
usage. Reaching the cap can yield an incomplete response with no visible strategy.
The official guide recommends an initial reasoning/output buffer of at least25K;
both configurations use that cap so the comparison isolates effort. No token or
latency requirement is assumed from the effort label. Whole-response completeness
is still a live question.
[Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning).

The V3 root remains an object with closed required fields, contextual enums and
supported nested anyOf. Existing schema metrics/semantic compiler remain intact;
schema adherence cannot establish coaching quality. First remotely approved
request would test server acceptance; no unapproved preflight call is required.
[Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).

The prior mini-versus-Luna/none proposal is superseded by the owner's model
amendment. Mini's documented shutdown is14 January2027 and it remains historical
baseline material; the existing production configuration is preserved until
separate production-replacement approval. No new mini scope or Terra benchmark is
prepared. [Deprecations](https://developers.openai.com/api/docs/deprecations).

Before future execution, review these sources again the same day, verify key
presence without disclosure, installed environment, exact manifest/source hashes,
explicit scope/cap approval and current model availability/prices. New rates,
unlisted returned alias, unsupported cache-billing dimensions or account rejection
stop the scope. No automatic substitution or fallback. No retirement date for Luna
was identified in this public preflight; that is not a guarantee of future service.
