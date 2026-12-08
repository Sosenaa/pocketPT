"""Run isolated Slice D tests and prove core/specialists unchanged since C."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'))


def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT).decode('utf-8').replace('\r\n','\n')


def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    from test_rowing_extension import RowingExtensionTests
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(RowingExtensionTests)
    cases=list(suite)
    result=unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful():raise SystemExit('Extension failed; no proof is saved.')
    protected=[]
    for name in git('ls-tree','-r','--name-only','0849162','--','backend/coaching').splitlines():
        reference=git('show',f'0849162:{name}')
        current=(ROOT/name).read_text(encoding='utf-8')
        if current!=reference:raise SystemExit('Existing core/specialist changed: '+name)
        protected.append({'file':name,'sha256_lf':hashlib.sha256(current.encode('utf-8')).hexdigest(),'unchanged':True})
    data={'scope':'TEST ONLY deterministic rowing fixture; not validated rowing methodology or physical-outcome evidence',
        'base_slice_c_commit':'0849162','tests_run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),
        'skips':len(result.skipped),'test_names':[case.id() for case in cases],
        'executed_flow':next(case.evidence for case in cases if hasattr(case,'evidence')),
        'core_and_existing_specialist_files':protected,'production_registered':False,'paid_calls':0,
        'extensions':['new test-only module','explicit injected registry config','new acceptance tests/proof runner',
                      'disposable preview registration option'],
        'presentation':'Existing kind=other legacy projection reuses web/native Seconds and Metres inputs; no renderer changes',
        'limitations':['Mock provider and deterministic review; no live AI or professional rowing claim',
                       'Future-phase revision is demonstrated; current workload stays unchanged',
                       'Native device interaction is not exercised by this backend acceptance test']}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'tests':result.testsRun,'protected_files_unchanged':len(protected),'paid_calls':0}))


if __name__=='__main__':main()
