"""Existing Stage7C4 journal/session architecture with narrow fresh-scope binding.

Unchanged inherited methods: load/append; active/stop/reconcile/tool_completed,
context-manager interruption handling. Overrides preserve original control flow,
changing confined scope roots/approval prefix, four-case cardinality and callbacks.
"""
from copy import deepcopy
from pathlib import Path
from datetime import datetime,timezone
import re
from experiments.stage7c4.ledger import Ledger as OriginalLedger,Session as OriginalSession
from experiments.stage6e.ledger import FileMutex,durable_file
from experiments.stage6e2.adapter import decode_envelope
from experiments.stage6d.contracts import fingerprint,canonical
from experiments.stage7c1.pilot import RESERVE
from .manifest import approval_template,PAIR_RESERVE,SCOPE_CAP
from .binding import ROOT,OUT,read,sha,first,final
from experiments.stage7c4.requests import tool_call

LIVE=ROOT/'.training-evaluation/stage81-live-ledger'
class Ledger(OriginalLedger):
    def __init__(self,root=LIVE,offline=False):
        self.root=Path(root).resolve();self.offline=offline;self.path=self.root/'ledger.jsonl'
        if type(offline) is not bool or (offline and not self.root.is_relative_to((OUT/'simulated-ledgers').resolve())) or (not offline and self.root!=LIVE.resolve()):raise ValueError('Separate confined canonical mode required.')
    def claim(self,m,approval,key_available=False):
        m.verify();t=approval_template(m,self.offline);a=deepcopy(approval);now=datetime.now(timezone.utc)
        if not isinstance(a,dict) or set(a)!=set(t) or a['approved'] is not True or a['version']!=1:raise ValueError('Explicit new approval required.')
        for k in ('manifest_sha256','effort','scope','model','mode','reviewed_on'):
            if a[k]!=t[k]:raise ValueError('Wrong scope/mode/model/source/preflight approval.')
        if type(a['cap_nano']) is not int or not 0<a['cap_nano']<=SCOPE_CAP:raise ValueError('Independent bounded cap required.')
        if not isinstance(a['approval_id'],str) or not re.fullmatch(r'stage81-[A-Za-z0-9_-]{8,100}',a['approval_id']) or len(a['owner_attestation'].strip())<20:raise ValueError('New owner attestation and unique ID required.')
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

class Session(OriginalSession):
    def begin(self,slot):
        self.active();rows=self.run['attempts'];expected=self.manifest.data['attempts']
        if len(rows)>=len(expected) or slot!=expected[len(rows)]['slot'] or any(r['status']!='completed' for r in rows):self.stop('Order/repeat/recursive attempt forbidden.');raise ValueError('No authorised next attempt.')
        used=sum(sum(q['accounted_nano'] for q in r['requests'])+r['remaining_pair_reservation'] for r in rows)
        if used+PAIR_RESERVE>self.run['approval']['cap_nano']:self.stop('Cannot reserve both requests of a complete bounded pair.');raise ValueError('Budget stop before dispatch.')
        r={'slot':slot,'status':'reserved','remaining_pair_reservation':PAIR_RESERVE,'requests':[],'tool_calls':0};rows.append(r);self.ledger.append(self.state,'whole_pair_reserved_before_first_dispatch');return r
    def reserve(self,attempt,phase,options):
        self.active()
        if attempt is not self.run['attempts'][-1] or attempt['status']!='reserved' or phase!=('draft','final')[min(len(attempt['requests']),1)] or len(attempt['requests'])>=2 or any(q['status']!='reconciled' for q in attempt['requests']) or attempt['remaining_pair_reservation']<RESERVE:raise ValueError('Two exact serial requests only.')
        if phase=='final' and attempt['tool_calls']!=1:raise ValueError('Exactly one valid diagnostic call required before finalisation.')
        a=self.manifest.case(attempt['slot']);expected,_=first(a)
        if phase=='final':
            raw=(self.folder/(attempt['slot']+'-draft-response.raw')).read_bytes()
            if sha(raw)!=attempt['requests'][0]['raw_sha256']:raise ValueError('Retained first provider response changed.')
            result=read(self.folder/(attempt['slot']+'-tool-result.json'))
            if fingerprint(result)!=attempt['tool_result_sha256']:raise ValueError('Retained diagnostic result changed.')
            v=decode_envelope(raw);tool_call(v);expected=final(a,expected,v,result)
        if fingerprint(options)!=fingerprint(expected):raise ValueError('Unapproved first request or dynamic final continuation.')
        q={'phase':phase,'request_sha256':fingerprint(options),'accounted_nano':RESERVE,'status':'reserved'}
        durable_file(self.folder/(attempt['slot']+'-'+phase+'-request.json'),(canonical(options)+'\n').encode());attempt['requests'].append(q);attempt['remaining_pair_reservation']-=RESERVE
        self.ledger.append(self.state,'request_reservation_fsynced_before_dispatch');return q
    def complete(self,r,result):
        self.active()
        if len(r['requests'])!=2 or r['remaining_pair_reservation']!=0 or any(q['status']!='reconciled' for q in r['requests']):raise ValueError('Complete reconciled pair required.')
        r.update(status='completed',result_sha256=fingerprint(result),candidate_status=result['status']);self.ledger.append(self.state,'attempt_completed_unaccepted')
        if len(self.run['attempts'])==len(self.manifest.data['attempts']):self.run['status']='complete_awaiting_review';self.ledger.append(self.state,'scope_complete_no_acceptance')
