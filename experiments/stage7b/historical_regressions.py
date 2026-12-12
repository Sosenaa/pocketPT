"""As-of historical OFFLINE fixture clock; never a live approval mechanism."""
from datetime import datetime,timezone,timedelta
from contextlib import ExitStack
from unittest.mock import patch
from copy import deepcopy
import subprocess,sys,unittest,uuid,re
from pathlib import Path
from .evidence import ROOT,OUT,verify

class HistoricalClock(datetime):
    @classmethod
    def now(cls,tz=None):
        value=datetime(2026,12,11,12,0,tzinfo=timezone.utc)
        return value.astimezone(tz) if tz is not None else value.replace(tzinfo=None)

def guards(stack):
    def forbidden(*a,**k):raise AssertionError('Historical compatibility tests forbid SDK/network/DB')
    for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo','sqlite3.connect'):stack.enter_context(patch(n,side_effect=forbidden))
    stack.enter_context(patch('dotenv.load_dotenv',return_value=False))

def child_paths(argv):
    if len(argv)!=4 or argv[1] not in ('lock','crash'):raise ValueError('Only synthetic historical lock/crash probes permitted.')
    root=Path(argv[2]).resolve();approval=Path(argv[3]).resolve()
    if root.parent!=(ROOT/'.training-evaluation').resolve() or not re.fullmatch(r'stage6e-test-[a-f0-9]{32}',root.name) or approval!=root/'test-approval.json':
        raise ValueError('Historical clock cannot target live journals or arbitrary approval paths.')
    return root,approval

def child():
    # Original cross-process lock/crash logic still executes against a new offline
    # synthetic ledger. Only this child-local clock is supplied deterministically.
    child_paths(sys.argv) # Reject live/other paths before clock patch or file IO.
    with ExitStack() as g:
        guards(g);g.enter_context(patch('experiments.stage6e.ledger.datetime',HistoricalClock))
        from experiments.stage6e.test_worker import main
        main()

class CurrentDateRejection(unittest.TestCase):
    def test_historical_child_cannot_target_operational_journal(self):
        p=ROOT/'.training-evaluation/stage6e-live-ledger'
        with self.assertRaises(ValueError):child_paths(['test','crash',str(p),str(p/'test-approval.json')])
    def test_historical_child_requires_exact_synthetic_owned_paths(self):
        p=ROOT/'.training-evaluation'/('stage6e-test-'+uuid.uuid4().hex)
        self.assertEqual(child_paths(['test','lock',str(p),str(p/'test-approval.json')]),(p.resolve(),(p/'test-approval.json').resolve()))
        with self.assertRaises(ValueError):child_paths(['test','lock',str(p),str(ROOT/'docs/POCKETPT_MASTER_SPECIFICATION.txt')])
    def test_old_mini_preflight_rejected_on_12_december_before_reservation(self):
        from experiments.stage6e.manifest import Manifest,approval_template
        from experiments.stage6e.ledger import Ledger
        from experiments.stage6d.contracts import SandboxError
        m=Manifest();l=Ledger(OUT/('stage6e-temporal-unit-mini-'+uuid.uuid4().hex),offline=True)
        a=approval_template(m);a.update(approved=True,approval_id='synthetic-current-day-mini-'+uuid.uuid4().hex,owner_attestation='Synthetic transport-free clock test only.',mode='transport_free_test',expires_utc='2026-12-13T00:00:00+00:00')
        with patch('experiments.stage6e.ledger.datetime') as clock:
            clock.now.return_value=datetime(2026,12,12,12,tzinfo=timezone.utc);clock.fromisoformat.side_effect=datetime.fromisoformat
            with self.assertRaises(SandboxError) as e:l.begin(a,m)
            self.assertEqual(e.exception.code,'preflight_expired')
        self.assertFalse(l.inspect().get('runs'))
    def test_old_luna_preflight_rejected_on_12_december_before_reservation(self):
        from experiments.stage6e2.manifest import Manifest,approval_template
        from experiments.stage6e2.prepare import build
        from experiments.stage6e2.ledger import Ledger
        from experiments.stage6d.contracts import SandboxError
        m=Manifest(build('low'));l=Ledger(OUT/('stage6e2-temporal-unit-luna-'+uuid.uuid4().hex),offline=True)
        a=approval_template(m,offline=True);a.update(approved=True,approval_id='stage6e2-synthetic-current-day-'+uuid.uuid4().hex,owner_attestation='Synthetic transport-free clock test only.',expires_utc='2026-12-13T00:00:00+00:00')
        with patch('experiments.stage6e2.ledger.datetime') as clock:
            clock.now.return_value=datetime(2026,12,12,12,tzinfo=timezone.utc);clock.fromisoformat.side_effect=datetime.fromisoformat
            with self.assertRaises(SandboxError) as e:l.claim(m,a)
            self.assertEqual(e.exception.code,'preflight_expired')
        state,_,_=l.load();self.assertFalse(state.get('runs'))

def main():
    verify();names=['experiments.stage6c.test_optimizer','experiments.stage6c1.test_refinement','experiments.stage6c2.test_policy','experiments.stage6d.test_sandbox','experiments.stage6d.test_runtime','experiments.stage6e.test_readiness','experiments.stage6e1.test_interface','experiments.stage6e2.test_readiness','experiments.stage6e4.test_accounting','experiments.stage6e6.test_ledger_history']
    originals=subprocess.run
    def run_child(args,*a,**kw):
        if isinstance(args,list) and 'experiments.stage6e.test_worker' in args:
            args=list(args);i=args.index('experiments.stage6e.test_worker');args[i]='experiments.stage7b.historical_regressions';args.insert(i+1,'--historical-child')
        return originals(args,*a,**kw)
    with ExitStack() as g:
        guards(g)
        actual=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(CurrentDateRejection))
        # Import all historical modules before replacing only their module-local
        # clock bindings. Expiry-advance adversaries retain their own inner mocks.
        suite=unittest.defaultTestLoader.loadTestsFromNames(names)
        for n in ('experiments.stage6e.test_readiness','experiments.stage6e.ledger','experiments.stage6e2.test_readiness','experiments.stage6e2.ledger','experiments.stage6e4.test_accounting'):
            g.enter_context(patch(n+'.datetime',HistoricalClock))
        g.enter_context(patch('subprocess.run',side_effect=run_child))
        print('HISTORICAL OFFLINE fixture clock:11 December2026; not live readiness or approval refresh.',flush=True)
        historical=unittest.TextTestRunner(verbosity=2).run(suite)
    verify();raise SystemExit(0 if actual.wasSuccessful() and historical.wasSuccessful() else 1)

if __name__=='__main__':
    if '--historical-child' in sys.argv:sys.argv.remove('--historical-child');child()
    else:main()
