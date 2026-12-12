"""Confined durable TRANSPORT-FREE spending simulation, never live authority.

Reuses retained lock/durable-file and Luna accounting primitives. Original live
journals and single-use approvals are read-only historical evidence.
"""
from pathlib import Path
from copy import deepcopy
from .evidence import OUT,read
from experiments.stage6e.ledger import FileMutex,durable_file
from experiments.stage6d.contracts import canonical,fingerprint
from experiments.stage6e2.config import reservation,usage_cost,MODEL
ORDER=('P01','A01','P04','P05');PROPOSED_CAP=1250000000
class Simulation:
    def __init__(self,root,scope):
        self.root=Path(root).resolve();self.scope=scope
        if not self.root.is_relative_to((OUT/'pilot-simulations').resolve()):raise ValueError('Confined Stage7C transport-free root required.')
        self.root.mkdir(parents=True,exist_ok=True)
    def load(self):
        previous='0'*64;state=None;rows=sorted(self.root.glob('event-*.json'))
        for i,p in enumerate(rows):
            r=read(p);payload={k:v for k,v in r.items() if k!='sha256'}
            if r['sequence']!=i+1 or r['previous']!=previous or fingerprint(payload)!=r['sha256']:raise ValueError('Corrupt journal; no reset/recovery.')
            previous=r['sha256'];state=r['state']
        return state,len(rows),previous
    def change(self,fn):
        lock=FileMutex(self.root/'simulation.lock').acquire()
        try:
            state,n,previous=self.load();state=fn(deepcopy(state));r={'sequence':n+1,'previous':previous,'state':state};r['sha256']=fingerprint(r)
            durable_file(self.root/('event-'+str(n+1).zfill(4)+'.json'),(canonical(r)+'\n').encode());return state
        finally:lock.close()
    def claim(self,approval):
        def apply(state):
            if state is not None:raise ValueError('Single-use simulation already consumed; no resume.')
            if set(approval)!={'mode','approved','scope','model','effort','cap_nano'} or approval['mode']!='transport_free_test' or approval['approved'] is not True or approval['scope']!=self.scope or approval['model']!=MODEL or approval['effort']!='low':raise ValueError('Bound transport-free approval required; never live.')
            cap=approval['cap_nano']
            if type(cap) is not int or not 0<cap<=PROPOSED_CAP:raise ValueError('Explicit positive process cap required.')
            return {'mode':'transport_free_test','scope':self.scope,'approval':deepcopy(approval),'status':'active','requests':[],'paid_usd':0}
        return self.change(apply)
    def reserve(self,slot,request_sha):
        def apply(state):
            if not state or state['status']!='active' or state['scope']!=self.scope:raise ValueError('No active simulation scope.')
            rows=state['requests'];n=len(rows)
            if n>=len(ORDER) or slot!=ORDER[n] or any(r['status']!='completed' for r in rows):raise ValueError('No repeat, reorder, pending request, fallback or automatic retry.')
            reserved=reservation('low')
            if sum(r['accounted_nano'] for r in rows)+reserved>state['approval']['cap_nano']:raise ValueError('Cannot reserve full worst-case cost before simulated dispatch.')
            rows.append({'slot':slot,'request_sha256':request_sha,'status':'reserved','accounted_nano':reserved,'reserved_nano':reserved})
            return state
        return self.change(apply)
    def settle(self,usage):
        def apply(state):
            if not state or state['status']!='active' or not state['requests'] or state['requests'][-1]['status']!='reserved':raise ValueError('No pending owned request.')
            try:costs=usage_cost(usage,'low')
            except Exception as e:
                state.update(status='stopped',reason='Invalid simulated usage; reservation retained.',failure=str(e));return state
            state['requests'][-1].update(status='completed',usage_kind='simulated_only',usage=deepcopy(usage),accounted_nano=costs['accounted_upper_nano'])
            if len(state['requests'])==len(ORDER):state['status']='completed'
            return state
        result=self.change(apply)
        if result['status']=='stopped':raise ValueError(result['reason'])
        return result
    def stop(self,reason):
        def apply(state):
            if not state or state['status']!='active':raise ValueError('No active scope to stop.')
            state.update(status='stopped',reason=reason);return state
        return self.change(apply)
