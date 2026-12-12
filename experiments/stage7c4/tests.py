from .evidence import OUT,save,verify
from experiments.stage7b2.evaluate import guard
from contextlib import ExitStack
from unittest.mock import patch
import unittest,io,time,sys
import sqlite3
from pathlib import Path
from .evidence import ROOT

def isolated_db(real,database,*args,**kwargs):
    p=Path(database).resolve()
    if p.name!='tracking.db' or not p.parent.name.startswith('.tracking-tests-') or p.parent.parent!=(ROOT/'backend').resolve():raise AssertionError('Only existing owned disposable tracking test DB is allowed.')
    return real(database,*args,**kwargs)

def run(label,regression=False):
    names=['experiments.stage7c4.test_tools']
    if regression:names+=['experiments.stage7c1.test_benchmark.PrescriptionTests','experiments.stage7c2.test_readiness.AccountingTests','test_coaching_sandbox_preview','test_resistance_observations','test_training_review_policy']
    stream=io.StringIO();p=OUT/'tests'/(label+'.log');p.parent.mkdir(parents=True,exist_ok=True);start=time.perf_counter()
    class Tee:
        def write(self,v):stream.write(v);log.write(v);log.flush()
        def flush(self):log.flush()
    real_sqlite=sqlite3.connect
    with p.open('x',encoding='utf-8') as log,ExitStack() as s:
        guard(s);s.enter_context(patch('sqlite3.connect',side_effect=lambda db,*a,**kw:isolated_db(real_sqlite,db,*a,**kw)))
        s.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('No optimisation matrix during diagnostic verification')))
        result=unittest.TextTestRunner(stream=Tee(),verbosity=2).run(unittest.defaultTestLoader.loadTestsFromNames(names))
    save(OUT/'tests'/(label+'.json'),{'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),
         'seconds':time.perf_counter()-start,'suites':names,'output':stream.getvalue(),'paid_calls':0,'transport':'recorded only; SDK/network/solver blocked; DB limited to owned disposable tracking fixture'})
    print(stream.getvalue());verify();raise SystemExit(0 if result.wasSuccessful() else 1)

if __name__=='__main__':run(sys.argv[1],'--regression' in sys.argv)
