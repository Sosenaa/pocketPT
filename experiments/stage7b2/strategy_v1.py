"""Verbatim legacy ranking validator with an explicit catalogue dependency.

Only this internal compatibility translation uses the new provider. External V3
choices and compilation remain frozen and are checked before entering it.
"""
from copy import deepcopy
from experiments.stage6c1.focus import parse_focus
from experiments.stage6c1.strategy import KINDS
from .catalogue import candidates

def validate_strategy(raw,context,version):
    allowed={'version','session_structures','exercise_rankings','calibration_guidance','phase_objective','exception_review_requests','single_exercise_justifications'}
    if not isinstance(raw,dict) or set(raw)-allowed or raw.get('version')!=1:raise ValueError('Only the bounded strategy contract is accepted; numeric prescriptions cannot be overridden.')
    structures=raw.get('session_structures',list(KINDS))
    if not isinstance(structures,list) or not structures or len(structures)!=len(set(structures)) or set(structures)-set(KINDS):raise ValueError('Choose supported candidate session structures.')
    eligible={e['key'] for e in candidates(context,version)}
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
