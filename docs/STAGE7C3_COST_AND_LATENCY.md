# Stage 7C.3 — actual tokens, costs and latency

All costs are usage-derived USD, not confirmed invoices. Reasoning is included in output once.

| Profile / effort | Input | Read cache | 30m / 12h writes | Output (reasoning included) | Standard USD | Accounted upper USD | HTTP path s | Independent assessment s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BALANCED / low | 11471 | 0 | 11468 / 0 | 2159 (484) | 0.002513300 | 0.002764630 | 11.708 | 1.023 |
| LOWER / low | 11468 | 0 | 11465 / 0 | 2326 (498) | 0.002596425 | 0.002856068 | 12.221 | 0.567 |
| REGIONAL / low | 11509 | 0 | 11506 / 0 | 871 (556) | 0.001874050 | 0.002061455 | 4.937 | 0.279 |
| BEGINNER / low | 11005 | 0 | 11002 / 0 | 734 (435) | 0.001742550 | 0.001916805 | 4.746 | 0.276 |
| BALANCED / medium | 11471 | 0 | 11468 / 0 | 4175 (2579) | 0.003521300 | 0.003873430 | 19.513 | 0.268 |
| LOWER / medium | 11468 | 0 | 11465 / 0 | 9775 (8351) | 0.006320925 | 0.006953018 | 56.700 | 0.219 |
| REGIONAL / medium | 11509 | 0 | 11506 / 0 | 8534 (7090) | 0.005705550 | 0.006276105 | 39.899 | 0.743 |
| BEGINNER / medium | 11005 | 0 | 11002 / 0 | 6457 (6214) | 0.004604050 | 0.005064455 | 31.710 | 0.197 |

| Scope | Requests | Cap USD | Standard usage-derived USD | Conservative accounted USD | Disposition |
| --- | ---: | ---: | ---: | ---: | --- |
| low | 4 | 0.75 | 0.008726325 | 0.009598958 | complete_awaiting_review; approval consumed |
| medium | 4 | 0.75 | 0.020151825 | 0.022167008 | complete_awaiting_review; approval consumed |

Combined standard: **USD0.028878150**; conservative upper: **USD0.031765966**; authorised maximum USD1.50.

All eight requests reported exactly 3 ordinary input tokens; the remaining input was 30-minute writes. No reads or 12-hour writes were billed in these recorded envelopes.
Input total 90,906; output total 35,031, including 26,207 reasoning tokens. Independent Decimal arithmetic agrees with all eight frozen reconciliations.
HTTP path timing observes httpx Client.send externally. The frozen adapter latency includes local identity checks, SDK setup and raw retention; both values are in JSON. These are not interchangeable server-only timings.
Independent assessment timing includes parsing, materialisation when reached and frozen validation. Early text/dose rejection does not reach all later gates; absent shared-materialisation measurements are null, not zero-cost passes.
External profiling observed call/return times only; it did not wrap/change the sender, requests, model, policies or validation. No provider content/credentials were recorded by the profiler.
Low elapsed scope 56.270 s; Medium 166.615 s. Four-call average HTTP response paths: Low 8.403 s; Medium 36.956 s. These small samples do not establish repeat latency or production performance.
All USD0.598125 pre-dispatch reservations were durably recorded and released only through valid usage reconciliation. No outstanding reservation, operational failure, retry, repair or transferred allowance. Residual caps are not reusable authority.
