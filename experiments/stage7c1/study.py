"""Four fresh A controls; authored B order controls; exact-initial C examples."""
from .evidence import ROOT,OUT,read,save,sha,verify
from .authority import Authority
from .prescription import from_control
from .independent import assess
from .protocol import MockAdapter,revise_once
from experiments.stage7b2.engine import construct
from coaching.adapters.provider import MockProvider
from experiments.stage7b2.evaluate import guard
from contextlib import ExitStack
from copy import deepcopy
import sys,os,subprocess

def control(key):
    verify();row=next(r for r in read(OUT/'cohort.json')['profiles'] if r['id']==key)
    a=Authority(row['input'],row['schedule'],row['reference']);record={'profile':key,'architecture':'A','historical':False,
        'authority':a.data,'authority_fingerprint':a.token,'accepted':False,'paid_calls':0}
    with ExitStack() as g:
        guard(g)
        c=construct(a.p,row['compiled_A'],a.data['catalogue_version'],cap=a.data['reference']['cap']);record['construction']=c
        if c.get('raw'):
            wire=from_control(a,c['raw'],c['purposes']);record['normalised_prescription']=wire;record['benchmark_assessment']=assess(a,wire)
        else:record['benchmark_assessment']={'status':'no_fresh_A_prescription','reason':c['status'],'not_proof_of_impossibility':True}
    save(OUT/'A'/(key+'.json'),record);print(key,c['status'],record['benchmark_assessment']['status'],flush=True)

def controls():
    # New source snapshot before these four comparison controls, no weight tuning.
    save(OUT/'construction-source.json',{'sha256':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in (ROOT/'experiments/stage7c1').glob('*.py')},'maximum_new_A_controls':4})
    env={**os.environ,'PYTHONHASHSEED':'0','PYTHONDONTWRITEBYTECODE':'1'}
    for row in read(OUT/'cohort.json')['profiles']:
        p=subprocess.run([sys.executable,'-B','-m','experiments.stage7c1.study','control',row['id']],cwd=ROOT,env=env,capture_output=True,text=True)
        with (OUT/'A-workers.log').open('a',encoding='utf-8') as f:f.write(p.stdout+p.stderr)
        print(p.stdout.strip(),flush=True)
        if p.returncode:raise RuntimeError('Implementation failure; do not retry: '+p.stderr)

def mocks():
    with ExitStack() as g:
        guard(g)
        from unittest.mock import patch
        g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('B/C must never solve or replace AI choices.')))
        for row in read(OUT/'cohort.json')['profiles']:
            a=Authority(row['input'],row['schedule'],row['reference']);control=read(OUT/'A'/(row['id']+'.json'))
            c=control['construction']
            if not c.get('raw'):
                save(OUT/'B-final'/(row['id']+'.json'),{'status':'authored_fixture_unavailable','not_proof_AI_cannot_prescribe':True});continue
            good=from_control(a,c['raw'],c['purposes'],alternate_order=True)
            adapter=MockAdapter(MockProvider(lambda t:deepcopy(good)));initial=adapter.generate(a)
            save(OUT/'B-final'/(row['id']+'.json'),{'provenance':'Authored transport fixture derived from fresh A with alternate order; NOT independent live AI coaching.',
                'initial':initial,'adapter_records':adapter.records})
            no_revision=revise_once(a,initial,MockAdapter(MockProvider(lambda t:(_ for _ in ()).throw(AssertionError('Unnecessary revision')))),row['id']+'-valid')
            save(OUT/'C-final'/(row['id']+'-valid.json'),no_revision)
            # Explicit rejected B initial, supplied identically to C; no new initial.
            bad=deepcopy(good);day=next(iter(bad['sessions']));bad['sessions'][day]['exercises']=[]
            bad_adapter=MockAdapter(MockProvider(lambda t:deepcopy(bad)));bad_initial=bad_adapter.generate(a)
            save(OUT/'B-final'/(row['id']+'-rejected.json'),{'provenance':'Authored mandatory-day rejection fixture, not a live/model outcome.','initial':bad_initial,'adapter_records':bad_adapter.records})
            revision_adapter=MockAdapter(MockProvider(lambda t:deepcopy(good)))
            corrected=revise_once(a,bad_initial,revision_adapter,row['id']+'-corrected')
            save(OUT/'C-final'/(row['id']+'-corrected.json'),{**corrected,'adapter_records':revision_adapter.records})
            other=deepcopy(good);other['sessions'][day]['exercises'].append(deepcopy(other['sessions'][day]['exercises'][0]))
            other_initial=MockAdapter(MockProvider(lambda t:deepcopy(other))).generate(a)
            save(OUT/'B-final'/(row['id']+'-failed-initial.json'),{'provenance':'SEPARATE authored duplicate-accounting initial for failed-revision testing; C receives this exact B response.','initial':other_initial})
            failed_adapter=MockAdapter(MockProvider(lambda t:deepcopy(other)))
            failed=revise_once(a,other_initial,failed_adapter,row['id']+'-failed')
            save(OUT/'C-final'/(row['id']+'-failed.json'),{**failed,'adapter_records':failed_adapter.records})
            print(row['id'],'B',initial['assessment']['status'],'C',corrected['status'],'failed',failed['status'],flush=True)
    verify()
if __name__=='__main__':
    if sys.argv[1]=='control':control(sys.argv[2])
    elif sys.argv[1]=='controls':controls()
    else:mocks()
