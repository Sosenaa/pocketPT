"""Durable paired reservations. Transport-free roots never authorise live calls."""
from copy import deepcopy
from datetime import datetime,timezone
from pathlib import Path
import re,os
from .evidence import ROOT,OUT
from .manifest import approval_template,PAIR_RESERVE,SCOPE_CAP
from experiments.stage7c1.pilot import RESERVE,cost
from experiments.stage6e.ledger import FileMutex,durable_file
from experiments.stage6e2.adapter import decode_envelope
from experiments.stage6d.contracts import fingerprint,canonical

LIVE=ROOT/'.training-evaluation/stage7c4-live-ledger'
class Ledger:
    def __init__(self,root=LIVE,offline=False):
        self.root=Path(root).resolve();self.offline=offline;self.path=self.root/'ledger.jsonl'
        if type(offline) is not bool or (offline and not self.root.is_relative_to((OUT/'simulated-ledgers').resolve())) or (not offline and self.root!=LIVE.resolve()):raise ValueError('Separate confined canonical mode required.')
    def load(self):
        state={'runs':{}};seq=0;previous='0'*64
        if self.path.exists():
            raw=self.path.read_bytes()
            if not raw.endswith(b'\n'):raise ValueError('Torn journal retained; no resume/reset.')
            for line in raw.splitlines():
                r=decode_envelope(line);p={k:v for k,v in r.items() if k!='sha256'}
                if r['sequence']!=seq+1 or r['previous']!=previous or fingerprint(p)!=r['sha256']:raise ValueError('Corrupt journal.')
                state=r['state'];seq=r['sequence'];previous=r['sha256']
        return state,seq,previous
    def append(self,state,event):
        _,seq,previous=self.load();r={'sequence':seq+1,'previous':previous,'event':event,'state':deepcopy(state),'utc':datetime.now(timezone.utc).isoformat()};r['sha256']=fingerprint(r)
        with self.path.open('ab') as f:f.write((canonical(r)+'\n').encode());f.flush();os.fsync(f.fileno())
    def claim(self,m,approval,key_available=False):
        m.verify();t=approval_template(m,self.offline);a=deepcopy(approval);now=datetime.now(timezone.utc)
        if not isinstance(a,dict) or set(a)!=set(t) or a['approved'] is not True or a['version']!=1:raise ValueError('Explicit new approval required.')
        for k in ('manifest_sha256','effort','scope','model','mode','reviewed_on'):
            if a[k]!=t[k]:raise ValueError('Wrong scope/mode/model/source/preflight approval.')
        if type(a['cap_nano']) is not int or not 0<a['cap_nano']<=SCOPE_CAP:raise ValueError('Independent bounded cap required.')
        if not isinstance(a['approval_id'],str) or not re.fullmatch(r'stage7c4-[A-Za-z0-9_-]{8,100}',a['approval_id']) or len(a['owner_attestation'].strip())<20:raise ValueError('New owner attestation and unique ID required.')
        expiry=datetime.fromisoformat(a['expires_utc'])
        if expiry.tzinfo is None or expiry<=now or now.date().isoformat()!=a['reviewed_on']:raise ValueError('Same-day preflight and unexpired approval required.')
        if not self.offline and key_available is not True:raise ValueError('Key availability not verified; no approval consumed.')
        self.root.mkdir(parents=True,exist_ok=True);lock=FileMutex(self.root/'execution.lock').acquire()
        try:
            state,_,_=self.load()
            if any(r['status']=='active' or r['approval']['scope']==a['scope'] or r['approval']['manifest_sha256']==m.hash for r in state['runs'].values()):raise ValueError('Consumed/conflicting scope; no aliases or automatic resume.')
            if a['approval_id'] in state['runs']:raise ValueError('Approval ID consumed.')
            folder=self.root/a['approval_id'];folder.mkdir(exist_ok=False);durable_file(folder/'approval.json',(canonical(a)+'\n').encode())
            state['runs'][a['approval_id']]={'approval':a,'status':'active','attempts':[],'offline':self.offline};self.append(state,'single_use_scope_consumed')
            return Session(self,m,state,a['approval_id'],lock)
        except BaseException:lock.close();raise

