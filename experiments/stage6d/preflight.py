"""Freeze future eight-call requests without any live sender or API credentials."""
from copy import deepcopy
import inspect
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'backend'));sys.path.insert(0,str(ROOT))
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from openai.resources.responses.responses import Responses
from .cases import cases
from .provider import prepare,request_options,INPUT_RESERVATION,MAX_OUTPUT,INPUT_NANO,OUTPUT_NANO
from .contracts import fingerprint


def prepare_pilot():
    lookup={r['case']:r for r in cases()};rows=[];module=default_registry().resolve('hypertrophy');sdk=set(inspect.signature(Responses.create).parameters)
    for name in ('BALANCED','LOWER','REGIONAL','BEGINNER'):
        inp=lookup[name]['context'];ctx=module.constraints(Request('hypertrophy',inp));pool=candidates(ctx);task=prepare(ctx,pool);options,sizes=request_options(task)
        assert set(options)<=sdk
        for repeat in (1,2):rows.append({'slot':name+'-r'+str(repeat),'input_sha256':fingerprint(inp),'prepared_request':deepcopy(options),'sizes':deepcopy(sizes),'request_sha256':fingerprint(options)})
    return {'version':'stage6e-pre-execution-1','frozen_on':'2026-12-11','authorised':False,'model':'gpt-4o-mini','strategy_requests':rows,'maximum_initial_calls':8,'automatic_retries':0,
        'live_critique_calls_in_scope':0,'repair_calls_in_scope':0,'proposed_process_cap_usd':.05,
        'per_inflight_reservation_usd':(INPUT_RESERVATION*INPUT_NANO+MAX_OUTPUT*OUTPUT_NANO)/1e9,
        'all_eight_full_context_cost_if_no_usage_reconciled_usd':8*(INPUT_RESERVATION*INPUT_NANO+MAX_OUTPUT*OUTPUT_NANO)/1e9,
        'reservation_behavior':'Only two full-context requests fit concurrently. Release unused reserve after valid usage, stop on any failure. Eight is a maximum, not permission to overrun cap to finish.',
        'sdk_request_keywords_checked':True,'remote_model_schema_acceptance_checked':False,'exact_billable_token_counts_verified':False,
        'execution_blockers':['Separate explicit owner spending/scope approval missing.','Model deprecated; public shutdown listing 2027-01-14. Fresh approved model/account availability preflight required; no fallback.','No authenticated schema or usage verification; exact billable tokens unknown.','Qualified coaching review and integration acceptance remain pending.'],
        'stop_conditions':['forbidden or invalid strategy','provider refusal/incomplete/error','budget cannot reserve worst-case request','unexpected validation failure','usage cannot reconcile','model or public-pricing assumptions changed','no automatic live critique/repair expansion']}
