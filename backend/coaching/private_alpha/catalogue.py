"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""

"""Two explicit specialist interpretations; no canonical identities or credits change."""
from copy import deepcopy
import hashlib,json
from exercise_catalogue import available,BY_KEY,resolve
from coaching.disciplines import hypertrophy_catalogue as historical
from .suitability import reduce_candidates,suitability
LEGACY=historical.VERSION
ALIGNED='hypertrophy-catalogue-stage7b2.1'
VERSIONS=(LEGACY,ALIGNED)
LUMBAR_HIGH=historical.LUMBAR_HIGH
COMPOUNDS=historical.COMPOUNDS
compact=historical.compact
def fingerprint(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def enrich(entry,version):
    if version not in VERSIONS:raise ValueError('Unknown specialist catalogue version.')
    if version==LEGACY:return historical.enrich(entry)
    e=deepcopy(entry)
    if e['key']=='close_grip_push_up':e['pattern']='horizontal_push'
    e=historical.enrich(e)
    if e['key']=='chin_up':e['grip']='supinated'
    e.update(catalogue_contract=ALIGNED,canonical_pattern=entry['pattern'],
        execution_position={'seated_leg_curl':'hip_flexed_seated','lying_leg_curl':'hip_near_neutral_prone'}.get(e['key'],'unspecified'),
        anatomical_actions=['elbow_extension','shoulder_horizontal_adduction'] if e['key']=='close_grip_push_up' else [],
        anatomical_action_status='CAT01 multi-joint correction' if e['key']=='close_grip_push_up' else 'not expanded in this bounded contract',
        muscular_emphasis=list(e['primary']))
    # All demand labels are inherited heuristics, not new physiological findings.
    return e
def candidates(context,version):
    if version not in VERSIONS:raise ValueError('Unknown specialist catalogue version.')
    if version==LEGACY:return historical.candidates(context)
    p=context['profile'];focus=p.get('specific_focus','').lower()
    prefs=context.get('exercise_preferences') or context.get('review_report',{}).get('preferences',{})
    prefer=set(prefs.get('prefer',[]));avoid=set(prefs.get('avoid',[]))
    known={r.get('prescription',{}).get('exercise_key') or (resolve(r.get('name','')) or {}).get('key') for r in context.get('recent_results',[])}
    entries=[enrich(e,version) for e in available(context) if e['key'] not in avoid]
    def rank(e):
        requested=e['key'] in prefer or e['name'].lower() in focus or e['key'].replace('_',' ') in focus
        return (not requested,e['key'] not in known,e['key']=='deadlift',p['experience']=='beginner' and e['skill']=='higher',e['stability']!='supported',e['lumbar_demand']=='higher',e['key'])
    seen=set();selected=[]
    for e in sorted(entries,key=rank):
        signature=(e['pattern'],tuple(e['equipment']),e['angle'],e['stability'],e['unilateral'],e['grip'],e['systemic_demand'],e['execution_position'])
        if signature in seen and e['key'] not in known and e['key'] not in prefer and e['name'].lower() not in focus:continue
        seen.add(signature);selected.append(e)
    return selected
def contract(context,version):
    rows=candidates(context,version)
    return {'version':version,'context_sha256':fingerprint(context),'entries_sha256':fingerprint(rows),
        'canonical_sha256':fingerprint(BY_KEY),'credit_policy':'unchanged direct=1 supporting=0.5',
        'identity_migrations':False,'production_registered':False}
def verify(context,version,envelope):
    expected=contract(context,version)
    if envelope!=expected:raise ValueError('Catalogue contract does not match independently derived version, context and entries.')
    return candidates(context,version)
def pool(context,focus,version):
    eligible=candidates(context,version)
    entries,report=reduce_candidates(eligible,context,focus)
    keep={e['key']:e for e in entries}
    # Existing Stage7B variant retention, extended ONLY to the demonstrated pair.
    # Eligibility is independent; being retained is never compulsory selection.
    for predicate in (lambda e:e['pattern']=='horizontal_push' and e['angle']=='incline',
                      lambda e:version==ALIGNED and e['key'] in ('seated_leg_curl','lying_leg_curl')):
        rows=[e for e in eligible if predicate(e)]
        if version==ALIGNED and rows and rows[0]['pattern']=='knee_flexion':
            for e in rows:keep[e['key']]=e
        elif rows:
            e=min(rows,key=lambda e:(suitability(e,context,focus)['cost'],e['key']));keep[e['key']]=e
    return sorted(keep.values(),key=lambda e:e['key']),report
