"""Transport-free HTTP-shaped recordings. Never a real provider client."""
from copy import deepcopy
import json
from types import SimpleNamespace
from experiments.stage6d.cases import cases

def wire_for(slot):return deepcopy(next(r['strategy'] for r in cases() if r['case']==slot.rsplit('-r',1)[0]))
def response_for(slot):
    return {'id':'resp_synthetic_'+slot,'model':'gpt-4o-mini-2024-07-18','status':'completed','error':None,'incomplete_details':None,'usage':{'input_tokens':4000,'output_tokens':400,'total_tokens':4400,'input_tokens_details':{'cached_tokens':0}},'output':[{'type':'message','role':'assistant','status':'completed','content':[{'type':'output_text','text':json.dumps(wire_for(slot))}]}]}

class RecordedClient:
    max_retries=0
    def __init__(self,value,callback=None,status=200,error=None):
        self.calls=[];self.value=value;self.callback=callback;self.status=status;self.error=error;self.closed=False
        self.responses=SimpleNamespace(with_raw_response=SimpleNamespace(create=self.create))
    def create(self,**options):
        self.calls.append(deepcopy(options))
        if self.callback:self.callback(options)
        if self.error:raise self.error
        body=self.value if isinstance(self.value,bytes) else json.dumps(self.value).encode()
        return SimpleNamespace(http_response=SimpleNamespace(content=body,headers={'x-request-id':'req_synthetic'},status_code=self.status))
    def close(self):self.closed=True

class RecordedFactory:
    """Explicit test transport authority; never constructs the SDK."""
    def __init__(self,client):
        if type(client) is not RecordedClient:raise TypeError('Exact recorded transport required.')
        self.client=client;self.call_count=0
    def __call__(self):self.call_count+=1;return self.client
    def assert_not_called(self):
        if self.call_count:raise AssertionError('Recorded factory was unexpectedly called.')
