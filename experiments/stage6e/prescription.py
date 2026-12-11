"""Frozen specialist construction and independent assessment, no critique call."""
from copy import deepcopy
from .manifest import ROOT
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from experiments.stage6c2 import engine
from experiments.stage6d.provider import decode
from experiments.stage6d.explanations import explain,FIELD_EFFECTS
from experiments.stage6d.contracts import fingerprint,SandboxError

def context_for(manifest,slot):
    inp=deepcopy(manifest.data['profiles'][slot.rsplit('-r',1)[0]]);module=default_registry().resolve('hypertrophy');request=Request('hypertrophy',inp)
    concern=module.review_readiness(request,inp.get('feedback',''))
    if concern:raise SandboxError('readiness_failed','Frozen profile no longer passes readiness.')
    ctx=module.constraints(request);return inp,ctx,candidates(ctx)

def construct(manifest,slot,wire,*,constructor=None):
    inp,ctx,pool=context_for(manifest,slot);strategy,raw_strategy=decode(wire,ctx,pool);cfg=manifest.data['solver']
    result=(constructor or engine.optimise)(deepcopy(inp),strategy_input=deepcopy(raw_strategy),seconds=cfg['solver_seconds'],nodes=cfg['solver_nodes'],preparation=cfg['preparation'],options=cfg['option_domain'])
    record={'synthetic':True,'accepted':False,'ready_for_acceptance':False,'publication':None,'strategy':strategy,'construction':result,'qualitative_review':{'status':'not_performed','reason':'Pilot terminates before critique; no mock approval supplied.'}}
    if result.get('strategy') is not None and fingerprint(result['strategy'])!=fingerprint(strategy):raise SandboxError('integrity_failure','Constructor changed validated strategy.')
    if not result.get('raw'):return {**record,'status':result['status']}
    purposes=result.get('purposes') or {d:p for d,p,v in result['attempts'][-1]['model_info']['purpose_variables'] if result['attempts'][-1]['values'][v]}
    judged=engine.assess(deepcopy(result['raw']),ctx,strategy,pool,purposes,result['roadmap']);record.update(status=judged['status'],independent_validation=judged)
    if judged['status']=='awaiting_qualitative_review':
        candidate={**judged,'calibration':deepcopy(result.get('calibration',[]))};record.update(candidate=candidate,explanation=explain(ctx,strategy,candidate))
    return record

def describe_strategy(value):
    return {'effective':{k:deepcopy(value[k]) for k in ('session_purposes','exercise_rankings','preferred_families','single_sessions')},'metadata':{k:deepcopy(value[k]) for k in ('weekly_intent','priority_muscles','maintenance_muscles','calibration_requirements','phase_objective','exception_review_requests')},'field_effects':FIELD_EFFECTS,'human_quality_judgement':'not_performed'}
