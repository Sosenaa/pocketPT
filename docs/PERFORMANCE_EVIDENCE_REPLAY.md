# Performance evidence correction and offline replay

This correction follows the performance and review requirements in the [PocketPT master specification](POCKETPT_MASTER_SPECIFICATION.txt). It applies to the server-side projection of hypertrophy candidates.

## Correction

- Observations now retain recorded RIR alongside recorded RPE. Calibration compares the proposed RIR with complete recorded RIR on the same scale. Zero is valid. RPE-only evidence remains available in its original scale, with numerical reuse withheld for an RIR target.
- The proposed measurement convention now reaches load calibration during generation, import, unit selection and acceptance revalidation. The saved prescription must explicitly use the same supported convention, and any convention on the actual record must agree. Unconfirmed recorded working-set setup and ambiguous exposure identity prevent reuse. Generated drafts keep an unambiguous, supported convention from the accepted programme for retained exercises.
- The load is the exact recorded value. Exercise identity, the 14-day age limit, recovery and technique checks, recovery-phase hold, constant positive load, rep brackets and the working-set count gate continue to apply. The existing ramp-set rule treats a load as known only when it can be reused for that exercise slot. A pending candidate whose revalidated block differs from its reviewed block requires a fresh candidate and individual review.

## Saved-response comparison

The replay used the recorded provider responses and frozen inputs for athletes 02 and 04. Both authority fingerprints and role-bound prescriptions matched the saved results. The archived observation, calibration and preparation code reproduced the saved blocks, calibration entries, preparation, measurements and mandatory findings exactly. The corrected projection then ran against the same inputs. The harness blocked network and database connections. Both source file hashes matched the evidence index. [Frozen evidence index](../PocketPT%20continuation%2002-04%20evidence/INDEX.md)

| Athlete | Calibration before | Calibration after | Reused load and retained convention |
| --- | --- | --- | --- |
| 02 | 15 missing effort, 4 unsupported | 15 reused exactly, 4 unsupported | 22.5 kg per hand in 15 slots. The four bodyweight slots stayed unweighted. |
| 04 | 20 missing effort, 1 unsupported | 20 reused exactly, 1 unsupported | 20 kg in each of 20 slots, recorded as stack in 13, total in 4 and per hand in 3. The assisted pull-up kept its assistance convention and no numerical load. |

Both drafts retained every saved measurement convention. Before the correction all working loads were blank. Each reused value came from an exact recorded exposure. Exercise order, working-set counts, rep ranges, RIR targets and rest prescriptions matched the original responses throughout.

| Athlete | Session | Working sets | Preparation sets before → after | Estimated time before → after |
| --- | --- | ---: | ---: | ---: |
| 02 | Monday | 16 | 9 → 8 | 48:45 → 47:30 |
| 02 | Wednesday | 15 | 9 → 9 | 46:09 → 46:09 |
| 02 | Friday | 18 | 10 → 9 | 53:30 → 52:15 |
| 04 | Monday | 19 | 8 → 4 | 56:03 → 51:03 |
| 04 | Wednesday | 18 | 10 → 5 | 56:03 → 49:48 |
| 04 | Friday | 19 | 9 → 4 | 56:09 → 49:54 |

Athlete 02 lost one preparation set each on lateral raises and rear-delt flyes. Beginner compound preparation stayed at two ramps where planned. Athlete 04 lost one ramp per affected exercise. On Monday those were bench press, chest-supported row, lying leg curl and cable lateral raise. On Wednesday they were incline dumbbell press, lat pulldown, leg extension, machine row and face pull. On Friday they were leg press, machine chest press, seated leg curl, machine lateral raise and seated calf raise. Retained preparation sets kept their existing unloaded prescription.

Both before and after, mandatory failures were empty and both drafts were `valid_awaiting_qualitative_review`, with `accepted=false` and `publication=null`.

All 86 tests passed across resistance observations, private alpha, mobile alpha backend routes and the hypertrophy cohort. These included missing effort, distinct RIR/RPE values, exact reuse, mismatched conventions, recorded setup, retained conventions and the four historical projection parity checks.

## Review limitations

Equipment compatibility uses the exact catalogue variant, saved measurement convention and recorded setup notes. An empty setup note cannot verify the physical machine, stack calibration, or dumbbell arrangement. The available evidence does not independently confirm whether the recorded conventions or values reflect the athlete’s equipment. The shorter sessions are calculated estimates. Individual review still needs to assess the reused loads and reduced preparation, especially for the recorded accessory loads.

For new drafts, the existing warm-up rule reserves fewer ramps when a load can be reused for that slot. Beginner and higher-skill compound reservations still apply, and earlier preparation for the same pattern or relevant muscles can still cover a later slot. This is a consequence of the existing rule, with no demonstrated coaching benefit from the shorter preparation.

Provider-free exact repeats use the accepted final week's working and preparation prescriptions, including blank loads, numerical loads and measurement conventions. The same independently validated proposal and explicit acceptance flow apply. Eligibility and the exact-working-prescription check still run. The repeat projection does not use the current load-calibration or warm-up rules to alter accepted sets.

The original comparison predates the change that includes exercise and workout IDs in the authority's historical observations. Its `exercise_completion:unknown` references reflect that earlier context. Current calibration diagnostics can link the date and canonical variant to the original exercise ID from the owned log. Adding those IDs changes the authority fingerprint for historical contexts where they were previously absent. A draft bound to an older fingerprint may require a fresh review.

The replay harness and exercise-level comparison are in the ignored local evaluation directory under `.training-evaluation/performance-evidence-replay`. The replay created no candidates and wrote no programme or observation records. No prompts, model response schemas, production settings, or accepted programmes were edited.
