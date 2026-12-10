# Stage 6C.1 verified root causes — 10 December 2026

Authority: [retained owner brief](POCKETPT_STAGE_6C_1_INSTRUCTIONS.txt).
This is an isolated offline investigation, not production repair or coaching
certification. Stage 6C source and historical evidence are preserved verbatim.

## Reproduced findings

The retained final Stage 6C results confirm all supplied concrete examples:
H06 has seven bodyweight-squat sets, twelve lying-curl sets, no hinge and no
horizontal row; H02 has eight dumbbell-fly sets in a session, six deadlift sets
and a Friday consisting only of four lying-curl sets; H03 has an isolated
three-set cable-crunch day; H11 has an isolated five-set bodyweight-squat day;
CF_PRIORITY has two ten-exercise days. REGIONAL_SIDE and REGIONAL_REAR have
identical programme hashes and neither has direct lateral-delt work. H06's
reported relative MIP gap is 0.7943914613. No retained final full weighted
objective is proven optimal. H08 is infeasible in the frozen strict domain.

Exact sessions, counts, hashes and findings are retained in the evidence pack.
These are observable construction problems and developer coaching concerns;
they do not establish harm or physiological effectiveness.

## Causal chain, not a single bad exercise

1. `training_audit.focus_muscles` lacks explicit regional aliases. The specialist
   group parser can recognise the word `delts` while missing `deltoids`; thus
   equivalent anatomy can also produce inconsistent parent-group budgets.
   The catalogue already distinguishes front, side and rear delts, lats and
   upper back. Information is lost before useful regional constraints exist.
2. Stage 6C gives target deviation 1,000 per tenth (double for priority groups),
   whereas many regional/movement preferences cost only 15–20. The optimiser
   can rationally choose an awkward numerically exact schedule.
3. Hard group coverage, ceilings and priority frequency do not establish session
   purpose, contextual loadability, complementary movement selection or a
   sensible number of exercise changes. The old soft idle-day preference can
   produce a token single-exercise appointment.
4. Bounded search leaves substantial quality gaps. More search can improve dose
   concentration and singleton days, but cannot repair an absent regional goal.
   Neither solver feasibility nor weighted optimality would certify coaching.
5. Conservative independent rehearsal reservations shrink a finite domain.
   Infeasibility there does not prove that all permitted coaching prescriptions
   or independently justified exceptions are infeasible.

## Shared correction proposed for separate review

Adopt a versioned structured focus `{broad_groups, regions, source_text,
unsupported_detail}` at the assessment boundary. Both the specialist budget
builder and independent audit should consume its canonical identities. A
regional request should identify its parent budget without declaring every
region a separate full group priority. Existing recorded budget anchors must
not be silently recalculated. Define mixed broad/regional priorities and
compatibility migrations before enabling this shared change.

The prototype instead uses a separately labelled canonical overlay. It retains
the **existing** parent-group budget, adds requested direct regional exposure
and experimental within-parent direct-work emphasis, then independently audits
actual regional counts. That rule is an engineering operationalisation for
comparison, not a verified dose requirement or production validator change.
Unrepresented chest subdivisions prompt clarification rather than invented
precision. Shared alias/budget/validator code remains unchanged.

## Protected boundaries

No historical prescription is repaired in place; no existing anchors, data,
readiness checks, progression policies, model settings or acceptance rules are
changed. Default review still holds without complete evidence. All proposed
integration and shared semantic changes require owner review. The hypertrophy
acceptance gate remains closed.
