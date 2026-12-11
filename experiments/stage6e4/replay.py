"""One exact genuine-response replay, fresh C2 construction, no network or SDK."""
from contextlib import ExitStack
from unittest.mock import patch
from datetime import datetime,timedelta,timezone
from pathlib import Path
import argparse,hashlib,json,os,time,uuid
from experiments.stage6e2.prepare import build
from experiments.stage6e2.manifest import Manifest,implementation,approval_template
from experiments.stage6e2.ledger import Ledger
from experiments.stage6e2.adapter import Adapter
from experiments.stage6e.fixtures import RecordedClient,RecordedFactory
from experiments.stage6d.contracts import fingerprint
from experiments.stage6e1.domain import ROOT

RAW=ROOT/'docs/fixtures/stage6e3-low-live-2026-12-11/raw-response.json'
SHA='23f021089cc7e8f1748c1734a32db4ea891884918fb46606bffcdd03ebb55fc5'
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    original=RAW.read_bytes();assert hashlib.sha256(original).hexdigest()==SHA
    before=json.loads((ROOT/'.training-evaluation/stage6e4-baseline/before.json').read_text());source=implementation();started=time.perf_counter();timestamp=datetime.now(timezone.utc).isoformat()
    def forbidden(*a,**k):raise AssertionError('OFFLINE recorded replay: actual SDK, network and DB forbidden')
    with ExitStack() as guards:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','socket.create_connection','socket.getaddrinfo','sqlite3.connect'):guards.enter_context(patch(target,side_effect=forbidden))
        guards.enter_context(patch('dotenv.load_dotenv',return_value=False))
        m=Manifest(build('low'));save(a.out/'new-source-manifest-for-offline-replay.json',m.data)
        old=json.loads((ROOT/'docs/fixtures/stage6e2/low-manifest.json').read_text());assert m.data['requests']==old['requests'],'Requests/athletes/prompts/schema must remain unchanged.'
        approval=approval_template(m,offline=True);approval.update(approved=True,approval_id='stage6e2-recorded-replay-'+uuid.uuid4().hex,owner_attestation='Synthetic offline replay only. Genuine old raw response; no new paid call or historical approval reuse.',expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat())
        ledger=Ledger(a.out/'stage6e2-recorded-replay-ledger',offline=True);client=RecordedClient(original);adapter=Adapter(RecordedFactory(client))
        assert adapter.constructor is None,'Fresh constructor required; no baseline substitution or injected solver.'
        with ledger.claim(m,approval) as session:
            result=adapter.dispatch(session,'BALANCED-r1')
            if session.run['status']=='active':session.stop('offline_recorded_replay_finished','One original recorded response processed; no further slots or provider requests.')
        save(a.out/'fresh-result.json',result);assert len(client.calls)==1 and client.calls[0]==old['requests'][0]['prepared_request']
        recorded=next(iter(ledger.load()[0]['runs'].values()))['requests'][0]
        assert recorded['cost']['standard_usage_derived_nano']==553050 and recorded['cost']['accounted_upper_nano']==608355
        c=result.get('construction') or {};assert c.get('solver_called') is True,'Fresh numerical construction was not reached.'
        metadata={'stage':'6E.4','mode':'OFFLINE_REPLAY_OF_GENUINE_RECORDED_LIVE_STRATEGY','started_utc':timestamp,'raw_sha256':SHA,'new_provider_calls':0,'actual_paid_usd':0,'recorded_transport_returns_original_bytes':True,'original_strategy_modified':False,'invented_exercise_preferences':False,'fresh_constructor_injected':False,'fresh_numerical_constructor_called':True,'current_implementation_sha256':source,'original_implementation_sha256':before['implementation_sha256'],'source_manifest_sha256':m.hash,'python_hash_seed':os.environ.get('PYTHONHASHSEED'),'status':result['status'],'numerical_runtime_seconds':c.get('runtime_seconds'),'replay_wall_seconds':time.perf_counter()-started,'cost_replay_only':recorded['cost'],'replay_ledger_usage_kind':recorded.get('usage_kind'),'usage_kind_note':'Frozen adapter labels offline journaling simulated; numbers are genuine original provider usage, not new tokens or charges.','historical_journals_unchanged':True,'accepted':False,'publication':None,'gate':'CLOSED'}
        for name,h in before['journals'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h
        assert implementation()==source and hashlib.sha256(RAW.read_bytes()).hexdigest()==SHA
        save(a.out/'summary.json',metadata)
    print(json.dumps({'status':metadata['status'],'fresh_construction_seconds':metadata['numerical_runtime_seconds'],'new_provider_calls':0,'raw_unchanged':True,'historical_journals_unchanged':True}))

if __name__=='__main__':main()
