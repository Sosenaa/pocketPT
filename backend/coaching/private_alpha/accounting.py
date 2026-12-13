"""Unchanged reviewed Luna usage accounting, materialised without research imports."""
MODEL="gpt-6-luna"
OUTPUT=25000
CONTEXT=1050000
RESERVE=598125000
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
