"""Focused frozen subset, three candidates maximum, explicit duplicate/failure records."""
from copy import deepcopy
from functools import partial
from contextlib import ExitStack
from unittest.mock import patch
import os,sys,subprocess,time,json
from .evidence import ROOT,OUT,OLD,read,save,sha,verify
from .demand import observe

def total(c):
    if not c or not c.get('block') or not c.get('independent_valid'):return None
    return sum(t['repeat'] for s in c['block']['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working')
def choose_reference(row):
    refs=[]
    for label,c in [('original_retained',row.get('retained'))]+[(cfg,read(OLD/'runs'/(row['id']+'-'+cfg+'.json')).get('result',{}).get('construction')) for cfg in ('A','C')]:
        n=total(c)
        if n:refs.append({'source':label,'sets':n,'construction':c})
    # Prescription-reference priority is fixed, not cherry-picked for low demand.
    return {'cap':min(x['sets'] for x in refs) if refs else None,'reference_source':refs[0]['source'] if refs else None,
        'construction':refs[0]['construction'] if refs else None,'counts':[{'source':x['source'],'sets':x['sets']} for x in refs]}

def prepare():
    verify();old={r['id']:r for r in read(OLD/'manifest.json')['cases']}
    ids=['LOW_BALANCED-r1','LOW_LOWER-r1','LOW_REGIONAL-r1','Q06','LOW_BEGINNER-r1','Q13','Q12','Q09','Q10','MANUAL_REGIONAL','U04','Q16','Q15']
    trade=read(OLD/'review/coverage-and-fatigue-tradeoffs.json')
    worst=sorted(trade,key=lambda v:(-(v['deadlift_sets_after']-v['deadlift_sets_before']),-(v['higher_lumbar_sets_after']-v['higher_lumbar_sets_before']),v['id']))[0]['id']
    if worst not in ids:ids.append(worst)
    rows=[]
    for key in ids:
        row=old[key];a=read(OLD/'runs'/(key+'-A.json'))
        rows.append({'id':key,'input':row['input'],'schedule':row['schedule'],'wire':a.get('compiled',{}).get('compiled',{}).get('original_response') or row['wire'],
            'reference':choose_reference(row),'synthetic':True,'origin':'predeclared existing evidence subset'})
    def add(key,c,question):
        c['effective_from']='2026-12-12';rows.append({'id':key,'input':c,'schedule':None,'wire':None,'reference':{'cap':None,'construction':None,'counts':[],'reference_source':None},'synthetic':True,'origin':'new unseen authored context','question':question})
    c=deepcopy(old['Q01']['input']);c['exercise_preferences']={'prefer':['deadlift'],'avoid':[]}
    c['checkins']=[{'week_end':'2026-12-11','recovery':'good','technique':'confident','energy':'normal','difficulty':'manageable'}]
    c['recent_results']=[{'exercise_id':8901+i,'date':d,'name':'Conventional Deadlift','is_complete':True,
        'prescription':{'kind':'resistance','exercise_key':'deadlift','optional':False,'targets':[{'repeat':3,'reps_min':6,'reps_max':10,'set_type':'working'}]},
        'sets':[{'weight':80,'reps':8,'rpe':8,'completed':True} for _ in range(3)]} for i,d in enumerate(('2026-12-06','2026-12-09'))]
    add('N1',c,'Known exact-variant synthetic observations and preference: demanding exercise is not banned or automatically increased; no real tolerance/effectiveness evidence.')
    c=deepcopy(old['Q01']['input']);c['profile'].update(available_days=['Monday','Wednesday','Saturday'],session_minutes=50,weekly_minutes=150,specific_focus='Rear delts')
    c['body_details']['trainingEnvironment']='home';c['profile']['equipment']='dumbbells, bench, pull up bar, bands'
    add('N2',c,'Regional intent with actual home facilities and uneven week spacing; preserve clarification/conflict if requirements cannot fit.')
    c=deepcopy(old['Q01']['input']);c['profile'].update(experience='advanced',specific_focus='Arms',session_minutes=50,weekly_minutes=200)
    c['exercise_preferences']={'prefer':['machine_row','lying_leg_curl'],'avoid':['barbell_row']}
    add('N3',c,'Experienced arm development with recorded setup choices and no measured working loads; no universal direct-dose quota.')
    save(OUT/'manifest.json',{'version':'stage7b1-focused-1','cases':rows,'candidate_types':['K','R','T'],
        'seconds':6,'nodes':1000,'coverage_missing_cost':600,'reference_union_excess_cost':600,
        'worst_regression_selection':worst,'selection_rule':'Predeclared domain coverage plus largest deadlift rise, lumbar tie break and ID; not an optimisation weight sweep.',
        'repeat_jobs':[{'id':i,'kind':k} for i in ('LOW_BALANCED-r1','N1') for k in ('K','T')],
        'neutral_priority_ids':list(dict.fromkeys(['LOW_BALANCED-r1',worst,'LOW_REGIONAL-r1','Q06','LOW_BEGINNER-r1','Q13','N1'])),
        'source_sha256':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in (ROOT/'experiments/stage7b1').glob('*.py')},
        'paid_calls':0,'gate':'CLOSED','unseen_inputs_frozen_before_construction':True})
    print('Frozen',len(rows),'contexts x3 candidate types and4 selected repeats. No solve or AI call.')

