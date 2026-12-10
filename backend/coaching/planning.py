"""Generic roadmap lifecycle. Discipline methodology and storage are injected."""
from copy import deepcopy
import hashlib
import json
import math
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


def validate_assessment(raw,schema,version=1):
    if type(version) is not int or version!=1:
        raise CoachingError('unsupported_version','Unsupported discipline assessment version.')
    properties=schema.get('properties',{})
    if not isinstance(raw,dict) or set(raw)-set(properties) or set(schema.get('required',[]))-set(raw):
        raise CoachingError('invalid_input','Complete only the declared discipline assessment fields.')
    for key,value in raw.items():
        field=properties[key]; kind=field.get('type')
        if kind=='string':
            if not isinstance(value,str) or len(value)>field.get('maxLength',1200) or len(value)<field.get('minLength',0):
                raise CoachingError('invalid_input',f'Check {key}.')
        elif kind in ('number','integer'):
            if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value) or kind=='integer' and type(value) is not int:
                raise CoachingError('invalid_input',f'Check {key} and its unit.')
            if not field.get('minimum',float('-inf'))<=value<=field.get('maximum',float('inf')):
                raise CoachingError('invalid_input',f'Check {key} and its allowed range.')
        elif kind=='boolean':
            if type(value) is not bool: raise CoachingError('invalid_input',f'Check {key}.')
        else: raise CoachingError('unsupported_version','This assessment field type is not supported.')
        if 'enum' in field and value not in field['enum']:
            raise CoachingError('invalid_input',f'Choose a valid {key}.')
    return deepcopy(raw)


class PlanningService:
    def __init__(self, registry, repository: ProposalRepository,observer=None):
        self.registry=registry; self.repository=repository;self.observer=observer

    def event(self,name,payload):
        if self.observer is not None:self.observer(name,deepcopy(payload))

    def propose(self, owner, key, discipline_id, goal, context, provider):
        if not isinstance(owner,Owner): raise CoachingError('forbidden','An authenticated owner is required.')
        module=self.registry.resolve(discipline_id)
        goal=validate_goal(goal,module.manifest)
        context={**context,'discipline_assessment':validate_assessment(context.get('discipline_assessment',{}),
            module.manifest.assessment_schema,context.get('assessment_version',1))}
        request=Request(discipline_id,context,owner)
        content={'discipline_id':discipline_id,'goal':goal,'start':context['effective_from'],
                 'profile':context['profile'],'assessment':context['discipline_assessment'],
                 'assessment_version':context.get('assessment_version',1)}
        digest=hashlib.sha256(json.dumps(content,sort_keys=True).encode()).hexdigest()
        claim=self.repository.claim(owner,key,digest,discipline_id,context)
        if claim['existing']: return claim['result']
        request_id=claim['id']
        try:
            assessment=module.assess(request,goal)
            self.event('assessment',{'result':assessment})
            if assessment['status']!='ready':
                return self.repository.finish(owner,request_id,assessment)
            constraints=module.constraints(request)
            self.event('independent_constraints',{'constraints':constraints})
            roadmap=module.propose_roadmap(request,goal,constraints,provider)
            module.validate_roadmap(request,goal,constraints,roadmap)
            self.event('roadmap_validated',{'roadmap':roadmap})
            if roadmap['feasibility']!='supported':
                return self.repository.finish(owner,request_id,{'status':'needs_information',
                    'assessment':roadmap['assessment'],'questions':roadmap['questions']})
            # The validated strategy is durable BEFORE any detailed-block task.
            roadmap_id=self.repository.save_roadmap(owner,request_id,goal,roadmap,context)
            block=None; issues=[]; approved=False
            for attempt in range(3):
                try:
                    block=module.propose_block(request,roadmap,constraints,provider,draft=block,issues=issues)
                    self.event('block_proposed',{'attempt':attempt+1,'block':block})
                except CoachingError as error:
                    if error.code not in ('invalid_block','invalid_exception','validation_failed'): raise
                    issues=getattr(error,'issues',[str(error)])
                    self.event('block_contract_failed',{'attempt':attempt+1,'issues':issues,'code':error.code})
                    continue
                try:
                    module.validate_block(request,roadmap,constraints,block)
                except ValueError as error:
                    issues=getattr(error,'issues',[str(error)])
                    self.event('block_validation_failed',{'attempt':attempt+1,'issues':issues,'code':getattr(error,'code','invalid_block')})
                    continue
                self.event('block_validation_passed',{'attempt':attempt+1})
                critique=module.review_block(request,roadmap,constraints,block,provider)
                self.event('independent_review',{'attempt':attempt+1,'review':critique})
                if critique['decision']=='approve': approved=True; break
                issues=critique['issues']
            if not approved:
                raise CoachingError('validation_failed','The proposal still needs coaching corrections.')
            return self.repository.finish(owner,request_id,{'status':'proposal',
                'roadmap_id':roadmap_id,'roadmap':roadmap,'block':block,
                'assessment':assessment,'module_version':module.manifest.module_version,
                'knowledge_version':module.manifest.knowledge_version,'contract_version':1,
                'provider_mode':getattr(provider,'mode','injected'),
                'prompt_versions':list(getattr(module,'prompt_versions',('roadmap-v1','block-v1','independent-review-v1')))})
        except Exception as error:
            self.repository.fail(owner,request_id,getattr(error,'code','generation_failed'))
            raise

    def review(self, owner, context, feedback, provider):
        current=self.repository.current(owner)
        if not current: raise CoachingError('not_found','No active roadmap exists.')
        module=self.registry.resolve(current['discipline_id'],generation=False)
        request=Request(current['discipline_id'],context,owner)
        preflight=getattr(module,'review_readiness',None)
        if callable(preflight):
            concern=preflight(request,feedback)
            if concern is not None:
                return self.repository.record_review(owner,current['id'],concern,context,current['revision'])
        adaptive=getattr(module,'review_lifecycle',None)
        if context.get('_lifecycle_enabled') is True and callable(adaptive):
            decision=adaptive(request,current)
            return self.repository.record_review(owner,current['id'],decision,context,current['revision'])
        # Evidence gating belongs to shared lifecycle, not a sport-specific branch.
        from training_review_policy import hold_without_evidence
        held=hold_without_evidence({**context,'feedback':feedback})
        if held:
            return {'status':'hold','assessment':held['assessment'],'changes':[]}
        decision=module.review_performance(request,current,feedback,provider)
        return self.repository.record_review(owner,current['id'],decision,context,current['revision'])
