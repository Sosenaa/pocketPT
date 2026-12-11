"""Read-only frozen scope and implementation identity; no provider access."""
from copy import deepcopy
import hashlib,json,platform,sys
from pathlib import Path
from importlib.metadata import version
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from experiments.stage6d.contracts import SandboxError,canonical,fingerprint

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify_baseline():
    proof=json.loads(Path(__file__).with_name('frozen-baseline.json').read_text())
    for name,h in proof['sha256'].items():
        if sha(ROOT/name)!=h:raise SandboxError('integrity_failure','Frozen file changed: '+name)
    return proof

def implementation():
    names=sorted(p for p in Path(__file__).parent.glob('*.py'))
    return fingerprint({p.name:sha(p) for p in names})

def environment():return {'python':platform.python_version(),'scipy':version('scipy'),'numpy':version('numpy'),'openai':version('openai')}
TESTED_ENVIRONMENT={'python':'3.14.8','scipy':'1.18.1','numpy':'2.5.5','openai':'2.28.0'}
def preflight():return json.loads((ROOT/'docs/fixtures/stage6e/public-preflight.json').read_text())
def preflight_hash():return sha(ROOT/'docs/fixtures/stage6e/public-preflight.json')
def schema_metrics(schema):
    props=enums=characters=depth=0
    def visit(s,level):
        nonlocal props,enums,characters,depth
        depth=max(depth,level);enums+=len(s.get('enum',[]));characters+=sum(len(str(v)) for v in s.get('enum',[]))
        if s['type']=='object':
            if s.get('additionalProperties') is not False or set(s['required'])!=set(s['properties']):raise SandboxError('schema_invalid','Closed all-required objects required.')
            props+=len(s['properties']);characters+=sum(map(len,s['properties']))
            for child in s['properties'].values():visit(child,level+1)
        elif s['type']=='array':visit(s['items'],level+1)
        elif s['type'] not in ('string','integer'):raise SandboxError('schema_invalid','Unexpected schema type.')
    visit(schema,1)
    if props>5000 or enums>1000 or characters>120000 or depth>10:raise SandboxError('schema_invalid','Published schema-size limit exceeded.')
    return {'properties':props,'enum_values':enums,'schema_name_enum_characters':characters,'maximum_depth':depth}

def verify_public_preflight(manifest):
    p=preflight();d=manifest.data
    if p['model']!=d['model'] or p['shutdown_date']!=d['shutdown_date'] or p['standard_usd_per_million_tokens']!={'input':.15,'cached':.075,'output':.6} or p['published_context_limit']!=d['input_limit'] or p['published_max_output']<d['output_limit'] or p['responses_and_structured_outputs_listed'] is not True or p['allowed_response_models']!=d['response_models']:raise SandboxError('preflight_changed','Reviewed pricing/model limits differ from frozen accounting; stop for review.')

class Manifest:
    def __init__(self):
        verify_baseline();self.data=json.loads((ROOT/'docs/fixtures/stage6e/execution-manifest.json').read_text());self.hash=fingerprint(self.data)
        self.rows={r['slot']:r for r in self.data['requests']};self.verify()
    def verify(self):
        verify_baseline()
        if fingerprint(self.data)!=self.hash:raise SandboxError('integrity_failure','In-memory manifest changed.')
        if fingerprint(self.rows)!=fingerprint({r['slot']:r for r in self.data['requests']}):raise SandboxError('request_hash_changed','Request lookup changed independently.')
        for slot,row in self.rows.items():
            if fingerprint(row['prepared_request'])!=row['request_sha256'] or row['prepared_request']['model']!='gpt-4o-mini':raise SandboxError('request_hash_changed',slot)
        if list(self.rows)!=self.data['request_order'] or len(self.rows)!=8:raise SandboxError('scope_changed','Frozen order changed.')
        verify_public_preflight(self)
        for row in self.rows.values():schema_metrics(row['prepared_request']['text']['format']['schema'])
    def request(self,slot):
        self.verify()
        if slot not in self.rows:raise SandboxError('scope_violation','Only frozen initial strategy slots permitted.')
        return deepcopy(self.rows[slot])

def approval_template(manifest):
    return {'version':1,'approved':False,'approval_id':'OWNER-TO-PROVIDE-UNIQUE-ID','owner_attestation':'','manifest_sha256':manifest.hash,'implementation_sha256':implementation(),'environment':environment(),'public_preflight_sha256':preflight_hash(),'cap_nano':50_000_000,'mode':'live','preflight_reviewed_on':preflight()['reviewed_on'],'expires_utc':'2026-12-12T00:00:00+00:00'}
