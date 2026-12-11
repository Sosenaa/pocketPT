"""Single-host durable, append-only, fail-closed approval/spending journal."""
from contextlib import contextmanager
from copy import deepcopy
from datetime import datetime,timezone
import json,os,re,time
from pathlib import Path
from .manifest import ROOT,implementation,environment,TESTED_ENVIRONMENT,preflight,preflight_hash
from experiments.stage6d.contracts import SandboxError,canonical,fingerprint

LIVE_ROOT=ROOT/'.training-evaluation/stage6e-live-ledger'

class FileMutex:
    def __init__(self,path):self.path=path;self.file=None
    def acquire(self):
        self.file=open(self.path,'a+b');self.file.seek(0,2)
        if self.file.tell()==0:self.file.write(b'0');self.file.flush();os.fsync(self.file.fileno())
        self.file.seek(0)
        try:
            if os.name=='nt':
                import msvcrt
                msvcrt.locking(self.file.fileno(),msvcrt.LK_NBLCK,1)
            else:
                import fcntl
                fcntl.flock(self.file.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
        except OSError as e:self.file.close();self.file=None;raise SandboxError('execution_locked','Another process owns the pilot lock.') from e
        return self
    def close(self):
        if self.file:
            if os.name=='nt':
                import msvcrt
                self.file.seek(0);msvcrt.locking(self.file.fileno(),msvcrt.LK_UNLCK,1)
            else:
                import fcntl
                fcntl.flock(self.file.fileno(),fcntl.LOCK_UN)
            self.file.close();self.file=None

def durable_file(path,data):
    """Write once: no retry may overwrite evidence after a crash."""
    with open(path,'xb') as f:f.write(data);f.flush();os.fsync(f.fileno())

class Ledger:
    def __init__(self,root=LIVE_ROOT,*,offline=False):
        if type(offline) is not bool:raise ValueError('Explicit Boolean transport mode required.')
        self.root=Path(root).resolve();self.offline=offline
        if not self.root.is_relative_to((ROOT/'.training-evaluation').resolve()) or not self.root.name.startswith('stage6e'):raise ValueError('Confined Stage6E ledger required.')
        if not offline and self.root!=LIVE_ROOT.resolve():raise ValueError('Live execution has one canonical ledger directory.')
        self.root.mkdir(parents=True,exist_ok=True);self.path=self.root/'ledger.jsonl'
    def load(self):
        state={'runs':{}};previous='0'*64;seq=0
        if self.path.exists():
            raw=self.path.read_bytes()
            if not raw.endswith(b'\n'):raise SandboxError('ledger_corrupt','Torn journal tail; manual review required, no truncation/retry.')
            for line in raw.splitlines():
                try:
                    row=json.loads(line);payload={k:v for k,v in row.items() if k!='sha256'}
                    if row['sequence']!=seq+1 or row['previous']!=previous or fingerprint(payload)!=row['sha256']:raise ValueError('Hash chain mismatch.')
                    previous=row['sha256'];seq=row['sequence'];state=row['state']
                except (ValueError,KeyError,TypeError) as e:raise SandboxError('ledger_corrupt','Invalid durable journal; no dispatch.') from e
        return state,previous,seq
    def append(self,state,event):
        _,previous,seq=self.load();payload={'sequence':seq+1,'previous':previous,'event':event,'utc':datetime.now(timezone.utc).isoformat(),'state':deepcopy(state)}
        row={**payload,'sha256':fingerprint(payload)}
        with open(self.path,'ab') as f:f.write((canonical(row)+'\n').encode());f.flush();os.fsync(f.fileno())
    def inspect(self):
        lock=FileMutex(self.root/'execution.lock').acquire()
        try:return deepcopy(self.load()[0])
        finally:lock.close()
    def recover(self):
        lock=FileMutex(self.root/'execution.lock').acquire()
        try:
            state,_,_=self.load()
            for run in state['runs'].values():
                if run['status']=='active':run.update(status='interrupted',stop_reason='Process ended; pending reservations retained. No automatic continuation.')
            self.append(state,'recovery_inspection_only');return state
        finally:lock.close()
    def begin(self,approval,manifest):
        lock=FileMutex(self.root/'execution.lock').acquire()
        try:
            state,_,_=self.load();manifest.verify()
            if approval is None:raise SandboxError('approval_missing','Separate explicit owner approval is required.')
            required={'version','approved','approval_id','owner_attestation','manifest_sha256','implementation_sha256','environment','public_preflight_sha256','cap_nano','mode','preflight_reviewed_on','expires_utc'}
            if set(approval)!=required or approval['approved'] is not True or type(approval['version']) is not int or approval['version']!=1 or not isinstance(approval['approval_id'],str) or not re.fullmatch(r'[A-Za-z0-9_-]{8,80}',approval['approval_id']) or not isinstance(approval['owner_attestation'],str) or len(approval['owner_attestation'].strip())<10:raise SandboxError('approval_invalid','Complete explicit owner attestation required.')
            if approval['approval_id'] in state['runs']:raise SandboxError('approval_reused','Single-use approval already consumed.')
            if any(r['manifest_sha256']==manifest.hash for r in state['runs'].values()):raise SandboxError('scope_consumed','Frozen pilot already claimed; no replay after restart or new approval ID.')
            if approval['manifest_sha256']!=manifest.hash or approval['implementation_sha256']!=implementation() or approval['environment']!=environment():raise SandboxError('approval_scope_mismatch','Approval does not cover these exact inputs/code/environment.')
            if environment()!=TESTED_ENVIRONMENT or approval['public_preflight_sha256']!=preflight_hash() or approval['preflight_reviewed_on']!=preflight()['reviewed_on']:raise SandboxError('preflight_changed','Tested environment/public preflight changed or unreviewed.')
            if type(approval['cap_nano']) is not int or not 0<approval['cap_nano']<=manifest.data['cap_nano']:raise SandboxError('approval_invalid','Explicit bounded integer cap required.')
            expected='transport_free_test' if self.offline else 'live'
            if approval['mode']!=expected:raise SandboxError('approval_invalid','Offline approvals cannot authorise live execution.')
            now=datetime.now(timezone.utc)
            try:expiry=datetime.fromisoformat(approval['expires_utc'])
            except (TypeError,ValueError) as e:raise SandboxError('approval_invalid','Explicit timezone-aware expiry required.') from e
            if expiry.tzinfo is None or not now<expiry or approval['preflight_reviewed_on']!=now.date().isoformat() or now.date().isoformat()>=manifest.data['shutdown_date']:raise SandboxError('preflight_expired','Fresh reviewed preflight and unexpired pre-retirement approval required.')
            identity=approval['approval_id'];run={'approval':deepcopy(approval),'manifest_sha256':manifest.hash,'implementation_sha256':implementation(),'status':'active','requests':[],'cap_nano':approval['cap_nano'],'offline':self.offline,'stop_reason':None};state['runs'][identity]=run
            folder=self.root/identity;folder.mkdir(exist_ok=False);durable_file(folder/'approval.json',(canonical(approval)+'\n').encode());self.append(state,'approval_consumed_before_dispatch')
            return Session(self,state,identity,manifest,lock)
        except BaseException:lock.close();raise

class Session:
    def __init__(self,ledger,state,identity,manifest,lock):self.ledger=ledger;self.state=state;self.identity=identity;self.manifest=manifest;self.lock=lock;self.closed=False;self.approval_hash=fingerprint(state['runs'][identity]['approval'])
    @property
    def run(self):return self.state['runs'][self.identity]
    @property
    def folder(self):return self.ledger.root/self.identity
    def __enter__(self):return self
    def __exit__(self,typ,value,tb):
        try:
            if self.run['status']=='active':self.stop('interrupted','Process did not complete; do not resume or redispatch. '+(getattr(value,'code',type(value).__name__) if value else ''))
        finally:self.closed=True;self.lock.close()
    def active(self):
        if self.closed or self.lock.file is None or self.run['status']!='active':raise SandboxError('execution_stopped','Pilot is not active.')
        approval=self.run['approval'];now=datetime.now(timezone.utc)
        if fingerprint(approval)!=self.approval_hash or self.run['offline'] is not self.ledger.offline or approval['mode']!=('transport_free_test' if self.ledger.offline else 'live') or self.run['cap_nano']!=approval['cap_nano']:raise SandboxError('authority_changed','Approval/mode/cap changed after claim.')
        if now>=datetime.fromisoformat(approval['expires_utc']) or now.date().isoformat()!=approval['preflight_reviewed_on'] or now.date().isoformat()>=self.manifest.data['shutdown_date']:raise SandboxError('preflight_expired','Approval expired or preflight day changed; no further dispatch.')
        self.manifest.verify()
        if self.run['implementation_sha256']!=implementation():raise SandboxError('integrity_failure','Executable source changed during pilot.')
        if self.run['approval']['public_preflight_sha256']!=preflight_hash():raise SandboxError('integrity_failure','Public preflight changed during pilot.')
    def stop(self,status,reason):
        if self.closed or self.lock.file is None:raise SandboxError('execution_stopped','No owned execution lock.')
        self.run.update(status=status,stop_reason=reason);self.ledger.append(self.state,'pilot_stopped')
    def reserve(self,slot,*,kind='strategy'):
        self.active();row=self.manifest.request(slot)
        if kind!='strategy' or len(self.run['requests'])>=8 or slot!=self.manifest.data['request_order'][len(self.run['requests'])]:raise SandboxError('scope_violation','Duplicate, reordered, critique or repair request blocked.')
        if any(r['status']!='completed' for r in self.run['requests']):raise SandboxError('pending_reservation','An unresolved request blocks further dispatch.')
        ceiling=self.manifest.data['reservation_nano'];used=sum(r['accounted_nano'] for r in self.run['requests'])
        if used+ceiling>self.run['cap_nano']:self.stop('budget_stop','Remaining cap cannot reserve the next worst-case request.');raise SandboxError('budget_stop','No request sent.')
        r={'slot':slot,'request_sha256':row['request_sha256'],'status':'reserved','reserved_nano':ceiling,'accounted_nano':ceiling,'usage':None,'actual_paid_usd':0 if self.ledger.offline else None};self.run['requests'].append(r)
        durable_file(self.folder/(slot+'-request.json'),(canonical(row['prepared_request'])+'\n').encode());self.ledger.append(self.state,'reservation_fsynced_before_dispatch');return r
    def usage(self,r,usage):
        self.active()
        if r is not self.run['requests'][-1] or r['status']!='reserved':raise SandboxError('usage_invalid','Unknown/already reconciled reservation.')
        limits=self.manifest.data
        if not isinstance(usage,dict) or any(type(usage.get(k)) is not int or not 0<=usage[k]<=limit for k,limit in [('input_tokens',limits['input_limit']),('output_tokens',limits['output_limit'])]):raise SandboxError('usage_invalid','Missing or out-of-reservation token usage.')
        details=usage.get('input_tokens_details',{});cached=details.get('cached_tokens',0) if isinstance(details,dict) else None
        if type(cached) is not int or not 0<=cached<=usage['input_tokens']:raise SandboxError('usage_invalid','Invalid cached token usage.')
        total=usage.get('total_tokens',usage['input_tokens']+usage['output_tokens'])
        if type(total) is not int or total!=usage['input_tokens']+usage['output_tokens']:raise SandboxError('usage_invalid','Inconsistent total token usage.')
        rates=limits['rates_nano_per_token'];cost=(usage['input_tokens']-cached)*rates['input']+cached*rates['cached']+usage['output_tokens']*rates['output']
        if cost>r['reserved_nano']:raise SandboxError('usage_invalid','Usage-derived cost exceeds reserved maximum.')
        r.update(usage=deepcopy(usage),accounted_nano=cost,status='usage_reconciled',usage_derived_cost_nano=cost,usage_kind='simulated' if self.ledger.offline else 'provider_reported')
        self.ledger.append(self.state,'validated_usage_reconciled')
    def completed(self,r,result_hash):
        self.active()
        if r['status']!='usage_reconciled':raise SandboxError('pending_reservation','Usage must reconcile before slot completion.')
        r.update(status='completed',result_sha256=result_hash);self.ledger.append(self.state,'slot_completed')
