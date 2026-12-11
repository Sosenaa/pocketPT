"""No dispatch by default. No approval file is created automatically."""
import argparse,json,os
from pathlib import Path
from .manifest import Manifest,approval_template,environment
from .ledger import Ledger
from .adapter import LiveStrategyAdapter
from experiments.stage6d.contracts import SandboxError

def sdk_client():
    import httpx
    from openai import OpenAI
    key=os.environ.get('OPENAI_API_KEY')
    if not key:raise SandboxError('credentials_missing','Set the API key locally; do not paste it into chat.')
    return OpenAI(api_key=key,base_url='https://api.openai.com/v1',max_retries=0,timeout=45,http_client=httpx.Client(trust_env=False,timeout=45))

def execute(approval,manifest,ledger,adapter):
    with ledger.begin(approval,manifest) as session:
        for slot in manifest.data['request_order']:
            result=adapter.dispatch(session,slot)
            if result['status']!='awaiting_qualitative_review':break
        if session.run['status']=='active':session.stop('completed','Eight initial strategies completed; all prescriptions await qualitative review.')
        return session.run

def main():
    p=argparse.ArgumentParser();p.add_argument('--execute-live',action='store_true');p.add_argument('--approval-file',type=Path);p.add_argument('--approval-id');p.add_argument('--maximum-usd');p.add_argument('--recover-inspect',action='store_true');a=p.parse_args();m=Manifest()
    if a.recover_inspect:
        if a.execute_live:raise SandboxError('scope_violation','Recovery is read/mark only; never execute automatically.')
        print(json.dumps(Ledger().recover(),indent=2));return
    if not a.execute_live:
        print(json.dumps({'paid_dispatch':False,'manifest_sha256':m.hash,'environment':environment(),'approval_template_not_granted':approval_template(m),'remote_compatibility':'unverified; the first separately authorised request tests acceptance'},indent=2));return
    if a.approval_file is None or not a.approval_id or a.maximum_usd is None:raise SandboxError('approval_missing','Explicit approval file, identity and numeric cap required.')
    from decimal import Decimal
    approval=json.loads(a.approval_file.read_text(encoding='utf-8-sig'));cap=Decimal(a.maximum_usd)*1_000_000_000
    if not cap.is_finite() or cap!=int(cap) or int(cap)!=approval.get('cap_nano') or a.approval_id!=approval.get('approval_id'):raise SandboxError('approval_invalid','CLI identity/cap must exactly match owner approval.')
    run=execute(approval,m,Ledger(),LiveStrategyAdapter(sdk_client));print(json.dumps(run,indent=2))

if __name__=='__main__':main()
