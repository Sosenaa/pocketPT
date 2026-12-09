"""Opt-in evaluation transport: reserve before dispatch, retain every attempt.

No client is created here. The caller must explicitly authorise a fixed-mini live
process and supply its cap. Development fixtures can exercise the same transport.
"""
from copy import deepcopy
from datetime import datetime,timezone
import json
import time
from pathlib import Path
from threading import Lock
from evaluation_budget import EvaluationBudget


class EvaluationTransport:
    def __init__(self,client,budget,output,*,state=None):
        self.client=client;self.budget=budget;self.output=Path(output)
        self.state=state if state is not None else {'lock':Lock(),'attempts':[]}
        self.responses=self

    def with_options(self,**options):
        options['max_retries']=0
        client=self.client.with_options(**options) if hasattr(self.client,'with_options') else self.client
        return EvaluationTransport(client,self.budget,self.output,state=self.state)

    def write(self):
        self.output.parent.mkdir(parents=True,exist_ok=True)
        temporary=self.output.with_suffix('.pending')
        temporary.write_text(json.dumps({'attempts':self.state['attempts'],'budget':self.budget.summary()},indent=2)+'\n',encoding='utf-8')
        temporary.replace(self.output)

    def create(self,**options):
        started=time.monotonic()
        reservation=self.budget.reserve(options) # Includes in-flight requests.
        with self.state['lock']:
            record={'attempt':len(self.state['attempts'])+1,'model':'gpt-4o-mini',
                'task':options.get('text',{}).get('format',{}).get('name'),'status':'in_flight',
                'reserved_usd':reservation,'started_utc':datetime.now(timezone.utc).isoformat(),
                'synthetic_input':deepcopy(options)}
            self.state['attempts'].append(record);self.write()
        usage=None;error=None
        try:
            response=self.client.responses.create(**options)
            reported_usage=getattr(response,'usage',None)
            if hasattr(reported_usage,'model_dump'):reported_usage=reported_usage.model_dump()
            response_model=getattr(response,'model',None)
            with self.state['lock']:
                record.update(status='response_received',usage=reported_usage,response_model=response_model,
                    response_id=getattr(response,'id',None),request_id=getattr(response,'_request_id',None),
                    raw_output=getattr(response,'output_text',None),provider_status=getattr(response,'status',None))
            # The approved alias may report its documented mini snapshot; it
            # never authorises another family or an automatic fallback.
            if response_model not in ('gpt-4o-mini','gpt-4o-mini-2024-07-18'):
                self.budget.stop('Unexpected response model; billing is uncertain, reservation retained and further dispatch blocked.')
                raise ValueError('Unexpected provider response model; evaluation stopped without fallback.')
            usage=reported_usage
            return response
        except Exception as caught:
            error=caught
            with self.state['lock']:record.update(status='failed',error_type=type(caught).__name__,
                status_code=getattr(caught,'status_code',None),request_id=record.get('request_id') or getattr(caught,'request_id',None))
            raise
        finally:
            self.budget.finish(reservation,usage=usage,error=error)
            with self.state['lock']:
                record['finished_utc']=datetime.now(timezone.utc).isoformat();record['latency_seconds']=round(time.monotonic()-started,4);self.write()
