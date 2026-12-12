"""Predeclared serial, fresh-process offline comparisons; never a paid sender."""
from copy import deepcopy
from contextlib import ExitStack
from unittest.mock import patch
from functools import partial
import argparse,os,subprocess,sys,time,json
from .evidence import ROOT,OUT,read,save,sha,verify

def prepare():
    from experiments.stage7a.audit import historical
    from experiments.stage7b.engine import SECONDS,NODES
    rows=[]
    for r in historical():rows.append({'id':r['id'],'source':'retained_live_strategy' if r['origin']!='MANUAL_OFFLINE' else 'retained_authored_strategy',
        'input':r['input'],'schedule':r['schedule'],'wire':r['compiled']['original_response'],'retained':r['construction']})
    for r in read(ROOT/'docs/fixtures/stage7a/evidence/holdout-inputs.json')['cases']:
        rows.append({'id':r['id'],'source':'retained_stage7a_context_authored_strategy','input':r['input'],'wire':None,'schedule':None,
            'retained':read(ROOT/'docs/fixtures/stage7a/evidence/holdout-runs'/(r['id']+'.json')).get('result',{}).get('construction')})
    balanced=next(r['input'] for r in rows if r['id']=='Q01')
    novice=next(r['input'] for r in rows if r['id']=='Q08')
    def add(i,c,question):rows.append({'id':i,'source':'new_predeclared_authored_synthetic_holdout','input':c,'schedule':None,'wire':None,'retained':None,'question':question})
    c=deepcopy(novice);c['_stage7b_goal_context']='general_muscle_development';add('U01',c,'Legitimate novice direct-accessory omissions; no coverage reward.')
    c=deepcopy(balanced);c['profile']['experience']='advanced';c['_stage7b_goal_context']='balanced_physique';add('U02',c,'Experienced physique intent, unknown measured tolerance; no automatic volume increase.')
    c=deepcopy(balanced);c['exercise_preferences']={'avoid':['barbell_bench','dumbbell_floor_press','close_grip_push_up'],'prefer':[]};add('U03',c,'Excluded press variants; do not reintroduce through local metadata or coverage.')
    c=deepcopy(balanced);c['exercise_preferences']={'avoid':[],'prefer':['seated_leg_curl','incline_dumbbell_press']};add('U04',c,'Established meaningful variant preferences make seated curl validator-compatible; never invent this preference in other cases.')
    c=deepcopy(balanced);c['checkins']=[{'week_end':'2026-12-11','energy':'low','recovery':'poor','technique':'uncertain'}];add('U05',c,'Recovery-constrained omission, no coverage expansion from poor recovery.')
    c=deepcopy(balanced);c['profile']['specific_focus']='Side delts and rear delts';add('U06',c,'Conflicting regional/broad constraints: preserve targets and report trade-offs.')
    c=deepcopy(balanced);c['_stage7b_goal_context']='general_muscle_development';add('U07',c,'General goal should differ from experimental balanced-physique emphasis without claiming isolation is necessary.')
    c=deepcopy(balanced);c['profile']['available_days']=['Tuesday','Friday'];c['profile']['session_minutes']=25;c['profile']['weekly_minutes']=50;c['profile']['specific_focus']='Chest and back';add('U08',c,'Hard time with multiple priorities; no availability or volume waiver.')
    for r in rows:
        if r['id'].startswith('U'):r['input']['effective_from']='2026-12-12'
    manifest={'version':'stage7b-predeclared-1','cases':rows,'configurations':['A','B','C','D','E'],'seconds':SECONDS,'nodes':NODES,
        'resource_note':'Fresh controlled offline resource regime,6s per configuration; frozen engine source and historical12s results preserved. No historical live outcome relabelled.',
        'repeat_cases':['LOW_BALANCED-r1','LOW_REGIONAL-r1','U04'],'repeat_configurations':['A','D','E'],
        'repeats_per_selected_configuration':1,'paid_calls':0,'gate':'CLOSED',
        'source_sha256':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in (ROOT/'experiments/stage7b').glob('*.py')}}
    save(OUT/'manifest.json',manifest);print('Frozen',len(rows),'contexts,5configurations and9 extra controlled repeats before evaluation.')

