"""Offline structured strategy interface; AI cannot prescribe counts/load/time."""
from copy import deepcopy
from .focus import parse_focus

KINDS=('full_body','upper_lower','push_pull_legs','priority_hybrid','restricted_time')


def validate_strategy(raw,context):
    allowed={'version','session_structures','exercise_rankings','calibration_guidance','phase_objective','exception_review_requests','single_exercise_justifications'}
    if not isinstance(raw,dict) or set(raw)-allowed or raw.get('version')!=1:raise ValueError('Only the bounded strategy contract is accepted; numeric prescriptions cannot be overridden.')
    structures=raw.get('session_structures',list(KINDS))
    if not isinstance(structures,list) or not structures or len(structures)!=len(set(structures)) or set(structures)-set(KINDS):raise ValueError('Choose supported candidate session structures.')
    from coaching.disciplines.hypertrophy_catalogue import candidates
    eligible={e['key'] for e in candidates(context)}
    ranks=raw.get('exercise_rankings',{})
    if not isinstance(ranks,dict) or set(ranks)-eligible or any(type(v) is not int or not -3<=v<=3 for v in ranks.values()):raise ValueError('Only bounded rankings of currently eligible identities are allowed.')
    for key in ('calibration_guidance','phase_objective'):
        value=raw.get(key,'')
        if not isinstance(value,str) or len(value)>1000:raise ValueError('Bounded explanatory strategy text required.')
    requests=raw.get('exception_review_requests',[])
    if not isinstance(requests,list) or any(v not in ('time','equipment','calibration','recovery') for v in requests):raise ValueError('Exception review is a request, not a waiver.')
    single=raw.get('single_exercise_justifications',{})
    if not isinstance(single,dict) or set(single)-set(context['profile']['available_days']) or any(not isinstance(v,str) or not 30<=len(v)<=300 for v in single.values()):raise ValueError('A single-exercise purpose requires an explicit bounded justification for an available day.')
    return {**deepcopy(raw),'session_structures':structures,'exercise_rankings':ranks,'single_exercise_justifications':single,
        'canonical_focus':parse_focus(context['profile'].get('specific_focus','')),
        'permission':'Strategy/ranking only; no budget, eligibility, dose, rest, load, horizon or acceptance override.'}


def default_strategy(context):
    return validate_strategy({'version':1,'calibration_guidance':'Preserve unknown loads and establish repeatable, manageable actual technique and effort.',
        'phase_objective':'Preserve independent workload policy and review actual performance before progression.'},context)


def structures(days):
    n=len(days);result=[]
    families=[('full_body',['full']*n),('upper_lower',[('upper','lower')[i%2] for i in range(n)]),
        ('upper_lower',[('lower','upper')[i%2] for i in range(n)]),
        ('push_pull_legs',[('push','pull','lower')[i%3] for i in range(n)]),
        ('priority_hybrid',[('full','upper','lower')[i%3] for i in range(n)]),('restricted_time',['full']*n)]
    seen=set()
    for kind,purposes in families:
        signature=(kind,tuple(purposes))
        if signature not in seen:result.append({'kind':kind,'purposes':dict(zip(days,purposes))});seen.add(signature)
    return result
