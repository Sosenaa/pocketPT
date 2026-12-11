# Stage 6E.5 — corrected Luna Low controlled live results

11 December 2026. Local branch `codex/stage6e5-luna-low-verification`.
Evidence-only execution and analysis; no application or frozen engine modification.

## Outcome

**8/8 first-pass strategies constructed programmes that passed the existing
independent, contextual and committed-training-day checks. All eight remain
awaiting qualitative review. The hypertrophy acceptance gate is CLOSED.**

No request retry, strategy repair, paid critique, fallback or additional profile
was executed. No unsuccessful provider or programme disposition occurred in this
pilot. Internal solver time limits and a post-run historical regression failure
are reported below; they must not be confused with proven optimality or a wholly
green software regression run.

The owner approved a new single-use Low-only scope, maximum US$0.50, eight frozen
initial serial requests and 25,000 total output tokens per request including
reasoning. Approval `stage6e2-owner-low-20261211-02` is now consumed/completed.
Unused allowance is not authority to run Medium or another evaluation.

## Preflight and immutable scope

Corrected implementation SHA256:
`06984ae9195f72b335f4c28fc9e21d55c54398a732583c92ac4a1bcf5f791572`.

Manifest SHA256:
`c159d5fd47534fc392bc9a94d0432c8d548d0e1fa31a222aa29f8308f8cea348`.

Exact environment: Python 3.14.8, OpenAI SDK 2.28.0, SciPy 1.18.1, NumPy 2.5.5.
The existing root development secret was loaded only into the execution process;
only key presence was recorded. No credential or environment file is exported.

