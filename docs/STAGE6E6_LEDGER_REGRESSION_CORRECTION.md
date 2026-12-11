# Stage 6E.6 — historical ledger regression correction

11 December 2026. Owner-authorised **test-only** correction. The live ledger,
accounting, approval rules, provider adapter and engine are unchanged.

## Root cause and correction

Stage6E.5 appended its separately approved run through the existing canonical
multi-scope ledger. The original five events remained byte-identical, but an old
test compared the entire private file with its earlier five-event SHA256. It
therefore failed after the legitimate extension to 47 events. The original failed
test and actual 26/27 result are preserved without revision.

`experiments/stage6e4/test_accounting.py` changes only that test method. Its new
test-only helper in `experiments/stage6e6/ledger_test_support.py` checks the sealed
archive's exact hash, original approval, request/response bytes and hashes,
stopped state and unresolved 309,375,000-nanoUSD reservation. Where the private
journal exists, it requires the exact archived prefix and runs the **unchanged
Ledger.load** parser across the whole journal. Every subsequent event must retain
the old state. The retained Stage6E.5 47-event checkpoint separately protects its
completed approval and evidence against deletion or alteration.

The helper calls the existing read-only load method without the constructor's
directory creation. It neither edits the ledger class nor performs an append,
lock write, reset, reconciliation or migration. No historical reservation is
released. On portable review checkouts without private operational journals,
the immutable archived checks still run; no fake private execution is created.

Twenty adversarial tests use disposable copies. They cover exact archive and
valid extension, original evidence, mutation even after rehashing, deletion and
reordering, invalid hash-chain extension, interrupted tails, valid-hash historical
approval/reservation changes, completed Low-state mutation, unknown events,
checkpoint-tail removal and missing/mutated original evidence. Rehashing a forged
history cannot bypass the sealed-prefix requirement.

## Actual verification and retained failures

The complete previous prototype suites plus the 20 new cases passed:
**265 tests in 227.884 seconds**. The former historical accounting test is now
green, with its original 26 other accounting/response tests unchanged.

Fresh broader backend regression results and all wrapper failures are retained
in the Medium preflight and final live report. Two early backend runs failed four
existing application tests because the new wrapper denied harmless SDK client
construction before mocked downstream providers ran. The first wrapper also
failed Windows temporary-directory cleanup by leaving its CWD inside that folder.
These are harness errors, not resolved by modifying the application/tests: the
wrapper restores its CWD and blocks HTTP transport/network with a dummy key,
while allowing harmless SDK construction. Original wrappers/logs remain retained.
The corrected transport-guard wrapper passed **368 tests in 125.592 seconds**
and exited successfully. The two earlier runs passed364/368, with the same four
constructor-guard failures (123.756s and124.669s); those results remain failed.
Pre-execution verification therefore succeeded before any Medium request.

Before correction, the original test source, failed result, 47-event journal,
frozen Stage6E.2 Python sources and all Stage6E.5 evidence file hashes were sealed
under `.training-evaluation/stage6e6-preparation-2026-12-11/`. These originals
and later results are included in the standalone review package. The initial
backend failures do not retroactively become passing runs.

Frozen live implementation identity remains
`06984ae9195f72b335f4c28fc9e21d55c54398a732583c92ac4a1bcf5f791572`:
the corrected test was outside the frozen live source identity/protected set.
The freshly regenerated Medium manifest is
`97e3ce16b0746697adecf9e27e4c5b2e76847ad604d9ac94f42026095962f216`.
All eight request bodies match Low exactly after removing only `reasoning.effort`.
No optimiser, prompt, schema, workload, catalogue, progression or quality rule
was changed. This test correction is not production integration or acceptance.
