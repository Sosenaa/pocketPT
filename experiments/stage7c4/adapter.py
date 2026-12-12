"""Exactly one forced check + one final response. No unbounded tool loop."""
from copy import deepcopy
import time
from .evidence import save,sha
from .requests import first,final,tool_call
from .diagnostics import check_programme_draft,final_assessment
from experiments.stage6e2.adapter import decode_envelope,response_text
from experiments.stage6d.contracts import fingerprint,canonical
from experiments.stage6e.ledger import durable_file
from experiments.stage7c1.pilot import MODEL,OUTPUT

class RecordedTransport:
    """Explicitly transport-free queue, never constructs an SDK or owns a key."""
    def __init__(self,replies):self.replies=deepcopy(replies);self.requests=[]
    def send(self,options):
        self.requests.append(deepcopy(options))
        if not self.replies:raise ValueError('Recorded response queue exhausted.')
        v=self.replies.pop(0)
        if isinstance(v,BaseException):raise v
        return 200,v if isinstance(v,bytes) else canonical(v).encode(),{'x-request-id':'recorded-only'}

def live_send(options):
    # Invoked only after claim and durable reservation, never during preparation.
    from openai import OpenAI
    client=OpenAI(max_retries=0,timeout=300,base_url='https://api.openai.com/v1')
    try:
        if client.max_retries!=0 or str(client.base_url).rstrip('/')!='https://api.openai.com/v1':raise ValueError('Unreviewed SDK settings.')
        r=client.responses.with_raw_response.create(**deepcopy(options));http=r.http_response
        return http.status_code,http.content,{'x-request-id':dict(http.headers).get('x-request-id')}
    finally:client.close()

def receive(s,attempt,phase,options,transport):
    s.active();q=s.reserve(attempt,phase,options);start=time.perf_counter()
    try:
        status,raw,headers=transport.send(options) if s.ledger.offline else live_send(options)
    except BaseException as e:
        http=getattr(e,'response',None)
        if isinstance(getattr(http,'content',None),bytes):durable_file(s.folder/(attempt['slot']+'-'+phase+'-response.raw'),http.content)
        raise
    if not isinstance(raw,bytes):raise ValueError('Exact raw HTTP bytes required.')
    durable_file(s.folder/(attempt['slot']+'-'+phase+'-response.raw'),raw)
    q.update(raw_sha256=sha(raw),provider_latency_seconds=time.perf_counter()-start,http_status=status,request_id=headers.get('x-request-id'))
    s.ledger.append(s.state,'raw_response_retained_before_parse')
    v=decode_envelope(raw);q.update(reported_usage=deepcopy(v.get('usage')),response_id=v.get('id'))
    s.ledger.append(s.state,'full_provider_usage_retained')
    if status!=200 or v.get('error') or v.get('model')!=MODEL or v.get('reasoning',{}).get('effort')!=s.manifest.data['effort'] or v.get('max_output_tokens')!=OUTPUT or v.get('service_tier') not in (None,'default') or not isinstance(v.get('id'),str) or not v['id']:raise ValueError('Provider identity/configuration/error; no retry.')
    if any(p is not q and p.get('response_id')==v['id'] for a in s.run['attempts'] for p in a['requests']):raise ValueError('Provider response replay/duplicate identity; no continuation.')
    s.reconcile(q,v.get('usage'))
    if v.get('status')!='completed' or v.get('incomplete_details'):raise ValueError('Incomplete/refused/ambiguous response; no continuation.')
    return v

def run_attempt(s,slot,transport=None):
    attempt=None;started=time.perf_counter()
    try:
        s.active()
        if s.ledger.offline and type(transport) is not RecordedTransport:raise ValueError('Synthetic approval permits exact recorded transport only.')
        if not s.ledger.offline and transport is not None:raise ValueError('Live sender cannot be injected.')
        case=s.manifest.case(slot);a=case['authority'];options,_=first(a,case['original'],s.manifest.data['effort'])
        expected=next(r for r in s.manifest.data['attempts'] if r['slot']==slot)
        if fingerprint(options)!=expected['measurement']['request_sha256']:raise ValueError('Frozen draft request changed.')
        if not a.screen['diagnostic_draft_permitted']:raise ValueError('Reported restrictions require caller review before prescribing.')
        attempt=s.begin(slot);v=receive(s,attempt,'draft',options,transport);call=tool_call(v)
        # Raw exact arguments persist before schema interpretation or calculation.
        durable_file(s.folder/(slot+'-tool-arguments.raw.json'),call['arguments'].encode())
        result=check_programme_draft(a,call['arguments'])
        save(s.folder/(slot+'-tool-result.json'),result)
        if result['status']!='checked':raise ValueError('Invalid diagnostic arguments or screening restriction; no subsequent request.')
        s.tool_completed(attempt,result)
        next_options=final(options,v,call,result,a)
        # Never trust a caller's favourable cached result: final assembly is bound
        # to this exact original, provider call, draft and freshly computed output.
        if attempt['tool_result_sha256']!=fingerprint(result):raise ValueError('Tool-result mutation.')
        value=receive(s,attempt,'final',next_options,transport);text=response_text(value)
        durable_file(s.folder/(slot+'-final-prescription.raw.txt'),text.encode())
        checked=final_assessment(a,text)
        checked.update(mode='transport_free_authored_demonstration' if s.ledger.offline else 'live_tool_assisted_revision',
            original_initial_request_sha256=expected['original_request_sha256'],original_initial_provider_sha256=expected['original_response_sha256'],
            draft_sha256=result['draft_sha256'],tool_call_id=call['call_id'],provider_requests=2,tool_calls=1,
            elapsed_seconds=time.perf_counter()-started,accepted=False,publication=None)
        if checked['status']=='scope_stopping_failure':raise ValueError('Final integrity failure.')
        save(s.folder/(slot+'-final-result.json'),checked);s.complete(attempt,checked);return checked
    except BaseException as e:
        if attempt is not None:attempt.update(failure={'type':type(e).__name__,'code':getattr(e,'code','operational_failure')})
        if not s.closed and s.lock.file is not None and s.run['status']=='active':s.stop('Operational/protocol/interruption failure; no automatic retry/resume.')
        raise
