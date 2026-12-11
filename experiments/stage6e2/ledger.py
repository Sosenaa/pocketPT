"""Separate fail-closed model/reasoning-specific durable approval journal."""
from copy import deepcopy
from datetime import datetime,timezone
from pathlib import Path
import json,re
from experiments.stage6e.ledger import FileMutex,durable_file
from experiments.stage6d.contracts import SandboxError,fingerprint,canonical
from experiments.stage6e1.domain import ROOT
from .config import CAP_NANO,usage_cost,MODEL
from .manifest import implementation,approval_template

LIVE_ROOT=ROOT/'.training-evaluation/stage6e2-luna-live-ledger'

class Ledger:
    def __init__(self,root=LIVE_ROOT,*,offline=False):
        self.root=Path(root).resolve();self.offline=offline
        if type(offline) is not bool or not self.root.is_relative_to((ROOT/'.training-evaluation').resolve()) or not self.root.name.startswith('stage6e2-'):raise ValueError('Confined new Stage6E2 journal required.')
        if not offline and self.root!=LIVE_ROOT.resolve():raise ValueError('Live approvals have one separate canonical Stage6E2 journal.')
        self.root.mkdir(parents=True,exist_ok=True);self.path=self.root/'ledger.jsonl'
    def load(self):
        state={'runs':{}};previous='0'*64;seq=0
        if self.path.exists():
            data=self.path.read_bytes()
            if not data.endswith(b'\n'):raise SandboxError('journal_corrupt','Interrupted tail retained; no automatic recovery/reset.')
            for raw in data.splitlines():
                try:
                    r=json.loads(raw);payload={k:v for k,v in r.items() if k!='sha256'}
                    if r['sequence']!=seq+1 or r['previous']!=previous or fingerprint(payload)!=r['sha256']:raise ValueError('hash chain')
                    state=r['state'];seq=r['sequence'];previous=r['sha256']
                except (ValueError,KeyError,TypeError) as e:raise SandboxError('journal_corrupt','Invalid journal retained; do not reset.') from e
        return state,seq,previous
    def append(self,state,event):
        _,seq,previous=self.load();r={'sequence':seq+1,'previous':previous,'event':event,'state':deepcopy(state)};r['sha256']=fingerprint(r)
        with open(self.path,'ab') as f:f.write((canonical(r)+'\n').encode());f.flush();__import__('os').fsync(f.fileno())
    def claim(self,m,approval,*,key_available=False):
        lock=FileMutex(self.root/'execution.lock').acquire()
        try:
            m.verify();state,_,_=self.load();a=deepcopy(approval);now=datetime.now(timezone.utc)
            template=approval_template(m,offline=self.offline)
            if not isinstance(a,dict) or set(a)!=set(template) or type(a['version']) is not int or a['version']!=1 or a['approved'] is not True:raise SandboxError('approval_required','Explicit new owner approval and numeric cap required.')
            for k in ('mode','manifest_sha256','scope','model','effort','implementation_sha256','preflight_sha256'):
                if a[k]!=template[k]:raise SandboxError('approval_mismatch','Approval must bind exact model/effort/manifest/source/preflight.')
            if type(a['cap_nano']) is not int or not 0<a['cap_nano']<=CAP_NANO:raise SandboxError('approval_invalid','Separate bounded scope spending cap required.')
            identity=a['approval_id']
            if not isinstance(identity,str) or not re.fullmatch(r'stage6e2-[a-zA-Z0-9-]{8,100}',identity) or identity in state['runs']:raise SandboxError('approval_reuse','Unique unconsumed Stage6E2 approval required; historical approvals forbidden.')
            if not isinstance(a['owner_attestation'],str) or len(a['owner_attestation'])<20:raise SandboxError('approval_required','Owner scope/cap attestation required.')
            try:expiry=datetime.fromisoformat(a['expires_utc'])
            except (ValueError,TypeError) as e:raise SandboxError('approval_invalid','Timezone-aware expiry required.') from e
            if expiry.tzinfo is None or expiry<=now or a['preflight_reviewed_on']!=now.date().isoformat() or a['preflight_reviewed_on']!=m.data['public_preflight']['reviewed_on']:raise SandboxError('preflight_expired','Fresh same-day public preflight and approval required.')
            if not self.offline and key_available is not True:raise SandboxError('key_unavailable','Verify key availability without exposing credentials before consuming approval.')
            run={'approval':a,'status':'active','requests':[],'stop_reason':None,'offline':self.offline};state['runs'][identity]=run
            folder=self.root/identity;folder.mkdir(exist_ok=False);durable_file(folder/'approval.json',(canonical(a)+'\n').encode());self.append(state,'new_scope_approval_consumed')
            return Session(self,m,state,identity,lock)
        except BaseException:lock.close();raise