def worker(identifier,kind,repeat=False):
    verify();manifest=read(OUT/'manifest.json')
    for n,h in manifest['source_sha256'].items():assert sha((ROOT/n).read_bytes())==h,n
    row=next(x for x in manifest['cases'] if x['id']==identifier);r={'id':identifier,'kind':kind,'repeat':repeat,'input':row['input'],'synthetic':True,'accepted':False,'publication':None,'professional_assessment':None,'paid_calls':0}
    def forbidden(*a,**k):raise AssertionError('Focused study forbids SDK/network/DNS/DB')
    start=time.perf_counter()
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo','sqlite3.connect'):g.enter_context(patch(n,side_effect=forbidden))
        g.enter_context(patch('dotenv.load_dotenv',return_value=False))
        try:
            from experiments.stage6e2.schedule import plan,frozen_contract,compile_for_plan,construct_for_plan
            from experiments.stage6e1.fixtures import authored
            from .engine import construct
            p=plan(row['input'],row['schedule'] or frozen_contract(row['input']));wire=row['wire'] or authored(p['domain'],'upper_first')
            comp=compile_for_plan(p,wire);r['compiled']=comp;reference=row['reference']['construction'];cap=row['reference']['cap'];equivalent=None
            if kind!='K':
                first=read(OUT/'runs'/(identifier+'-K.json'));k=first.get('result',{}).get('construction',{})
                if reference is None and total(k):reference=k
                if total(k):cap=min(x for x in (cap,total(k)) if x is not None)
                if kind!='K':equivalent=k
                if kind=='T':
                    other=read(OUT/'runs'/(identifier+'-R.json')).get('result',{}).get('construction',{})
                    if other.get('named_model'):equivalent=other
            if kind!='K' and (cap is None or reference is None):r.update(status='valid_reference_unavailable',reason='No valid same-input reference; no invented demand allowance or volume cap.')
            else:
                demand_reference=observe(reference['block'],p['domain'].context) if reference else None
                r.update(cap=cap,reference_source=row['reference']['reference_source'] or ('fresh_K' if reference else None),demand_reference=demand_reference)
                result=construct_for_plan(p,comp,constructor=partial(construct,kind=kind,cap=cap,reference=demand_reference,equivalent=equivalent))
                r.update(status=result['status'],result=result)
        except Exception as e:r.update(status=getattr(e,'code','study_error'),failure={'type':type(e).__name__,'message':str(e)})
    r['wall_seconds']=time.perf_counter()-start
    try:
        import ctypes
        from ctypes import wintypes
        class Memory(ctypes.Structure):_fields_=[('cb',wintypes.DWORD),('PageFaultCount',wintypes.DWORD)]+[(n,ctypes.c_size_t) for n in ('PeakWorkingSetSize','WorkingSetSize','QuotaPeakPagedPoolUsage','QuotaPagedPoolUsage','QuotaPeakNonPagedPoolUsage','QuotaNonPagedPoolUsage','PagefileUsage','PeakPagefileUsage')]
        m=Memory();m.cb=ctypes.sizeof(m)
        ctypes.windll.kernel32.GetCurrentProcess.restype=wintypes.HANDLE
        query=ctypes.windll.psapi.GetProcessMemoryInfo;query.argtypes=[wintypes.HANDLE,ctypes.POINTER(Memory),wintypes.DWORD];query.restype=wintypes.BOOL
        if query(ctypes.windll.kernel32.GetCurrentProcess(),ctypes.byref(m),m.cb):r['process_peak_working_set_bytes']=m.PeakWorkingSetSize
        else:r['process_peak_working_set_bytes']=None
    except (AttributeError,OSError):r['process_peak_working_set_bytes']=None
    save(OUT/('repeats' if repeat else 'runs')/(identifier+'-'+kind+'.json'),r)
    print(identifier,kind,'repeat' if repeat else 'first',r['status'],round(r['wall_seconds'],3),flush=True)

def run():
    spec=read(OUT/'manifest.json');env={**os.environ,'PYTHONHASHSEED':'0','PYTHONDONTWRITEBYTECODE':'1'}
    jobs=[(r['id'],k,False) for r in spec['cases'] for k in spec['candidate_types']]+[(r['id'],r['kind'],True) for r in spec['repeat_jobs']]
    for i,k,repeat in jobs:
        proc=subprocess.run([sys.executable,'-B','-m','experiments.stage7b1.evaluate','worker',i,k]+(['--repeat'] if repeat else []),cwd=ROOT,env=env,capture_output=True,text=True)
        with (OUT/'workers.log').open('a',encoding='utf-8') as f:f.write(proc.stdout+proc.stderr)
        print(proc.stdout.strip(),flush=True)
        if proc.returncode:raise RuntimeError('Worker failed; no automatic retry: '+i+k+proc.stderr)
        r=read(OUT/('repeats' if repeat else 'runs')/(i+'-'+k+'.json'))
        if r['status']=='study_error':raise RuntimeError('Stop and investigate implementation: '+i+k)
    verify();print('Focused first outcomes and repeats retained; no paid requests.')

if __name__=='__main__':
    action=sys.argv[1]
    if action=='prepare':prepare()
    elif action=='worker':worker(sys.argv[2],sys.argv[3],'--repeat' in sys.argv)
    else:run()
