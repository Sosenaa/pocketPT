"""Version2 reference repair: include every valid retained BEFORE total; no tuning."""
from functools import partial
from contextlib import ExitStack
from unittest.mock import patch
from copy import deepcopy
import os,subprocess,sys,json,unittest,time
from .evidence import ROOT,OUT,read,save,sha,verify
VERSION='stage7b-cap-reference-2'
DEST=OUT/'cap-reference-correction'
def total(c):
    if not c or not c.get('independent_valid') or not c.get('block'):return None
    return sum(t['repeat'] for s in c['block']['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working')
def reference(case):
    refs=[]
    for cfg in ('A','C'):
        r=read(OUT/'runs'/(case['id']+'-'+cfg+'.json'));n=total(r.get('result',{}).get('construction'))
        if n:refs.append({'source':'fresh_'+cfg,'sets':n})
    n=total(case.get('retained'))
    if n:refs.append({'source':'exact_original_retained_before','sets':n})
    return {'version':VERSION,'references':refs,'cap':min(x['sets'] for x in refs) if refs else None}
def prepare():
    verify();jobs=[]
    for case in read(OUT/'manifest.json')['cases']:
        ref=reference(case)
        for cfg in 'DE':
            old=read(OUT/'runs'/(case['id']+'-'+cfg+'.json'))
            if ref['cap'] and old.get('set_cap') and ref['cap']<old['set_cap']:
                jobs.append({'id':case['id'],'configuration':cfg,'input':case['input'],'reference':ref,'initial_cap':old['set_cap'],
                    'compiled':old['compiled'],'source_input_unchanged':True,'objective_weights_unchanged':True})
    save(DEST/'manifest.json',{'version':VERSION,'predeclared_before_corrected_runs':True,'jobs':jobs,'seconds':6,'nodes':1000,
        'source_sha256':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in (ROOT/'experiments/stage7b').glob('*.py')},
        'reason':'Initial cap reference omitted retained BEFORE when fresh references existed. Repair conservatively includes it, never increasing targets, changing weights or replacing first outcomes.','paid_calls':0})
    print('Predeclared',len(jobs),'separate cap-reference corrections; initial225+9 outcomes immutable.')
def worker(identifier,configuration):
    from experiments.stage6e2.schedule import plan,construct_for_plan
    from .engine import construct
    from export_stage6e5 import render
    verify();spec=read(DEST/'manifest.json')
    for n,h in spec['source_sha256'].items():assert sha((ROOT/n).read_bytes())==h,n
    job=next(x for x in spec['jobs'] if (x['id'],x['configuration'])==(identifier,configuration))
    def forbidden(*a,**k):raise AssertionError('Offline cap repair forbids transport/DB')
    start=time.perf_counter()
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo','sqlite3.connect'):g.enter_context(patch(n,side_effect=forbidden))
        g.enter_context(patch('dotenv.load_dotenv',return_value=False))
        p=plan(job['input'],job['compiled']['schedule'])
        result=construct_for_plan(p,job['compiled'],constructor=partial(construct,configuration=configuration,set_cap=job['reference']['cap']))
    record={**job,'version':VERSION,'synthetic':True,'paid_calls':0,'accepted':False,'publication':None,'professional_assessment':None,
        'status':result['status'],'result':result,'wall_seconds':time.perf_counter()-start,'first_outcome_replaced':False}
    save(DEST/'runs'/(identifier+'-'+configuration+'.json'),record)
    c=result.get('construction',{})
    if c.get('block'):
        assert total(c)<=job['reference']['cap']
        text=render(c,identifier+' '+configuration+' SEPARATE cap-reference correction',job['compiled']['compiled']['authoritative_facts']['availability'],'Bounded repair only; initial outcomes retained, no qualified approval')
        p=DEST/'programmes'/(identifier+'-'+configuration+'.md');p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8',newline='\n')
    # Neutral repair comparisons remain separate from the first-study packet set.
    old=read(OUT/'runs'/(identifier+'-'+configuration+'.json'))
    folder=DEST/'neutral'/(identifier+'-'+configuration)
    save(folder/'athlete.json',{'synthetic':True,'input':job['input'],'constraints':job['compiled']['compiled']['authoritative_facts']})
    for label,r in (('X',old),('Y',record)):
        c=r.get('result',{}).get('construction',{});save(folder/(label+'.json'),{'status':r['status'],'prescription':c.get('block'),'raw':c.get('raw'),'independent_valid':c.get('independent_valid'),'accepted':False})
    save(folder/'qualified-review-blank.json',{'reviewer':None,'credentials':None,'findings':[],'preferred_variant':None,'acceptance':None,'professional_assessment_complete':False})
    print(identifier,configuration,record['status'],'cap',job['reference']['cap'],flush=True)
def run():
    spec=read(DEST/'manifest.json');env={**os.environ,'PYTHONHASHSEED':'0','PYTHONDONTWRITEBYTECODE':'1'}
    for j in spec['jobs']:
        r=subprocess.run([sys.executable,'-B','-m','experiments.stage7b.cap_correction','worker',j['id'],j['configuration']],cwd=ROOT,env=env,capture_output=True,text=True)
        with (DEST/'console.log').open('a',encoding='utf-8') as f:f.write(r.stdout+r.stderr)
        print(r.stdout.strip(),flush=True)
        if r.returncode:raise RuntimeError('Separate correction failed; no automatic retry: '+r.stderr)
    results=[read(p) for p in sorted((DEST/'runs').glob('*.json'))]
    save(DEST/'summary.json',{'version':VERSION,'outcomes':[{'id':r['id'],'configuration':r['configuration'],'status':r['status'],'cap':r['reference']['cap'],'actual_sets':total(r['result'].get('construction'))} for r in results],
        'paid_calls':0,'accepted':0,'initial_outcomes_replaced':False,'gate':'CLOSED'})
    verify()

class CapReferenceTests(unittest.TestCase):
    def test_reference_never_exceeds_any_valid_before(self):
        for case in read(OUT/'manifest.json')['cases']:
            ref=reference(case)
            for r in ref['references']:self.assertLessEqual(ref['cap'],r['sets'])
    def test_three_known_reference_conflicts_are_repaired_conservatively(self):
        cases={r['id']:r for r in read(OUT/'manifest.json')['cases']}
        for i,n in (('MANUAL_REGIONAL',57),('Q06',55),('Q13',65)):self.assertEqual(reference(cases[i])['cap'],n)
    def test_original_records_unchanged_since_predeclared_correction(self):
        for j in read(DEST/'manifest.json')['jobs']:
            old=read(OUT/'runs'/(j['id']+'-'+j['configuration']+'.json'))
            self.assertEqual(old['set_cap'],j['initial_cap']);self.assertEqual(old['compiled'],j['compiled'])
    def test_each_corrected_proposal_is_valid_capped_and_unaccepted(self):
        spec=read(DEST/'manifest.json');self.assertEqual(len(spec['jobs']),6)
        for j in spec['jobs']:
            r=read(DEST/'runs'/(j['id']+'-'+j['configuration']+'.json'))
            c=r['result'].get('construction',{});self.assertFalse(r['accepted']);self.assertEqual(r['paid_calls'],0)
            if c.get('block'):
                self.assertLessEqual(total(c),j['reference']['cap']);self.assertTrue(c['independent_valid'])
                self.assertEqual(r['result']['independent_revalidation']['status'],'awaiting_qualitative_review')

if __name__=='__main__':
    action=sys.argv[1]
    if action=='prepare':prepare()
    elif action=='worker':worker(sys.argv[2],sys.argv[3])
    elif action=='run':run()
