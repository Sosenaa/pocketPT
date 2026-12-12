"""Stage7C4 two-request flow bound to fresh requests; receive/sender unchanged."""
import time
from .binding import first,final,diagnostic,final_assessment,save
from experiments.stage7c4.adapter import receive,RecordedTransport,live_send
from experiments.stage7c4.requests import tool_call
from experiments.stage6e2.adapter import response_text
from experiments.stage6e.ledger import durable_file
from experiments.stage6d.contracts import fingerprint

def run_attempt(s,slot,transport=None):
    attempt=None;started=time.perf_counter()
    try:
        s.active()
        if s.ledger.offline and type(transport) is not RecordedTransport:raise ValueError('Synthetic approval permits exact recorded transport only.')
        if not s.ledger.offline and transport is not None:raise ValueError('Live sender cannot be injected.')
        a=s.manifest.case(slot);options,_=first(a);expected=next(r for r in s.manifest.data['attempts'] if r['slot']==slot)
        if fingerprint(options)!=expected['measurement']['request_sha256']:raise ValueError('Frozen draft request changed.')
        if not a.screen['diagnostic_draft_permitted']:raise ValueError('Reported restrictions require caller review before prescribing.')
        attempt=s.begin(slot);v=receive(s,attempt,'draft',options,transport);call=tool_call(v)
        durable_file(s.folder/(slot+'-tool-arguments.raw.json'),call['arguments'].encode())
        result=diagnostic(a,call['arguments']);save(s.folder/(slot+'-tool-result.json'),result)
        if result['status']!='checked':raise ValueError('Invalid diagnostic arguments; no subsequent request.')
        s.tool_completed(attempt,result);next_options=final(a,options,v,result)
        if attempt['tool_result_sha256']!=fingerprint(result):raise ValueError('Tool-result mutation.')
        value=receive(s,attempt,'final',next_options,transport);text=response_text(value)
        durable_file(s.folder/(slot+'-final-prescription.raw.txt'),text.encode());checked=final_assessment(a,text)
        checked.update(mode='transport_free_authored_demonstration' if s.ledger.offline else 'live_fresh_tool_assisted',
            authority_sha256=a.token,draft_sha256=result['draft_sha256'],tool_call_id=call['call_id'],provider_requests=2,tool_calls=1,
            elapsed_seconds=time.perf_counter()-started,accepted=False,publication=None)
        save(s.folder/(slot+'-final-result.json'),checked);s.complete(attempt,checked);return checked
    except BaseException as e:
        if attempt is not None:attempt.update(failure={'type':type(e).__name__,'code':getattr(e,'code','operational_failure')})
        if not s.closed and s.lock.file is not None and s.run['status']=='active':s.stop('Operational/protocol/interruption failure; no automatic retry/resume.')
        raise
