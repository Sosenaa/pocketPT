from copy import deepcopy
from importlib.metadata import version
import platform
from .evidence import ROOT,OUT,read,save,sha,verify
from .contracts import cases
from .requests import first
from experiments.stage7c2.manifest import sources
from experiments.stage7c1.pilot import MODEL,RESERVE,OUTPUT
from experiments.stage6d.contracts import fingerprint

PAIR_RESERVE=2*RESERVE
SCOPE_CAP=2*PAIR_RESERVE
_VERIFIED=set()
def environment():return {'python':platform.python_version(),**{n:version(n) for n in ('openai','numpy','scipy')}}
def build(effort):
    if effort not in ('low','medium'):raise ValueError('Original Low/Medium only.')
    rows=[]
    for c in cases():
        if c['effort']!=effort:continue
        opts,meta=first(c['authority'],c['original'],effort)
        rows.append({'slot':c['id'],'authority':c['authority'].token,'original_request_sha256':c['original']['measurement']['request_sha256'],
                     'original_response_sha256':c['original']['measurement']['raw_response_sha256'],
                     'original_prescription_text_sha256':c['original']['measurement']['raw_prescription_text_sha256'],
                     'prepared_request':opts,'measurement':meta})
    return {'version':'stage7c4.tool-revision.1','scope':'stage7c4-tool-revision-'+effort+'-v1','effort':effort,'model':MODEL,
            'operation':'one_diagnostic_one_finalisation','attempts':rows,'max_requests':4,'max_tool_calls_per_attempt':1,
            'output_tokens_per_request':OUTPUT,'request_reserve_nano':RESERVE,'pair_reserve_nano':PAIR_RESERVE,
            'proposed_cap_nano':SCOPE_CAP,'approved':False,'environment':environment(),'source_sha256':sources(),
            'external_reporting_dependency':{'scripts/stage7c3_review.py':sha((ROOT/'scripts/stage7c3_review.py').read_bytes())},
            'input_lineage_sha256':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in (ROOT/'.training-evaluation/stage7c3-live-benchmark/review/full').glob('*-low.json')}|
                                  {p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in (ROOT/'.training-evaluation/stage7c3-live-benchmark/review/full').glob('*-medium.json')},
            'public_preflight_date':'2026-12-12','continuation':'Exact first request + unchanged complete returned reasoning/function-call items + one matching function_call_output; tools disabled on final. Dynamic second identity must be durably frozen before dispatch.',
            'gate':'CLOSED'}

class Manifest:
    def __init__(self,data):self.data=deepcopy(data);self.hash=fingerprint(data);self.verify()
    def verify(self):
        if fingerprint(self.data)!=self.hash or self.data['source_sha256']!=sources() or self.data['environment']!=environment():raise ValueError('Frozen manifest/source/environment changed.')
        for n,h in self.data['external_reporting_dependency'].items():
            if sha((ROOT/n).read_bytes())!=h:raise ValueError('Diagnostic dependency changed.')
        for n,h in self.data['input_lineage_sha256'].items():
            if sha((ROOT/n).read_bytes())!=h:raise ValueError('Original input/response lineage changed.')
        if self.hash not in _VERIFIED:
            verify()
            if self.data!=build(self.data['effort']):raise ValueError('Frozen authority, original response or request changed.')
            _VERIFIED.add(self.hash)
    def case(self,slot):
        self.verify()
        return next(c for c in cases() if c['id']==slot and c['effort']==self.data['effort'])

def approval_template(m,offline=False):
    return {'version':1,'approved':False,'approval_id':'stage7c4-NEW-UNIQUE-ID','owner_attestation':'',
            'manifest_sha256':m.hash,'effort':m.data['effort'],'scope':m.data['scope'],'model':MODEL,
            'cap_nano':SCOPE_CAP,'mode':'transport_free_test' if offline else 'live',
            'reviewed_on':'2026-12-12','expires_utc':'OWNER-MUST-SET-TIMEZONE-AWARE-EXPIRY'}

def freeze():
    verify()
    for effort in ('low','medium'):
        m=Manifest(build(effort));save(OUT/'frozen'/(effort+'-manifest.json'),m.data)
        save(OUT/'frozen'/(effort+'-approval-UNGRANTED.json'),approval_template(m))
    save(OUT/'spending-proposal.json',{'approved':False,'target_combined_usd':1.50,'target_guarantees_all_interactions':False,
         'per_request_reservation_nano':RESERVE,'per_complete_pair_reservation_nano':PAIR_RESERVE,
         'scope_low_nano':SCOPE_CAP,'scope_medium_nano':SCOPE_CAP,'combined_guaranteed_nano':2*SCOPE_CAP,
         'target_075_each_fails_before_first_dispatch':True,'provider_requests_maximum':8,
         'conditional_final_requests':'Prepared only from bound real tool-call/result; never pre-invented call IDs.',
         'reasoning_charged_once':True,'repeated_context_and_tool_tokens':'All included in each full-context reservation; no cache discount assumed.',
         'paid_calls':0})

if __name__=='__main__':freeze()