class Session:
    def __init__(self,l,m,state,identity,lock):self.ledger=l;self.manifest=m;self.state=state;self.identity=identity;self.lock=lock;self.closed=False;self.approval_sha=fingerprint(self.run['approval'])
    @property
    def run(self):return self.state['runs'][self.identity]
    @property
    def folder(self):return self.ledger.root/self.identity
    def __enter__(self):return self
    def __exit__(self,*args):
        try:
            if self.run['status']=='active':self.stop('Interrupted; no automatic resume or reservation release.')
        finally:self.closed=True;self.lock.close()
    def active(self):
        if self.closed or self.lock.file is None or self.run['status']!='active' or fingerprint(self.run['approval'])!=self.approval_sha or self.run['offline'] is not self.ledger.offline or fingerprint(self.state)!=fingerprint(self.ledger.load()[0]):raise ValueError('No active intact owned scope.')
        now=datetime.now(timezone.utc);a=self.run['approval']
        if now>=datetime.fromisoformat(a['expires_utc']) or now.date().isoformat()!=a['reviewed_on']:raise ValueError('Expired scope/preflight.')
        self.manifest.verify()
    def stop(self,reason):
        self.run.update(status='stopped',reason=reason);self.ledger.append(self.state,'scope_terminal_no_resume')
    def begin(self,slot):
        self.active();rows=self.run['attempts'];expected=self.manifest.data['attempts']
        if len(rows)>=2 or slot!=expected[len(rows)]['slot'] or any(r['status']!='completed' for r in rows):self.stop('Order/repeat/recursive attempt forbidden.');raise ValueError('No authorised next attempt.')
        used=sum(sum(q['accounted_nano'] for q in r['requests'])+r['remaining_pair_reservation'] for r in rows)
        if used+PAIR_RESERVE>self.run['approval']['cap_nano']:self.stop('Cannot reserve both requests of a complete bounded pair.');raise ValueError('Budget stop before dispatch.')
        r={'slot':slot,'status':'reserved','remaining_pair_reservation':PAIR_RESERVE,'requests':[],'tool_calls':0};rows.append(r);self.ledger.append(self.state,'whole_pair_reserved_before_first_dispatch');return r
    def reserve(self,attempt,phase,options):
        self.active()
        if attempt is not self.run['attempts'][-1] or attempt['status']!='reserved' or phase!=('draft','final')[min(len(attempt['requests']),1)] or len(attempt['requests'])>=2 or any(q['status']!='reconciled' for q in attempt['requests']) or attempt['remaining_pair_reservation']<RESERVE:raise ValueError('Two exact serial requests only.')
        if phase=='final' and attempt['tool_calls']!=1:raise ValueError('Exactly one valid diagnostic call required before finalisation.')
        from .requests import first,final,tool_call
        from .evidence import read,sha
        c=self.manifest.case(attempt['slot']);expected,_=first(c['authority'],c['original'],self.manifest.data['effort'])
        if phase=='final':
            raw=(self.folder/(attempt['slot']+'-draft-response.raw')).read_bytes()
            if sha(raw)!=attempt['requests'][0]['raw_sha256']:raise ValueError('Retained first provider response changed.')
            result=read(self.folder/(attempt['slot']+'-tool-result.json'))
            if fingerprint(result)!=attempt['tool_result_sha256']:raise ValueError('Retained diagnostic result changed.')
            v=decode_envelope(raw);expected=final(expected,v,tool_call(v),result,c['authority'])
        if fingerprint(options)!=fingerprint(expected):raise ValueError('Unapproved first request or dynamic final continuation.')
        q={'phase':phase,'request_sha256':fingerprint(options),'accounted_nano':RESERVE,'status':'reserved'}
        durable_file(self.folder/(attempt['slot']+'-'+phase+'-request.json'),(canonical(options)+'\n').encode());attempt['requests'].append(q);attempt['remaining_pair_reservation']-=RESERVE
        self.ledger.append(self.state,'request_reservation_fsynced_before_dispatch');return q
    def reconcile(self,q,usage):
        self.active()
        if q is not self.run['attempts'][-1]['requests'][-1] or q['status']!='reserved':raise ValueError('Unknown/double reconciliation.')
        c=cost(usage);q.update(status='reconciled',usage=deepcopy(usage),cost=c,accounted_nano=c['accounted_upper_nano']);self.ledger.append(self.state,'usage_reconciled')
    def tool_completed(self,r,result):
        self.active()
        if r is not self.run['attempts'][-1] or len(r['requests'])!=1 or r['requests'][0]['status']!='reconciled' or r['tool_calls']!=0 or result['status']!='checked':raise ValueError('One valid diagnostic only.')
        r.update(tool_calls=1,tool_result_sha256=fingerprint(result));self.ledger.append(self.state,'single_diagnostic_result_bound')
    def complete(self,r,result):
        self.active()
        if len(r['requests'])!=2 or r['remaining_pair_reservation']!=0 or any(q['status']!='reconciled' for q in r['requests']):raise ValueError('Complete reconciled pair required.')
        r.update(status='completed',result_sha256=fingerprint(result),candidate_status=result['status']);self.ledger.append(self.state,'attempt_completed_unaccepted')
        if len(self.run['attempts'])==2:self.run['status']='complete_awaiting_review';self.ledger.append(self.state,'scope_complete_no_acceptance')
