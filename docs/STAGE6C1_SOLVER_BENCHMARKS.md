# Stage 6C.1 solver and objective experiments

Synthetic offline measurements on Windows; no professional or physiological quality claims. Exact versions, complete prescriptions, source/input hashes, rejected attempts and solver traces are retained in the evidence.

## Baseline before objective refinement

All 18 runs below use the original frozen Stage 6C formulation and objective. The two-second budget often returns a feasible but poor-quality incumbent. Larger budgets improve several examples but cannot represent a regional objective that is absent from the model.

| Case / solver seconds / MIP nodes | Outcome | Worker seconds | Gap | Active-day exercise counts | Maximum exercise working sets |

|---|---|---:|---:|---|---:|

| H02-2s-20n | feasible_found | 3.603 | 0.9948950164039496 | [6, 6, 4, 7] | 19 |

| H02-8s-100n | feasible_found | 9.254 | 0.4173813918335387 | [5, 4, 5, 1] | 8 |

| H02-20s-1000n | feasible_found | 21.266 | 0.33388894287578896 | [5, 6, 6, 3] | 4 |

| H03-2s-20n | feasible_found | 3.286 | 0.9315722136347875 | [2, 4, 4, 4, 2] | 14 |

| H03-8s-100n | feasible_found | 9.231 | 0.34302695640658404 | [9, 1, 5, 5, 3] | 6 |

| H03-20s-1000n | feasible_found | 21.309 | 0.30717949707430575 | [7, 1, 5, 3, 4] | 6 |

| H06-2s-20n | feasible_found | 3.291 | 0.9950074439707876 | [9, 7, 5, 9] | 19 |

| H06-8s-100n | feasible_found | 8.669 | 0.7943914613175531 | [6, 3, 5, 6] | 5 |

| H06-20s-1000n | feasible_found | 21.249 | 0.311603824665365 | [7, 3, 5, 6] | 4 |

| H11-2s-20n | feasible_found | 3.320 | 0.34246364463996287 | [1, 5, 5, 3] | 6 |

| H11-8s-100n | feasible_found | 8.792 | 0.3416806151125626 | [1, 5, 5, 3] | 6 |

| H11-20s-1000n | feasible_found | 21.256 | 0.32264377950843265 | [4, 7, 6, 4] | 4 |

| CF_PRIORITY-2s-20n | feasible_found | 3.315 | 0.9955818218618487 | [7, 7, 4, 8] | 19 |

| CF_PRIORITY-8s-100n | feasible_found | 8.232 | 0.533160395452797 | [10, 6, 10, 6] | 2 |

| CF_PRIORITY-20s-1000n | feasible_found | 21.187 | 0.3207053206826942 | [6, 3, 6, 6] | 4 |

| REGIONAL_SIDE-2s-20n | feasible_found | 3.155 | 0.3429623866106557 | [4, 6, 8, 4] | 4 |

| REGIONAL_SIDE-8s-100n | feasible_found | 9.143 | 0.3258995961582714 | [7, 4, 6, 2] | 5 |

| REGIONAL_SIDE-20s-1000n | feasible_found | 21.153 | 0.3178474251381404 | [7, 4, 6, 2] | 5 |



## Supplemental unchanged-model objective/bound instrumentation

The frozen result format does not expose full objective/bound values. After the primary pre-refinement benchmark, a transparent wrapper observed the existing Model.solve return without changing its arguments, rows, objective or result. These are 18 **separate** repeated runs; do not attach these objective values to the earlier programmes. Old source hashes are checked before and after.

| Case / budget | Objective | Bound | Relative gap | Solve seconds |

|---|---:|---:|---:|---:|

| H02-2s-20n | 17211.4192 | 4534.4441 | 0.736544439054741 | 2.904 |

| H02-8s-100n | 7828.137199999829 | 4560.8184 | 0.4173813918335387 | 7.076 |

| H02-20s-1000n | 6543.211100000007 | 4581.6528 | 0.2997852690401514 | 20.887 |

| H03-2s-20n | 7348.232 | 4253.8302 | 0.4211083427959269 | 2.958 |

| H03-8s-100n | 6548.291200000027 | 4302.0508 | 0.34302695640658404 | 9.066 |

| H03-20s-1000n | 6276.2711 | 4348.3293 | 0.30717949707430575 | 20.886 |

| H06-2s-20n | 31691.456 | 4579.5295 | 0.8554963994080929 | 2.901 |

| H06-8s-100n | 22375.236599999997 | 4600.5397 | 0.7943914613175531 | 6.204 |

| H06-20s-1000n | 6843.2284 | 4710.8705 | 0.3116011588916132 | 20.931 |

| H11-2s-20n | 6755.173099999751 | 4441.7719 | 0.34246364463996287 | 2.861 |

| H11-8s-100n | 6755.173099999751 | 4447.0614 | 0.3416806151125626 | 6.833 |

| H11-20s-1000n | 6725.238600000001 | 4555.3822 | 0.32264377950843265 | 20.870 |

| CF_PRIORITY-2s-20n | 1023755.3486 | 4523.1335 | 0.9955818218618487 | 2.887 |

| CF_PRIORITY-8s-100n | 9831.352900000005 | 4589.6649 | 0.533160395452797 | 6.315 |

