"""Expose existing assessment rules; never change the prescription validators."""
from copy import deepcopy
from experiments.stage7c1.protocol import INSTRUCTIONS
from experiments.stage7c1.pilot import request as old_request
from experiments.stage7c1.prescription import history
from experiments.stage6c import optimizer as base
from experiments.stage6c1.focus import PARENT
from experiments.stage7b2 import policy, catalogue
from resistance_policy import GROUPS, credits
from coaching.disciplines.hypertrophy_catalogue import LUMBAR_HIGH
from experiments.stage6d.contracts import canonical, fingerprint

ADDITION = ''' The authoritative validation_contract explains the existing workload, priority, regional, purpose, preparation, timing and contextual review requirements. Respect the supplied per-exercise tuple as a whole, not independent choices for each number. Select the actual session purpose and full working prescription yourself. No Architecture A workout is supplied. Python derives only disclosed mechanical preparation, supported exact-unit calibration and current-phase expansion. All results await independent qualitative review; rationale cannot waive a requirement.'''


def validation_contract(a):
    a.verify(); d = a.data; ctx = a.context; focus = a.p['domain'].base['focus']
    known = {r.get('prescription', {}).get('exercise_key') for r in ctx.get('recent_results', [])
             if history(ctx, r.get('prescription', {}).get('exercise_key'))['status'] == 'recent_exact'
             and r.get('is_complete') and any(s.get('completed') and s.get('weight') is not None for s in r.get('sets', []))}
    return {
        'version': 'stage7c2-visible-requirements-1',
        'accounting': {
            'parent_groups': deepcopy(GROUPS), 'regional_parent': deepcopy(PARENT),
            'group_credit_rule': 'Per working set: 1 when ANY parent-group muscle is primary, otherwise 0.5 when ANY is supporting, otherwise 0. Count a group once, never sum its regions. Warmups excluded. Direct/supporting counts are unweighted; equivalent = direct + 0.5*supporting.',
            'targets': {g: {'minimum_equivalent': max(0, s['target_sets'] - .5), 'target': s['target_sets'], 'maximum_equivalent': s['max_sets'],
                            'minimum_direct_sets': 1 if s['priority'] else 0,
                            'minimum_direct_days': min(2, len(ctx['profile']['available_days'])) if s['priority'] else 0}
                        for g, s in ctx['workload_budget']['groups'].items()},
            'frequency': 'A direct day requires positive working sets with parent-group credit 1. Supporting-only exposure is not a direct day.',
            'reference_cap': d['reference']['cap'], 'reference_cap_meaning': 'Total repeated working sets, not equivalent-credit sum; a matched comparison restriction, not physiological requirement.'},
        'regional': {
            'requested_regions': focus['regions'],
            'rule': 'Each requested region needs primary/direct working exposure. Its weekly direct sets must strictly exceed each UNREQUESTED sibling region sharing the same parent. Do not add regional totals onto the parent budget.',
            'shared_requirement': 'Requested side/rear delts also require positive direct sets under shared validation. Other absent unrequested regions are not universal new minima.'},
        'session_purposes': {p: [sorted(x) for x in policy.purpose_requirements(p, focus)]
                             for p in sorted({p for choices in d['purposes'].values() for p in choices})},
        'purpose_semantics': 'For each listed pattern-alternative group include at least one pattern. Regional purpose additionally needs requested PRIMARY regional coverage AND a major push/pull/lower pattern. Calibration purpose must match the supported exact single-session context. Every committed day must be nonempty.',
        'regional_major_complement_patterns': sorted(policy.MAJOR_PUSH | policy.MAJOR_PULL | policy.MAJOR_LOWER),
        'supported_single_sessions': deepcopy(a.p['domain'].base['single_sessions']),
        'weekly_pattern_requirements': policy.weekly_requirements(ctx, {'focus': focus}, d['matched_catalogue']),
        'exercise_integrity': 'Only listed eligible canonical identities and their role_options. One occurrence per identity per session. Choose one allowed (reps_min,reps_max,rest_seconds,rir) tuple for every working group. Sum repeat over all groups of an exercise <= its routine_dose_envelope.',
        'preparation': {
            'compound_patterns': sorted(catalogue.COMPOUNDS),
            'reserved_ramp_sets': {e['key']: base.warmup_reservation(e, ctx['profile'], known) for e in d['matched_catalogue']},
            'actual_order_rule': 'Maintain prior patterns and union of prior PRIMARY+SUPPORTING muscles within this session. Ramp count is zero if this pattern appeared earlier OR (noncompound and all its primary muscles are already prepared); otherwise use reserved_ramp_sets. Then add this exercise pattern and primary/supporting muscles. No working sets are changed.',
            'ramp_prescription': {'reps_min': 5, 'reps_max': 5, 'rest_seconds': 60, 'rir': 5, 'load': 'unknown/light rehearsal'},
            'warmups_not_working_volume': True},
        'timing': {
            'session_base_seconds': 300, 'between_exercise_seconds': 60, 'seconds_per_rep': 3,
            'formula': 'Empty session=0. Otherwise 300 + 60*(exercise_count-1) + sum over each exercise of [sum across expanded warmup+working repetitions of reps_max*3 + rest_seconds after every set EXCEPT the final set of that exercise]. No rest after final exercise set. Include mechanical ramps. Target and hard limits remain authoritative; no added tolerance.',
            'do_not_return_duplicate_totals': True},
        'contextual_review': {
            'status': 'Retained engineering review boundaries, not physiological certainty; unresolved findings remain unaccepted.',
            'exercise_change_limits': {day: policy.change_limit(min(t['target_minutes'], t['hard_minutes'])) for day, t in d['hard_time'].items()},
            'single_exercise_rule': 'Requires supported_single_sessions for the day; prose alone cannot justify a singleton.',
            'repeated_setups': 'At most one exercise per exact core* or calf_raise pattern per session without an unresolved concern.',
            'higher_lumbar_keys': sorted(e['key'] for e in d['matched_catalogue'] if e['key'] in LUMBAR_HIGH),
            'shared_fatigue_rule': 'Conventional deadlift plus another higher_lumbar_key, or conventional deadlift+squat with deadlift working sets greater than knee-flexion working sets, creates a shared fatigue concern. Adjacent days (including Sunday/Monday) each with higher_lumbar_keys create a concern. No exception/waiver is offered in this wire.',
            'lumbar_label_working_set_review_limit': 4 if ctx['workload_budget']['phase'] in ('calibration', 'recovery') else 6},
        'text_contract': {'assessment_characters': [20, 500], 'exercise_reason_characters': [20, 250],
                          'session_reason_characters': [20, 250], 'programme_questions': [],
                          'nonprogramme': 'No exercises. needs_information requires focused questions; no_suitable_programme is a model assertion, not proof of infeasibility.'},
        'derived_only': 'Calibration reuses only supported exact-variant evidence with compatible repetitions, effort and explicit units. Unknown loads remain unknown. Current-phase weeks repeat without automatic progression; missing actual logs mean hold. Do not supply numeric loads, extra totals, athlete facts, waivers or extra days.'}


def request(a, effort):
    options, old = old_request(a, effort)
    payload = {'authoritative': a.payload(), 'validation_contract': validation_contract(a)}
    # Exact canonical credits supplement the existing primary/supporting metadata.
    for e in payload['authoritative']['matched_domain']['exercises']:
        e['group_credits'] = {g: v for g, v in credits(e['key']).items() if v}
    options.update(instructions=INSTRUCTIONS + ADDITION, input=canonical(payload))
    bound = len(canonical(options).encode()) + 4096
    if bound + options['max_output_tokens'] > 1050000: raise ValueError('No context truncation permitted.')
    return options, {'request_sha256': fingerprint(options), 'previous_request_sha256': old['request_sha256'],
                     'utf8_bytes': len(canonical(options).encode()), 'conservative_input_token_bound': bound,
                     'approved': False, 'model_facing_changes': 'Explicit existing rules only; no A workout, validator/domain change or duplicate model totals.'}
