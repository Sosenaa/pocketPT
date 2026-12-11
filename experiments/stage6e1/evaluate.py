"""Serial isolated offline evaluations; complete authored inputs/results retained."""
from copy import deepcopy
from contextlib import ExitStack
import argparse,hashlib,json,os,subprocess,sys,time
from pathlib import Path
from unittest.mock import patch
from .domain import ROOT,Domain,verify_baseline
from .fixtures import contexts,authored,provider
from .compiler import compile_strategy
from .pipeline import run
from .provider import request_options
from experiments.stage6d.contracts import fingerprint
from experiments.stage6d.field_effects import representation
from experiments.stage6c2.engine import build

def write(path,value):path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n',encoding='utf-8',newline='\n')
def sources():return {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(__file__).parent.glob('*.py'))}

def scenario(name):
    inputs=contexts();base_name=name.split('__')[0];ctx=deepcopy(inputs[base_name]);variant=name.split('__')[1] if '__' in name else 'lower_first'
    if variant=='saved_preferences':ctx['exercise_preferences']={'prefer':['leg_press'],'avoid':['barbell_bench']}
    d=Domain(ctx);response=authored(d,'upper_first' if variant=='upper_first' else 'regional' if variant=='regional' else 'lower_first')
    if variant=='rank':response['exercise_preferences']=[{'option_id':'squat:leg_press','rank':3},{'option_id':'squat:hack_squat','rank':-3}]
    if variant=='family':response['preferred_families']=['hinge']
    if variant=='rationale':response['weekly_rationale']='Different unverified prose in an otherwise identical authored synthetic response.'
    if variant=='saved_preferences':response['exercise_preferences']=[{'option_id':'squat:leg_press','rank':3}];response['preference_rationale']='Respect the explicitly saved synthetic leg-press preference and excluded bench variant.'
    if variant=='special':response['sessions']['Monday']={'special_option_id':next(iter(d.special['Monday'])),'rationale':'Existing synthetic exact-variant evidence supports this offered calibration choice.'}
    return ctx,d,response

CASES=['BALANCED','LOWER','REGIONAL','BEGINNER','BALANCED__upper_first','BALANCED__rank','BALANCED__family','BALANCED__rationale','REGIONAL__regional','BALANCED__saved_preferences','HARD_TIME','EXACT_SPECIAL__special','RECOVERY']

def worker(name,dest):
    def forbidden(*a,**k):raise AssertionError('Offline evaluation: provider/network/database access forbidden')
    with ExitStack() as guard:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guard.enter_context(patch(target,side_effect=forbidden))
        guard.enter_context(patch('dotenv.load_dotenv',return_value=False))
        before=sources();started=time.perf_counter();ctx,d,response=scenario(name)
        write(dest/'input.json',ctx);write(dest/'domain.json',d.snapshot());write(dest/'authored-response.json',response);options,sizes=request_options(d);write(dest/'prepared-request.json',options);write(dest/'request-measurements.json',sizes)
        compiled=compile_strategy(d,response);write(dest/'compiled.json',compiled)
        m,choices,obj,info=build(d.context,d.construction_entries,compiled['normalized_strategy_v2'],preparation='sequenced',options='standard');rep=representation(m,obj)
        write(dest/'model-representation.json',rep);write(dest/'model-info.json',info)
        result=run(ctx,provider(response),synthetic=True);write(dest/'result.json',result)
        memory=None
        try:
            import psutil
            mem=psutil.Process().memory_info();memory={'rss_end_bytes':mem.rss,'peak_working_set_bytes':getattr(mem,'peak_wset',None),'method':'psutil process working-set sample; Windows peak working set when available; includes imports/model construction'}
        except ImportError:pass
        assert sources()==before;verify_baseline()
        summary={'case':name,'synthetic':True,'source_sha256':before,'input_sha256':fingerprint(ctx),'response_sha256':fingerprint(response),'status':result['status'],'independent_valid':result.get('independent_revalidation',{}).get('independent_valid'),'quality_issues':result.get('independent_revalidation',{}).get('quality',{}).get('issues'),'wall_seconds':time.perf_counter()-started,'memory':memory,'actual_minutes':result.get('independent_revalidation',{}).get('actual_minutes'),'purposes':result.get('independent_revalidation',{}).get('purposes'),'paid_calls':0,'accepted':False,'publication':None}
        write(dest/'summary.json',summary);print(json.dumps(summary,default=str))