class Session:
    def __init__(self,ledger,m,state,identity,lock):self.ledger=ledger;self.manifest=m;self.state=state;self.identity=identity;self.lock=lock;self.closed=False;self.authority=fingerprint(self.run['approval'])
    @property
    def run(self):return self.state['runs'][self.identity]
    @property
    def folder(self):return self.ledger.root/self.identity
    def __enter__(self):return self
    def __exit__(self,typ,value,tb):
        try:
            if self.run['status']=='active':self.stop('interrupted','No automatic resume or redispatch after interruption.')
        finally:self.closed=True;self.lock.close()
    def active(self):
        a=self.run['approval'];now=datetime.now(timezone.utc)
        if self.closed or self.lock.file is None or self.run['status']!='active':raise SandboxError('execution_stopped','No active owned scope.')
        if fingerprint(a)!=self.authority or self.run['offline'] is not self.ledger.offline or a['mode']!=('transport_free_test' if self.ledger.offline else 'live'):raise SandboxError('authority_changed','Approval/mode cannot change after claim.')
        if fingerprint(self.state)!=fingerprint(self.ledger.load()[0]):raise SandboxError('state_changed','Runtime spending state differs from durable authority.')
        if now>=datetime.fromisoformat(a['expires_utc']) or now.date().isoformat()!=a['preflight_reviewed_on']:raise SandboxError('preflight_expired','Approval expired or preflight day changed.')
        self.manifest.verify()
    def stop(self,status,reason):
        if self.closed or self.lock.file is None:raise SandboxError('execution_stopped','No owned lock for journal mutation.')
        self.run.update(status=status,stop_reason=reason);self.ledger.append(self.state,'scope_stopped')
    def reserve(self,slot):
        self.active();rows=self.run['requests'];d=self.manifest.data
        if len(rows)>=8 or slot!=d['requests'][len(rows)]['slot'] or any(r['status']!='completed' for r in rows):raise SandboxError('scope_violation','No reordered/repeated/pending/repair/fallback request.')
        ceiling=d['reservation_nano']
        if sum(r['accounted_nano'] for r in rows)+ceiling>self.run['approval']['cap_nano']:self.stop('budget_stop','Cannot reserve full worst-case input/reasoning/output cost.');raise SandboxError('budget_stop','No dispatch permitted.')
        row=self.manifest.request(slot);r={'slot':slot,'request_sha256':row['request_sha256'],'status':'reserved','reserved_nano':ceiling,'accounted_nano':ceiling,'actual_invoice_usd':0 if self.ledger.offline else None};rows.append(r)
        durable_file(self.folder/(slot+'-request.json'),(canonical(row['prepared_request'])+'\n').encode());self.ledger.append(self.state,'reservation_fsynced_before_dispatch');return r
    def reconcile(self,r,usage):
        self.active()
        if r is not self.run['requests'][-1] or r['status']!='reserved':raise SandboxError('usage_invalid','Unknown or already reconciled request.')
        costs=usage_cost(usage,self.manifest.data['effort']);r.update(status='usage_reconciled',reported_usage=deepcopy(usage),usage_kind='simulated' if self.ledger.offline else 'provider_reported',cost=costs,accounted_nano=costs['accounted_upper_nano']);self.ledger.append(self.state,'usage_reconciled')
    def completed(self,r,result):
        self.active()
        if r['status']!='usage_reconciled':raise SandboxError('usage_invalid','Usage required before completion.')
        r.update(status='completed',result_sha256=fingerprint(result));self.ledger.append(self.state,'initial_slot_completed')
        if len(self.run['requests'])==8:self.stop('complete_awaiting_review','Scope finished; no acceptance, next scope requires independent approval.')
