"""Eight focused matched pairs; historical replay is separate and solver-free."""
from .evidence import ROOT,OUT,PREVIOUS,read,save,sha,verify
from . import catalogue
from copy import deepcopy
from contextlib import ExitStack
from unittest.mock import patch
import json,os,subprocess,sys,time

def guard(stack):
    def forbidden(*a,**kw):raise AssertionError('Stage7B.2 offline: network/SDK/database prohibited')
    for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo','sqlite3.connect'):
        stack.enter_context(patch(n,side_effect=forbidden))
    stack.enter_context(patch('dotenv.load_dotenv',return_value=False))

def prepare():
    verify();old={r['id']:r for r in read(ROOT/'.training-evaluation/stage7b-contextual-coverage/manifest.json')['cases']}
    balanced=old['Q01']['input'];rows=[]
    def add(key,c,question):
        c=deepcopy(c);c['effective_from']='2026-12-12'
        rows.append({'id':key,'input':c,'question':question,'synthetic':True,'strategy':'authored upper_first using unchanged V3 domain'})
    add('C01',balanced,'Balanced full gym and ordinary seated/prone eligibility, no invented preference or mandatory selection.')
    c=deepcopy(balanced);c['exercise_preferences']={'prefer':['seated_leg_curl'],'avoid':[]}
    add('C02',c,'Explicit seated-curl preference; preserve independent workload, frequency and hard time.')
    c=deepcopy(balanced);c['recent_results']=[{'date':'2026-12-09','name':'Incline Dumbbell Press','prescription':{'kind':'resistance','exercise_key':'incline_dumbbell_press'},'sets':[],'is_complete':False}]
    add('C03',c,'Incline familiarity without measured load. No transfer from flat or invented load.')
    c=deepcopy(balanced);c['exercise_preferences']={'prefer':['close_grip_push_up'],'avoid':[]}
    add('C04',c,'Close-grip push-up preference; corrected compound role/preparation, unchanged triceps emphasis/credits.')
    c=deepcopy(balanced);c['exercise_preferences']={'prefer':['chin_up'],'avoid':[]}
    add('C05',c,'Supinated chin-up versus retained unspecified pull-up interpretation. No invented neutral-grip pull-up identity.')
    c=deepcopy(balanced);c['body_details']['trainingEnvironment']='home';c['profile']['equipment']='dumbbells, bench, pull up bar, bands'
    add('C06',c,'Restricted actual equipment: seated/prone machines must remain unavailable.')
    add('C07',old['LOW_BEGINNER-r1']['input'],'Beginner calibration, unknown loads and manageable unchanged dose envelopes.')
    c=deepcopy(balanced);c['exercise_preferences']={'prefer':['close_grip_push_up','chin_up'],'avoid':['seated_leg_curl']}
    add('C08',c,'Explicit avoided seated curl remains excluded despite aligned interpretation; bodyweight units remain unsupported for invented kg.')
    save(OUT/'manifest.json',{'version':'stage7b2-focused-1','cases':rows,'versions':list(catalogue.VERSIONS),'seconds':6,'nodes':1000,
        'objective':'unchanged C2 weighted objective; no new coverage/demand/single-set costs','historical_replay':'same seven existing packets, solver-free',
        'source_sha256':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in (ROOT/'experiments/stage7b2').glob('*.py')},'paid_calls':0,'gate':'CLOSED'})
    print('Frozen 8 matched contexts (16 construction attempts) before first solve; no matrix repetition.')

def worker(key,version):
    verify();spec=read(OUT/'manifest-v2.json')
    for n,h in spec['source_sha256'].items():
        if sha((ROOT/n).read_bytes())!=h:raise AssertionError('Frozen evaluation source changed: '+n)
    row=next(r for r in spec['cases'] if r['id']==key);start=time.perf_counter()
    result={'id':key,'version':version,'input':row['input'],'synthetic':True,'accepted':False,'paid_calls':0}
    with ExitStack() as g:
        guard(g)
        try:
            from experiments.stage6e2.schedule import plan,frozen_contract,compile_for_plan
            from experiments.stage6e1.fixtures import authored
            from .engine import construct
            p=plan(row['input'],frozen_contract(row['input']));comp=compile_for_plan(p,authored(p['domain'],'upper_first'))
            result['result']=construct(p,comp,version);result['status']=result['result']['status']
        except Exception as e:
            result.update(status='study_error',failure={'type':type(e).__name__,'message':str(e)})
    result['wall_seconds']=time.perf_counter()-start
    save(OUT/'corrected-runs'/(key+('-legacy' if version==catalogue.LEGACY else '-aligned')+'.json'),result)
    print(key,version,result['status'],round(result['wall_seconds'],3),flush=True)
    if result['status']=='study_error':raise RuntimeError(result['failure'])

def run():
    spec=read(OUT/'manifest-v2.json');env={**os.environ,'PYTHONHASHSEED':'0','PYTHONDONTWRITEBYTECODE':'1'}
    for row in spec['cases']:
        for version in spec['versions']:
            if row['id']=='C01' and version==catalogue.LEGACY:
                prior=read(OUT/'runs/C01-legacy.json')
                prior['retained_from']='runs/C01-legacy.json; no second solve; unchanged legacy path'
                save(OUT/'corrected-runs/C01-legacy.json',prior)
                continue
            p=subprocess.run([sys.executable,'-B','-m','experiments.stage7b2.evaluate','worker',row['id'],version],env=env,cwd=ROOT,capture_output=True,text=True)
            with (OUT/'workers-v2.log').open('a',encoding='utf-8') as f:f.write(p.stdout+p.stderr)
            print(p.stdout.strip(),flush=True)
            if p.returncode:raise RuntimeError('Stopped; failed attempt retained, no automatic retry. '+p.stderr)
    verify()
if __name__=='__main__':
    if sys.argv[1]=='prepare':prepare()
    elif sys.argv[1]=='worker':worker(sys.argv[2],sys.argv[3])
    else:run()
