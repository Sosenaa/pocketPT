"""Canonical single-use live scopes; mock journals are confined separately."""
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
import os, re
from .evidence import ROOT, OUT
from .manifest import approval_template, CAP
from experiments.stage7c1.pilot import RESERVE, cost
from experiments.stage6e.ledger import FileMutex, durable_file
from experiments.stage6e2.adapter import decode_envelope
from experiments.stage6d.contracts import canonical, fingerprint, SandboxError

LIVE = ROOT / '.training-evaluation/stage7c2-live-ledger'
CANDIDATES = {'valid_pending_qualitative_review', 'valid_unresolved_qualitative_concerns',
              'prescription_rejected', 'clarification_required', 'no_suitable_programme'}


def fail(code, message): raise SandboxError(code, message)


class Ledger:
    def __init__(self, root=LIVE, *, offline=False):
        self.root = Path(root).resolve(); self.offline = offline
        if type(offline) is not bool: raise ValueError('Explicit mode required.')
        if offline:
            if not self.root.is_relative_to((OUT / 'simulated-ledgers').resolve()): raise ValueError('Confined transport-free ledger required.')
        elif self.root != LIVE.resolve(): raise ValueError('One canonical live approval journal; no alternate root/reset.')
        self.path = self.root / 'ledger.jsonl'

    def load(self):
        state = {'runs': {}}; seq = 0; previous = '0' * 64
        if self.path.exists():
            data = self.path.read_bytes()
            if not data.endswith(b'\n'): fail('journal_corrupt', 'Interrupted tail retained; no automatic truncation.')
            for raw in data.splitlines():
                try:
                    r = decode_envelope(raw); payload = {k: v for k, v in r.items() if k != 'sha256'}
                    if r['sequence'] != seq + 1 or r['previous'] != previous or fingerprint(payload) != r['sha256']: raise ValueError('Hash chain.')
                    state = r['state']; seq = r['sequence']; previous = r['sha256']
                except (ValueError, KeyError, TypeError) as e: fail('journal_corrupt', 'Invalid journal retained; no reset.')
        return state, seq, previous

    def append(self, state, event):
        _, seq, previous = self.load()
        row = {'sequence': seq + 1, 'previous': previous, 'event': event,
               'utc': datetime.now(timezone.utc).isoformat(), 'state': deepcopy(state)}
        row['sha256'] = fingerprint(row)
        with self.path.open('ab') as f: f.write((canonical(row) + '\n').encode()); f.flush(); os.fsync(f.fileno())

    def claim(self, m, approval, *, key_available=False):
        m.verify(); a = deepcopy(approval); t = approval_template(m, offline=self.offline); now = datetime.now(timezone.utc)
        if not isinstance(a, dict) or set(a) != set(t) or a['approved'] is not True or type(a['version']) is not int or a['version'] != 1: fail('approval_required', 'New explicit exact-scope approval required.')
        for k in ('mode', 'operation', 'scope', 'effort', 'model', 'manifest_sha256', 'implementation_sha256', 'preflight_sha256'):
            if a[k] != t[k]: fail('approval_mismatch', 'Bind exact initial scope, model, effort, requests and frozen sources.')
        if type(a['cap_nano']) is not int or not 0 < a['cap_nano'] <= CAP: fail('approval_invalid', 'Scope cap cannot exceed USD0.75.')
        if not isinstance(a['approval_id'], str) or not re.fullmatch(r'stage7c2-[A-Za-z0-9_-]{8,100}', a['approval_id']): fail('approval_invalid', 'New Stage7C2 ID required; historical approvals forbidden.')
        if not isinstance(a['owner_attestation'], str) or len(a['owner_attestation'].strip()) < 20: fail('approval_required', 'Owner scope/cap attestation required.')
        try: expiry = datetime.fromisoformat(a['expires_utc'])
        except (ValueError, TypeError): fail('approval_invalid', 'Timezone-aware expiry required.')
        if expiry.tzinfo is None or expiry <= now or a['preflight_reviewed_on'] != now.date().isoformat() or a['preflight_reviewed_on'] != m.data['public_preflight']['reviewed_on']: fail('preflight_expired', 'Same-day public preflight and unexpired approval required.')
        if not self.offline and key_available is not True: fail('key_unavailable', 'Check key availability without exposing credentials before consumption.')
        self.root.mkdir(parents=True, exist_ok=True); lock = FileMutex(self.root / 'execution.lock').acquire()
        try:
            state, _, _ = self.load()
            if any(r['status'] == 'active' for r in state['runs'].values()): fail('interrupted_scope', 'Unfinished process: inspect and terminate, never resume.')
            if a['approval_id'] in state['runs'] or any(r['approval']['scope'] == a['scope'] or r['approval']['manifest_sha256'] == m.hash for r in state['runs'].values()): fail('approval_reuse', 'Single-use scope consumed; aliases cannot repeat it.')
            folder = self.root / a['approval_id']; folder.mkdir(exist_ok=False)
            durable_file(folder / 'approval.json', (canonical(a) + '\n').encode())
            state['runs'][a['approval_id']] = {'approval': a, 'status': 'active', 'requests': [], 'offline': self.offline}
            self.append(state, 'single_use_initial_scope_consumed')
            return Session(self, m, state, a['approval_id'], lock)
        except BaseException: lock.close(); raise

    def inspect(self):
        if not self.root.exists(): return {'runs': {}}
        lock = FileMutex(self.root / 'execution.lock').acquire()
        try: return deepcopy(self.load()[0])
        finally: lock.close()

    def recover(self):
        # Administrative terminal inspection only. No dispatch or release of pending reserves.
        if not self.root.exists(): return {'runs': {}}
        lock = FileMutex(self.root / 'execution.lock').acquire()
        try:
            state, _, _ = self.load()
            for r in state['runs'].values():
                if r['status'] == 'active': r.update(status='interrupted', stop_reason='Process interrupted. Reservations retained. No resume.')
            self.append(state, 'terminal_recovery_inspection'); return state
        finally: lock.close()


