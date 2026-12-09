"""Offline adversarial policy verification; failed checks remain in the report.

No simulation can establish physiological effectiveness or qualified-coach approval.
"""
import argparse
from contextlib import ExitStack
from datetime import datetime,timezone
import io
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))


class RecordedResult(unittest.TextTestResult):
    def __init__(self,*args,**kwargs):super().__init__(*args,**kwargs);self.checks=[]
    def addSuccess(self,test):
        super().addSuccess(test);self.checks.append({'test':test.id(),'status':'pass'})
    def addFailure(self,test,err):
        super().addFailure(test,err);self.checks.append({'test':test.id(),'status':'fail','error':str(err[1])})
    def addError(self,test,err):
        super().addError(test,err);self.checks.append({'test':test.id(),'status':'error','error':str(err[1])})
    def addSubTest(self,test,subtest,err):
        super().addSubTest(test,subtest,err)
        if err:self.checks.append({'test':subtest.id(),'status':'fail','error':str(err[1])})


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    stream=io.StringIO()
    with ExitStack() as guards:
        for target in ('socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','openai.OpenAI.__init__'):
            guards.enter_context(patch(target,side_effect=AssertionError('External I/O and paid providers forbidden in policy verification')))
        suite=unittest.defaultTestLoader.loadTestsFromName('test_coaching_quality_review')
        result=unittest.TextTestRunner(stream=stream,verbosity=1,resultclass=RecordedResult).run(suite)
    data={'scope':'Independent adversarial software-policy checks using synthetic input, not live AI or professional/physiological validation',
        'utc_recorded_at':datetime.now(timezone.utc).isoformat(),
        'checkout_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'working_tree_may_include_uncommitted_repairs':True,
        'source_sha256_lf':{str(path.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(path.read_text(encoding='utf-8').encode('utf-8')).hexdigest()
            for path in sorted((ROOT/'backend/coaching').rglob('*.py'))},
        'tests_run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),
        'checks':result.checks,'passed':result.wasSuccessful(),'paid_calls':0,
        'guards':['network sockets denied','SQLite connections denied','OpenAI constructor denied'],
        'clinical_or_coach_validation':'not performed','production_activation':'not authorised'}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print(stream.getvalue())
    print(json.dumps({'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'passed':result.wasSuccessful()}))
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__=='__main__':main()
