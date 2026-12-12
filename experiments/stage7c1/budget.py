"""Durable TRANSPORT-FREE scope simulation, separate initial/revision approvals."""
from copy import deepcopy
from pathlib import Path
from .evidence import OUT,read
from .pilot import RESERVE,cost,MODEL
from experiments.stage6e.ledger import FileMutex,durable_file
from experiments.stage6d.contracts import canonical,fingerprint
EXPECTED_CANDIDATE_OUTCOMES={'valid_pending_qualitative_review','valid_unresolved_qualitative_concerns','prescription_rejected','clarification_required','no_suitable_programme'}
class Journal:
    def __init__(self,root,manifest):
        self.root=Path(root).resolve();self.manifest=deepcopy(manifest);self.token=fingerprint(manifest)
        if not self.root.is_relative_to((OUT/'simulated-ledgers').resolve()):raise ValueError('Confined benchmark simulation required.')
        if manifest['operation'] not in ('initial','revision') or manifest['effort'] not in ('low','medium') or len(manifest['slots'])>4:raise ValueError('Separate bounded operation/effort manifest required.')
        if manifest['operation']=='revision' and any(not s.get('initial_response_sha256') for s in manifest['slots']):raise ValueError('Revision scope must bind retained initial responses; unresolved templates cannot execute.')
        self.root.mkdir(parents=True,exist_ok=True)
    def load(self):
        state=None;previous='0'*64;files=sorted(self.root.glob('event-*.json'))
        for n,p in enumerate(files,1):
            r=read(p);payload={k:v for k,v in r.items() if k!='sha256'}
            if r['sequence']!=n or r['previous']!=previous or fingerprint(payload)!=r['sha256']:raise ValueError('Journal corrupt; no reset.')
            state=r['state'];previous=r['sha256']
        return state,len(files),previous
    def change(self,fn):
        if fingerprint(self.manifest)!=self.token:raise ValueError('Frozen manifest changed.')
        lock=FileMutex(self.root/'execution.lock').acquire()
        try:
            state,n,previous=self.load();state=fn(deepcopy(state));r={'sequence':n+1,'previous':previous,'state':state};r['sha256']=fingerprint(r)
            durable_file(self.root/('event-'+str(n+1).zfill(4)+'.json'),(canonical(r)+'\n').encode());return state
        finally:lock.close()
    def claim(self,approval):
        def apply(state):
            if state is not None:raise ValueError('Consumed scope; no automatic reuse/resume.')
            if set(approval)!={'mode','approved','manifest_sha256','operation','effort','model','cap_nano'} or approval['mode']!='transport_free_test' or approval['approved'] is not True or approval['manifest_sha256']!=self.token or approval['operation']!=self.manifest['operation'] or approval['effort']!=self.manifest['effort'] or approval['model']!=MODEL:raise ValueError('Separate bound simulation grant required; never live authority.')
            if type(approval['cap_nano']) is not int or not 0<approval['cap_nano']<=2500000000:raise ValueError('Independent numeric operation/effort cap required.')
            return {'status':'active','approval':deepcopy(approval),'requests':[],'actual_paid_usd':0,'mode':'transport_free_test'}
        return self.change(apply)
    def reserve(self,slot):
        def apply(state):
            if not state or state['status']!='active':raise ValueError('No active scope.')
            rows=state['requests'];n=len(rows)
            if n>=len(self.manifest['slots']) or slot!=self.manifest['slots'][n]['id'] or any(r['status']!='completed' for r in rows):
                state.update(status='stopped',reason='Order/retry/pending-request violation.');return state
            if sum(r['accounted_nano'] for r in rows)+RESERVE>state['approval']['cap_nano']:
                state.update(status='stopped',reason='Full reservation unavailable.');return state
            rows.append({'id':slot,'status':'reserved','accounted_nano':RESERVE,'request_sha256':self.manifest['slots'][n]['request_sha256']});return state
        s=self.change(apply)
        if s['status']=='stopped':raise ValueError(s['reason'])
        return s
    def reconcile(self,usage):
        def apply(s):
            if not s or s['status']!='active' or not s['requests'] or s['requests'][-1]['status']!='reserved':raise ValueError('No pending owned request.')
            try:c=cost(usage)
            except (ValueError,TypeError,KeyError) as e:s.update(status='stopped',reason=str(e));return s
            s['requests'][-1].update(status='reconciled',cost=c,usage_kind='simulated',accounted_nano=c['accounted_upper_nano']);return s
        state=self.change(apply)
        if state['status']=='stopped':raise ValueError(state['reason'])
        return state
    def finish(self,outcome):
        def apply(s):
            if not s or s['status']!='active' or not s['requests']:raise ValueError('No active result.')
            if s['requests'][-1]['status']!='reconciled' or outcome not in EXPECTED_CANDIDATE_OUTCOMES:
                s.update(status='stopped',reason='Provider/integrity/accounting/implementation failure.');return s
            s['requests'][-1].update(status='completed',prescription_outcome=outcome)
            if len(s['requests'])==len(self.manifest['slots']):s['status']='completed'
            return s
        return self.change(apply)
