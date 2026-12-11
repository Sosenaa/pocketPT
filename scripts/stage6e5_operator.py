"""Write-once evidence wrapper for the owner's approved Stage 6E.5 Low pilot.

No strategy, policy, adapter, accounting or constructor overrides. Preflight does
not consume authority. Execute hands off exactly once to the frozen CLI.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, sys, time

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'backend')]
from experiments.stage6e2.manifest import Manifest, implementation, environment
from experiments.stage6e2.config import reservation, usage_cost
from experiments.stage6e2.ledger import Ledger, LIVE_ROOT
from experiments.stage6e.ledger import FileMutex, durable_file

OUT = ROOT / '.training-evaluation/stage6e5-low-live-2026-12-11'
MANIFEST = ROOT / 'docs/fixtures/stage6e4/low-manifest.json'
BRIEF = Path('C:/Users/Kryst/.codex/attachments/2e2d8349-6a73-4bfa-b73b-c5867f5099f0/Pasted text.txt')
IDENTITY = 'stage6e2-owner-low-20261211-02'
OLD = 'stage6e2-owner-low-20261211-01'
SOURCE = '06984ae9195f72b335f4c28fc9e21d55c54398a732583c92ac4a1bcf5f791572'
MANIFEST_HASH = 'c159d5fd47534fc392bc9a94d0432c8d548d0e1fa31a222aa29f8308f8cea348'

def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(b): return hashlib.sha256(b).hexdigest()
def save(n, v): durable_file(OUT / n, (json.dumps(v, indent=2) + '\n').encode())
def folder_hashes():
    return {f.relative_to(LIVE_ROOT / OLD).as_posix(): sha(f.read_bytes())
            for f in sorted((LIVE_ROOT / OLD).rglob('*')) if f.is_file()}
def verify():
    m = Manifest(read(MANIFEST))
    assert m.hash == MANIFEST_HASH and implementation() == SOURCE
    assert environment() == {'python':'3.14.8','openai':'2.28.0','scipy':'1.18.1','numpy':'2.5.5'}
    assert m.data['model'] == 'gpt-6-luna' and m.data['effort'] == 'low'
    assert m.data['output_limit'] == 25000 and reservation('low') == 309375000
    assert datetime.now(timezone.utc).date().isoformat() == '2026-12-11'
    return m
def key_presence():
    from dotenv import load_dotenv
    load_dotenv(ROOT / '.env', override=False)
    assert bool(os.environ.get('OPENAI_API_KEY', '').strip()), 'API key unavailable'
    return True
def history_check(proof):
    l = Ledger(); state, count, head = l.load()
    original = (OUT / 'original-journal-prefix.jsonl').read_bytes()
    assert sha(original) == proof['original_journal_sha256']
    assert l.path.read_bytes().startswith(original)
    assert state['runs'][OLD] == proof['old_run_state']
    assert folder_hashes() == proof['old_run_files']
    assert sha((ROOT / '.training-evaluation/stage6e-live-ledger/ledger.jsonl').read_bytes()) == proof['mini_journal_sha256']
    return state, count, head

def preflight():
    m = verify(); key_presence()
    historical = read(ROOT / 'docs/fixtures/stage6e3-low-live-2026-12-11/raw-response.json')
    cost = usage_cost(historical['usage'], 'low')
    assert cost['standard_usage_derived_nano'] == 553050 and cost['accounted_upper_nano'] == 608355
    lock = FileMutex(LIVE_ROOT / 'execution.lock').acquire()
    try:
        ledger = Ledger(); state, count, head = ledger.load()
        assert set(state['runs']) == {OLD} and state['runs'][OLD]['status'] == 'stopped'
        assert state['runs'][OLD]['stop_reason'] == 'usage_invalid'
        assert state['runs'][OLD]['requests'][0]['accounted_nano'] == 309375000
        assert not (LIVE_ROOT / IDENTITY).exists()
        OUT.mkdir(exist_ok=False)
        original = ledger.path.read_bytes()
        durable_file(OUT / 'original-journal-prefix.jsonl', original)
        durable_file(OUT / 'owner-brief.txt', BRIEF.read_bytes())
        proof = {'checked_utc':datetime.now(timezone.utc).isoformat(), 'manifest_sha256':m.hash,
                 'implementation_sha256':implementation(), 'environment':environment(),
                 'key_available':True, 'sdk_constructed':False, 'approval_consumed':False,
                 'original_journal_sha256':sha(original), 'original_events':count, 'original_head':head,
                 'old_run_state':state['runs'][OLD], 'old_run_files':folder_hashes(),
                 'mini_journal_sha256':sha((ROOT / '.training-evaluation/stage6e-live-ledger/ledger.jsonl').read_bytes()),
                 'cache_accounting_regression':cost, 'source_brief_sha256':sha(BRIEF.read_bytes()),
                 'protected_files':len(m.data['protected_source_sha256']),
                 'reservation_nano':309375000, 'cap_nano':500000000,
                 'order':[r['slot'] for r in m.data['requests']],
                 'journal_handling':'Original five events sealed byte-for-byte here; canonical append-only journal receives a separate new run. Original run state, approval folder and held reservation remain unchanged.'}
        save('preflight.json', proof)
        public = {'reviewed_utc':datetime.now(timezone.utc).isoformat(), 'model':'gpt-6-luna',
                  'reasoning':'low', 'context_limit':1050000, 'responses_supported':True,
                  'structured_outputs_supported':True, 'output_includes_reasoning':True,
                  'standard_usd_per_million':{'input':.10,'cache_read':.01,'cache_write_30m':.125,'cache_write_12h':.25,'output':.50},
                  'cache_write_12h':'unsupported and rejected by frozen accounting',
                  'long_context':{'threshold':272000,'input_cache_multiplier':2,'output_multiplier':1.5},
                  'regional_premium':.1, 'frozen_configuration_matches':True,
                  'sources':['https://developers.openai.com/api/docs/models/gpt-6-luna',
                             'https://developers.openai.com/api/docs/pricing',
                             'https://developers.openai.com/api/docs/guides/prompt-caching',
                             'https://developers.openai.com/api/docs/guides/reasoning'],
                  'remote_access':'Observed on first authorised request; no access probe or extra request.'}
        save('same-day-public-preflight.json', public)
        a = read(ROOT / 'docs/fixtures/stage6e4/low-approval.UNGRANTED.json')
        a.update(approved=True, approval_id=IDENTITY, owner_attestation='Owner explicitly approved one fresh corrected Stage6E.4 manifest run under Stage6E.5, GPT-6 Luna low only, eight initial serial slots in frozen order, USD0.50 maximum total,25000 output tokens including reasoning. All existing stop conditions retained; no retries, repairs, continuation, skip, fallback or Medium. Gate CLOSED.')
        save('owner-approval.GRANTED.json', a)
        print('Preflight PASS; corrected source/environment/cache accounting; key present; historical run sealed. No SDK client or paid call.', flush=True)
    finally: lock.close()

def execute():
    m = verify(); proof = read(OUT / 'preflight.json'); key_presence()
    state, count, head = history_check(proof)
    assert IDENTITY not in state['runs'] and count == proof['original_events'] and head == proof['original_head']
    clock = time.perf_counter()
    save('operator-start.json', {'started_utc':datetime.now(timezone.utc).isoformat(),
         'manifest_sha256':m.hash,'implementation_sha256':implementation(),
         'invocation':'Frozen CLI; default live factory and real C2 construction; no overrides.'})
    from experiments.stage6e2.cli import safe_main
    sys.argv = ['stage6e2.cli','live','--manifest',str(MANIFEST),'--approval',str(OUT / 'owner-approval.GRANTED.json')]
    try: safe_main()
    finally:
        state, count, head = history_check(proof)
        save('operator-end.json', {'ended_utc':datetime.now(timezone.utc).isoformat(),
             'operator_wall_seconds':time.perf_counter()-clock, 'implementation_sha256_after':implementation(),
             'original_events_preserved':True,'old_run_state_and_files_preserved':True,
             'journal_events_after':count,'journal_head_after':head,
             'new_run_status':state['runs'].get(IDENTITY,{}).get('status')})

if __name__ == '__main__':
    {'preflight':preflight,'execute':execute}[sys.argv[1]]()