Same-day official [model documentation](https://developers.openai.com/api/docs/models/gpt-6-luna),
[pricing](https://developers.openai.com/api/docs/pricing),
[cache accounting](https://developers.openai.com/api/docs/guides/prompt-caching)
and [reasoning behaviour](https://developers.openai.com/api/docs/guides/reasoning)
were checked before consumption. They matched the frozen model, Low effort,
Responses/Structured Outputs support, text rates and cache/premium assumptions.
The exact original recorded response again calculated to 553,050 standard and
608,355 conservative nanoUSD during local preflight, without SDK construction.

The unmodified frozen CLI dispatched to the default SDK factory and actual C2
constructor. No injected result, constructor override, request change, new policy
or new mandatory acceptance threshold was introduced. All 211 protected manifest
files and the earlier baseline are checked by the unchanged verifier.

Each dispatch reserved US$0.309375 durably before transmission. Reconciliation
released the excess only after valid provider usage. Requests were serial, using
`gpt-6-luna`, Low, default tier, zero SDK retries and the frozen 180-second timeout.
Every provider response reported the exact approved model and completed status.

## Slot-by-slot results

All rows: schema/semantic compilation PASS; independent numerical validation PASS;
existing contextual issues empty; exact selected-day commitment PASS; final status
`awaiting_qualitative_review`. First-pass successes 8; repaired successes 0; rejected,
infeasible, provider-failed, clarification and UNRUN outcomes 0.

| Slot | Working sets/week | Calculated active-day minutes, chronological | Hard limit | Constructor seconds | Solver relative gap |
| --- | ---: | --- | ---: | ---: | ---: |
| BALANCED r1 | 55 | 45 / 38 / 42 / 32.25 | 60 | 13.0374 | 0.118277 |
| BALANCED r2 | 56 | 41.75 / 31.5 / 45.25 / 40.5 | 60 | 12.1758 | 0.103506 |
| LOWER r1 | 58 | 47 / 35 / 47 / 34.75 | 60 | 12.1938 | 0.078111 |
| LOWER r2 | 61 | 47 / 38 / 47 / 37.25 | 60 | 12.1746 | 0.085109 |
| REGIONAL r1 | 59 | 48.5 / 47.5 / 39 / 31.5 | 60 | 12.1739 | 0.092042 |
| REGIONAL r2 | 59 | 48.5 / 47.5 / 39 / 31.5 | 60 | 12.1646 | 0.092042 |
| BEGINNER r1 | 34 | 39.1 / 41.7 / 31.7 | 45 | 12.1344 | 0.118728 |
| BEGINNER r2 | 34 | 41.7 / 36.7 / 34.1 | 45 | 12.1472 | 0.114805 |

Intermediate days are Mon/Tue/Thu/Fri; Beginner days Mon/Wed/Fri. No hard
availability tolerance was applied. Extra available time is not a requirement
to add exercises or sets. These are modelled durations, not measured gym sessions.

Every solver attempt retained a feasible, independently valid incumbent when
its existing time limit was reached (`raw_status=1`, HiGHS status 13); one attempt
per construction, node limit 1,000. The frozen policy allows that disposition.
No programme was labelled search-exhausted or infeasible, and no retry was made.
**None of the eight searches proved global optimality.** The optimisation gap is
a mathematical search bound, not a coaching quality score or biological result.

## Actual usage and spending

Full disjoint input splits, provider envelopes, requested reasoning configuration,
output/reasoning counts and accounting records are in `slot-outcomes.json` and the
eight exact `*-response.raw` / `*-request.json` pairs.

| Slot | Input | Cache read | 30m write | Output total | Reasoning included | Standard USD | Conservative USD | Response-path seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BALANCED r1 | 3649 | 0 | 3646 | 343 | 135 | 0.000627550 | 0.000690305 | 8.3048 |
| BALANCED r2 | 3649 | 3646 | 0 | 549 | 144 | 0.000311260 | 0.000342386 | 5.9347 |
| LOWER r1 | 3670 | 0 | 3667 | 574 | 151 | 0.000745675 | 0.000820243 | 6.4535 |
| LOWER r2 | 3670 | 3667 | 0 | 335 | 0 | 0.000204470 | 0.000224917 | 5.9230 |
| REGIONAL r1 | 3683 | 0 | 3680 | 243 | 0 | 0.000581800 | 0.000639980 | 3.7038 |
| REGIONAL r2 | 3683 | 3680 | 0 | 404 | 159 | 0.000239100 | 0.000263010 | 4.9267 |
| BEGINNER r1 | 3592 | 0 | 3589 | 548 | 136 | 0.000722925 | 0.000795218 | 6.9383 |
| BEGINNER r2 | 3592 | 3589 | 0 | 489 | 128 | 0.000280690 | 0.000308759 | 5.2502 |
| **Total** | **29188** | **14582** | **14582** | **3485** | **853** | **0.003713470** | **0.004084818** | |

24 ordinary input tokens; 2,632 non-reasoning output-token remainder; 32,673 total
tokens. Reasoning is already inside output and is not charged twice. No 12-hour
cache writes occurred. Standard arithmetic uses the checked US$0.10/0.01/0.125/0.50
per million ordinary/read/30m-write/output rates. Conservative accounting adds
10% and rounds each request up to integer nanoUSD. Invoice/actual regional billing
was not retrieved; **US$0.00371347 is usage-derived, not a verified invoice**.

Average response-path latency 5.9294 seconds; average constructor latency 12.2752
seconds. The adapter's response-path clock includes local integrity checks and
client setup, so it is not pure provider/network latency. Whole operator elapsed
time was 211.245938 seconds, including repeated guards, compilation, validation
and evidence writes. Output remained well below the frozen 25,000 ceiling; this
small pilot does not establish future maximum reasoning requirements or cost.

## Historical ledger preservation and regression results

The frozen ledger has one canonical append-only journal for multiple approval
identities. Its original five-event bytes were sealed before execution at
`operator-original-journal-prefix.jsonl`; they remain a byte-identical prefix of
the 47-event journal. The old approval folder and stopped run state are unchanged
in every new event; its US$0.309375 held reservation was neither reconciled nor
released. The earlier mini journal is also byte-identical. The canonical file
itself grew with new scope events: it is **not claimed to have an unchanged full
file hash**. This distinction and the before/after records are retained explicitly.

Actual post-run checks:

| Check | Actual result |
| --- | --- |
| Frozen live first-pass pipeline | 8/8 awaiting qualitative review |
| Historical accounting suite | **26 passed, 1 failed**, 27 tests in 15.902s |
| New read-only evidence consistency suite | **12 passed**, 5.074s |
| Earlier Stage6E.4 backend suite | 368 passed in 108.891s, **previous stage**, not rerun here |
| Earlier Stage6E.4 combined prototypes | 245 passed in 193.002s, **previous stage**, not a current all-green result |

The retained failure is `test_historical_journal_unchanged`: it compares the entire
private canonical journal to the old five-event hash, which is incompatible with
appending the separately approved run through the existing multi-scope ledger.
Its historical archived-journal assertion still passes. The test and frozen source
were not weakened, edited or hidden. The new suite independently verifies exact
original bytes, hash chain, old state in all 42 new events, raw request/response
identity, full recompilation without solving, independent Decimal costs, cap,
day/time constraints, baseline input/domain identities, typed-set rendering and
unassessed neutral packets. This does not turn the historical suite green.

Two evidence-checker authoring errors were retained: an initial unittest `run`
method name collision prevented tests starting; the next run passed 11 and errored
on a wrongly prefixed exported approval filename. Both were corrected only in the
new evidence utility. Their sources and logs are preserved; no prescription,
policy, validator, spending or provider code changed. The comparison exporter was
also strengthened to explicitly assert identical baseline input/domain hashes;
all eight existing evidence comparisons satisfy that assertion.

The initial evidence export copied the accounting log while that local suite was
still running. Its short early snapshot is preserved; the complete failed-suite
log is `operator-completed-accounting-regression.log`. A finalizer correctly
stopped on that byte difference; its diagnostic/source are retained and the
completed log was added separately without overwriting the early evidence.

## Quality and next decision

See [the complete coaching/baseline review](STAGE6E5_COACHING_AND_BASELINE_REVIEW.md).
The numerical result is encouraging but insufficient for professional acceptance.
Missing direct side/rear-delt work in balanced outputs, inconsistent direct arms,
duplicate patterns, exercise ordering, assistance units and the provisional
roadmap remain review questions. These observations did not change frozen outcomes.

Recommend reviewing the eight Low programmes with a qualified coach before
authorising Medium. A future same-profile Medium comparison could test whether
strategic judgement improves, but cannot be presumed to fix Python-owned dose,
ordering, workload policy or roadmap limitations. No Medium execution or new
spending authority has been created. No corrective engine implementation, branch
push, deployment, production activation, model replacement, migration, mobile
release or additional training discipline occurred. Gate CLOSED.

## Evidence map

`docs/fixtures/stage6e5-low-live-2026-12-11/` contains full results, exact raw
requests/responses, compiled choices, validation findings, programme Markdown,
workload/region observations, named-model comparisons, retained manual baselines,
repeat comparisons, neutral packets with a separate mapping, operator preflight,
sealed original journal and complete new journal. Each result retains the actual
solver attempt, incumbent, bounds, findings and complete roadmap/prescription.

The standalone ZIP's START_HERE.txt gives the reading order and safe no-execution
review instructions. SHA256SUMS.json covers every other member; the adjacent
`.zip.sha256` covers the archive. Historical evidence, old failed accounting source,
current full pipeline dependencies and unchanged original neutral packets are
included. Credentials, environment files, application databases and real-user
records are excluded.
