"""Opt-in frozen strategy dispatch; raw HTTP evidence precedes interpretation."""
from copy import deepcopy
import json,time
from .ledger import durable_file
from .manifest import implementation
from .prescription import context_for,construct,describe_strategy
from experiments.stage6d.contracts import SandboxError,parse,canonical,fingerprint
from experiments.stage6d.provider import decode

class LiveStrategyAdapter:
    def __init__(self,client_factory,*,constructor=None):self.factory=client_factory;self.constructor=constructor
    def dispatch(self,session,slot,*,kind='strategy'):
        from .fixtures import RecordedFactory
        if session.ledger.offline and type(self.factory) is not RecordedFactory:raise SandboxError('offline_transport_forbidden','Synthetic approval permits only recorded transport; no arbitrary factory.')
        session.active();row=session.manifest.request(slot);r=session.reserve(slot,kind=kind);start=time.perf_counter();client=None;raw_saved=False
        try:
            session.active();client=self.factory()
            if type(getattr(client,'max_retries',None)) is not int or client.max_retries!=0:raise SandboxError('retry_configuration','Automatic retries must be disabled.')
            if not session.ledger.offline and str(getattr(client,'base_url','')).rstrip('/')!='https://api.openai.com/v1':raise SandboxError('endpoint_configuration','Only the frozen standard API endpoint is permitted.')
            session.active() # Recheck expiry/scope after client setup, at dispatch boundary.
            response=client.responses.with_raw_response.create(**deepcopy(row['prepared_request']))
            body=response.http_response.content
            if not isinstance(body,bytes):raise SandboxError('raw_response_invalid','Exact raw HTTP bytes required.')
            durable_file(session.folder/(slot+'-response.raw'),body);raw_saved=True
            header=dict(response.http_response.headers)
            r.update(latency_seconds=time.perf_counter()-start,http_status=response.http_response.status_code,request_id=header.get('x-request-id'),raw_sha256=__import__('hashlib').sha256(body).hexdigest())
            session.ledger.append(session.state,'complete_raw_response_retained_before_interpretation')
            session.active()
            def unique_pairs(rows):
                result={}
                for k,v in rows:
                    if k in result:raise SandboxError('malformed_output','Duplicate provider-envelope field.')
                    result[k]=v
                return result
            try:value=json.loads(body,object_pairs_hook=unique_pairs)
            except (ValueError,UnicodeError) as e:raise SandboxError('malformed_output','Raw response is not valid JSON.') from e
            if not isinstance(value,dict):raise SandboxError('provider_response_invalid','Object response required.')
            r.update(response_id=value.get('id'),response_model=value.get('model'),provider_status=value.get('status'),reported_usage=deepcopy(value.get('usage')))
            session.ledger.append(session.state,'response_metadata_retained')
            if response.http_response.status_code!=200 or value.get('error'):
                error=value.get('error') or {};code='unsupported_schema' if isinstance(error,dict) and error.get('code')=='invalid_json_schema' else 'provider_error'
                raise SandboxError(code,'Provider error response; no retry.')
            if value.get('model') not in session.manifest.data['response_models']:raise SandboxError('unexpected_model','No fallback; reservation remains unresolved.')
            session.usage(r,value.get('usage'))
            if value.get('status')!='completed' or value.get('incomplete_details'):raise SandboxError('provider_incomplete','Incomplete response retained; no repair.')
            output=value.get('output');texts=[]
            if not isinstance(output,list) or not output:raise SandboxError('malformed_output','No complete response message.')
            for message in output:
                if message.get('type')!='message' or message.get('role')!='assistant' or message.get('status')!='completed':raise SandboxError('malformed_output','Unexpected response message/tool output.')
                for part in message.get('content',[]):
                    if part.get('type')=='refusal':raise SandboxError('provider_refusal','Refusal retained; no retry.')
                    if part.get('type')!='output_text' or not isinstance(part.get('text'),str):raise SandboxError('malformed_output','Unexpected content type.')
                    texts.append(part['text'])
            if len(texts)!=1:raise SandboxError('malformed_output','Exactly one complete strategy text required.')
            wire=parse(texts[0],row['prepared_request']['text']['format']['schema']);inp,ctx,pool=context_for(session.manifest,slot);strategy,v2=decode(wire,ctx,pool)
            durable_file(session.folder/(slot+'-strategy.json'),(canonical({'wire':wire,'normalized':strategy,'assessment':describe_strategy(strategy)})+'\n').encode())
            session.active();result=construct(session.manifest,slot,wire,constructor=self.constructor);session.active()
            result.update(mode='transport_free_test' if session.ledger.offline else 'live_strategy_only',provider_request_id=r.get('request_id'),provider_response_id=r.get('response_id'),manifest_sha256=session.manifest.hash)
            durable_file(session.folder/(slot+'-construction.json'),(canonical(result)+'\n').encode())
            from .comparison import compare
            previous=None
            if slot.endswith('-r2'):
                prior_slot=slot[:-1]+'1';prior_file=session.folder/(prior_slot+'-result.json')
                previous=json.loads(prior_file.read_text());prior=next(v for v in session.run['requests'] if v['slot']==prior_slot)
                if fingerprint(previous)!=prior.get('result_sha256'):raise SandboxError('integrity_failure','Prior repeat evidence changed.')
            result['baseline_comparison']=compare(session.manifest,slot,result,previous)
            durable_file(session.folder/(slot+'-result.json'),(canonical(result)+'\n').encode())
            if result['status']!='awaiting_qualitative_review':session.stop(result['status'],'Construction/quality did not reach review; no automatic repair.');return result
            session.completed(r,fingerprint(result));return result
        except BaseException as e:
            # APIStatusError exposes body bytes even when the raw SDK wrapper raises.
            http=getattr(e,'response',None)
            if not raw_saved and isinstance(getattr(http,'content',None),bytes):
                durable_file(session.folder/(slot+'-response.raw'),http.content);r['raw_sha256']=__import__('hashlib').sha256(http.content).hexdigest()
            r.update(status='failed_reconciled' if r.get('usage') is not None else 'failed_reservation_retained',failure={'code':getattr(e,'code','execution_failure'),'type':type(e).__name__,'request_id':getattr(e,'request_id',None),'status_code':getattr(e,'status_code',None)},total_execution_seconds=time.perf_counter()-start)
            r.setdefault('latency_seconds',time.perf_counter()-start)
            session.stop('stopped',r['failure']['code']);raise
        finally:
            if client is not None and hasattr(client,'close'):
                try:client.close()
                except Exception as e:
                    r['close_failure']=type(e).__name__;session.stop('stopped','Client close failure; no further dispatch.');raise
