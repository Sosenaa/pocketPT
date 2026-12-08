"""Shared strategic contract validation; no discipline methodology."""
from .contracts import CoachingError
from .planning import object_schema,text_schema,require_text

STRINGS={'type':'array','items':text_schema(10,300),'minItems':1,'maxItems':6}
PHASE=object_schema({'id':text_schema(1,50),'purpose':text_schema(20,400),
    'entry_criteria':STRINGS,'exit_criteria':STRINGS,'milestones':STRINGS,
    'horizon_weeks':{'type':'integer','minimum':1,'maximum':6},'horizon_reason':text_schema(20,400)})
ROADMAP=object_schema({'feasibility':{'type':'string','enum':['supported','uncertain','infeasible']},
    'assessment':text_schema(20,500),'questions':{'type':'array','items':text_schema(10,200),'maxItems':3},
    'assumptions':STRINGS,'phases':{'type':'array','items':PHASE,'minItems':1,'maxItems':5}})


def validate_roadmap(roadmap):
    if not isinstance(roadmap,dict) or set(roadmap)!=set(ROADMAP['properties']):
        raise CoachingError('invalid_roadmap','Unexpected roadmap fields.')
    if roadmap['feasibility'] not in ('supported','uncertain','infeasible'):
        raise CoachingError('invalid_roadmap','Choose a valid feasibility outcome.')
    require_text(roadmap['assessment'],'roadmap assessment',20,500)
    questions=roadmap['questions']
    if not isinstance(questions,list) or len(questions)>3 or bool(questions)==(roadmap['feasibility']=='supported'):
        raise CoachingError('invalid_roadmap','Feasibility and essential questions must agree.')
    for q in questions: require_text(q,'essential question',10,200)
    if not isinstance(roadmap['phases'],list) or not 1<=len(roadmap['phases'])<=5:
        raise CoachingError('invalid_roadmap','Provide bounded strategic phases.')
    ids=set()
    for phase in roadmap['phases']:
        if not isinstance(phase,dict) or set(phase)!=set(PHASE['properties']):
            raise CoachingError('invalid_roadmap','Invalid phase contract.')
        phase_id=require_text(phase['id'],'phase identity',1,50)
        if phase_id in ids: raise CoachingError('invalid_roadmap','Phase IDs must be unique.')
        ids.add(phase_id)
        if type(phase['horizon_weeks']) is not int or not 1<=phase['horizon_weeks']<=6:
            raise CoachingError('invalid_roadmap','Choose a justified one-to-six-week actionable horizon.')
        for key in ('purpose','horizon_reason'): require_text(phase[key],key,20,400)
        for key in ('entry_criteria','exit_criteria','milestones'):
            if not isinstance(phase[key],list) or not 1<=len(phase[key])<=6:
                raise CoachingError('invalid_roadmap','A phase needs explicit criteria and milestones.')
            for value in phase[key]: require_text(value,key,10,300)
    if not isinstance(roadmap['assumptions'],list) or not 1<=len(roadmap['assumptions'])<=6:
        raise CoachingError('invalid_roadmap','Record roadmap assumptions.')
    for value in roadmap['assumptions']: require_text(value,'assumption',10,300)
