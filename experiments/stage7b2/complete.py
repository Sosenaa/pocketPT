"""Restore the existing v2 reference cap; no new objective or context search."""
from .evidence import ROOT,OUT,read,save,sha,verify
from .evaluate import guard
from . import catalogue
from contextlib import ExitStack
from copy import deepcopy
import os,sys,subprocess
def total(c):return sum(t['repeat'] for s in c.get('raw',{}).get('workouts',{}).values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working') if c.get('raw') else None
def prepare():
    verify();m=read(OUT/'manifest-v2.json');references={}
    for row in m['cases']:
        old=read(OUT/'corrected-runs'/(row['id']+'-legacy.json'));c=old['result']
        references[row['id']]={'cap':total(c) if c.get('independent_valid') else None,'source':'corrected-runs/'+row['id']+'-legacy.json',
            'sha256':sha((OUT/'corrected-runs'/(row['id']+'-legacy.json')).read_bytes()),'same_input_verified':old['input']==row['input'],
            'historical_exact_input_references':[]}
    # All exact matching historical before references would also enter the minimum.
    # These authored inputs have no exact historical match; dates are not erased.
    from .evidence import PREVIOUS
    historical=read(PREVIOUS/'manifest.json')['cases']
    assert all(not any(catalogue.fingerprint(row['input'])==catalogue.fingerprint(h['input']) for h in historical) for row in m['cases'])
    m.update(version='stage7b2-focused-3-preserved-v2-reference',references=references,
        correction='Previous local comparison omitted the existing v2 volume-reference constraint. Retain uncapped results. Cap aligned candidates at the matched independently valid legacy before result; no new weights or targets.',
        source_sha256={p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in (ROOT/'experiments/stage7b2').glob('*.py')})
    save(OUT/'manifest-v3.json',m);print('Same eight contexts; unchanged v2 cap restored. Only four over-cap aligned candidates need another solve.')
def worker(key):
    verify();m=read(OUT/'manifest-v3.json');row=next(r for r in m['cases'] if r['id']==key);reference=m['references'][key]
    for n,h in m['source_sha256'].items():assert sha((ROOT/n).read_bytes())==h,n
    assert sha((OUT/reference['source']).read_bytes())==reference['sha256']
    before=read(OUT/reference['source']);prior=read(OUT/'corrected-runs'/(key+'-aligned.json'));c=prior['result'];cap=reference['cap']
    with ExitStack() as g:
        guard(g)
        from experiments.stage6e2.schedule import plan,frozen_contract
        from .engine import assess,construct
        p=plan(row['input'],frozen_contract(row['input']))
        assert before['input']==prior['input']==row['input'] and before['result']['compiled']==c['compiled']
        save(OUT/'final-runs'/(key+'-legacy.json'),{**before,'retained_from':reference['source'],'solver_called_this_stage':False})
        if cap is None:
            # No programme exists on either side; preserve the finite conflict,
            # do not invent a reference, construct another candidate or claim a pass.
            assert not c.get('raw')
            final={**prior,'volume_reference':'unavailable; no valid before programme','retained_from':'corrected-runs/'+key+'-aligned.json','solver_called_this_stage':False}
        elif total(c)<=cap:
            judged=assess(c['raw'],p['domain'].context,c['strategy'],c['purposes'],catalogue.ALIGNED,c['catalogue_contract'],c['roadmap'],cap=cap)
            assert judged['status']=='awaiting_qualitative_review' and judged['block']==c['block']
            final={**prior,'result':{**c,**judged,'volume_reference_cap':cap},'retained_from':'corrected-runs/'+key+'-aligned.json','solver_called_this_stage':False}
        else:
            replacement=construct(p,c['compiled'],catalogue.ALIGNED,cap=cap)
            final={**prior,'status':replacement['status'],'result':replacement,'retained_from':None,'solver_called_this_stage':True}
        final['volume_reference']=reference;save(OUT/'final-runs'/(key+'-aligned.json'),final)
        print(key,final['status'],'new solve',final['solver_called_this_stage'],'cap',cap,'sets',total(final['result']),flush=True)
    verify()
def run():
    env={**os.environ,'PYTHONHASHSEED':'0','PYTHONDONTWRITEBYTECODE':'1'}
    for row in read(OUT/'manifest-v3.json')['cases']:
        p=subprocess.run([sys.executable,'-B','-m','experiments.stage7b2.complete','worker',row['id']],cwd=ROOT,env=env,capture_output=True,text=True)
        with (OUT/'workers-v3.log').open('a',encoding='utf-8') as f:f.write(p.stdout+p.stderr)
        print(p.stdout.strip(),flush=True)
        if p.returncode:raise RuntimeError('Stop and retain failed attempt: '+p.stderr)
if __name__=='__main__':
    if sys.argv[1]=='prepare':prepare()
    elif sys.argv[1]=='worker':worker(sys.argv[2])
    else:run()
