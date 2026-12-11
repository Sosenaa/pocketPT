"""End-to-end specialist sandbox. No production registry/publication modifications."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from experiments.stage6c2 import engine
from experiments.stage6c2.strategy import validate,default
from .provider import StrategyAdapter
from .critique import CritiqueAdapter
from .explanations import explain
from .contracts import SandboxError,fingerprint

ROOT=Path(__file__).resolve().parents[2]


def verify_baseline():
    freeze=json.loads(Path(__file__).with_name('frozen-baseline.json').read_text(encoding='utf-8'))
    for name,h in {**freeze['source_byte_sha256'],**freeze['prior_evidence_sha256']}.items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=h:raise SandboxError('baseline_changed','Frozen baseline/evidence changed: '+name)
    return freeze


class Sandbox:
    def __init__(self,strategy_provider,critique_provider,constructor=None):
        self.strategy=StrategyAdapter(strategy_provider);self.critique=CritiqueAdapter(critique_provider);self.constructor=constructor or engine.optimise
    def run(self,input_context,*,synthetic=False,current=None,revision_provider=None):
        if synthetic is not True:raise SandboxError('synthetic_only','Only explicitly synthetic sandbox inputs are permitted.')
        freeze=verify_baseline();ctx=deepcopy(input_context);saved=deepcopy(current);trace=[]
        result={'accepted':False,'ready_for_acceptance':False,'publication':None,'synthetic':True,'live_ai':False,'paid_calls':0,'trace':trace,'attempts':[],'baseline_policy':freeze['policy']}
        def finish(status,**extra):
            result.update(status=status,**extra,strategy_records=deepcopy(self.strategy.records),critique_records=deepcopy(self.critique.records),current_state_unchanged=current==saved)
            if current!=saved:raise SandboxError('state_changed','Sandbox changed existing programme state.')
            return result
        module=default_registry().resolve('hypertrophy');request=Request('hypertrophy',ctx)
        goal={'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}}
        concern=module.review_readiness(request,ctx.get('feedback',''));trace.append({'stage':'readiness','concern':concern})
        if concern:return finish('essential_information_required',assessment=concern)
        if current is not None:
            trace.append({'stage':'existing_lifecycle_review'})
            decision=module.review_lifecycle(request,deepcopy(current))
            return finish('existing_programme_maintained' if decision.get('action')=='maintain' else 'lifecycle_proposal_awaiting_review',lifecycle_decision=decision)
        ready=module.assess(request,goal);trace.append({'stage':'assessment','result':ready})
        if ready['status']!='ready':return finish('essential_information_required',assessment=ready)
        from training_review_policy import hold_without_evidence,constraints_changed
        if ctx.get('previous_programme'):
            held=hold_without_evidence(ctx)
            if held or not ctx.get('_new_programme_requested') and not constraints_changed(ctx):return finish('existing_programme_maintained',assessment=held or 'Use existing lifecycle; no routine regeneration.')
        constraints=module.constraints(request)
        if '_experimental_availability' in ctx:constraints['_experimental_availability']=deepcopy(ctx['_experimental_availability'])
        pool=candidates(constraints);trace.append({'stage':'independent_constraints','budget':deepcopy(constraints['workload_budget'])})
        # Existing canonical/regional policy conflict needs no strategy request.
        focus=default(constraints,pool)['focus']
        missing={r:[e['key'] for e in pool if r in e['supporting']] for r in focus['regions'] if not any(r in e['primary'] for e in pool)}
        if missing:return finish('constraint_policy_conflict',conflict={'kind':'regional_catalogue_semantics','supporting_options':missing,'meaning':'No represented direct regional option; not a physiological impossibility claim.'})
        try:
            strategy,raw_strategy=self.strategy.get(constraints,pool);trace.append({'stage':'strategy_validated','strategy':deepcopy(strategy)})
            for iteration in range(2 if revision_provider is not None else 1):
                if iteration:
                    if result['status']!='coaching_revision_required':break
                    revised=StrategyAdapter(revision_provider)
                    try:strategy,raw_strategy=revised.get(constraints,pool)
                    finally:result['revision_strategy_records']=deepcopy(revised.records)
                construction=self.constructor(deepcopy(ctx),strategy_input=deepcopy(raw_strategy),seconds=freeze['solver_seconds'],nodes=freeze['solver_nodes'],preparation=freeze['preparation'],options=freeze['option_domain'])
                record={'iteration':iteration+1,'construction':deepcopy(construction)};result['attempts'].append(record)
                trace.append({'stage':'deterministic_construction','status':construction['status']})
                if construction.get('strategy') is not None and fingerprint(construction['strategy'])!=fingerprint(strategy):raise SandboxError('strategy_changed','Constructor changed the validated strategy.')
                if not construction.get('raw'):return finish(construction['status'],conflict=construction.get('conflict'),assessment=construction.get('assessment'))
                purposes=construction.get('purposes') or {d:p for d,p,v in construction['attempts'][-1]['model_info']['purpose_variables'] if construction['attempts'][-1]['values'][v]}
                validated=engine.assess(deepcopy(construction['raw']),constraints,strategy,pool,purposes,construction['roadmap'])
                record['independent_revalidation']=deepcopy(validated);trace.append({'stage':'independent_and_quality_validation','status':validated['status']})
                if validated['status']!='awaiting_qualitative_review':return finish(validated['status'],candidate=validated)
                candidate={**validated,'calibration':deepcopy(construction.get('calibration',[]))}
                explanation=explain(constraints,strategy,candidate);trace.append({'stage':'roadmap_explanation','phase':explanation['phase']})
                critique=self.critique.review(constraints,strategy,candidate,explanation)
                record.update(candidate=deepcopy(candidate),explanation=explanation,critique=critique)
                trace.append({'stage':'mock_qualitative_critique','decision':critique['decision']})
                status='awaiting_qualitative_review' if critique['decision']=='approve' else 'coaching_revision_required' if critique['decision']=='revise' else 'essential_information_required'
                result.update(status=status,candidate=candidate,strategy=strategy,explanation=explanation,critique=critique,
                    interpretation='Mock favourable critique is not qualified-coach approval, acceptance or publication.')
                if status!='coaching_revision_required' or revision_provider is None:return finish(status)
            return finish(result['status'])
        except Exception as e:
            code=getattr(e,'code','sandbox_execution_error')
            status=('critique_response_rejected' if self.critique.records else 'strategy_response_rejected') if code in ('invalid_response','invalid_strategy','invalid_critique') else 'independently_invalid' if code in ('prescription_changed','strategy_changed') else 'preflight_blocked' if code in ('budget_stop','request_too_large') else 'sandbox_failure'
            if code in ('strategy_provider_failure','critique_provider_failure'):status=code
            return finish(status,failure={'code':code,'type':type(e).__name__,'message':str(e)})
