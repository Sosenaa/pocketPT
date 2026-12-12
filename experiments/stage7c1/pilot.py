"""Pure Low/Medium request preparation and isolated strict usage accounting."""
from copy import deepcopy
from .protocol import task
from experiments.stage6d.contracts import canonical,fingerprint
from experiments.stage6e1.wire import metrics
MODEL='gpt-6-luna';EFFORTS=('low','medium');OUTPUT=25000;CONTEXT=1050000
RATES={'ordinary':100,'cached':10,'write_30m':125,'write_12h':250,'output':500} # nanoUSD/token
RESERVE=(CONTEXT*250*2+OUTPUT*500*3//2)*11//10
def request(authority,effort,feedback=None):
    if effort not in EFFORTS:raise ValueError('Only explicitly prepared Luna Low/Medium scopes.')
    t=task(authority,feedback);metrics(t.schema)
    options={'model':MODEL,'reasoning':{'effort':effort},'max_output_tokens':OUTPUT,'store':False,'service_tier':'default',
        'tools':[],'tool_choice':'none','instructions':t.instructions,'input':canonical(t.payload),
        'text':{'format':{'type':'json_schema','name':t.name,'strict':True,'schema':t.schema}}}
    b=len(canonical(options).encode())
    if b+4096+OUTPUT>CONTEXT:raise ValueError('Conservative context bound exceeded; no evidence truncation.')
    return options,{'request_sha256':fingerprint(options),'utf8_bytes':b,'conservative_input_token_bound':b+4096,
        'bound_is_not_billable_token_usage':True,'output_includes_reasoning':OUTPUT,'reservation_nano':RESERVE,'approved':False}

def cost(usage):
    """Separate reviewed benchmark dimensions; old live accounting stays intact."""
    def integer(v):return type(v) is int and v>=0
    if not isinstance(usage,dict) or set(usage)!={'input_tokens','output_tokens','total_tokens','input_tokens_details','output_tokens_details'}:raise ValueError('Unknown/missing usage dimensions.')
    i,o,total=[usage[k] for k in ('input_tokens','output_tokens','total_tokens')]
    if not all(integer(x) for x in (i,o,total)) or total!=i+o or i>CONTEXT or o>OUTPUT:raise ValueError('Invalid token totals.')
    inp=usage['input_tokens_details'];out=usage['output_tokens_details']
    if not isinstance(inp,dict) or not isinstance(out,dict) or set(inp)-{'cached_tokens','cache_write_tokens','cache_write_tokens_details'} or not {'cached_tokens','cache_write_tokens'}<=set(inp) or set(out)!={'reasoning_tokens'}:raise ValueError('Unreviewed detailed usage shape.')
    cached,writes,reason=inp['cached_tokens'],inp['cache_write_tokens'],out['reasoning_tokens'];ttl=inp.get('cache_write_tokens_details')
    if not all(integer(v) for v in (cached,writes,reason)) or cached+writes>i or reason>o:raise ValueError('Conflicting cache/reasoning totals.')
    if 'cache_write_tokens_details' not in inp and writes==0:ttl={'ttl_30m_tokens':0,'ttl_12h_tokens':0}
    if not isinstance(ttl,dict) or set(ttl)!={'ttl_30m_tokens','ttl_12h_tokens'} or not all(integer(v) for v in ttl.values()) or sum(ttl.values())!=writes:raise ValueError('Complete disjoint recognised cache TTLs required.')
    weighted=(i-cached-writes)*100+cached*10+ttl['ttl_30m_tokens']*125+ttl['ttl_12h_tokens']*250
    standard=weighted*(2 if i>272000 else 1)+o*500*(3 if i>272000 else 2)//2
    upper=(standard*11+9)//10
    if upper>RESERVE:raise ValueError('Usage exceeds full reserved bound.')
    return {'standard_usage_derived_nano':standard,'accounted_upper_nano':upper,'reasoning_in_output_total':reason,'actual_invoice_usd':None}
