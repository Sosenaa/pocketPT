"""OFFLINE proposed product policy examples; unregistered, never benchmark policy."""
from decimal import Decimal, InvalidOperation

VERSION='stage7c5.proposed.duration.1'
DISPOSITIONS={'fully_compliant','acceptable_preference_deviation','material_coaching_concern',
              'mandatory_rejection','clarification_required','human_review_required'}

def positive(v):
    if isinstance(v,bool):raise ValueError('Explicit finite positive duration required.')
    try:d=Decimal(str(v))
    except InvalidOperation:raise ValueError('Explicit finite positive duration required.')
    if not d.is_finite() or d<=0:raise ValueError('Explicit finite positive duration required.')
    return d

def duration(preferred_minutes,actual_seconds,mode,consent=None,strict_max_minutes=None):
    """Exact illustrative classification only. Never accepts a programme."""
    target=positive(preferred_minutes)*60;actual=positive(actual_seconds)
    if mode not in ('preferred','strict','unknown') or (consent is not None and type(consent) is not bool):raise ValueError('Explicit mode and optional boolean consent required.')
    strict=positive(strict_max_minutes)*60 if strict_max_minutes is not None else None
    maximum=target*Decimal('1.2') if mode=='preferred' and consent is True else target
    if strict is not None:maximum=min(maximum,strict)
    revision=False
    if strict is not None and actual>strict:
        disposition='mandatory_rejection';reason='Explicit maximum availability exceeded; consent cannot waive it.';revision=True
    elif actual<=min(target,maximum):
        disposition='fully_compliant';reason='Estimated duration within the stated target and explicit maximum.'
    elif mode=='strict' or consent is False:
        disposition='mandatory_rejection';reason='Strict maximum or explicit refusal of extra time; revise.';revision=True
    elif mode=='unknown' or consent is None:
        disposition='clarification_required';reason='No authority to invent extra availability; ask before exceeding target.';revision=True
    elif actual<=maximum:
        disposition='acceptable_preference_deviation';reason='Within separately consented bounded preference flexibility; target remains unchanged.'
    else:
        disposition='material_coaching_concern';reason='Beyond consented flexibility; revise before any activation.';revision=True
    return {'version':VERSION,'scope':'DURATION ONLY; hypothetical future policy, NOT current benchmark validation',
        'disposition':disposition,'reason':reason,'revision_required':revision,'target_seconds':str(target),
        'effective_max_seconds':str(maximum),'actual_seconds':str(actual),'accepted':False,'production_registered':False,
        'calculated_duration_is_guarantee':False,'historical_results_changed':False}

def requirement(identity,category,source,communication,current,purpose,evidence,consequence,future):
    return dict(id=identity,proposed_category=category,current_source_and_validator=source,
        current_model_communication=communication,current_rejection_behaviour=current,intended_product_purpose=purpose,
        required_evidence_or_consent=evidence,consequences_of_deviation=consequence,proposed_future_disposition=future,
        historical_enforcement_unchanged=True,proposal_not_implemented=True)

