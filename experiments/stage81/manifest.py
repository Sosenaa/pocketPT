from copy import deepcopy
from datetime import datetime,timezone
from importlib.metadata import version
import platform
from .binding import ROOT,OUT,read,save,sha,preserve,cases,first
from experiments.stage7c2.manifest import sources
from experiments.stage7c1.pilot import MODEL,OUTPUT,RESERVE
from experiments.stage6d.contracts import fingerprint

PAIR_RESERVE=2*RESERVE
SCOPE_CAP=4*PAIR_RESERVE
_VERIFIED=set()
def environment():return {'python':platform.python_version(),**{k:version(k) for k in ('openai','numpy','scipy')}}
def build():
    rows=[]
    for a in cases():
        q,measurement=first(a);rows.append({'slot':a.id,'authority':a.state(),'authority_sha256':a.token,'prepared_request':q,'measurement':measurement})
    return {'version':'stage81.fresh-low.execution.1','scope':'stage81-simplified-fresh-low-v1','model':MODEL,'effort':'low','attempts':rows,
        'max_requests':8,'max_requests_per_attempt':2,'max_tool_calls_per_attempt':1,'output_tokens_per_request':OUTPUT,
        'request_reserve_nano':RESERVE,'pair_reserve_nano':PAIR_RESERVE,'proposed_cap_nano':SCOPE_CAP,
        'source_sha256':sources(),'environment':environment(),'public_preflight_date':datetime.now(timezone.utc).date().isoformat(),
        'input_sha256':sha((ROOT/'.training-evaluation/stage7c1-ai-led-benchmark/cohort.json').read_bytes()),
        'historical_preparation_manifest_sha256':'64ad2469b95a1065caff9cc760424e6334acd26977e766dd8c66682e47402ef0',
        'duration_contract':'Exact calculated seconds/minutes, separate preferred target; private integer structural view/no additional tolerance; exact per-day maximum enforced once.',
        'operational_binding':'Stage7C4 receive/live_send/RecordedTransport, journal load/append and Session active/stop/reconcile/tool_completed reused unchanged; finite-cardinality/request/approval binding only.',
        'approved':False,'readiness':'offline verified binding; separate owner paid approval required','gates':'CLOSED'}

class Manifest:
    def __init__(self,data):self.data=deepcopy(data);self.hash=fingerprint(data);self.verify()
    def verify(self):
        if fingerprint(self.data)!=self.hash or self.data['source_sha256']!=sources() or self.data['environment']!=environment():raise ValueError('Frozen runtime/source/manifest changed.')
        if sha((ROOT/'.training-evaluation/stage7c1-ai-led-benchmark/cohort.json').read_bytes())!=self.data['input_sha256']:raise ValueError('Athlete inputs changed.')
        if datetime.now(timezone.utc).date().isoformat()!=self.data['public_preflight_date']:raise ValueError('Same-day public preflight needs reviewed manifest refresh, never backdating.')
        if self.hash not in _VERIFIED:
            preserve()
            if self.data!=build():raise ValueError('Frozen requests/authority/limits changed.')
            _VERIFIED.add(self.hash)
    def case(self,slot):
        self.verify();return next(a for a in cases() if a.id==slot)

def approval_template(m,offline=False):
    return {'version':1,'approved':False,'approval_id':'stage81-NEW-UNIQUE-ID','owner_attestation':'',
        'manifest_sha256':m.hash,'effort':'low','scope':m.data['scope'],'model':MODEL,'cap_nano':SCOPE_CAP,
        'mode':'transport_free_test' if offline else 'live','reviewed_on':m.data['public_preflight_date'],
        'expires_utc':'OWNER-MUST-SET-TIMEZONE-AWARE-EXPIRY'}

def freeze():
    m=Manifest(build());save(OUT/'frozen/execution-manifest.json',m.data);save(OUT/'frozen/approval-UNGRANTED.json',approval_template(m))
    for row in m.data['attempts']:save(OUT/'frozen/requests'/(row['slot']+'.json'),row['prepared_request'])
    save(OUT/'spending-proposal.json',{'manifest_sha256':m.hash,'approved':False,'scope':m.data['scope'],'model':MODEL,'effort':'low',
        'order':[r['slot'] for r in m.data['attempts']],'max_requests':8,'request_reserve_usd':'0.598125','pair_reserve_usd':'1.196250','maximum_spending_usd':'4.785000',
        'max_output_tokens_including_reasoning':OUTPUT,'reasoning_charged_once':True,'same_day_preflight_and_new_numeric_owner_approval_required':True})
    print('UNGRANTED final execution manifest '+m.hash)

if __name__=='__main__':freeze()
