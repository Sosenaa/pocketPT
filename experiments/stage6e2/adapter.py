"""Opt-in Responses V3 adapter: no SDK/client construction at import time."""
from copy import deepcopy
import json,time
from experiments.stage6e.ledger import durable_file
from experiments.stage6d.contracts import SandboxError,canonical,fingerprint
from .schedule import plan,compile_for_plan,construct_for_plan
from .config import MODEL

def decode_envelope(body):
    def unique(rows):
        d={}
        for k,v in rows:
            if k in d:raise SandboxError('malformed_output','Duplicate provider envelope key.')
            d[k]=v
        return d
    def nonfinite(_):raise SandboxError('malformed_output','Nonfinite provider value.')
    try:r=json.loads(body,object_pairs_hook=unique,parse_constant=nonfinite)
    except (ValueError,TypeError,UnicodeError) as e:raise SandboxError('malformed_output','Provider response not valid finite JSON.') from e
    if not isinstance(r,dict):raise SandboxError('malformed_output','Object provider response required.')
    return r

def response_text(value):
    if value.get('status')!='completed' or value.get('incomplete_details'):raise SandboxError('provider_incomplete','Reasoning/output budget exhausted or response incomplete; retain partial output, no repair.')
    rows=value.get('output');texts=[]
    if not isinstance(rows,list) or not rows:raise SandboxError('malformed_output','Completed assistant response required.')
    for item in rows:
        if not isinstance(item,dict):raise SandboxError('malformed_output','Unexpected output item.')
        if item.get('type')=='reasoning':
            # Retain returned envelope; never request, reconstruct or interpret
            # private reasoning. Public summary text is not coaching evidence.
            if set(item)-{'id','type','summary','content','encrypted_content','status'}:raise SandboxError('malformed_output','Unreviewed reasoning envelope.')
            continue
        if item.get('type')!='message' or item.get('role')!='assistant' or item.get('status')!='completed':raise SandboxError('malformed_output','Tool calls/fallback or unexpected output forbidden.')
        for part in item.get('content',[]):
            if part.get('type')=='refusal':raise SandboxError('provider_refusal','Refusal retained; stop this scope.')
            if part.get('type')!='output_text' or not isinstance(part.get('text'),str):raise SandboxError('malformed_output','Unexpected assistant content.')
            texts.append(part['text'])
    if len(texts)!=1:raise SandboxError('malformed_output','Exactly one complete strategy text required.')
    return texts[0]

class Adapter:
    def __init__(self,factory,*,constructor=None):self.factory=factory;self.constructor=constructor
    def dispatch(self,session,slot):
        from experiments.stage6e.fixtures import RecordedFactory
        if session.ledger.offline and type(self.factory) is not RecordedFactory:raise SandboxError('offline_transport_forbidden','Only exact transport-free recording factory in offline mode.')
        session.active();row=session.manifest.request(slot);reservation=session.reserve(slot);started=time.perf_counter();client=None;raw_saved=False
        try:
            session.active();client=self.factory()
            if type(getattr(client,'max_retries',None)) is not int or client.max_retries!=0:raise SandboxError('retries_forbidden','SDK retries must be zero.')
            if not session.ledger.offline and str(getattr(client,'base_url','')).rstrip('/')!='https://api.openai.com/v1':raise SandboxError('endpoint_configuration','Only reviewed standard Responses endpoint.')
            session.active();response=client.responses.with_raw_response.create(**deepcopy(row['prepared_request']));raw=response.http_response.content
            if not isinstance(raw,bytes):raise SandboxError('raw_response_invalid','Exact HTTP bytes required.')
            durable_file(session.folder/(slot+'-response.raw'),raw);raw_saved=True
            reservation.update(latency_seconds=time.perf_counter()-started,http_status=response.http_response.status_code,request_id=dict(response.http_response.headers).get('x-request-id'),raw_sha256=__import__('hashlib').sha256(raw).hexdigest());session.ledger.append(session.state,'raw_response_retained_before_interpretation')
            value=decode_envelope(raw);reservation.update(response_id=value.get('id'),response_model=value.get('model'),reported_usage=deepcopy(value.get('usage')));session.ledger.append(session.state,'provider_metadata_retained')
            if response.http_response.status_code!=200 or value.get('error'):raise SandboxError('provider_error','Provider error retained; no automatic retry or fallback.')
            if value.get('model')!=MODEL:raise SandboxError('unexpected_model','Unreviewed alias/snapshot/model; retain reservation and stop.')
            if value.get('service_tier') not in (None,'default'):raise SandboxError('unexpected_service_tier','Unreviewed premium/tier; retain reserve and stop.')
            session.reconcile(reservation,value.get('usage'));text=response_text(value);p=plan(row['athlete'],row['schedule']);compiled=compile_for_plan(p,text)
            durable_file(session.folder/(slot+'-compiled.json'),(canonical(compiled)+'\n').encode());session.active()
            result=construct_for_plan(p,compiled,constructor=self.constructor);result.update(mode='transport_free_test' if session.ledger.offline else 'live_initial_strategy',scope=session.manifest.data['scope'],effort=session.manifest.data['effort'],model=MODEL,accepted=False,ready_for_acceptance=False,publication=None,qualitative_review='not_performed',paid_calls=0 if session.ledger.offline else 1)
            durable_file(session.folder/(slot+'-result.json'),(canonical(result)+'\n').encode());session.active()
            if result['status']!='awaiting_qualitative_review':reservation['status']='failed_reconciled';session.stop('stopped',result['status']);return result
            session.completed(reservation,result);return result
        except BaseException as e:
            http=getattr(e,'response',None)
            if not raw_saved and isinstance(getattr(http,'content',None),bytes):durable_file(session.folder/(slot+'-response.raw'),http.content)
            reservation.update(status='failed_reconciled' if 'cost' in reservation else 'failed_reservation_retained',failure={'code':getattr(e,'code','execution_failure'),'type':type(e).__name__},total_execution_seconds=time.perf_counter()-started)
            session.stop('stopped',reservation['failure']['code']);raise
        finally:
            if client is not None and hasattr(client,'close'):
                try:client.close()
                except BaseException:
                    session.stop('stopped','client_close_failure');raise

def live_client_factory():
    # Only a separately approved operator may use this after successful claim.
    from openai import OpenAI
    return OpenAI(max_retries=0,timeout=180,base_url='https://api.openai.com/v1')
