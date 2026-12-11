"""Matched model semantics, avoiding cross-process unordered-row confounding."""
import sys,json,math
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e1.evaluate import scenario,write,worker
from experiments.stage6e1.compiler import compile_strategy
from experiments.stage6c2.engine import build
from experiments.stage6d.contracts import fingerprint,canonical
OUT=ROOT/'.training-evaluation/stage6e1-controlled-effects-final';OUT.mkdir(exist_ok=False)
def forbidden(*a,**k):raise AssertionError('Offline comparison: no provider/network/database')
def semantic(ctx,d,response):
    compiled=compile_strategy(d,response);m,c,obj,info=build(d.context,d.construction_entries,compiled['normalized_strategy_v2'],preparation='sequenced',options='standard')
    finite=lambda x:str(x) if isinstance(x,float) and not math.isfinite(x) else x
    names=[canonical(v) for v in m.names]
    return {'variables':{name:[finite(m.lower[i]),finite(m.upper[i])] for i,name in enumerate(names)},'rows':sorted(canonical({'coefficients':{names[int(i)]:v for i,v in row.items()},'bounds':[finite(v) for v in bounds]}) for row,bounds in zip(m.rows,m.bounds)),'objective':dict(zip(names,obj))}
with ExitStack() as g:
    for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):g.enter_context(patch(target,side_effect=forbidden))
    models={};strategies={}
    for name in ('BALANCED','BALANCED__upper_first','BALANCED__rank','BALANCED__family','BALANCED__rationale','REGIONAL','REGIONAL__regional','BALANCED__saved_preferences'):
        ctx,d,response=scenario(name);models[name]=semantic(ctx,d,response);strategies[name]=compile_strategy(d,response)['normalized_strategy_v2']
    comparisons=[]
    for a,b in [('BALANCED','BALANCED__upper_first'),('BALANCED','BALANCED__rank'),('BALANCED','BALANCED__family'),('BALANCED','BALANCED__rationale'),('REGIONAL','REGIONAL__regional'),('BALANCED','BALANCED__saved_preferences')]:
        x,y=models[a],models[b];comparisons.append({'baseline':a,'variant':b,'constraints_semantically_identical':x['variables']==y['variables'] and x['rows']==y['rows'],'objective_semantically_identical':x['objective']==y['objective'],'compiled_v2_identical':strategies[a]==strategies[b],'baseline_model_sha256':fingerprint(x),'variant_model_sha256':fingerprint(y)})
    assert comparisons[3]['compiled_v2_identical'] and comparisons[3]['constraints_semantically_identical'] and comparisons[3]['objective_semantically_identical']
    assert all(not(x['constraints_semantically_identical'] and x['objective_semantically_identical']) for i,x in enumerate(comparisons) if i!=3)
    write(OUT/'semantic-models.json',models);write(OUT/'comparisons.json',{'method':'Same process, complete coefficient/bound/objective comparison using variable names and sorted rows; removes irrelevant variable/row ordering. Original raw positional comparisons are retained but not treated as causal evidence.','pairs':comparisons,'paid_calls':0})
    # A separately labelled fixed-hash-seed replicate, not replacement of prior runs.
    for name in ('BALANCED','BALANCED__rank','BALANCED__rationale'):
        worker(name,OUT/name)
    read=lambda name:json.loads((OUT/name/'result.json').read_text())['construction']
    a,b,c=map(read,('BALANCED','BALANCED__rank','BALANCED__rationale'))
    write(OUT/'constructed-comparison.json',{'python_hash_seed':__import__('os').environ.get('PYTHONHASHSEED'),'same_input':True,'rank_raw_identical':a.get('raw')==b.get('raw'),'rationale_raw_identical':a.get('raw')==c.get('raw'),'statuses':[v['status'] for v in (a,b,c)],'no_claim_of_coaching_superiority':True,'caveat':'Bounded solver timing may still produce different incumbents even for identical models. Rationale prose has no compiler/model effect.'})
print('Matched semantics verified; complete controlled prescriptions retained.')
