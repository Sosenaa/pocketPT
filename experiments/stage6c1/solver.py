"""Experimental solver adapters; no production dependency or automatic fallback."""
import math
from pathlib import Path
import sys
import time
from types import SimpleNamespace

CP_TARGET=Path(__file__).resolve().parents[2]/'.training-evaluation/stage6c1-cpsat'


def solve(model,objective,seconds,nodes,*,engine='highs',hint=None,preferred=None):
    started=time.perf_counter()
    if engine=='highs':
        result=model.solve(objective,seconds,nodes)
        result.telemetry={'solver':'SciPy/HiGHS','time_to_first_feasible_exact':None,
            'time_to_first_feasible_upper':time.perf_counter()-started if model.exact_incumbent(result) is not None else None,
            'time_to_preferred_quality_exact':None,'callback_available':False,
            'hint_used':False,'hint_limitation':'Public scipy.optimize.milp has no x0 or incumbent callback.',
            'objective':float(result.fun) if getattr(result,'fun',None) is not None else None,
            'bound':float(result.mip_dual_bound) if getattr(result,'mip_dual_bound',None) is not None else None,
            'trajectory':[]}
        return result
    if engine!='cpsat':raise ValueError('Explicit experimental solver selection required.')
    if not CP_TARGET.is_dir():raise RuntimeError('CP-SAT comparator not installed in its isolated development target; no fallback.')
    if str(CP_TARGET) not in sys.path:sys.path.insert(0,str(CP_TARGET))
    from ortools.sat.python import cp_model
    def integer(v):
        if not math.isfinite(v) or abs(v-round(v))>1e-7:raise ValueError('CP-SAT requires explicitly integral model coefficients/bounds.')
        return int(round(v))
    cp=cp_model.CpModel();variables=[cp.NewIntVar(integer(lo),integer(hi),str(n)) for n,lo,hi in zip(model.names,model.lower,model.upper)]
    for coeff,(lo,hi) in zip(model.rows,model.bounds):
        expression=sum(integer(v)*variables[i] for i,v in coeff.items())
        if math.isfinite(lo):cp.Add(expression>=integer(lo))
        if math.isfinite(hi):cp.Add(expression<=integer(hi))
    scale=10000;cost=[integer(v*scale) for v in objective];cp.Minimize(sum(c*v for c,v in zip(cost,variables)))
    if hint is not None:
        for v,n in zip(variables,hint):cp.AddHint(v,int(n))
    class Observer(cp_model.CpSolverSolutionCallback):
        def __init__(self):super().__init__();self.rows=[];self.first=None;self.preferred=None
        def on_solution_callback(self):
            values=[self.Value(v) for v in variables];elapsed=self.WallTime()
            if self.first is None:self.first=elapsed
            good=bool(preferred(values)) if preferred else None
            if good and self.preferred is None:self.preferred=elapsed
            self.rows.append({'seconds':elapsed,'objective':self.ObjectiveValue()/scale,'bound':self.BestObjectiveBound()/scale,
                'structural_preferred':good,'values':values})
    observer=Observer();s=cp_model.CpSolver();s.parameters.num_search_workers=1;s.parameters.random_seed=0;s.parameters.max_time_in_seconds=seconds
    status=s.Solve(cp,observer);name=s.StatusName(status);feasible=status in (cp_model.FEASIBLE,cp_model.OPTIMAL)
    values=[s.Value(v) for v in variables] if feasible else None
    obj=s.ObjectiveValue()/scale if feasible else None;bound=s.BestObjectiveBound()/scale
    return SimpleNamespace(status=0 if status==cp_model.OPTIMAL else 2 if status==cp_model.INFEASIBLE else 1,
        x=values,message=name,mip_gap=abs(obj-bound)/max(1,abs(obj)) if obj is not None else None,mip_node_count=s.NumBranches(),
        telemetry={'solver':'OR-Tools CP-SAT 9.15.6755 (isolated target)','raw_status':name,
            'time_to_first_feasible_exact':observer.first,'time_to_first_feasible_upper':observer.first,
            'time_to_preferred_quality_exact':observer.preferred,'preferred_meaning':'Solver-side structural gate, not independent/professional validation.',
            'callback_available':True,'hint_used':hint is not None,'objective':obj,'bound':bound,
            'branches_not_milp_nodes':s.NumBranches(),'conflicts':s.NumConflicts(),'budget_note':'Time budget only; CP branches/conflicts are not HiGHS nodes.',
            'trajectory':observer.rows,'elapsed_including_adapter':time.perf_counter()-started})
