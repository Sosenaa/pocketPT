# Stage 8.3 — proposed focused Stage 8.4 live benchmark

**Preparation only. No paid execution approved or performed. Both gates CLOSED.**

| Frozen item | Proposed value |
| --- | --- |
| Scope | `stage83-focused-fresh-low-v1` |
| Manifest SHA-256 | `5f378ffbab7a7039356b22d07628688adcb82f5360ad331fd6cae48a93207245` |
| Order | BALANCED → LOWER, once each |
| Model / effort | `gpt-6-luna` / `low` |
| Programmes / provider requests | maximum2 / maximum4 |
| Diagnostic interaction | exactly one complete draft, one Python check, one final response per profile |
| Maximum output / request |25,000tokens including reasoning |
| Individual reservation | USD0.598125 =598,125,000nanoUSD |
| Complete-pair reservation before first dispatch | USD1.196250 =1,196,250,000nanoUSD |
| Maximum combined spend proposed | **USD2.392500 =2,392,500,000nanoUSD** |
| Approval template | `approved: false`, new attestation/unique ID required |
| Production / private-alpha activation | neither authorised |

Request hashes:

- BALANCED: `1d78091e6644072ec0c804d2c8de8f23e9ca9ab3777fbbdbaa6841f8bbfb910c`.
- LOWER: `efd8048d27d27ef1040a11bcb28a70aabc9cc172a5d9b65403fc6a86f9665a9c`.

Initial request sizes42,199/42,203UTF-8bytes. Conservative input bounds46,295/46,299
are **not** actual billed token estimates. Existing context-fit checks and paired
worst-case reservations remain unchanged. The Stage8.2 realised cost is historical,
not a guarantee of future cost. Output includes reasoning, counted once.

## Future operator procedure — only after separate explicit owner approval

1. Review the manifest, full requests and before/after brief. Obtain an explicit
   owner approval naming the exact scope/hash/model/effort/max4requests/USD2.3925.
   The template and this document grant nothing. Do not reuse Stage8.2 or older IDs.
2. Recheck current official documentation/rates, same-day public preflight, environment,
   source hashes, request identities and conflict-free durable journal. Frozen date
   is12 December2026. Changed date/source/environment/request requires a reviewed
   identity refresh and approval of that identity; never backdate or silently update
   an approved manifest. Stage8.2 public receipts are historical preparation context,
   not a substitute for execution-day verification.
3. Check API-key availability without exposing the key; no key was read in Stage8.3.
   Create a new reviewed, time-bounded, single-use grant only then. Retain the existing
   `stage81-...` unique ID namespace required by the unchanged journal guard.
4. Use `scripts/stage83_binding.py`'s `Manifest`, `Ledger` and `run_attempt` with this
   frozen manifest. **Do not use the old Stage8.1 CLI**, which loads its old scope and
   old brief. The new module privately binds the same reviewed code objects; it does
   not add a new sender or ledger design. Live use appends the existing canonical
   `.training-evaluation/stage81-live-ledger/ledger.jsonl` under the NEW scope/hash/ID,
   retaining every historical event and consumed grant. Do not reset that journal.
5. Claim the new grant, then dispatch BALANCED followed by LOWER. Existing controls
   reserve the complete pair, retain exact request/raw response/diagnostic bytes,
   reconcile usage, enforce exactly one diagnostic and final response and recalculate
   final validation. Dynamic final identity is reconstructed from the actual draft
   response and exact diagnostic; it cannot be a precomputed fixed final request.
6. Retain ordinary rejected/clarification programmes and continue only where the
   existing flow permits. Provider, accounting, integrity, malformed tool/identity,
   interruption and other operational failures stop the scope. No retry, additional
   tool, paid repair, fallback, Medium or automatic resume.

No live operator is invoked by the preparation script. Transport-free test grants
are explicitly synthetic and confined to the Stage8.3 simulated-ledger directory;
they cannot authorise a live sender. Unused historical allowances grant no authority.

## Subsequent evaluation, not a prescribed outcome

Retain every complete draft/final in readable workout tables, including rejections.
Compare with the exact Stage8.2 counterparts: working sets and their distribution,
direct/supporting/equivalent muscle workload, exercise choice/order/complementarity,
reps/rest/RIR, calculated session time, meaningful leg priority, experience fit,
mandatory findings, diagnostic-to-final changes and qualitative suitability.
Retain actual tokens, cost, latency and first-pass versus final outcomes separately.
No score, pre-required volume increase or assumption that more work is better.
Do not claim improved model capability or physiological effectiveness from validity.
Screening and individual/qualified review remain pending; no alpha/deployment follows
automatically even if the eventual programmes appear suitable.
