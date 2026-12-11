"""Write-once fresh LOW-only proposal. Never authorises or dispatches a call."""
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT),str(ROOT/'backend')]
from experiments.stage6e2.prepare import build
from experiments.stage6e2.manifest import Manifest,implementation,approval_template
from experiments.stage6d.contracts import fingerprint

def main():
    out=ROOT/'.training-evaluation/stage6e4-fresh-low-proposal';out.mkdir(exist_ok=False)
    m=Manifest(build('low'));old=json.loads((ROOT/'docs/fixtures/stage6e2/low-manifest.json').read_text());assert m.data['requests']==old['requests']
    assert m.data['reservation_nano']==309375000 and m.data['proposed_cap_nano']==500000000 and m.data['output_limit']==25000 and m.data['effort']=='low'
    for n,v in [('low-manifest.json',m.data),('low-approval.UNGRANTED.json',approval_template(m)),('proposal-identities.json',{'implementation_sha256':implementation(),'new_manifest_sha256':m.hash,'historical_manifest_sha256':fingerprint(old),'request_bodies_unchanged':True,'athletes_prompts_schema_model_effort_output_unchanged':True,'new_owner_approval_required':True,'historical_approval_may_not_be_reused':True,'medium_prepared':False,'new_provider_calls':0})]:
        (out/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('Fresh Low-only proposal frozen, approval UNGRANTED. Manifest',m.hash)

if __name__=='__main__':main()
