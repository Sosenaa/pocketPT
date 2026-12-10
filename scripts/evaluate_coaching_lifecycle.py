"""Estimate by default. Live execution requires NEW explicit owner approval/cap.

Only synthetic retained contexts, gpt-4o-mini and isolated proposal artifacts.
Never opens the application database or publishes programmes.
"""
import argparse
import hashlib
from copy import deepcopy
from datetime import datetime,timezone
import json
from pathlib import Path
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'))
sys.path.insert(0,str(ROOT))
from coaching.adapters.bootstrap import default_registry
from coaching.adapters.provider import MockProvider,MiniProvider
from coaching.adapters.evaluation import EvaluationTransport
from coaching.contracts import Owner,CoachingError
from coaching.planning import PlanningService
from evaluation_budget import EvaluationBudget


class EvaluationEvents:
    def __init__(self,path,*,abort_critical=False):self.path=path;self.events=[];self.abort_critical=abort_critical
    def __call__(self,name,payload):
        self.events.append({'stage':name,**payload})
        self.path.parent.mkdir(parents=True,exist_ok=True)
        self.path.write_text(json.dumps(self.events,indent=2)+'\n',encoding='utf-8')
        if self.abort_critical and name in ('block_contract_failed','block_validation_failed'):
            raise CoachingError('critical_evaluation_failure','Stop paid evaluation after a deterministic contract/constraint failure; evidence retained.')


def claim_approval(directory,reference,cap,selected):
    directory.mkdir(parents=True,exist_ok=True)
    path=directory/(hashlib.sha256(reference.encode()).hexdigest()+'.json')
    with path.open('x',encoding='utf-8') as file:
        json.dump({'approval_reference':reference,'model':'gpt-4o-mini','cap_usd':cap,
            'case_ids':[c['case'] for c in selected],
            'evaluation_ids':[c.get('evaluation_id',c['case']) for c in selected],
            'state':'claimed_once_no_automatic_paid_replay'},file)


def evaluation_metrics(outcome,events,records):
    first_review=next((e for e in events if e['stage']=='independent_review' and e.get('attempt')==1),None)
    first_valid=any(e['stage']=='block_validation_passed' and e.get('attempt')==1 for e in events)
    attempts=max((e.get('attempt',0) for e in events),default=0)
    return {'status':outcome['status'],'task_attempts':len(records),
        'first_pass_validated':(bool(first_valid and first_review and first_review['review']['decision']=='approve')
            if outcome['status']=='proposal' else False if records else None),
        'repair_count':max(0,attempts-1),'final_deterministic_validation_passed':True if outcome['status'] in ('proposal','adaptation_proposal') else None,
        'qualified_coach_assessment':'pending','real_world_validation':'pending',
        'categorical_review':{key:'pending independent source/programme assessment' for key in
            ('safety','personalisation','exercise_selection','dose','fatigue','feasibility','roadmap','clarity')},
        'usage':records}


class ArtifactRepository:
    def __init__(self,directory,current=None):self.directory=directory;self.directory.mkdir(parents=True,exist_ok=True);self.result=None;self.active=current
    def current(self,owner):return deepcopy(self.active)
    def record_review(self,owner,roadmap_id,decision,context,expected_revision):return self.finish(owner,1,decision)
    def claim(self,owner,key,digest,module_id,context):
        self.directory.joinpath('request.json').write_text(json.dumps({'synthetic':True,'input_hash':digest,'module':module_id,'context':context},indent=2),encoding='utf-8')
        return {'existing':False,'id':1}
    def save_roadmap(self,owner,request_id,goal,roadmap,context):
        self.directory.joinpath('validated-roadmap.json').write_text(json.dumps(roadmap,indent=2),encoding='utf-8');return 1
    def finish(self,owner,request_id,result):
        self.result=result;self.directory.joinpath('outcome.json').write_text(json.dumps(result,indent=2),encoding='utf-8');return result
    def fail(self,owner,request_id,code):
        self.directory.joinpath('failure.json').write_text(json.dumps({'code':code,'synthetic':True}),encoding='utf-8')


def cases(limit,selected=None):
    data=json.loads((ROOT/'docs/fixtures/stage5-live-profile-manifest.json').read_text(encoding='utf-8'))
    identifiers=selected or data['pilot_case_ids']
    if len(identifiers)!=len(set(identifiers)):raise ValueError('Duplicate paid profile requests are not allowed.')
    chosen=data['profiles'] if identifiers==['ALL'] else [c for key in identifiers for c in data['profiles'] if c['case']==key]
    if len(chosen)!=len(identifiers) and identifiers!=['ALL']:raise ValueError('Unknown or duplicate profile selection.')
    return chosen[:limit]


