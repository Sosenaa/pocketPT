"""Candidate-specific pure configuration/accounting; production model untouched."""
from copy import deepcopy
from experiments.stage6d.contracts import SandboxError,canonical
from experiments.stage6e1.provider import request_options as v3_options

MODEL='gpt-6-luna'
EFFORTS=('low','medium')
OUTPUT_LIMITS={'low':25000,'medium':25000}
CONTEXT_LIMIT=1050000
RATES_NANO={'input':100,'cached':10,'cache_write':125,'output':500}
CAP_NANO=500000000

def options(p,effort):
    if effort not in EFFORTS:raise SandboxError('scope_violation','Only explicit Luna low or medium candidate scope permitted.')
    result,_=v3_options(p['domain']);result.update(model=MODEL,reasoning={'effort':effort},max_output_tokens=OUTPUT_LIMITS[effort],store=False,service_tier='default',tools=[],tool_choice='none')
    result['instructions']+=' The named session days are independent committed training days, not merely availability. Return a purpose for each; you cannot silently omit a committed day. Requested frequency and selected rest days are fixed outside this V3 response.'
    payload=__import__('json').loads(result['input']);payload['authoritative_day_commitment']={k:deepcopy(v) for k,v in p['contract'].items()};payload['selected_rest_days']=p['selected_rest_days'];result['input']=canonical(payload)
    if len(canonical(result).encode())>30000:raise SandboxError('request_too_large','No truncation or hidden request changes.')
    return result

def reservation(effort):
    if effort not in EFFORTS:raise SandboxError('scope_violation','Unsupported accounting configuration.')
    # Worst listed cache-write input; >272K full-request premiums; reserve 10%
    # regional premium conservatively. Context includes output but over-reserve.
    base=CONTEXT_LIMIT*RATES_NANO['cache_write']*2+OUTPUT_LIMITS[effort]*RATES_NANO['output']*3//2
    return (base*11+9)//10

def usage_cost(usage,effort):
    def integer(v):return type(v) is int and v>=0
    if not isinstance(usage,dict):raise SandboxError('usage_invalid','Provider usage required; retain reserve.')
    i=usage.get('input_tokens');o=usage.get('output_tokens');total=usage.get('total_tokens')
    if not all(integer(v) for v in (i,o,total)) or i>CONTEXT_LIMIT or o>OUTPUT_LIMITS[effort] or total!=i+o:raise SandboxError('usage_invalid','Missing/inconsistent/out-of-reservation token totals.')
    inp=usage.get('input_tokens_details');out=usage.get('output_tokens_details')
    if not isinstance(inp,dict) or not isinstance(out,dict):raise SandboxError('usage_invalid','Detailed input/output usage required for candidate accounting.')
    cached=inp.get('cached_tokens');writes=inp.get('cache_write_tokens');reason=out.get('reasoning_tokens')
    if not all(integer(v) for v in (cached,writes,reason)) or cached+writes>i or reason>o:raise SandboxError('usage_invalid','Invalid cache/write/reasoning split; never double-charge reasoning.')
    # Unknown billable dimensions cannot silently use these text-only prices.
    if set(usage)-{'input_tokens','output_tokens','total_tokens','input_tokens_details','output_tokens_details'} or set(inp)-{'cached_tokens','cache_write_tokens','cache_write_tokens_details'} or set(out)-{'reasoning_tokens'}:raise SandboxError('usage_invalid','Unreviewed usage dimensions; retain reservation.')
    ttl=inp.get('cache_write_tokens_details')
    if 'cache_write_tokens_details' not in inp and writes==0:
        ttl={'ttl_30m_tokens':0,'ttl_12h_tokens':0}
    if not isinstance(ttl,dict) or set(ttl)!={'ttl_30m_tokens','ttl_12h_tokens'} or not all(integer(v) for v in ttl.values()):raise SandboxError('usage_invalid','Recognised complete nonnegative integer cache TTL breakdown required.')
    if ttl['ttl_30m_tokens']+ttl['ttl_12h_tokens']!=writes:raise SandboxError('usage_invalid','Cache TTL counts must equal the disjoint aggregate cache-write count.')
    if ttl['ttl_12h_tokens']!=0:raise SandboxError('usage_invalid','12-hour cache writes are unsupported by the reviewed reservation/pricing scope.')
    weighted=(i-cached-writes)*100+cached*10+writes*125
    base=weighted*(2 if i>272000 else 1)+o*500*(3 if i>272000 else 2)//2
    conservative=(base*11+9)//10
    if conservative>reservation(effort):raise SandboxError('usage_invalid','Usage exceeds conservative reservation.')
    return {'standard_usage_derived_nano':base,'accounted_upper_nano':conservative,'reasoning_tokens_in_output_total':reason,'nonreasoning_output_token_remainder':o-reason,'regional_assumption':'Upper bound adds10%; actual invoice/region not verified','actual_invoice_usd':None}
