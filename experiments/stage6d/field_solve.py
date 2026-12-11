"""Matched actual prescriptions: one strategy field changed, identical athlete."""
import argparse
from contextlib import ExitStack
from copy import deepcopy
import json
from pathlib import Path
import sys
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from experiments.stage6c2.strategy import default,validate
from .cases import cases
from .provider import wire
from .fixtures import strategy_provider,critique_provider,APPROVE
from .pipeline import Sandbox
from .contracts import fingerprint


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=False)
    ctx=deepcopy(next(r['context'] for r in cases() if r['case']=='BALANCED'));constraints=default_registry().resolve('hypertrophy').constraints(Request('hypertrophy',ctx));pool=candidates(constraints);original=default(constraints,pool)
    base={k:deepcopy(v) for k,v in original.items() if k not in ('focus','authority')}
    variants=[('baseline',{}),('exercise_rankings',{'exercise_rankings':{pool[0]['key']:3}}),('preferred_families',{'preferred_families':[pool[0]['pattern']]}),('session_purposes',{'session_purposes':{d:[('upper','lower')[i%2]] for i,d in enumerate(ctx['profile']['available_days'])}})]
    rows=[]
    with ExitStack() as guards:
        for t in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guards.enter_context(patch(t,side_effect=AssertionError('Offline matched comparison only')))
        for name,change in variants:
            s=validate({**deepcopy(base),**change},constraints,pool);r=Sandbox(strategy_provider(wire(s)),critique_provider(APPROVE)).run(ctx,synthetic=True)
            (a.output/(name+'.json')).write_text(json.dumps({'input':ctx,'change':change,'result':r},indent=2)+'\n',encoding='utf-8',newline='\n')
            raw=r.get('candidate',{}).get('raw');rows.append({'field':name,'input_sha256':fingerprint(ctx),'change':change,'status':r['status'],'raw_prescription_sha256':fingerprint(raw) if raw else None,'source_file':name+'.json'})
            print(name,r['status'],flush=True)
    (a.output/'summary.json').write_text(json.dumps({'synthetic':True,'paid_calls':0,'method':'Same saved athlete; one accepted strategy field changed. Different raw prescriptions alone do not establish superior coaching quality. Model-objective comparisons establish causal pathway; search can also vary incumbents.','runs':rows},indent=2)+'\n',encoding='utf-8',newline='\n')


if __name__=='__main__':main()
