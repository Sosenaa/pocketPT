"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""

"""Eligibility remains canonical. Costs below are reviewable contextual heuristics."""
from copy import deepcopy
from collections import defaultdict


def suitability(entry,context,focus):
    p=context['profile'];equipment=set(entry['equipment']);full=context['body_details'].get('trainingEnvironment')=='full_gym'
    preferred=set(context.get('exercise_preferences',{}).get('prefer',[]));familiar={r.get('prescription',{}).get('exercise_key') for r in context.get('recent_results',[])}
    reasons=[];cost=0
    def add(n,reason):
        nonlocal cost
        cost+=n;reasons.append({'cost':n,'reason':reason,'status':'experimental engineering preference, not physiological evidence'})
    major_pattern=entry['pattern'] in ('squat','horizontal_pull','vertical_pull','horizontal_push','vertical_push')
    if full and p['experience'] in ('intermediate','advanced') and major_pattern:
        if not equipment:add(8,'Externally tracked progression alternatives are available; unweighted major movement needs contextual justification.')
        if 'band' in equipment:add(6,'Full-gym calibrated alternatives simplify repeatable loading; bands remain eligible and can be preferred/familiar.')
    if p['experience']=='beginner' and entry['skill']=='higher' and entry['key'] not in familiar:add(4,'Unfamiliar higher technical demand requires coaching/calibration.')
    if p['experience']=='beginner' and entry['stability']=='supported':add(-1,'Supported setup can simplify initial technique calibration; no equipment superiority is inferred.')
    if entry['systemic_demand']=='higher' and context['workload_budget']['phase'] in ('calibration','recovery'):add(4,'Recovery/calibration favours manageable systemic demands when alternatives exist.')
    if entry['key'] in familiar:add(-5,'Reported exact-variant familiarity is useful; no strength or load is inferred.')
    if entry['key'] in preferred:add(-12,'Explicit recorded athlete preference can outweigh generic suitability ranking.')
    if set(entry['primary'])&set(focus['regions']):add(-3,'Canonical primary coverage directly matches the requested supported region.')
    return {'key':entry['key'],'cost':cost,'reasons':reasons,'eligibility_changed':False,
        'limitations':'Not a clinical suitability classifier. Existing readiness/limitations/eligibility remain authoritative.'}


def reduce_candidates(entries,context,focus,per_class=2):
    """Bounded search domain, not eligibility. Preserve coverage/meaningful diversity."""
    ranked={e['key']:suitability(e,context,focus) for e in entries};buckets=defaultdict(list)
    for e in entries:
        signature=(e['pattern'],tuple(sorted(e['primary'])),tuple(sorted(e['supporting'])),tuple(e['role_options']))
        buckets[signature].append(e)
    keep=set();preferred=set(context.get('exercise_preferences',{}).get('prefer',[]))
    familiar={r.get('prescription',{}).get('exercise_key') for r in context.get('recent_results',[])}
    for rows in buckets.values():
        ordered=sorted(rows,key=lambda e:(ranked[e['key']]['cost'],e['lumbar_demand']=='higher',e['stability']!='supported',e['key']))
        keep.update(e['key'] for e in ordered[:per_class])
        keep.update(e['key'] for e in ordered if e['key'] in preferred|familiar)
        # Preserve different technical demand/stability alongside coverage.
        for signature in {(e['stability'],e['skill'],e['systemic_demand']) for e in ordered}:
            keep.add(next(e['key'] for e in ordered if (e['stability'],e['skill'],e['systemic_demand'])==signature))
    selected=sorted((deepcopy(e) for e in entries if e['key'] in keep),key=lambda e:e['key'])
    return selected,{'eligible_keys':sorted(e['key'] for e in entries),'modelled_keys':sorted(keep),
        'removed_from_search_not_eligibility':sorted(e['key'] for e in entries if e['key'] not in keep),
        'rankings':ranked,'policy':'Coverage/pattern/role classes plus stability/skill/systemic representatives, preferred and familiar variants retained.'}
