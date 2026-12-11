"""Explicit C2 compatibility adapter; no optimiser/policy/validator modification."""
from copy import deepcopy
from .domain import Domain
from .compiler import compile_strategy
from experiments.stage6c2 import engine
from experiments.stage6d.explanations import explain
from experiments.stage6d.contracts import SandboxError,fingerprint

CONFIG={'seconds':12,'nodes':1000,'preparation':'sequenced','options':'standard'}

def construct(input_context,compiled,*,constructor=None):
    d=Domain(input_context);expected=compile_strategy(d,compiled['original_response'])
    if fingerprint(compiled)!=fingerprint(expected):raise SandboxError('compiled_strategy_changed','Compiled strategy no longer matches original decisions/facts.')
    c=(constructor or engine.optimise)(deepcopy(input_context),strategy_input=deepcopy(compiled['raw_strategy_v2']),**CONFIG)
    result={'status':c['status'],'compiled_strategy':deepcopy(compiled),'construction':c,'accepted':False,'ready_for_acceptance':False,'publication':None,'qualitative_review':'not_performed','paid_calls':0,'synthetic':True}
    def reject(message,details=None):
        error=SandboxError('strategy_changed',message);error.retained_construction=deepcopy(c);error.bridge_details=details;raise error
    if c.get('strategy') is not None and fingerprint(c['strategy'])!=fingerprint(compiled['normalized_strategy_v2']):reject('Constructor changed the compiled strategy.')
    if not c.get('raw'):return result
    purposes=c.get('purposes') or {day:p for day,p,var in c['attempts'][-1]['model_info']['purpose_variables'] if c['attempts'][-1]['values'][var]}
    if set(purposes)!=set(d.purposes) or any(p not in compiled['raw_strategy_v2']['session_purposes'][day] for day,p in purposes.items()):reject('Actual purposes differ from validated AI choices.',{'actual':purposes,'selected':compiled['raw_strategy_v2']['session_purposes'],'note':'No missing-day correction or optimiser tuning. Retain the complete unaccepted construction for review.'})
    judged=engine.assess(deepcopy(c['raw']),d.context,compiled['normalized_strategy_v2'],d.entries,purposes,c['roadmap']);result.update(status=judged['status'],independent_revalidation=judged)
    if judged['status']=='awaiting_qualitative_review':
        candidate={**judged,'calibration':deepcopy(c.get('calibration',[]))};result.update(candidate=candidate,explanation=explain(d.context,compiled['normalized_strategy_v2'],candidate))
    d.verify();return result
