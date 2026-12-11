"""Read-only assertions, not a replacement live ledger or approval policy."""
from pathlib import Path
import hashlib,json,tarfile
from experiments.stage6e2.ledger import Ledger
from experiments.stage6d.contracts import fingerprint
from experiments.stage6e1.domain import ROOT

EVENTS={'new_scope_approval_consumed','reservation_fsynced_before_dispatch',
        'raw_response_retained_before_interpretation','provider_metadata_retained',
        'usage_reconciled','initial_slot_completed','scope_stopped'}

def assert_append_only(path,prefix):
    """Exact sealed checkpoint plus existing full-chain parser and old states.

    Read the existing Ledger.load implementation without calling its constructor
    (which can create folders). No append, lock write, reset or reconciliation.
    """
    data=Path(path).read_bytes()
    assert prefix and prefix.endswith(b'\n') and data.startswith(prefix),'Historical prefix mutated, removed or reordered'
    reader=object.__new__(Ledger);reader.path=Path(path)
    state,seq,head=reader.load()  # unchanged production-independent experiment parser
    old=json.loads(prefix.splitlines()[-1])['state']['runs']
    for line in data[len(prefix):].splitlines():
        event=json.loads(line)
        assert event['event'] in EVENTS,'Unknown extension event'
        for identity,run in old.items():
            assert run['status']!='active','Seal a quiescent historical checkpoint'
            assert event['state']['runs'].get(identity)==run,'Historical approval/state/reservation changed'
    return state,seq,head

def archived():
    folder=ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11'
    with tarfile.open(folder/'complete-live-evidence.tar.gz') as t:
        prefix=t.extractfile('ledger.jsonl').read()
        evidence={p.name:t.extractfile(p).read() for p in t.getmembers()
                  if p.isfile() and p.name.startswith('stage6e2-owner-low-20261211-01/')}
    expected=json.loads((folder/'summary.json').read_text())['ledger_sha256']
    assert hashlib.sha256(prefix).hexdigest()==expected,'Archived journal hash changed'
    last=json.loads(prefix.splitlines()[-1]);run=last['state']['runs']['stage6e2-owner-low-20261211-01']
    assert len(prefix.splitlines())==5 and run['status']=='stopped' and run['stop_reason']=='usage_invalid'
    assert run['requests'][0]['accounted_nano']==309375000
    assert json.loads(evidence['stage6e2-owner-low-20261211-01/approval.json'])==run['approval']
    assert fingerprint(json.loads(evidence['stage6e2-owner-low-20261211-01/BALANCED-r1-request.json']))==run['requests'][0]['request_sha256']
    assert hashlib.sha256(evidence['stage6e2-owner-low-20261211-01/BALANCED-r1-response.raw']).hexdigest()==run['requests'][0]['raw_sha256']
    return prefix,evidence

def assert_evidence(root,expected):
    for name,raw in expected.items():
        p=Path(root)/name
        assert p.is_file() and p.read_bytes()==raw,'Historical request/response/approval evidence missing or changed: '+name

def assert_retained_history():
    prefix,evidence=archived()
    root=ROOT/'.training-evaluation/stage6e2-luna-live-ledger'
    if (root/'ledger.jsonl').exists():
        assert_append_only(root/'ledger.jsonl',prefix)
        assert_evidence(root,evidence)
        low=ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/canonical-journal-after.jsonl'
        if low.exists():assert_append_only(root/'ledger.jsonl',low.read_bytes())
    return True
