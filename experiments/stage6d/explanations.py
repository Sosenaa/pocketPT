"""Deterministic structured explanations over a frozen, validated prescription."""
from copy import deepcopy
from experiments.stage6c.roadmap import criteria,validate_criteria
from .contracts import fingerprint

FIELD_EFFECTS={
 'objective':'scope validation only', 'weekly_intent':'context validation and explanation; no direct objective/constraint effect',
 'priority_muscles':'validated labels/explanation only; saved profile priorities drive independent budgets and canonical focus',
 'maintenance_muscles':'validated labels/explanation only; no target reduction',
 'session_purposes':'direct hard day-purpose/composition constraints',
 'exercise_rankings':'direct bounded suitability/objective preferences',
 'preferred_families':'direct bounded rank offset, not a hard movement requirement',
 'recovery':'fixed preserve-assessed guard, not adjustable recovery intelligence',
 'calibration_requirements':'recording guidance metadata only; existing evidence rules independently control kg',
 'phase_objective':'phase-matched validation and explanation only; does not choose/advance phase',
 'exception_review_requests':'review metadata only; no automatic exception execution',
 'single_sessions':'evidence-gated hard identity and calibration-only structure constraints',
 'version':'contract validation only'}


def explain(context,strategy,candidate):
    before=fingerprint(candidate);c=validate_criteria(criteria(context));phase=context['workload_budget']['phase'];profile=context['profile']
    result={'version':'stage6d-explanation-1','basis':'Deterministic source-linked explanation; not live AI reasoning or qualified assessment.',
        'goal':{'objective':profile['primary_goal'],'saved_focus':profile.get('specific_focus',''),'saved_regions':strategy['focus']['regions'],'strategy_intent':strategy['weekly_intent']},
        'phase':{'kind':phase,'declared_objective':strategy['phase_objective'],'horizon_weeks':c['horizon_weeks'],'entry':c['entry'],'exit':c['exit']},
        'why_structure':{'actual_purposes':deepcopy(candidate.get('purposes',{})),'direct_strategy_constraints':deepcopy(strategy['session_purposes']),
            'limits':'A label is not the causal optimiser input: only declared purposes, validated ranks and existing assessment constraints directly influence this engine.'},
        'record':deepcopy(strategy['calibration_requirements']),
        'calibration':deepcopy(candidate.get('calibration',[])),
        'progression':{'required_evidence':c['evidence_required'],'hold':c['progression'],'calendar_alone_advances':False},
        'reassessment':{'review_opportunity_days':c['review_after_days'],'required_observation_days':c['required_observation_days'],'meaning':'Review opportunity, not automatic phase completion; changed availability, symptoms or poor recovery require earlier attention.'},
        'limitations':['Frozen roadmap still uses provisional one/two-week observation scaffolds.','Contextual dose bands require qualified assessment.','Regional catalogue/minimum-dose/unsupported units remain separately reviewed policy boundaries.'],
        'field_effects':deepcopy(FIELD_EFFECTS),'prescription_mutated':False}
    if fingerprint(candidate)!=before:raise ValueError('Explanation changed the candidate.')
    return result
