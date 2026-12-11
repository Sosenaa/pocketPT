"""Pure frozen scope verification; no SDK, key lookup or provider call."""
from copy import deepcopy
from pathlib import Path
import hashlib,json
from .config import MODEL,OUTPUT_LIMITS,CAP_NANO,reservation,options,RATES_NANO
from .schedule import plan
from experiments.stage6d.contracts import SandboxError,fingerprint
from experiments.stage6e1.domain import verify_baseline,ROOT

def implementation():return fingerprint({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(__file__).parent.glob('*.py'))})

def environment():
    import platform
    from importlib.metadata import version
    return {'python':platform.python_version(),**{n:version(n) for n in ('openai','scipy','numpy')}}

class Manifest:
    def __init__(self,data):self.data=deepcopy(data);self.hash=fingerprint(data);self.verify()
    def verify(self):
        verify_baseline();d=self.data
        from .prepare import PUBLIC_PREFLIGHT
        from experiments.stage6e1.bridge import CONFIG
        if d['environment']!=environment():raise SandboxError('environment_changed','Reviewed interpreter/SDK/solver environment changed.')
        if fingerprint(d)!=self.hash or d['model']!=MODEL or d['effort'] not in OUTPUT_LIMITS or d['implementation_sha256']!=implementation():raise SandboxError('integrity_failure','Manifest/model/source changed.')
        if d['rates_nano']!=RATES_NANO or d['reservation_nano']!=reservation(d['effort']) or d['proposed_cap_nano']!=CAP_NANO:raise SandboxError('accounting_changed','Frozen pricing/reservation differs.')
        if d['output_limit']!=OUTPUT_LIMITS[d['effort']] or d['constructor_config']!=CONFIG or d['public_preflight']!=PUBLIC_PREFLIGHT:raise SandboxError('configuration_changed','Output, constructor and reviewed public preflight must remain frozen.')
        if d['scope']!='stage6e2-luna-'+d['effort']+'-v1' or d['paid_approval_granted'] is not False:raise SandboxError('scope_violation','Readiness manifest is not spending approval.')
        order=[n+'-r'+str(r) for n in ('BALANCED','LOWER','REGIONAL','BEGINNER') for r in (1,2)]
        if [r['slot'] for r in d['requests']]!=order:raise SandboxError('scope_violation','Exact eight initial slots per independent scope required.')
        prepared={}
        for row in d['requests']:
            if fingerprint(row['athlete'])!=row['athlete_sha256'] or fingerprint(row['prepared_request'])!=row['request_sha256']:raise SandboxError('integrity_failure','Changed frozen input/request.')
            identity=fingerprint({'athlete':row['athlete'],'schedule':row['schedule']})
            if identity not in prepared:prepared[identity]=options(plan(row['athlete'],row['schedule']),d['effort'])
            if prepared[identity]!=row['prepared_request']:raise SandboxError('integrity_failure','Request no longer matches independently prepared V3 configuration.')
        for n,h in d['protected_source_sha256'].items():
            if hashlib.sha256((ROOT/n).read_bytes()).hexdigest()!=h:raise SandboxError('integrity_failure','Historical v3/source/evidence changed: '+n)
    def request(self,slot):
        self.verify()
        try:return deepcopy(next(r for r in self.data['requests'] if r['slot']==slot))
        except StopIteration as e:raise SandboxError('scope_violation','Unapproved profile/repeat/repair.') from e

def approval_template(m,*,offline=False):
    return {'version':1,'approved':False,'approval_id':'NEW-UNIQUE-OWNER-ID','owner_attestation':'','mode':'transport_free_test' if offline else 'live','manifest_sha256':m.hash,'scope':m.data['scope'],'model':MODEL,'effort':m.data['effort'],'implementation_sha256':implementation(),'cap_nano':CAP_NANO,'preflight_sha256':fingerprint(m.data['public_preflight']),'preflight_reviewed_on':m.data['public_preflight']['reviewed_on'],'expires_utc':'2026-12-12T00:00:00+00:00'}
