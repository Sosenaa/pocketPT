"""Fresh callbacks for the unchanged two-request Stage7C.4 operational pattern."""
from experiments.stage8.policy import ROOT,OUT as PREVIOUS,cases,read,save,sha
from experiments.stage8.protocol import initial,continuation
from experiments.stage8.diagnostics import check_programme_draft,assess
from experiments.stage7c1.independent import unpack
from experiments.stage6d.contracts import fingerprint

OUT=ROOT/'.training-evaluation/stage81-readiness'

def preserve():
    b=read(OUT/'baseline.json')
    for g in ('sources','previous_evidence','journals'):
        for n,h in b[g].items():
            if sha((ROOT/n).read_bytes())!=h:raise ValueError('Protected historical bytes changed: '+n)
    return {g:len(b[g]) for g in ('sources','previous_evidence','journals')}

def first(a):return initial(a)

def diagnostic(a,args):
    result=check_programme_draft(a,args)
    if result['status']=='invalid_arguments_or_prescription':raise ValueError('Invalid diagnostic arguments; no continuation.')
    return {'status':'checked','authority':a.token,'draft_sha256':result['draft_sha256'],'assessment':result,'accepted':False}

def final(a,options,response,result):
    if result.get('status')!='checked' or result.get('authority')!=a.token:raise ValueError('Bound diagnostic result required.')
    if result['draft_sha256']!=result['assessment']['draft_sha256']:raise ValueError('Diagnostic draft identity changed.')
    return continuation(a,options,response,result['assessment'])

def final_assessment(a,text):
    value=unpack(text)
    if not isinstance(value,dict) or value.get('authority_fingerprint')!=a.token or value.get('catalogue_fingerprint')!=fingerprint(a.base.data['catalogue_contract']):raise ValueError('Final athlete/catalogue identity mismatch.')
    result=assess(a,value)
    if result['status']=='invalid_arguments_or_prescription':result['status']='mandatory_rejection'
    return result
