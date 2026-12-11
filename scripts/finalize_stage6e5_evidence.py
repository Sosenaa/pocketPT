"""Supplement evidence with verified control comparison and all actual test logs."""
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
import json,sys
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend'),str(ROOT/'scripts')]
from export_stage6e5 import OUT, read, save, text, render
from stage6e5_operator import OUT as OP, history_check, verify, sha
from export_stage6e4 import semantic,metrics
from experiments.stage6e2.schedule import plan

def main():
    m=verify();history_check(read(OP/'preflight.json'))
    assert not (OUT/'test-results.json').exists()
    for f in OP.iterdir():
        if f.is_file():
            target=OUT/('operator-'+f.name)
            if target.exists():
                if target.read_bytes()!=f.read_bytes():
                    # Keep the early snapshot. Tests had been running concurrently
                    # with the first export; retain the completed log separately.
                    completed=OUT/('operator-completed-'+f.name)
                    assert not completed.exists();completed.write_bytes(f.read_bytes())
            else:target.write_bytes(f.read_bytes())
    tests={'current_historical_accounting_suite':{'run':27,'passed':26,'failed':1,'seconds':15.902,
              'failure':'test_historical_journal_unchanged expects whole private canonical journal to retain pre-new-run hash; unchanged test fails after approved append.',
              'retained_log':'operator-completed-accounting-regression.log'},
           'evidence_checker_first':{'tests_started':False,'error':'unittest run method shadowed by dictionary','source':'operator-first-evidence-checker.py.txt','log':'operator-evidence-verification.log'},
           'evidence_checker_second':{'run':12,'passed':11,'errors':1,'seconds':5.148,'error':'Wrong exported approval path prefix','source':'operator-second-evidence-checker.py.txt','log':'operator-evidence-verification-final.log'},
           'evidence_checker_confirmed':{'run':12,'passed':12,'seconds':5.074,'result':'OK','log':'operator-evidence-verification-confirmed.log'},
           'previous_stage6e4_not_rerun':{'backend':{'passed':368,'seconds':108.891},'prototypes':{'passed':245,'seconds':193.002}},
           'frozen_test_or_validator_modified':False}
    save('test-results.json',tests)
    c=read(OUT/'BALANCED-r1-result.json');b=read(OUT/'matched-authored-baselines.json')['BALANCED__upper_first']
    p=plan(m.data['requests'][0]['athlete'],m.data['requests'][0]['schedule'])
    def forbidden(*a,**k):raise AssertionError('Read-only control comparison; no SDK/network/DB/solve')
    with ExitStack() as g:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect','experiments.stage6c2.engine.optimise'):g.enter_context(patch(target,side_effect=forbidden))
        a=c['scheduled_compilation']['compiled'];z=b['compiled_strategy']
        same_model=semantic(p['domain'].context,p['domain'].construction_entries,a['normalized_strategy_v2'])==semantic(p['domain'].context,p['domain'].construction_entries,z['normalized_strategy_v2'])
    assert same_model and a['normalized_strategy_v2']==z['normalized_strategy_v2'] and c['construction']['raw']!=b['construction']['raw']
    save('balanced-identical-model-control.json',{'same_normalized_strategy':True,'same_named_model':True,'same_raw_prescription':False,
         'live':metrics(c['construction']),'retained_authored_upper_first':metrics(b['construction']),
         'interpretation':'Different feasible incumbents despite identical strategies/mathematical model. Finite solver/process effects confound attribution; no AI improvement inferred. No new solve.'})
    attempts={}
    for row in m.data['requests']:
        s=row['slot'];r=read(OUT/(s+'-result.json'))
        attempts[s]=[{k:a.get(k) for k in ('kind','raw_status','message','gap','node_limit')} for a in r['construction']['attempts']]
        n=next(k for k,v in read(OUT/'neutral-mapping.json').items() if v==s)
        text('neutral/'+n+'.md',render(r['construction'],'Programme '+n,
            r['scheduled_compilation']['compiled']['authoritative_facts']['availability'],'Synthetic programme for independent assessment'))
    save('solver-performance.json',{'attempts':attempts,'proved_global_optimality':False,'note':'Time-limited feasible incumbents independently validated under unchanged policy; gap is mathematical, not a quality score.'})
    print('Finalised current test results, preserved failed checker sources/logs, neutral readable programmes and identical-model control proof. No new solve/call.')

if __name__=='__main__':main()
