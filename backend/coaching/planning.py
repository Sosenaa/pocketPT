"""Generic roadmap lifecycle. Discipline methodology and storage are injected."""
from copy import deepcopy
import hashlib
import json
from .contracts import CoachingError, Owner, Request, Goal, ProposalRepository


def object_schema(properties):
    return {'type':'object','properties':properties,'required':list(properties),'additionalProperties':False}


def text_schema(low=10, high=500):
    return {'type':'string','minLength':low,'maxLength':high}


def require_text(value, label, low=10, high=2000):
    if not isinstance(value,str) or not low <= len(value.strip()) <= high:
        raise CoachingError('invalid_input', f'Check {label}.')
    return value.strip()


def validate_goal(raw, manifest) -> Goal:
    if not isinstance(raw,dict) or set(raw)-{'objective','priority','target_date','parameters'}:
        raise CoachingError('invalid_input','Provide a typed goal.')
    if raw.get('objective') not in manifest.objectives or raw.get('priority','primary') != 'primary':
        raise CoachingError('unsupported_goal','This creation slice needs a supported primary objective.')
    if not isinstance(raw.get('parameters',{}),dict):
        raise CoachingError('invalid_input','Goal parameters must be an object.')
    return {'schema_version':1,'objective':raw['objective'],'priority':'primary',
            'target_date':raw.get('target_date'), 'parameters':deepcopy(raw.get('parameters',{}))}


class PlanningService:
    def __init__(self, registry, repository: ProposalRepository):
        self.registry=registry; self.repository=repository

    def propose(self, owner, key, discipline_id, goal, context, provider):
        if not isinstance(owner,Owner): raise CoachingError('forbidden','An authenticated owner is required.')
        module=self.registry.resolve(discipline_id)
        goal=validate_goal(goal,module.manifest)
        request=Request(discipline_id,context,owner)
        content={'discipline_id':discipline_id,'goal':goal,'start':context['effective_from'],
                 'profile':context['profile']}
        digest=hashlib.sha256(json.dumps(content,sort_keys=True).encode()).hexdigest()
        claim=self.repository.claim(owner,key,digest,discipline_id,context)
        if claim['existing']: return claim['result']
        request_id=claim['id']
        try:
            assessment=module.assess(request,goal)
            if assessment['status']!='ready':
                return self.repository.finish(owner,request_id,assessment)
            constraints=module.constraints(request)
            roadmap=module.propose_roadmap(request,goal,constraints,provider)
            module.validate_roadmap(request,goal,constraints,roadmap)
            if roadmap['feasibility']!='supported':
                return self.repository.finish(owner,request_id,{'status':'needs_information',
                    'assessment':roadmap['assessment'],'questions':roadmap['questions']})
            # The validated strategy is durable BEFORE any detailed-block task.
            roadmap_id=self.repository.save_roadmap(owner,request_id,goal,roadmap,context)
            block=module.propose_block(request,roadmap,constraints,provider)
            module.validate_block(request,roadmap,constraints,block)
            critique=module.review_block(request,roadmap,constraints,block,provider)
            for attempt in range(2):
                if critique['decision']!='revise': break
                block=module.propose_block(request,roadmap,constraints,provider,
                                          draft=block,issues=critique['issues'])
                module.validate_block(request,roadmap,constraints,block)
                critique=module.review_block(request,roadmap,constraints,block,provider)
            if critique['decision']!='approve':
                raise CoachingError('validation_failed','The proposal still needs coaching corrections.')
            return self.repository.finish(owner,request_id,{'status':'proposal',
                'roadmap_id':roadmap_id,'roadmap':roadmap,'block':block,
                'assessment':assessment,'module_version':module.manifest.module_version,
                'knowledge_version':module.manifest.knowledge_version,'contract_version':1,
                'provider_mode':getattr(provider,'mode','injected'),
                'prompt_versions':['roadmap-v1','block-v1','independent-review-v1']})
        except Exception as error:
            self.repository.fail(owner,request_id,getattr(error,'code','generation_failed'))
            raise

    def review(self, owner, context, feedback, provider):
        current=self.repository.current(owner)
        if not current: raise CoachingError('not_found','No active roadmap exists.')
        module=self.registry.resolve(current['discipline_id'],generation=False)
        # Evidence gating belongs to shared lifecycle, not a sport-specific branch.
        from training_review_policy import hold_without_evidence
        held=hold_without_evidence({**context,'feedback':feedback})
        if held:
            return {'status':'hold','assessment':held['assessment'],'changes':[]}
        decision=module.review_performance(Request(current['discipline_id'],context,owner),current,feedback,provider)
        return self.repository.record_review(owner,current['id'],decision,context,current['revision'])