class Session:
    def __init__(self, ledger, manifest, state, identity, lock):
        self.ledger = ledger; self.manifest = manifest; self.state = state; self.identity = identity
        self.lock = lock; self.closed = False; self.authority = fingerprint(self.run['approval'])
    @property
    def run(self): return self.state['runs'][self.identity]
    @property
    def folder(self): return self.ledger.root / self.identity
    def __enter__(self): return self
    def __exit__(self, typ, value, tb):
        try:
            if self.run['status'] == 'active': self.stop('interrupted', 'Scope ended before all results; no automatic resume.')
        finally: self.closed = True; self.lock.close()
    def active(self):
        if self.closed or self.lock.file is None or self.run['status'] != 'active': fail('scope_stopped', 'No owned active execution scope.')
        if fingerprint(self.run['approval']) != self.authority or self.run['offline'] is not self.ledger.offline or fingerprint(self.state) != fingerprint(self.ledger.load()[0]): fail('authority_changed', 'Runtime authority/spending differs from durable state.')
        a = self.run['approval']; now = datetime.now(timezone.utc)
        if now >= datetime.fromisoformat(a['expires_utc']) or now.date().isoformat() != a['preflight_reviewed_on']: fail('preflight_expired', 'Approval/preflight expired.')
        self.manifest.verify()
    def stop(self, status, reason):
        if self.closed or self.lock.file is None: fail('scope_stopped', 'No owned journal lock.')
        self.run.update(status=status, stop_reason=reason); self.ledger.append(self.state, 'terminal_scope_disposition')
    def reserve(self, slot, *, operation='initial'):
        self.active(); rows = self.run['requests']; expected = self.manifest.data['requests']
        if operation != 'initial' or len(rows) >= len(expected) or slot != expected[len(rows)]['slot'] or any(r['status'] != 'completed' for r in rows):
            self.stop('stopped', 'Unapproved order/retry/revision/pending request.'); fail('scope_violation', 'Only next frozen initial slot is authorised.')
        if sum(r['accounted_nano'] for r in rows) + RESERVE > self.run['approval']['cap_nano']:
            self.stop('budget_stop', 'Full USD0.598125 reservation unavailable; remaining slots UNRUN.'); fail('budget_stop', 'No request dispatched.')
        row = self.manifest.row(slot); r = {'slot': slot, 'request_sha256': row['request_sha256'], 'status': 'reserved',
                                         'reserved_nano': RESERVE, 'accounted_nano': RESERVE, 'actual_invoice_usd': 0 if self.ledger.offline else None}
        durable_file(self.folder / (slot + '-request.json'), (canonical(row['prepared_request']) + '\n').encode())
        rows.append(r); self.ledger.append(self.state, 'reservation_fsynced_before_dispatch'); return r
    def reconcile(self, r, usage):
        self.active()
        if r is not self.run['requests'][-1] or r['status'] != 'reserved': fail('usage_invalid', 'Owned unreconciled reservation required.')
        c = cost(usage)
        r.update(status='usage_reconciled', reported_usage=deepcopy(usage), cost=c, accounted_nano=c['accounted_upper_nano'], usage_kind='simulated' if self.ledger.offline else 'provider_reported')
        self.ledger.append(self.state, 'validated_usage_reconciled')
    def completed(self, r, result):
        self.active()
        if r is not self.run['requests'][-1] or r['status'] != 'usage_reconciled' or result['status'] not in CANDIDATES: fail('unexpected_result', 'Operational failures cannot become candidate outcomes.')
        r.update(status='completed', prescription_outcome=result['status'], result_sha256=fingerprint(result))
        self.ledger.append(self.state, 'initial_candidate_retained')
        if len(self.run['requests']) == len(self.manifest.data['requests']): self.stop('complete_awaiting_review', 'All initial slots complete; none accepted or published.')
