"""Offline strategy-interface sandbox; no publication, live sender or repair."""
from .domain import Domain
from .provider import Adapter
from .bridge import construct

def run(context,provider,*,synthetic=False,constructor=None):
    if synthetic is not True:raise ValueError('Explicit synthetic input required.')
    adapter=Adapter(provider);base={'accepted':False,'ready_for_acceptance':False,'publication':None,'paid_calls':0,'synthetic':True,'qualitative_review':'not_performed'}
    try:
        d=Domain(context);compiled=adapter.get(d);result=construct(context,compiled,constructor=constructor)
    except Exception as e:
        return {**base,'status':'construction_bridge_rejected' if hasattr(e,'retained_construction') else 'interface_rejected','failure':{'code':getattr(e,'code','offline_execution_failure'),'type':type(e).__name__,'message':str(e),'details':getattr(e,'bridge_details',None)},'construction':getattr(e,'retained_construction',None),'provider_records':adapter.records}
    return {**base,**result,'provider_records':adapter.records}