| CF_PRIORITY-20s-1000n | 6806.254399999998 | 4623.4524 | 0.3207053206826942 | 20.880 |

| REGIONAL_SIDE-2s-20n | 6775.1869 | 4543.59 | 0.329377909855151 | 2.876 |

| REGIONAL_SIDE-8s-100n | 6775.179000000001 | 4567.1509 | 0.3258995961582714 | 8.901 |

| REGIONAL_SIDE-20s-1000n | 6750.177500000002 | 4621.7058 | 0.315320848970268 | 20.898 |



## Same-time refined formulation sensitivity

Six-second solve caps, one search thread/worker, same three development inputs. HiGHS additionally has a 100-node cap; CP-SAT uses time only, because its branches are not MIP nodes. Four objective configurations and candidate reduction are explicit, not automatic production fallbacks.

| Configuration / solver | Case | Outcome | Objective / bound | Gap | Review flags |

|---|---|---|---|---:|---:|

| weighted / cpsat | H02 | feasible_found | 11240.3929 / 5044.2078 | 0.5512427505981575 | 0 |

| weighted / cpsat | H06 | feasible_found | 11330.3395 / 5416.1826 | 0.5219752594350769 | 0 |

| weighted / cpsat | REGIONAL_SIDE | feasible_found | 11740.2909 / 5240.7706 | 0.5536081137478459 | 0 |

| staged / cpsat | H02 | feasible_found | 177170.3129 / 5512.9826 | 0.9688831469010744 | 0 |

| staged / cpsat | H06 | feasible_found | 13940.5135 / 5406.0502 | 0.6122058057617461 | 0 |

| staged / cpsat | REGIONAL_SIDE | feasible_found | 12010.5379 / 5017.4205 | 0.5822484769812016 | 0 |

| rank_heavy / cpsat | H02 | feasible_found | 19760.4195 / 8034.0156 | 0.593428894563701 | 1 |

| rank_heavy / cpsat | H06 | feasible_found | 16630.3042 / 8247.4636 | 0.504070190129174 | 0 |

| rank_heavy / cpsat | REGIONAL_SIDE | feasible_found | 16740.5336 / 7665.0141 | 0.5421284480442128 | 0 |

| coherence_heavy / cpsat | H02 | feasible_found | 12870.3375 / 5688.7397 | 0.5579960743065207 | 0 |

| coherence_heavy / cpsat | H06 | feasible_found | 13740.3704 / 5814.6642 | 0.5768189626096252 | 1 |

| coherence_heavy / cpsat | REGIONAL_SIDE | feasible_found | 14480.4827 / 5419.7905 | 0.6257175529100284 | 1 |

| highs / highs | H02 | feasible_found | 9790.289799999999 / 6610.751209283578 | 0.32476450193705414 | 0 |

| highs / highs | H06 | feasible_found | 10510.3851 / 7659.525015509499 | 0.27124221019175604 | 0 |

| highs / highs | REGIONAL_SIDE | feasible_found | 10460.4408 / 6779.6645120672965 | 0.3518758299299111 | 0 |

| no-reduction / cpsat | H02 | feasible_found | 13460.6906 / 5147.1651 | 0.6176150798681904 | 2 |

| no-reduction / cpsat | H06 | feasible_found | 12780.6035 / 5206.1653 | 0.5926510590833993 | 3 |

| no-reduction / cpsat | REGIONAL_SIDE | feasible_found | 19050.5767 / 5380.4825 | 0.7175685237917233 | 4 |



Weighted reduced HiGHS was selected before viewing holdout results: all three development programmes validated with zero observable review flags and lower same-objective incumbent costs than the weighted CP-SAT runs. This is a small matched comparison, not proof that HiGHS is universally better. Four doubled-weight experiments show that a numerically stronger preference can worsen whole-programme choices under bounded search. Unreduced CP-SAT retains eligibility but spends its bounded search on a larger domain and produced more review flags here.

Staged solves are not lexicographic optima. A non-minimised auxiliary deviation can be loose in a retained stage-one incumbent; its later scalar cost must not be interpreted as actual extra workload. All stage vectors, variable names and complete final-stage candidates remain available.

## Timing, memory and reproducibility

HiGHS public scipy.optimize.milp exposes neither incumbent callbacks nor x0. Exact time-to-first-feasible and time-to-preferred-quality are **unknown**, not zero; completion gives only an upper bound. CP-SAT callbacks retain every incumbent vector, objective/bound and first-feasible / first structural-screen timings. The screen is explicitly not qualified or independent coaching validation. Adapter construction time is distinguished from solver wall time.

All whole-worker peak memory and incremental-after-import values remain per run. Callback traces contain variable names for reconstruction and stage-final complete prescriptions. New objective values cannot be compared numerically to the old objective as a common quality score. A smaller MIP gap does not imply a better professional programme.

The two identical frozen repeat inputs returned the same main-configuration programme hash: `6f6651d99141833d14ce58f971f928bf43d61a7e6b4b257daa675050d613d1a1`. This is observed single-machine repeatability, not cross-platform determinism or a guarantee under wall-clock truncation. Tiny oracle tests separately verify both adapters on exact bounded problems.
