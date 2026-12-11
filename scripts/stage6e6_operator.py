"""Single-use owner-approved Medium handoff to the unchanged frozen CLI."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,re,sys,time
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e2.manifest import Manifest,implementation,environment,approval_template
from experiments.stage6e2.prepare import build
from experiments.stage6e2.config import reservation,usage_cost
from experiments.stage6e2.ledger import Ledger,LIVE_ROOT
from experiments.stage6e.ledger import FileMutex,durable_file
from experiments.stage6e6.ledger_test_support import assert_retained_history,assert_append_only

PREP=ROOT/'.training-evaluation/stage6e6-preparation-2026-12-11'
OUT=ROOT/'.training-evaluation/stage6e6-medium-live-2026-12-11'
BRIEF=Path('C:/Users/Kryst/.codex/attachments/e795b6a3-f2b6-437f-9ba5-756bc4dcb052/Pasted text.txt')
IDENTITY='stage6e2-owner-medium-20261211-01'
SOURCE='06984ae9195f72b335f4c28fc9e21d55c54398a732583c92ac4a1bcf5f791572'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,v):durable_file(OUT/n,(json.dumps(v,indent=2)+'\n').encode())
def source_and_history():
    b=read(PREP/'before.json')
    for group in ('low_evidence','frozen_stage6e2_source'):
        for name,h in b[group].items():assert sha((ROOT/name).read_bytes())==h,name
    for name,h in b['files'].items():
        if name.endswith('ledger.jsonl'):assert sha((ROOT/name).read_bytes())==h,name
    assert implementation()==SOURCE and assert_retained_history()
def files_for_runs(state):
    return {f.relative_to(LIVE_ROOT).as_posix():sha(f.read_bytes()) for identity in state['runs']
            for f in sorted((LIVE_ROOT/identity).rglob('*')) if f.is_file()}
def history_check(proof):
    state,seq,head=assert_append_only(LIVE_ROOT/'ledger.jsonl',(PREP/'journal-before.jsonl').read_bytes())
    for name,h in proof['historical_run_file_sha256'].items():assert sha((LIVE_ROOT/name).read_bytes())==h,name
    b=read(PREP/'before.json')
    for name,h in b['low_evidence'].items():assert sha((ROOT/name).read_bytes())==h,name
    mini=ROOT/'.training-evaluation/stage6e-live-ledger/ledger.jsonl'
    assert sha(mini.read_bytes())==b['files']['.training-evaluation/stage6e-live-ledger/ledger.jsonl']
    return state,seq,head
def verify_medium(m):
    m.verify();assert m.data['model']=='gpt-6-luna' and m.data['effort']=='medium'
    assert m.data['output_limit']==25000 and m.data['reservation_nano']==reservation('medium')==309375000
    assert implementation()==SOURCE and environment()=={'python':'3.14.8','openai':'2.28.0','scipy':'1.18.1','numpy':'2.5.5'}
    low=Manifest(read(ROOT/'docs/fixtures/stage6e4/low-manifest.json'))
    for a,b in zip(m.data['requests'],low.data['requests']):
        assert a['slot']==b['slot'] and a['athlete']==b['athlete'] and a['schedule']==b['schedule']
        x=dict(a['prepared_request']);y=dict(b['prepared_request'])
        assert x.pop('reasoning')=={'effort':'medium'} and y.pop('reasoning')=={'effort':'low'} and x==y
    assert m.data['protected_source_sha256']==low.data['protected_source_sha256']
    assert m.data['constructor_config']==low.data['constructor_config']
    assert datetime.now(timezone.utc).date().isoformat()=='2026-12-11'
def key_presence():
    from dotenv import load_dotenv
    load_dotenv(ROOT/'.env',override=False)
    assert bool(os.environ.get('OPENAI_API_KEY','').strip()),'API key unavailable'

def preflight():
    source_and_history();m=Manifest(build('medium'));verify_medium(m);key_presence()
    tests={}
    for name,expected in [('prototype-regressions.log',265),('backend-regressions-transport-guard.log',368)]:
        t=(PREP/name).read_text(encoding='utf-8-sig');r=re.search(r'Ran (\d+) tests in ([\d.]+)s',t)
        assert r and int(r[1])==expected and re.search(r'^OK\s*$',t,re.M) and not re.search(r'^FAILED',t,re.M)
        tests[name]={'tests':int(r[1]),'seconds':float(r[2]),'result':'OK','sha256':sha((PREP/name).read_bytes())}
    recorded=read(ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11/raw-response.json')
    cost=usage_cost(recorded['usage'],'medium');assert cost['standard_usage_derived_nano']==553050 and cost['accounted_upper_nano']==608355
    lock=FileMutex(LIVE_ROOT/'execution.lock').acquire()
    try:
        state,seq,head=Ledger().load()
        assert seq==47 and len(state['runs'])==2 and all(r['status']!='active' for r in state['runs'].values())
        assert IDENTITY not in state['runs'] and not (LIVE_ROOT/IDENTITY).exists()
        OUT.mkdir(exist_ok=False)
        save('medium-manifest.json',m.data)
        proof={'checked_utc':datetime.now(timezone.utc).isoformat(),'manifest_sha256':m.hash,'implementation_sha256':implementation(),
               'environment':environment(),'tests':tests,'key_available':True,'approval_consumed':False,'sdk_constructed':False,
               'original_journal_sha256':sha((PREP/'journal-before.jsonl').read_bytes()),'original_events':seq,'original_head':head,
               'historical_run_file_sha256':files_for_runs(state),'historic_state':state,'low_evidence_unchanged':True,
               'only_request_difference':'reasoning.effort: low -> medium','cap_nano':500000000,'reservation_nano':309375000,
               'accounting_regression':cost,'source_brief_sha256':sha(BRIEF.read_bytes()),
               'test_only_source_sha256':{p.relative_to(ROOT).as_posix():sha(p.read_bytes()) for p in [ROOT/'experiments/stage6e4/test_accounting.py',*sorted((ROOT/'experiments/stage6e6').glob('*.py'))]}}
        save('preflight.json',proof)
        save('same-day-public-preflight.json',{'reviewed_utc':datetime.now(timezone.utc).isoformat(),'model':'gpt-6-luna','effort':'medium',
             'responses_structured_outputs_supported':True,'output_includes_reasoning':True,
             'standard_usd_per_million':{'input':.10,'cache_read':.01,'30m_write':.125,'12h_write':.25,'output':.50},
             '12h_writes':'Rejected; frozen scope unchanged','long_context_input_cache_multiplier':2,'long_context_output_multiplier':1.5,'long_context_threshold':272000,'regional_upper_premium':.1,
             'sources':['https://developers.openai.com/api/docs/models/gpt-6-luna','https://developers.openai.com/api/docs/pricing'],
             'account_access':'First authorised Medium request; no extra probe.'})
        a=approval_template(m);a.update(approved=True,approval_id=IDENTITY,owner_attestation='Owner explicitly approved one Stage6E.6 controlled GPT-6 Luna Medium scope only, eight frozen initial serial slots, USD0.50 maximum total,25000 total output including reasoning; only reasoning differs from Low. All existing stops preserved, no Low rerun, retry, repair, continuation, fallback, paid critique or additional profile. Gate CLOSED.')
        save('owner-approval.GRANTED.json',a);durable_file(OUT/'owner-brief.txt',BRIEF.read_bytes())
        print('Medium preflight PASS; regressions265+368; exact source/environment; only effort differs; preserved historical records. No client/call.',flush=True)
        print('Manifest',m.hash,flush=True)
    finally:lock.close()

def execute():
    m=Manifest(read(OUT/'medium-manifest.json'));verify_medium(m);proof=read(OUT/'preflight.json');key_presence()
    state,seq,head=history_check(proof);assert IDENTITY not in state['runs'] and seq==proof['original_events'] and head==proof['original_head']
    for n,h in proof['test_only_source_sha256'].items():assert sha((ROOT/n).read_bytes())==h
    started=time.perf_counter();save('operator-start.json',{'started_utc':datetime.now(timezone.utc).isoformat(),'manifest_sha256':m.hash,'implementation_sha256':implementation(),'invocation':'Frozen CLI, actual C2 constructor/default live factory; no overrides.'})
    from experiments.stage6e2.cli import safe_main
    sys.argv=['stage6e2.cli','live','--manifest',str(OUT/'medium-manifest.json'),'--approval',str(OUT/'owner-approval.GRANTED.json')]
    try:safe_main()
    finally:
        state,seq,head=history_check(proof)
        save('operator-end.json',{'ended_utc':datetime.now(timezone.utc).isoformat(),'operator_wall_seconds':time.perf_counter()-started,
             'implementation_sha256_after':implementation(),'old_47_events_and_runs_preserved':True,'low_evidence_unchanged':True,
             'journal_events_after':seq,'journal_head_after':head,'new_run_status':state['runs'].get(IDENTITY,{}).get('status')})

if __name__=='__main__':{'preflight':preflight,'execute':execute}[sys.argv[1]]()
