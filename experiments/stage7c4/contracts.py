"""Versioned text/screening clarification; numerical authority stays original."""
from copy import deepcopy
from .evidence import ROOT,PREVIOUS,read
from experiments.stage7c1.authority import Authority as BaseAuthority
from experiments.stage7c1.prescription import schema as old_schema
from experiments.stage7c1.independent import unpack
from experiments.stage6e1.wire import check
from experiments.stage6d.contracts import fingerprint,SandboxError
from experiments.stage7c2.requirements import request as old_request
from coaching.disciplines.hypertrophy_readiness import readiness_concern

NAME='check_programme_draft'
SLOTS=('BALANCED','LOWER')

def screening(context,receipt):
    required={'version','status','source','evidence_ref','reported_restrictions'}
    if not isinstance(receipt,dict) or set(receipt)!=required or receipt['version']!=1 or receipt['status'] not in ('completed_passed','incomplete','reported_restrictions'):
        raise ValueError('Explicit caller-owned screening status required.')
    if not all(isinstance(receipt[k],str) for k in ('source','evidence_ref','reported_restrictions')) or not receipt['source'].strip():raise ValueError('Screening provenance required.')
    concern=readiness_concern(context)
    if receipt['status']=='completed_passed' and (not receipt['evidence_ref'].strip() or receipt['reported_restrictions'].strip() or concern):raise ValueError('A completed screen cannot erase reported restrictions or invent evidence.')
    restriction=bool(receipt['reported_restrictions'].strip() or concern or receipt['status']=='reported_restrictions')
    return {'status':'reported_restrictions' if restriction else receipt['status'],
        'diagnostic_draft_permitted':not restriction,'private_alpha_screening_passed':receipt['status']=='completed_passed' and not restriction,
        'nonessential_missing':['actual_performance' for _ in [0] if not context.get('recent_results')]+['recovery_observations' for _ in [0] if not context.get('checkins')],
        'interpretation':'Incomplete screening permits only provisional diagnostic research drafts, never client activation. Reported restrictions require clarification/review before prescribing. Missing load/recovery history is not a fabricated failed screen; unknown loads remain unknown and progression holds.',
        'receipt':deepcopy(receipt),'medical_certification':False}

class Authority:
    def __init__(self,original,receipt):
        self.original=deepcopy(original)
        self.base=BaseAuthority(original['input'],original['schedule'],original['reference'])
        self.screen=screening(self.base.context,receipt)
        self.token=fingerprint({'legacy_authority':self.base.token,'screening':self.screen,'origin':self.original})
    def verify(self):
        self.base.verify()
        if self.token!=fingerprint({'legacy_authority':self.base.token,'screening':self.screen,'origin':self.original}):raise ValueError('Trusted caller authority changed.')
    def payload(self):
        self.verify();options,_=old_request(self.base,'low');payload=unpack(options['input'])
        payload['validation_contract']['text_contract']['session_reason_characters']=[20,120]
        payload['validation_contract']['text_contract']['exercise_reason_characters']=[20,250]
        payload['validation_contract']['text_contract']['assessment_characters']=[20,500]
        payload['screening_contract']=deepcopy(self.screen)
        payload['screening_contract']['roadmap_entry_interpretation']='The existing screening entry criterion is an activation gate. A diagnostic revision is provisional when screening is incomplete; do not invent a pass or treat absent nonessential actuals as a failed health screen.'
        payload['diagnostic_authority_fingerprint']=self.token
        return payload

def schema(a):
    a.verify();s=old_schema(a.base)
    s['properties']['assessment'].update(minLength=20,maxLength=500)
    for day in s['properties']['sessions']['properties'].values():
        day['properties']['reason'].update(minLength=20,maxLength=120)
        day['properties']['exercises']['items']['properties']['reason'].update(minLength=20,maxLength=250)
    return s

def parse(value,s):
    v=unpack(value)
    def trim(x):
        if isinstance(x,dict):return {k:trim(z) for k,z in x.items() if k!='minLength'}
        if isinstance(x,list):return [trim(z) for z in x]
        return x
    check(v,trim(s))
    def lengths(x,t,path='$'):
        if t.get('type')=='string' and len(x.strip())<t.get('minLength',0):raise SandboxError('invalid_tool_arguments','Meaningful text below minimum at '+path)
        if t.get('type')=='object':
            for k,z in t['properties'].items():lengths(x[k],z,path+'/'+k)
        if t.get('type')=='array':
            for i,z in enumerate(x):lengths(z,t['items'],path+'/'+str(i))
    lengths(v,s);return v

def tool_schema(a):
    return {'type':'function','name':NAME,'description':'Check your complete proposed weekly prescription against caller-owned athlete facts, workload, preparation, timing and matched limits. Read-only factual diagnostics only; no replacement programme or acceptance.',
            'strict':True,'parameters':{'type':'object','properties':{'draft':schema(a)},'required':['draft'],'additionalProperties':False}}

def cases():
    # Original B is context, not a valid new tool argument. Its known invalid
    # historical text must not be silently normalised or retrospectively accepted.
    manifest=read(ROOT/'.training-evaluation/stage7c1-ai-led-benchmark/cohort.json')
    rows=[]
    for effort in ('low','medium'):
        for slot in SLOTS:
            source=read(PREVIOUS/'review/full'/(slot+'-'+effort+'.json'))
            assert source['frozen_result']['status']=='prescription_rejected'
            original=next(r for r in manifest['profiles'] if r['id']==slot)
            receipt={'version':1,'status':'incomplete','source':'Unchanged Stage7C.3 snapshot explicitly has no completed screening observation.',
                     'evidence_ref':'','reported_restrictions':''}
            a=Authority(original,receipt)
            rows.append({'id':slot,'effort':effort,'authority':a,'original':source})
    return rows