def repeat_cases(selected,repeats):
    if type(repeats) is not int or not 1<=repeats<=3:raise ValueError('Choose one to three explicit replicates.')
    return [{**deepcopy(case),'replicate':i,'evaluation_id':f'{case["case"]}-r{i:02d}',
        'input_sha256':hashlib.sha256(json.dumps(case['input'],sort_keys=True).encode()).hexdigest()}
        for case in selected for i in range(1,repeats+1)]


def estimate(limit,selected=None,repeats=1,review_generated=False,artifact_root=None):
    if artifact_root is None:
        artifact_root=ROOT/'.training-evaluation'/('cost-estimate-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f'))
    from coaching_fixture_data import prescription_fixture
    from test_coaching_roadmap import roadmap_fixture
    result=[]
    for case in repeat_cases(cases(limit,selected),repeats):
        tasks=[]
        def fixture(task):
            tasks.append(task)
            if task.name=='coaching_roadmap_v1':return roadmap_fixture(2)
            if task.name=='hypertrophy_prescription_v1':return prescription_fixture(task.payload)
            return {'decision':'approve','assessment':'Offline estimate fixture; not live quality evidence.','issues':[]}
        # An artifact-only repository, inside ignored evaluation output.
        repository=ArtifactRepository((artifact_root or ROOT/'.training-evaluation'/'cost-estimate')/case['evaluation_id'],case.get('current'))
        ctx=deepcopy(case['input']);ctx['_lifecycle_enabled']=True
        events=EvaluationEvents(repository.directory/'events.json')
        service=PlanningService(default_registry(),repository,observer=events)
        failure=None
        try:
            if case['operation']=='review':service.review(Owner(1),ctx,'no logs' if case['case']=='HOLD_NO_ACTUALS' else 'good recovery',MockProvider(fixture))
            else:service.propose(Owner(1),'estimate-request-0001','hypertrophy',{'objective':'build_muscle'},ctx,MockProvider(fixture))
            if review_generated and repository.result['status']=='proposal':
                from scripts.coaching_review_scenarios import review_generated_programme
                review_generated_programme(case,repository.result,repository.directory/'coaching-reviews',ArtifactRepository)
        except Exception as error:failure={'type':type(error).__name__,'message':str(error)}
        ceilings=[];expected=[]
        for task in tasks:
            options={'model':'gpt-4o-mini','max_output_tokens':task.max_output_tokens,
                'text':{'format':{'type':'json_schema','name':task.name,'strict':True,'schema':task.schema}},
                'instructions':task.instructions,'input':json.dumps(task.payload,ensure_ascii=False)}
            serialized=len(json.dumps(options,ensure_ascii=False).encode())
            ceilings.append(((serialized+4096)*.15+task.max_output_tokens*.60)/1_000_000)
            expected.append((serialized/4*.15+task.max_output_tokens*.60)/1_000_000)
        # One roadmap, up to three detailed drafts and independent critiques.
        ceiling=ceilings[0]+3*sum(ceilings[1:]) if ceilings else 0
        result.append({'case':case['case'],'evaluation_id':case['evaluation_id'],'replicate':case['replicate'],
            'input_sha256':case['input_sha256'],'first_pass_upper_output_rough_input_usd':round(sum(expected),6),
            'conservative_reserved_first_pass_usd':round(sum(ceilings),6),'bounded_repair_ceiling_usd':round(ceiling,6),
            'offline_outcome':repository.result['status'] if repository.result else 'failed','offline_failure':failure,'fixture_tasks':len(tasks),
            'offline_action':repository.result.get('action') if repository.result else None,
            'stages':[{'name':t.name,'max_output_tokens':t.max_output_tokens} for t in tasks]})
    original_pilot=repeats==1 and {r['case'] for r in result}=={'H02','H06','H08','H12'}
    return {'model':'gpt-4o-mini','rates_usd_per_million':{'input':.15,'cached_input':.075,'output':.60},
        'pricing_source':'https://developers.openai.com/api/docs/pricing','verified_on':'2026-12-09',
        'method':'Rough input estimate assumes 4 UTF-8 bytes/token; reservation uses UTF-8 bytes + protocol allowance. Uncached rates, maximum outputs. Not a billing quote.',
        'cases':result,'worst_bounded_repair_usd':round(sum(r['bounded_repair_ceiling_usd'] for r in result),6),
        'proposed_process_cap_usd':.25 if original_pilot else None,
        'cap_scope':'Pilot H02/H06/H08/H12 only; additional cases need separate approval.' if original_pilot else 'Different/repeated scope: agree a NEW numeric cap before any live execution.',
        'repeats':repeats,'generated_programme_reviews':review_generated,
        'artifact_root':str((artifact_root or ROOT/'.training-evaluation'/'cost-estimate').resolve()),
        'paid_calls':0,'approval':'NOT GRANTED; estimate only'}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--live',action='store_true')
    p.add_argument('--approval-id');p.add_argument('--max-cost-usd',type=float);p.add_argument('--max-cases',type=int,default=4)
    p.add_argument('--cases',nargs='+');p.add_argument('--repeats',type=int,default=1)
    p.add_argument('--review-generated',action='store_true',help='Apply labelled synthetic review scenarios to each actual generated block; no additional AI tasks.')
    p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    if not 1<=args.max_cases<=17:p.error('Use a bounded 1–17-case evaluation.')
    if not args.live:
        stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f')
        data=estimate(args.max_cases,args.cases,args.repeats,args.review_generated,
            args.output.parent/(args.output.stem+'-details-'+stamp));args.output.parent.mkdir(parents=True,exist_ok=True)
        body=json.dumps(data,indent=2)+'\n'
        args.output.parent.joinpath(args.output.stem+'-attempt-'+stamp+'.json').write_text(body,encoding='utf-8')
        args.output.write_text(body,encoding='utf-8');print(json.dumps(data))
        if any(c['offline_failure'] for c in data['cases']):raise SystemExit(1)
        return
    if not args.approval_id or not args.max_cost_usd:p.error('Live requires a new owner approval reference AND explicit process spending cap.')
    budget=EvaluationBudget(args.max_cost_usd)
    selected=repeat_cases(cases(args.max_cases,args.cases),args.repeats)
    # Repository-local ledger prevents replay simply by choosing another output
    # folder. An operator must obtain a NEW approval after a failed/used attempt.
    claim_approval(ROOT/'.training-evaluation'/'approvals',args.approval_id,args.max_cost_usd,selected)
    # Deliberately after all opt-in checks; never instantiated in default mode.
    from dotenv import load_dotenv
    from openai import OpenAI
    root=args.output/('live-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f'));root.mkdir(parents=True,exist_ok=False)
    try:
        load_dotenv(ROOT/'.env')  # Same root configuration as the existing app.
        load_dotenv(ROOT/'backend/.env')  # Optional fallback; never overrides root/process values.
        client=OpenAI(max_retries=0,timeout=110)
    except Exception as error:
        root.joinpath('summary.json').write_text(json.dumps({'synthetic':True,'approval_id':args.approval_id,
            'model':'gpt-4o-mini','outcomes':[],'budget':budget.summary(),
            'startup_failure':{'stage':'provider_initialisation','error_type':type(error).__name__},
            'professional_or_physical_validation':False},indent=2)+'\n',encoding='utf-8')
        raise
    outcomes=[]
    for ordinal,case in enumerate(selected,1):
        directory=root/case['evaluation_id'];repo=ArtifactRepository(directory,case.get('current'))
        provider=MiniProvider(EvaluationTransport(client,budget,directory/'attempts.json'),deadline=time.monotonic()+110,maximum_calls=7)
        ctx=deepcopy(case['input']);ctx['_lifecycle_enabled']=True
        try:
            events=EvaluationEvents(directory/'events.json',abort_critical=True)
            service=PlanningService(default_registry(),repo,observer=events)
            outcome=(service.review(Owner(ordinal),ctx,'no logs' if case['case']=='HOLD_NO_ACTUALS' else 'good recovery',provider)
                if case['operation']=='review' else service.propose(Owner(ordinal),'live-synthetic-request','hypertrophy',{'objective':'build_muscle'},ctx,provider))
            reviews=None
            if args.review_generated and outcome['status']=='proposal':
                from scripts.coaching_review_scenarios import review_generated_programme
                reviews=review_generated_programme(case,outcome,directory/'coaching-reviews',ArtifactRepository)
            outcomes.append({'case':case['case'],'evaluation_id':case['evaluation_id'],
                'input_sha256':case['input_sha256'],'replicate':case['replicate'],
                'synthetic_coaching_reviews':reviews,**evaluation_metrics(outcome,events.events,provider.records)})
        except Exception as error:
            outcomes.append({'case':case['case'],'evaluation_id':case['evaluation_id'],
                'input_sha256':case['input_sha256'],'replicate':case['replicate'],
                **evaluation_metrics(repo.result or {'status':'failed'},events.events,provider.records),
                'status':'failed','error_type':type(error).__name__})
            # Preserve failure and stop; never silently rerun a failed paid case.
            break
        finally:
            root.joinpath('summary.json').write_text(json.dumps({'synthetic':True,'approval_id':args.approval_id,
                'model':'gpt-4o-mini','outcomes':outcomes,'budget':budget.summary(),
                'professional_or_physical_validation':False},indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'artifacts':str(root),'budget':budget.summary(),'outcomes':outcomes}))
    if any(o['status']=='failed' for o in outcomes):raise SystemExit(1)


if __name__=='__main__':main()
