"""Versioned local semantics; incompatible paths explicitly quarantined, not waived."""
from copy import deepcopy
from .evidence import ROOT
from exercise_catalogue import BY_KEY,available
from coaching.disciplines.hypertrophy_catalogue import enrich as old_enrich,candidates as old_candidates
from experiments.stage6c1.suitability import reduce_candidates,suitability
VERSION='stage7b-catalogue-1'
VARIANTS='stage7b-variants-1'

def enrich(entry):
    e=deepcopy(entry)
    if e['key']=='close_grip_push_up':e['pattern']='horizontal_push'
    e=old_enrich(e)
    e['semantics_version']=VERSION
    e['joint_class']='multi_joint' if e['role_options'][0]=='primary_compound' else 'not_asserted'
    e['programming_emphasis']=list(e['primary']) # credits deliberately unchanged
    if e['key']=='chin_up':e['grip']='supinated'
    if e['key'] in ('seated_leg_curl','lying_leg_curl'):
        e['joint_position']='hip_flexed_seated' if e['key']=='seated_leg_curl' else 'hip_near_neutral_prone'
    else:e['joint_position']='unspecified'
    e['canonical_pattern']=BY_KEY[e['key']]['pattern']
    e['canonical_identity_preserved']=True
    return e

def pool(context,focus,preserve=False):
    original=old_candidates(context);old_by={e['key']:e for e in original}
    eligible={e['key']:enrich(e) for e in available(context)}
    prefs=context.get('exercise_preferences') or context.get('review_report',{}).get('preferences',{})
    avoid=set(prefs.get('avoid',[]));eligible={k:v for k,v in eligible.items() if k not in avoid}
    # Historical first-stage candidate membership remains the validator boundary.
    # Only the demonstrated joint-position pair is restored as a research proposal.
    proposals={k:eligible[k] for k in old_by if k in eligible}
    if preserve and 'seated_leg_curl' in eligible:proposals['seated_leg_curl']=eligible['seated_leg_curl']
    blocked={}
    for k,e in proposals.items():
        if k not in old_by:blocked[k]='Canonical identity is eligible but frozen materialiser candidate policy excludes it.'
        elif not set(e['role_options'])<=set(old_by[k]['role_options']):blocked[k]='Corrected compound roles conflict with unchanged canonical materialiser roles; no projection or validator waiver.'
    compatible=[e for k,e in proposals.items() if k not in blocked]
    entries,reduction=reduce_candidates(compatible,context,focus)
    if preserve:
        # Preserve ONE representative per demonstrated missing angle or joint-position
        # class, alongside existing preferred/familiar preservation. No cosmetic expansion.
        keep={e['key']:e for e in entries}
        for name,predicate in (
            ('incline_press',lambda e:e['pattern']=='horizontal_push' and e['angle']=='incline'),
            ('seated_knee_flexion',lambda e:e['pattern']=='knee_flexion' and e['joint_position']=='hip_flexed_seated')):
            rows=[e for e in compatible if predicate(e)]
            if rows:
                best=min(rows,key=lambda e:(suitability(e,context,focus)['cost'],e['key']))
                keep[best['key']]=best
        entries=sorted(keep.values(),key=lambda e:e['key'])
    return entries,{'version':VERSION,'variant_version':VARIANTS if preserve else None,
        'canonical_eligible':sorted(eligible),'old_overlay_keys':sorted(old_by),'proposed_overlay_keys':sorted(proposals),
        'incompatible_paths':blocked,'modelled_keys':[e['key'] for e in entries],
        'rankings':reduction['rankings'],'construction_membership_not_eligibility':True,
        'seated_curl_construction_status':'blocked by unchanged independent candidate contract' if 'seated_leg_curl' in blocked else 'not applicable',
        'credits_changed':False}
