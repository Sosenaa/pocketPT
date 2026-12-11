"""Full frozen eight-slot transport-free rehearsal with actual C2 construction."""
import argparse,json
from contextlib import ExitStack
from datetime import datetime,timedelta,timezone
from pathlib import Path
from unittest.mock import patch
from .manifest import ROOT,Manifest,approval_template,implementation
from .ledger import Ledger,durable_file
from .adapter import LiveStrategyAdapter
from .fixtures import RecordedClient,RecordedFactory,response_for
from .comparison import compare
from experiments.stage6d.contracts import canonical,fingerprint

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);a=p.parse_args()
    if a.output.exists():raise ValueError('Use a fresh disposable output directory.')
    m=Manifest();ledger=Ledger(a.output,offline=True);approval=approval_template(m);approval.update(approved=True,approval_id='synthetic-eight-slot-rehearsal',owner_attestation='Transport-free synthetic permission; not live authorisation.',mode='transport_free_test',preflight_reviewed_on=datetime.now(timezone.utc).date().isoformat(),expires_utc=(datetime.now(timezone.utc)+timedelta(hours=1)).isoformat());responses={};clients=[];rows=[]
    for slot in m.data['request_order']:
        value=response_for(slot)
        if slot.endswith('-r2'):
            body=json.loads(m.request(slot)['prepared_request']['input']);targets=set(body['canonical_focus']['groups']+body['canonical_focus']['regions']);eligible=body['eligible'];chosen=next((e for e in eligible if targets&set(e['primary'])),eligible[0]);wire=json.loads(value['output'][0]['content'][0]['text']);wire['exercise_rankings']=[{'exercise_key':chosen['key'],'rank':3}];value['output'][0]['content'][0]['text']=json.dumps(wire)
        responses[slot]=value
    source=implementation()
    with ExitStack() as guards:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guards.enter_context(patch(target,side_effect=AssertionError('No SDK/network/database during rehearsal')))
        with ledger.begin(approval,m) as session:
            for slot in m.data['request_order']:
                client=RecordedClient(responses[slot]);clients.append(client);adapter=LiveStrategyAdapter(RecordedFactory(client));result=adapter.dispatch(session,slot);comparison=result['baseline_comparison'];durable_file(session.folder/(slot+'-comparison.json'),(canonical(comparison)+'\n').encode());rows.append({'slot':slot,'status':result['status'],'comparison':comparison,'provider_calls_simulated':len(client.calls)});print(slot,result['status'],flush=True)
                if result['status']!='awaiting_qualitative_review':break
            if session.run['status']=='active':session.stop('completed','Eight transport-free fixtures; no qualitative review.')
            assert all(r['status']=='awaiting_qualitative_review' for r in rows) and len(rows)==8
            assert source==implementation()
            summary={'mode':'transport_free','actual_paid_calls':0,'actual_paid_usd':0,'live_quality_tested':False,'fixture_variation':'r1 retained manual default; r2 one manually authored eligible rank change, not stochastic model output','manifest_sha256':m.hash,'implementation_sha256':source,'simulated_accounted_usd':sum(r['accounted_nano'] for r in session.run['requests'])/1e9,'runs':rows,'run_state':session.run}
            durable_file(ledger.root/'summary.json',(canonical(summary)+'\n').encode())

if __name__=='__main__':main()
