"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""

"""Canonical focus overlay for experiments ONLY; shared budget/audit unchanged."""
import re

REGIONS={
 'side_delts':r'\b(?:side|lateral|medial)\s+(?:delts?|deltoids?|shoulders?)\b',
 'rear_delts':r'\b(?:rear|posterior)\s+(?:delts?|deltoids?|shoulders?)\b',
 'front_delts':r'\b(?:front|anterior)\s+(?:delts?|deltoids?|shoulders?)\b',
 'upper_back':r'\bupper\s+back\b',
 'lats':r'\b(?:lats?|latissimus(?:\s+dorsi)?)\b'}
GROUP_ALIASES={'chest':r'chest|pecs?|pectorals?','back':r'back','shoulders':r'shoulders?|delts?|deltoids?',
 'quads':r'quads?|quadriceps','hamstrings':r'hamstrings?','glutes':r'glutes?|gluteals?',
 'biceps':r'biceps?','triceps':r'triceps?','calves':r'calves|calf','core':r'core|abs|abdominals?'}
PARENT={'side_delts':'shoulders','rear_delts':'shoulders','front_delts':'shoulders','lats':'back','upper_back':'back'}


def parse_focus(text):
    if not isinstance(text,str):raise ValueError('Focus must be supplied as text before canonicalisation.')
    text=re.split(r'\bwhile\s+(?:maintaining|keeping)\b',text.lower(),maxsplit=1)[0]
    regions=set();remainder=text
    for name,pattern in REGIONS.items():
        if re.search(pattern,remainder):regions.add(name);remainder=re.sub(pattern,' ',remainder)
    groups={g for g,words in GROUP_ALIASES.items() if re.search(r'\b(?:'+words+r')\b',remainder)}
    if re.search(r'\blegs?\b',remainder):groups.update(('quads','hamstrings'))
    if re.search(r'\barms?\b',remainder):groups.update(('biceps','triceps'))
    broad=sorted(groups);groups.update(PARENT[r] for r in regions)
    unsupported=[]
    if re.search(r'\b(?:upper|lower|inner|outer)\s+(?:chest|pecs?)\b',text):unsupported.append('Catalogue supports chest, not independently quantified chest subdivisions.')
    return {'version':1,'groups':sorted(groups),'regions':sorted(regions),'broad_groups':broad,'unsupported_detail':unsupported,
        'provenance':'Experimental canonical alias interpretation; no shared budget, anatomy or validator change.'}


def regional_findings(block,focus):
    from exercise_catalogue import BY_KEY
    result={r:{'direct_sets':0,'supporting_sets':0,'direct_days':[]} for r in ('front_delts','side_delts','rear_delts','lats','upper_back')}
    for s in block['weeks'][0]['workouts']:
        seen=set()
        for e in s['exercises']:
            entry=BY_KEY[e['exercise_key']];n=sum(t['repeat'] for t in e['targets'] if t['set_type']=='working')
            for region in result:
                if region in entry['primary']:result[region]['direct_sets']+=n;seen.add(region)
                elif region in entry['supporting']:result[region]['supporting_sets']+=n
        for region in seen:result[region]['direct_days'].append(s['day_name'])
    missing=[r for r in focus['regions'] if result[r]['direct_sets']==0]
    dominance=[]
    for region in focus['regions']:
        for other in result:
            if other not in focus['regions'] and PARENT[region]==PARENT[other] and result[region]['direct_sets']<=result[other]['direct_sets']:
                dominance.append({'requested':region,'other':other,'requested_direct_sets':result[region]['direct_sets'],'other_direct_sets':result[other]['direct_sets']})
    return {'regions':result,'missing_requested_direct_exposure':missing,
        'regional_emphasis_conflicts':dominance,
        'scope':'Independent experimental regional check, additional to UNCHANGED shared validation. No biological stimulus precision claimed.'}
