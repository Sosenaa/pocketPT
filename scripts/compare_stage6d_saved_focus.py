"""Same synthetic athlete, saved focus changed; no solve or provider required."""
from copy import deepcopy
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from experiments.stage6c2.cases import rows
from experiments.stage6c2.strategy import default
from experiments.stage6c2.engine import build
from experiments.stage6d.field_effects import representation
from experiments.stage6d.contracts import fingerprint


def main():
    athlete=deepcopy(next(r['input'] for r in rows('frozen') if r['case']=='H06'));module=default_registry().resolve('hypertrophy');out=[]
    for focus in (athlete['profile']['specific_focus'],'Balanced'):
        inp=deepcopy(athlete);inp['profile']['specific_focus']=focus;ctx=module.constraints(Request('hypertrophy',inp));pool=candidates(ctx);s=default(ctx,pool);m,options,objective,info=build(ctx,pool,s)
        out.append({'saved_focus':focus,'canonical_focus':s['focus'],'budget':ctx['workload_budget'],'model_sha256':fingerprint(representation(m,objective)),'input':inp})
    assert out[0]['canonical_focus']!=out[1]['canonical_focus']
    assert out[0]['budget']!=out[1]['budget'] and out[0]['model_sha256']!=out[1]['model_sha256']
    print(json.dumps({'synthetic':True,'paid_calls':0,'method':'Only saved specific_focus changed on H06. Independently derived focus, budget and exact construction model change before provider input; no solved-result or physiological claim.','comparisons':out},indent=2))


if __name__=='__main__':main()
