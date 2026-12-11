"""Matched exact model comparisons: no attribution from hash-only differences."""
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from experiments.stage6c2.strategy import validate,default
from experiments.stage6c2.engine import build
from experiments.stage6c2.cases import rows
from .contracts import fingerprint
from .explanations import FIELD_EFFECTS


def representation(model,objective):
    def finite(x):return str(x) if isinstance(x,float) and not math.isfinite(x) else x
    return {'names':model.names,'lower':model.lower,'upper':model.upper,'rows':model.rows,'bounds':[[finite(a),finite(b)] for a,b in model.bounds],'objective':objective}


def evaluate():
    source=next(r['input'] for r in rows('frozen') if r['case']=='H06');ctx=default_registry().resolve('hypertrophy').constraints(Request('hypertrophy',source));pool=candidates(ctx)
    original=default(ctx,pool)
    raw={k:deepcopy(v) for k,v in original.items() if k not in ('focus','authority')}
    baseline=build(ctx,pool,original);base=representation(baseline[0],baseline[2]);results=[]
    variants=[('weekly_intent',{'weekly_intent':'lower_emphasis'}),('priority_muscles',{'priority_muscles':[]}),('maintenance_muscles',{'maintenance_muscles':['calves']}),
        ('calibration_requirements',{'calibration_requirements':[]}),('exception_review_requests',{'exception_review_requests':['time']}),
        ('exercise_rankings',{'exercise_rankings':{pool[0]['key']:3}}),('preferred_families',{'preferred_families':[pool[0]['pattern']]}),
        ('session_purposes',{'session_purposes':{d:[('upper','lower')[i%2]] for i,d in enumerate(source['profile']['available_days'])}})]
    for field,change in variants:
        altered={**deepcopy(raw),**change};strategy=validate(altered,ctx,pool);m,choices,obj,info=build(ctx,pool,strategy);rep=representation(m,obj)
        same_constraints=all(base[k]==rep[k] for k in ('names','lower','upper','rows','bounds'));same_objective=base['objective']==obj
        results.append({'field':field,'input_change':change,'same_athlete':True,'constraints_identical':same_constraints,'objective_identical':same_objective,
            'baseline_model_sha256':fingerprint(base),'altered_model_sha256':fingerprint(rep),'implemented_effect':FIELD_EFFECTS[field],
            'result':'metadata/validation only in this valid matched comparison' if same_constraints and same_objective else 'direct model change demonstrated'})
    assert all(r['constraints_identical'] and r['objective_identical'] for r in results if r['field'] in ('weekly_intent','priority_muscles','maintenance_muscles','calibration_requirements','exception_review_requests'))
    assert all(not (r['constraints_identical'] and r['objective_identical']) for r in results if r['field'] in ('exercise_rankings','preferred_families','session_purposes'))
    return {'method':'Exact matched source/model comparison, not a claim that stored metadata personalises a programme. Actual solved comparisons are separate.',
        'results':results,'all_field_classifications':FIELD_EFFECTS,'scope':'Version/objective/recovery/phase are fixed validation guards; singleton context is evidence-gated structural input, covered by contract tests.'}


if __name__=='__main__':print(json.dumps(evaluate(),indent=2))
