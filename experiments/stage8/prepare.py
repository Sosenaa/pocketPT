"""Write-once four-profile fresh-generation scope, UNGRANTED and transport-free."""
from pathlib import Path
from importlib.metadata import version
import platform
from .policy import ROOT,OUT,ORDER,VERSION,cases,preserve,read,save,sha
from .protocol import initial
from experiments.stage6d.contracts import fingerprint
from experiments.stage7c1.pilot import RESERVE

def sources():
    from experiments.stage7c2.manifest import sources as original
    return original()

def build():
    rows=[]
    for a in cases():
        options,measurement=initial(a);rows.append({'profile':a.id,'authority':a.state(),'authority_sha256':a.token,
            'original_athlete_schedule':a.original,'historical_caps_not_applied':a.original['reference']['cap'],
            'fresh_request':options,'measurement':measurement})
    return {'version':'stage8.fresh-low.preparation.1','scope':'stage8-simplified-fresh-low-v1','model':'gpt-6-luna','effort':'low','policy':VERSION,
        'order':list(ORDER),'rows':rows,'source_sha256':sources(),'environment':{'python':platform.python_version(),**{k:version(k) for k in ('openai','numpy','scipy')}},
        'max_provider_requests':8,'max_requests_per_profile':2,'max_tool_calls_per_profile':1,'output_tokens_per_request_including_reasoning':25000,
        'request_reservation_nano':RESERVE,'complete_pair_reservation_nano':2*RESERVE,'proposed_cap_nano':8*RESERVE,
        'approved':False,'paid_execution_ready':False,
        'operator_gap':'Existing Stage7C4 durable adapter is hard-bound to revision cases and request/diagnostic modules. New first/final/tool/assessor callbacks and this exact fresh manifest must be bound by a separately verified new ledger adapter before paid use. Do not patch the historical sender, reuse its grants or bypass reservations.',
        'continuation':'Exact initial input plus unchanged returned reasoning/function call and one correlated function_call_output; tools disabled; fresh final validation. Conditional body identity frozen before eventual separately authorised dispatch.',
        'gates':'Public CLOSED; private alpha UNGRANTED'}

def verify_manifest(m):
    if m!=build():raise ValueError('New policy/profile/source/request/environment identity changed.')
    preserve();return fingerprint(m)

def run():
    preserve();m=build();h=verify_manifest(m);save(OUT/'frozen/low-fresh-manifest.json',m)
    for row in m['rows']:
        save(OUT/'frozen/requests'/(row['profile']+'.json'),row['fresh_request'])
        save(OUT/'frozen/authorities'/(row['profile']+'.json'),row['authority'])
    save(OUT/'proposed-scope-UNGRANTED.json',{'manifest_sha256':h,'scope':m['scope'],'model':m['model'],'effort':'low','order':m['order'],
        'approved':False,'maximum_provider_requests':8,'request_reserve_usd':'0.598125','pair_reserve_usd':'1.196250','proposed_cap_usd':'4.785000',
        'reasoning_in_output_once':True,'no_retry_fallback_extra_tools_or_critique':True,'live_sender_not_implemented':True,
        'preconditions':'Separate owner scope/cap approval, minimal durable adapter binding verification/new freeze, same-day official public/source/runtime preflight and key availability without exposure. No automatic approval refresh.'})
    print('Four fresh Low requests frozen, UNGRANTED. Manifest '+h)

if __name__=='__main__':run()
