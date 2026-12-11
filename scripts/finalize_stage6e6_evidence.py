"""Finish the retained evidence set after read-only checks complete."""
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from stage6e6_operator import OUT as OP,PREP,read,history_check,verify_medium,sha
from experiments.stage6e2.manifest import Manifest
from export_stage6e6 import OUT,save

def main():
    m=Manifest(read(OUT/'manifest.json'));verify_medium(m);history_check(read(OP/'preflight.json'))
    assert not (OUT/'verification-results.json').exists()
    results={}
    for folder,name,expected in [(PREP,'prototype-regressions.log',265),(PREP,'backend-regressions-transport-guard.log',368),
                                 (OP,'post-run-ledger-accounting-regressions.log',47),(OP,'evidence-verification.log',12)]:
        t=(folder/name).read_text(encoding='utf-8-sig');r=re.search(r'Ran (\d+) tests in ([\d.]+)s',t)
        assert r and int(r[1])==expected and re.search(r'^OK\s*$',t,re.M) and not re.search(r'^FAILED',t,re.M)
        results[name]={'tests':int(r[1]),'seconds':float(r[2]),'result':'OK','sha256':sha((folder/name).read_bytes())}
    for f in OP.iterdir():
        if f.is_file():
            target=OUT/('operator-'+f.name)
            if target.exists():assert target.read_bytes()==f.read_bytes(),f.name
            else:target.write_bytes(f.read_bytes())
    save('verification-results.json',{'successful':results,
        'retained_failed_historical_accounting':{'passed':26,'run':27,'reason':'Obsolete whole-journal hash expectation; original source/log retained'},
        'retained_backend_wrapper_failures':[{'run':368,'passed':364,'failed':4,'seconds':123.756,'cleanup':'Windows CWD directory cleanup also failed'},
                                             {'run':368,'passed':364,'failed':4,'seconds':124.669,'cleanup':'CWD restored; constructor guard still over-restrictive'}],
        'application_or_live_ledger_code_changed':False,'only_original_method_changed':'AccountingTests.test_historical_journal_unchanged',
        'new_adversarial_history_tests':20,'gate':'CLOSED'})
    print(json.dumps(results,indent=2))

if __name__=='__main__':main()