def compare(a,b):
    modelkeys=('names','lower','upper','rows','bounds');same_constraints=all(a[k]==b[k] for k in modelkeys)
    return {'constraints_identical':same_constraints,'objective_identical':a['objective']==b['objective'],'changed_objective_coefficients':sum(x!=y for x,y in zip(a['objective'],b['objective'])) if len(a['objective'])==len(b['objective']) else None,'exact_model_identical':a==b}

def main():
    p=argparse.ArgumentParser();p.add_argument('--worker',choices=CASES);p.add_argument('--out',type=Path,required=True);args=p.parse_args()
    if args.worker:worker(args.worker,args.out);return
    args.out.mkdir(parents=True,exist_ok=False);write(args.out/'source-proof.json',sources());summaries=[]
    for name in CASES:
        path=args.out/name;path.mkdir();start=time.perf_counter()
        try:
            proc=subprocess.run([sys.executable,'-B','-m','experiments.stage6e1.evaluate','--worker',name,'--out',str(path.resolve())],cwd=ROOT,capture_output=True,text=True,timeout=100)
            (path/'stdout.txt').write_text(proc.stdout,encoding='utf-8');(path/'stderr.txt').write_text(proc.stderr,encoding='utf-8')
            if proc.returncode:summary={'case':name,'status':'worker_failed','exit_code':proc.returncode,'wall_seconds':time.perf_counter()-start,'paid_calls':0};write(path/'summary.json',summary)
            else:summary=json.loads((path/'summary.json').read_text())
        except subprocess.TimeoutExpired as e:
            summary={'case':name,'status':'worker_timeout','wall_seconds':time.perf_counter()-start,'paid_calls':0};write(path/'summary.json',summary)
            (path/'stderr.txt').write_text(str(e),encoding='utf-8')
        summaries.append(summary);print(name,summary['status'],flush=True)
    effects=[]
    for first,second in [('BALANCED','BALANCED__upper_first'),('BALANCED','BALANCED__rank'),('BALANCED','BALANCED__family'),('BALANCED','BALANCED__rationale'),('REGIONAL','REGIONAL__regional'),('BALANCED','BALANCED__saved_preferences')]:
        if not all((args.out/n/'model-representation.json').exists() for n in (first,second)):continue
        read=lambda n,f:json.loads((args.out/n/f).read_text())
        ar=read(first,'result.json');br=read(second,'result.json');ac=ar.get('construction',{});bc=br.get('construction',{})
        effects.append({'baseline':first,'variant':second,'same_athlete_input':read(first,'input.json')==read(second,'input.json'),**compare(read(first,'model-representation.json'),read(second,'model-representation.json')),'constructed_raw_identical':ac.get('raw')==bc.get('raw') if ac.get('raw') and bc.get('raw') else None,'baseline_status':ar['status'],'variant_status':br['status'],'workload_budget_identical':read(first,'domain.json')['facts']['workload_budget']==read(second,'domain.json')['facts']['workload_budget'],'time_limits_identical':read(first,'domain.json')['times']==read(second,'domain.json')['times'],'interpretation':'Numerical construction effect is not proof of improved coaching or physiology. Saved-preference variant explicitly changes synthetic athlete context.'})
    write(args.out/'summary.json',{'method':'Fresh serial subprocess per authored synthetic response, original C2 config and full revalidation; no provider requests. Model arrays compared directly.','runs':summaries,'matched_effects':effects,'paid_calls':0,'accepted':False,'gate':'CLOSED'})

if __name__=='__main__':main()