def worker(identifier,config,repeat=False):
    verify();spec=read(OUT/'manifest.json')
    for n,h in spec['source_sha256'].items():assert sha((ROOT/n).read_bytes())==h,n
    row=next(r for r in spec['cases'] if r['id']==identifier)
    record={'id':identifier,'configuration':config,'repeat':repeat,'synthetic':True,'paid_calls':0,'accepted':False,'publication':None,'professional_assessment':None,'input':row['input'],'original_wire':row['wire'],'source':row['source']}
    def forbidden(*a,**k):raise AssertionError('Stage7B forbids SDK/network/DNS/DB access')
    started=time.perf_counter()
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo','sqlite3.connect'):g.enter_context(patch(n,side_effect=forbidden))
        g.enter_context(patch('dotenv.load_dotenv',return_value=False))
        try:
            from experiments.stage6e2.schedule import plan,compile_for_plan,construct_for_plan,frozen_contract
            from experiments.stage6e1.fixtures import authored
            from .engine import construct
            p=plan(row['input'],row['schedule'] or frozen_contract(row['input']))
            wire=row['wire'] or authored(p['domain'],'lower_first' if identifier=='Q04' else 'upper_first')
            comp=compile_for_plan(p,wire);record['compiled']=comp
            caps=[]
            if config in ('D','E'):
                for cfg in ('A','C'):
                    f=OUT/'runs'/(identifier+'-'+cfg+'.json')
                    if f.exists():
                        c=read(f).get('result',{}).get('construction',{})
                        if c.get('block') and c.get('independent_valid'):caps.append(sum(t['repeat'] for s in c['block']['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working'))
                retained=row.get('retained')
                if not caps and retained and retained.get('independent_valid') and retained.get('block'):
                    caps.append(sum(t['repeat'] for s in retained['block']['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working'))
                if not caps:
                    record.update(status='matched_baseline_unavailable',reason='No valid matched working-set reference; no arbitrary volume cap or coverage construction.')
            if record.get('status')!='matched_baseline_unavailable':
                record['set_cap']=min(caps) if caps else None
                result=construct_for_plan(p,comp,constructor=partial(construct,configuration=config,set_cap=record['set_cap']))
                record.update(status=result['status'],result=result)
        except Exception as e:record.update(status=getattr(e,'code','review_tool_error'),failure={'type':type(e).__name__,'message':str(e)})
    record['wall_seconds']=time.perf_counter()-started
    dest=OUT/('repeats' if repeat else 'runs')/(identifier+'-'+config+'.json');save(dest,record)
    print(identifier,config,'repeat' if repeat else 'first',record['status'],round(record['wall_seconds'],3),flush=True)

def run():
    verify();spec=read(OUT/'manifest.json');env={**os.environ,'PYTHONHASHSEED':'0','PYTHONDONTWRITEBYTECODE':'1'}
    jobs=[(r['id'],c,False) for r in spec['cases'] for c in spec['configurations']]
    jobs += [(i,c,True) for i in spec['repeat_cases'] for c in spec['repeat_configurations']]
    for i,c,repeat in jobs:
        cmd=[sys.executable,'-B','-m','experiments.stage7b.evaluate','worker','--id',i,'--config',c]+(['--repeat'] if repeat else [])
        proc=subprocess.run(cmd,cwd=ROOT,env=env,capture_output=True,text=True)
        with (OUT/'worker-console.log').open('a',encoding='utf-8') as f:f.write(proc.stdout+proc.stderr)
        print(proc.stdout.strip(),flush=True)
        if proc.returncode:raise RuntimeError('Worker failed; evidence retained, no automatic retry: '+i+' '+c)
        r=read(OUT/('repeats' if repeat else 'runs')/(i+'-'+c+'.json'))
        if r['status']=='review_tool_error':raise RuntimeError('Implementation error; stop to investigate '+i+' '+c)
    verify();print('All predeclared first outcomes and controlled repeats retained; no paid calls.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run','worker']);p.add_argument('--id');p.add_argument('--config');p.add_argument('--repeat',action='store_true');a=p.parse_args()
    prepare() if a.action=='prepare' else run() if a.action=='run' else worker(a.id,a.config,a.repeat)
