"""Small exact oracle / bounded search comparator, not a full-profile fallback."""
import math
import time


def search(model,objective,maximum_nodes=100000):
    start=time.perf_counter();best=None;best_score=math.inf;nodes=0;exhausted=False
    def visit(values):
        nonlocal nodes,best,best_score,exhausted
        if nodes>=maximum_nodes:exhausted=True;return
        nodes+=1;n=len(values)
        for row,(lo,hi) in zip(model.rows,model.bounds):
            known=sum(c*values[i] for i,c in row.items() if i<n)
            minimum=known+sum(c*(model.lower[i] if c>=0 else model.upper[i]) for i,c in row.items() if i>=n)
            maximum=known+sum(c*(model.upper[i] if c>=0 else model.lower[i]) for i,c in row.items() if i>=n)
            if maximum<lo or minimum>hi:return
        bound=sum(c*v for c,v in zip(objective,values))+sum(c*(model.lower[i] if c>=0 else model.upper[i]) for i,c in enumerate(objective) if i>=n)
        if bound>=best_score:return
        if n==len(model.names):best=list(values);best_score=bound;return
        for v in range(math.ceil(model.lower[n]),math.floor(model.upper[n])+1):
            visit(values+[v])
            if exhausted:return
    visit([])
    return {'status':'feasible_found' if best is not None else 'search_exhausted' if exhausted else 'infeasible_under_model',
        'values':best,'objective':best_score if best else None,'optimality_proven':not exhausted,'nodes':nodes,
        'runtime_seconds':time.perf_counter()-start,'scope':'Finite integer model only; tiny exact test oracle, not production planner.'}
