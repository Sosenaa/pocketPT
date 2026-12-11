"""Read-only provider/key preflight and write-once owner approval attestation.

No client construction, transport or approval consumption. Owner approved the
exact low-only scope in the retained Stage6E.3 brief on11 December2026.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os,sys
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e2.manifest import Manifest,implementation,environment
from experiments.stage6e2.config import reservation
from experiments.stage6d.contracts import fingerprint

OUT=ROOT/'.training-evaluation/stage6e3-low-live-2026-12-11'
BRIEF=Path('C:/Users/Kryst/.codex/attachments/f17f4418-f81b-474a-8490-f96a49f5c82c/Pasted text.txt')

def main():
    OUT.mkdir(exist_ok=False)
    m=Manifest(json.loads((ROOT/'docs/fixtures/stage6e2/low-manifest.json').read_text(encoding='utf-8')))
    assert m.hash=='fad0a9222dc81c56e2eb3268753d80afb2b92b166c1172ccae9747af68bed6b5'
    assert implementation()=='fdc1eae1392465d1441e929b806a6d17a43a6dae858efb961111f11cb2410078'
    assert m.data['model']=='gpt-6-luna' and m.data['effort']=='low' and m.data['output_limit']==25000 and reservation('low')==309375000
    now=datetime.now(timezone.utc);assert now.date().isoformat()=='2026-12-11'
    # Load the existing local development secret only into this process. Neither
    # values nor other .env contents are logged, copied or exported.
    from dotenv import load_dotenv
    load_dotenv(ROOT/'.env',override=False)
    key_available=bool(os.environ.get('OPENAI_API_KEY','').strip())
    assert key_available,'API key unavailable; no approval consumed or client created.'
    ledger=ROOT/'.training-evaluation/stage6e2-luna-live-ledger'
    assert not ledger.exists(),'Inspect conflicting existing journal before any new consumption.'
    previous=ROOT/'.training-evaluation/stage6e-live-ledger/ledger.jsonl'
    public={'reviewed_utc':now.isoformat(),'model':'gpt-6-luna','effort':'low','official_model_publicly_listed':True,'responses_and_structured_outputs_listed':True,'rates_usd_per_million':{'input':.10,'cached':.01,'cache_write':.125,'output':.50},'long_input_threshold':272000,'long_input_cache_multiplier':2,'long_output_multiplier':1.5,'regional_premium':.1,'frozen_pricing_configuration_unchanged':True,'sources':['https://developers.openai.com/api/docs/models/gpt-6-luna','https://developers.openai.com/api/docs/guides/reasoning','https://developers.openai.com/api/reference/resources/responses/methods/create','https://developers.openai.com/api/docs/guides/structured-outputs'],'remote_schema_acceptance':'First authorised request will observe; no unapproved test call','account_model_access':'not queried before dispatch'}
    proof={'checked_utc':now.isoformat(),'manifest_sha256':m.hash,'implementation_sha256':implementation(),'environment':environment(),'key_available':key_available,'sdk_constructed':False,'approval_consumed':False,'new_live_journal_exists':False,'old_live_journal_sha256':hashlib.sha256(previous.read_bytes()).hexdigest(),'protected_files':len(m.data['protected_source_sha256']),'source_brief_sha256':hashlib.sha256(BRIEF.read_bytes()).hexdigest(),'request_order':[r['slot'] for r in m.data['requests']],'cap_nano':500000000,'reservation_nano':309375000,'output_limit':25000,'scope':'stage6e2-luna-low-v1'}
    a=json.loads((ROOT/'docs/fixtures/stage6e2/low-approval.UNGRANTED.json').read_text());a.update(approved=True,approval_id='stage6e2-owner-low-20261211-01',owner_attestation='Owner explicitly approved one Stage6E.3 frozen stage6e2-luna-low-v1 run, gpt-6-luna low only, eight initial serial requests maximum, USD0.50 total,25000 output tokens including reasoning; all existing stops retained. Medium/repairs/retries forbidden.')
    for name,value in [('same-day-public-preflight.json',public),('local-preflight-before-consumption.json',proof),('owner-approval.GRANTED.json',a)]:
        with open(OUT/name,'x',encoding='utf-8',newline='\n') as f:json.dump(value,f,indent=2);f.write('\n')
    (OUT/'owner-brief.txt').write_bytes(BRIEF.read_bytes())
    print('Preflight passed: exact frozen low scope/environment, key available, no live journal or pending approval. No SDK client or paid request.');print('Manifest',m.hash)

if __name__=='__main__':main()
