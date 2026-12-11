# Stage7A — catalogue and metadata audit

All63canonical and63enriched records were read; used identities are enumerated in
the retained audit. **No shared record, overlay or credit was changed.** Findings
below separate confirmed semantic problems from reviewable approximations.
Canonical IDs, aliases and historical prescriptions must remain interpretable.

| ID / status | Observed source and proposed correction | Evidence/rationale | Effects and required verification before implementation |
| --- | --- | --- | --- |
| CAT01 — confirmed classification problem | `exercise_catalogue.close_grip_push_up` has pattern`elbow_extension`; `hypertrophy_catalogue.enrich` therefore offers isolation/accessory roles. Review a compound triceps-emphasis push classification while preserving its canonical identity and independently reviewing credits. | R14,R17; multi-joint action is distinct from programming emphasis. | Changing pattern affects eligibility purposes, dose options, warmup reuse, set caps, redundancy and timing, not just a label. Role-only patch is insufficient because several constructors test pattern tuples directly. Test all those consumers and old-plan compatibility; qualified coach decides emphasis/credits. |
| CAT02 — confirmed grip mismatch | `enrich` labels `chin_up` neutral along with hammer curl. Propose a supinated grip for canonical chin-up; retain a distinct neutral variant only if explicitly defined. | R18 and stable canonical meaning. | Changes candidate signatures/search retention and rationale; not permission to transfer loads or change biceps credits. Preserve old grip labels in history and verify alternatives. |
| CAT03 — confirmed distinction lost | `candidates` signature drops seated leg curl because lying curl has the same pattern/equipment/angle/stability/grip/demand signature. Propose explicit seated/prone joint-position metadata and preservation of meaningful variants. | R16; one relevant study, not a universal seated-curl rule. | Candidate count/search time and selection can change. Test same-equipment variants survive where purposeful; do not introduce every cosmetic variant or force one curl into every plan. |
| CAT04 — confirmed reduction trade-off | Search-class reduction drops incline barbell/DB presses in Balanced after the earlier overlay retained them. Its class signature lacks angle and muscle-length/setup distinctions. | R07,R09; exact losses are measured in candidate-pool-audit.json. | Review a minimal representative policy for meaningful angle/setup variants with bounded runtime. Priorities/preferences/familiarity must remain preserved. No guarantee an incline press is required. |
| CAT05 — approximation | Generic supporting credits do not quantify row contribution to posterior delts, and all regions share parent budgets. Propose separating known anatomical involvement from accounting weights and confidence. | R03,R14,R15; no EMG-to-growth conversion. | Any credit change can alter budgets, phase/history comparisons and validation. Require specialist review and versioned counting; do not solve missing-region concerns by inventing credits. |
| CAT06 — approximation | Conventional deadlift and RDL both receive primary hamstring/glute credit; squat/leg press credit glutes uniformly across unknown ROM/setup. | Existing anatomy is coarse; actual stimulus varies with technique/loading. | Review rather than asserting an exact correction from this audit. Recompute all old/new comparisons under explicit versioning; never retroactively rewrite measured history. No universal deadlift ban. |
| CAT07 — incomplete practical metadata | Most `angle` values are standard; elbow position, ROM convention and meaningful regional function are absent. Face pull is reduced to reverse-fly family despite additional setup/actions. | R09,R14,R16; anatomy alone does not prescribe a dose. | A bounded specialist overlay could record movement/action and setup provenance. Test no unsupported chest-head/biceps-head targets are promised and no stable ID merges. |
| CAT08 — ambiguous heuristic | Equipment ending`_machine` drives supported stability; DB floor press is also supported. Those labels feed suitability/dose treatment without a common quantified definition. | R08 does not establish machine superiority. | Define torso support, external path constraint and balance requirements separately where useful. Review lumbar/skill labels contextually; avoid treating heuristic support as clinical safety. |
| CAT09 — unit boundary | Assisted pull-up, bodyweight and band movements cannot use a generic external-kg progression contract. `external_load_supported/reuse` correctly leaves them unsupported/null. | Mechanical unit meaning; existing safeguards, not a new research dose. | Propose typed assistance direction, band/setup and additional-load fields in a later scoped logging change; maintain unknowns until supported. Test assisted-machine plates are not inverted external load. |
| CAT10 — semantic/side-counting review | Generic DB row is marked unilateral through its key/alias; split squats also unilateral. Set repeat does not explicitly describe per-side completion/load convention. | Practical logging requirement; not an automatic doubled-stimulus rule. | Clarify whether repetitions/sets are per side; preserve existing counting and do not double historical workload. Follows unit/observation contracts, not a cosmetic catalogue rename. |
| CAT11 — taxonomy consistency | `dead_bug` uses`core_stability` while an experimental CORE constant lists`core_anti_extension`; active pathways often use`startswith('core')`. | Source inconsistency, not a demonstrated current rejection. | Audit actual consumers before renaming; no claim that the unused constant caused these live programmes. Retain IDs and renderer compatibility. |
| CAT12 — unvalidated fatigue scale | Systemic/lumbar/skill values and exact dose caps are overlay heuristics, sometimes key-based (deadlift alone systemic-higher). | No evidence register entry establishes those categorical thresholds as physiology. | Document rationale and context; compare actual recovery when available. Require coach review rather than deriving a universal score or making all hinges equivalent. |

This list is traceable to canonical/enriched before snapshots, actual candidate
flow, source-function index and references. It is not an approved patch list.
CAT01/CAT02are the clearest semantic corrections; CAT03/CAT04are meaningful
selection-domain decisions; the rest require definition/evidence and may be
legitimate modelling simplifications. Resolve disagreement in the coach guide.

The audit also distinguishes an anatomical compound classification from a
session role: a secondary compound is still multi-joint; an accessory need not
be single-joint. Changing a displayed role alone must not silently change
working-set credits, eligibility, rest or historical exercise identity.

No excluded variant is universally superior. Equipment, technique, preferences,
prior performance and feasibility decide whether retaining/choosing it adds value.
Testing should include all16live outcomes plus new chest/back/arm/restricted/
recovery holdouts, without tuning one desired programme or weakening validators.