def classifications():
    # A: mandatory; B: flexible preference; C: contextual; D: experiment-only.
    independent='experiments/stage7c1/independent.py:assess'
    visible='experiments/stage7c2/requirements.py:validation_contract'
    return [
      requirement('screening','A','experiments/stage7c4/contracts.py:screening; diagnostics.final_assessment','screening_contract; diagnostic-only incomplete receipt','Restrictions block draft; incomplete blocks alpha, not research draft','Readiness and truthful unknowns','Completed appropriate caller-owned screening with provenance; review restrictions','Unsafe or misleading clearance','Clarification/human review; no activation while incomplete'),
      requirement('identity','A',independent+'; authority.Authority.verify','authority/catalogue fingerprints; closed enums','Integrity mismatch stops scope','Correct athlete, catalogue and state','Trusted caller version/state; never model assertion','Cross-athlete or stale prescriptions','Mandatory rejection/integrity stop'),
      requirement('equipment_exclusions','A','experiments/stage7b2/catalogue.py:pool; stage7c1/authority.py:Authority','Eligible matched exercises, profile limitations/equipment','Ineligible enum/role rejected','Available and permitted exercise','Owner confirms changed equipment/limitations; rerun assessment','Unavailable or restricted movement','Mandatory rejection; legitimate authority update only'),
      requirement('strict_duration','A','experiments/stage6c2/strategy.py:availability; '+independent,'hard_availability and timing formula','Hard60 remains hard; overrun rejected','Respect explicit appointment maximum','Explicit available minutes and per-day caps','Cannot complete within availability','Mandatory rejection; no tolerance stacking'),
      requirement('committed_days','A',independent+'; experiments/stage6e2/schedule.py:plan','committed_days; every committed day nonempty','Omitted or extra day fails contract','Honour confirmed schedule','User changes actual commitment via assessment','Wrong plan schedule/adherence expectations','Mandatory rejection; do not fill every merely available day'),
      requirement('workload_ceiling_anchor','A','backend/resistance_policy.py:make_budget/validate_budget; '+independent,'requirements.budget; accounting maximum_equivalent','Above versioned ceiling rejected','Avoid unsupported workload growth; preserve evidence anchor','Comparable actual tolerance/recovery and reviewed versioned policy','Unjustified workload spike','Mandatory rejection until legitimate reassessment; exact ceilings are policy not biology'),
      requirement('unknown_load_progression','A','experiments/stage6c2/calibration.py:reuse; backend/training_review_policy.py','derived_only; calibration_progression','Unsupported reuse/progression blocked; incomplete actuals hold','Preserve truthful units/history and earned progression','Exact variant, comparable units/repetitions/effort/recovery','Invented weights or false improvement','Hold; restrictions trigger review; no calendar-only progression'),
      requirement('set_accounting','A',independent+'; backend/training_audit.py','1 direct/0.5 supporting; count parent once; warmups excluded','Duplicate identity/accounting fails','Correct arithmetic, not measured physiological stimulus','Versioned accounting with qualified review before change','Miscounted volume','Mandatory rejection of incorrect computation; retain raw ledgers'),
      requirement('preferred_duration','B','experiments/stage6c2/strategy.py:availability; '+visible,'target and explicit flexible hard limit; historical cases use hard','Explicit experimental flexibility bounded; frozen hard profiles unchanged','Fit preferred time without filling tolerance','Separate duration mode, per-day hard limits and explicit consent','Longer real appointment, uncertainty/setup cost','Acceptable preference deviation within reviewed boundary; ambiguity clarification'),
      requirement('split_and_preferred_exercise','B','stage7c1/authority.py:payload; stage6e2/schedule.py:plan; stage7b2/policy.py','preferences; allowed_purposes; eligible options','Only allowed purposes/eligibility and commitments enforced; preferences not all universally hard','Adherence and personal fit','Distinguish preference from strict exclusion/confirmed commitment','Lower adherence or unnecessary restriction','Explain reasonable preference deviation; exclusion stays mandatory'),
      requirement('workload_target_minimum','B',independent+'; backend/coaching/disciplines/hypertrophy_allocation.py','minimum_equivalent and target; benchmark no waiveable exceptions','Current frozen target-minus0.5 and shared coverage checks reject','Sufficient personalised stimulus across full week','Qualified-reviewed ranges plus actual baseline, priorities, recovery and tradeoff review','Reduced stimulus or appropriate conservative dose; cannot assume which','Versioned contextual target range/exception review; never blanket reduction to pass'),
      requirement('variety','B','stage7c1/authority.py:payload; backend/coaching/disciplines/hypertrophy_lifecycle.py','Exercise preferences, continuity and catalogue alternatives','No universal novelty requirement; duplicates within day blocked','Practical adherence and stable measurable training','Stated preference, equipment or demonstrated need','Unnecessary skill/calibration reset','Explain deviation; keep successful routine unless justified'),
      requirement('sequencing','C','stage7c1/prescription.py:raw_from_wire; stage7b2/policy.py:findings','Actual chosen order, preparation rule, purposes','Order timed; contextual fatigue/coverage concerns may block review','Prioritise useful work with manageable fatigue','Athlete skill, tolerance, priorities and practical session observations','Preparation, performance or fatigue changes','Material concern/human review; no universal exercise ordering rule'),
      requirement('regional_complementarity','C','experiments/stage6c1/focus.py:regional_findings; stage7b2/policy.py:weekly_requirements/findings','regional and weekly_pattern_requirements','Missing required patterns/regional emphasis rejects or raises concern under frozen policy','Goal specificity and complementary stimulus','Supported priority, full-week coverage, qualified review','Omitted region or unjustified extra movements','Contextual assessment; confirmed goal remains authoritative, not universal regional quotas'),
      requirement('fatigue_distribution','C','backend/coaching/disciplines/hypertrophy_catalogue.py; stage7b2/policy.py:findings','shared_fatigue_rule, higher_lumbar_keys, review_limit','Unresolved contextual findings remain unaccepted','Manage local/systemic/lumbar and adjacent-day demand','Actual technique, recovery/tolerance and coach assessment','Potential excessive demand; labels not physiological measurements','Material concern/human review; no automatic deadlift ban or biological score'),
      requirement('accessory_dose_and_setups','C','stage7b2/policy.py:change_limit/dose_envelope/findings','contextual_review exercise counts/repeated_setups and dose','Routine dose often early mandatory matched-domain rejection; setup concerns contextual','Meaningful exercise dose and practical equipment use','Athlete tolerance, exercise role, effort and practical execution review','Fragmentation, redundant setup or excessive concentration','Contextual review bands, not universal minimum3sets; preserve hard true restrictions'),
      requirement('reference_total_cap','D',independent+'; stage7c1/authority.py:Authority','matched_reference_cap and comparison meaning','Above53/56 rejected here','Fair matched historical comparison','Separate product workload policy and independent assessment','Different comparator invalidates experiment; may be valid product volume','Mandatory within experiment only; do not export53/56 as commercial defaults'),
      requirement('finite_option_domain','D','stage7c1/prescription.py:schema; stage7c1/authority.py:Authority','Each complete allowed reps/rest/RIR tuple and role','Unlisted tuple and routine upper fail','Matched finite A/B/D prescription domain','Separate review of clinically supported options and exercise semantics','Loss of comparability; unsupported dosing if unconstrained','Keep benchmark fixed; broader product options independently validated'),
      requirement('restricted_catalogue','D','experiments/stage7b2/catalogue.py; stage7c1/authority.py:Authority','matched_domain.exercises and catalogue_version','Outside supplied experiment pool rejected','Version-compatible controlled comparison','Reviewed semantic/catalogue additions; actual equipment and exclusions remain A','New unsupported materialisation/history identities','Experiment restriction only; retain legitimate eligibility safeguards'),
      requirement('text_and_output_contract','D','stage7c4/contracts.py:schema/parse; backend/coaching/disciplines/hypertrophy.py','Explicit session20..120/exercise20..250; strict JSON','Short/excess text rejected; shared120 unchanged','Bounded interpretable interface, not coaching validity itself','Separate version/renderer review; no hidden truncation','Could reject clinically sensible programme for format','Distinguish interface failure from coaching weakness; new versions require review'),
      requirement('tool_and_spend_limits','A','stage7c4/ledger.py; adapter.py; requests.py','Exactly one check then one final; original scope/cap','Unexpected tool/usage/interruption stops, no retry','Prevent unintended spending and execution','Separate explicit numeric scope/cap for any future experiment','Excess costs or uncontrolled loops','Mandatory operational stop; no residual-cap authority')]
