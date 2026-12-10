"""Specialist-owned prototype semantic criteria; no model or storage access."""
from copy import deepcopy
import re


def semantic_findings(roadmap):
    findings=[]
    numbers={'one':1,'two':2,'three':3,'four':4,'five':5,'six':6}
    for phase in roadmap['phases']:
        text=' '.join(phase['exit_criteria']+phase['milestones']).lower()
        durations=[int(t) if t.isdigit() else numbers[t] for t in re.findall(r'\b(\d+|one|two|three|four|five|six)\s+weeks?\b',text)]
        if any(n>phase['horizon_weeks'] for n in durations) and not re.search(r'prior|historical|cumulative|extend|provisional',text):
            findings.append({'phase':phase['id'],'issue':'observation_window_exceeds_horizon','status':'needs explanation'})
        if re.search(r'1\s*rm|one.rep.max|maximal.*test',text) and not re.search(r'justified.*(?:event|assessment)|clinician',text):
            findings.append({'phase':phase['id'],'issue':'unjustified_maximal_testing','status':'review'})
    return findings


def criteria(context):
    p=context['profile'];phase=context['workload_budget']['phase']
    horizon=1 if phase in ('recovery','calibration') else 2
    return {'version':'stage6c-criteria-1','kind':phase,'horizon_weeks':horizon,
        'review_after_days':7,'evidence_window_days':horizon*7,
        'required_observation_days':7,'requires_maximal_test':False,'maximal_test_justification':None,
        'evidence_required':['comparable actual sets, reps and effort','technique confidence','reported recovery and limitations'],
        'entry':'Existing readiness and symptom screening must pass.',
        'exit':'An evidence review is due; a date or workout completion alone does not authorise transition.',
        'calibration':'Keep unknown variant loads null; select manageable effort and record actual loads/reps, without a maximum test.',
        'progression':'Hold incomplete actuals; only the existing adaptive specialist may authorise a supported change.',
        'limits':'Prototype review opportunities, not a universal progression schedule or physiological phase duration.'}


def validate_criteria(value):
    for key in ('horizon_weeks','review_after_days','evidence_window_days','required_observation_days'):
        if type(value.get(key)) is not int or value[key]<=0:raise ValueError('Positive integer semantic criteria required.')
    window=value['horizon_weeks']*7
    if not 1<=value['horizon_weeks']<=6 or value['evidence_window_days']>window or value['required_observation_days']>value['evidence_window_days'] or value['review_after_days']>window:
        raise ValueError('Evidence/review window contradicts the phase horizon; explain prior/cumulative evidence or review the strategy.')
    if type(value.get('requires_maximal_test')) is not bool:raise ValueError('Explicit maximal-testing decision required.')
    if value['requires_maximal_test'] and not value.get('maximal_test_justification'):
        raise ValueError('Ordinary hypertrophy calibration does not require an unexplained maximum test.')
    return deepcopy(value)


def make_roadmap(context):
    c=validate_criteria(criteria(context))
    phase={'id':'evidence-review','purpose':'Establish a comparable hypertrophy prescription and assess actual tolerance.',
        'entry_criteria':[c['entry']], 'exit_criteria':[c['exit']],
        'milestones':['Record actual working loads, repetitions, technique and recovery for evidence review.'],
        'horizon_weeks':c['horizon_weeks'],
        'horizon_reason':'A bounded provisional observation window supports review without automatic progression.'}
    return {'feasibility':'supported','assessment':'OFFLINE prototype strategy; independent qualitative critique and explicit acceptance remain outstanding.',
        'questions':[],'assumptions':[c['calibration']], 'phases':[phase]}


def frozen_contract(block,roadmap):
    """AI may annotate, not change solved exercise IDs, sets, rest, load or dates."""
    import hashlib,json
    content={'weeks':block['weeks'],'budget':block['strategy']['workload_budget'],'roadmap':roadmap}
    return hashlib.sha256(json.dumps(content,sort_keys=True).encode()).hexdigest()


def attach_explanation(block,roadmap,token,annotation):
    if frozen_contract(block,roadmap)!=token:raise ValueError('Prescription changed: re-optimisation and full independent validation required.')
    if not isinstance(annotation,dict) or set(annotation)-{'explanation','calibration_guidance'}:
        raise ValueError('Only explanation/calibration annotations are allowed; no prescription override.')
    if any(not isinstance(v,str) or len(v)>1500 for v in annotation.values()):raise ValueError('Bounded explanatory text required.')
    return {'block':deepcopy(block),'roadmap':deepcopy(roadmap),'annotation':deepcopy(annotation),'accepted':False}
