"""Explicit single-scope operator entry. No live call without new owner approval."""
import argparse,json,os
from pathlib import Path
from .manifest import Manifest
from .ledger import Ledger
from .adapter import Adapter,live_client_factory

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['verify','live']);p.add_argument('--manifest',type=Path,required=True);p.add_argument('--approval',type=Path);a=p.parse_args()
    m=Manifest(json.loads(a.manifest.read_text(encoding='utf-8')))
    if a.mode=='verify':print('Frozen scope verified; NO paid execution authorised or performed.');return
    if a.approval is None:p.error('Live requires a separately reviewed new owner scope/cap approval file; templates are ungranted.')
    approval=json.loads(a.approval.read_text(encoding='utf-8'))
    # Presence only. No dotenv file loading, value output or credentials in evidence.
    key_available=bool(os.environ.get('OPENAI_API_KEY','').strip())
    with Ledger().claim(m,approval,key_available=key_available) as session:
        adapter=Adapter(live_client_factory)
        for row in m.data['requests']:
            result=adapter.dispatch(session,row['slot']);print(row['slot'],result['status'],flush=True)
            if result['status']!='awaiting_qualitative_review':break

def safe_main():
    try:main()
    except Exception as e:
        # Provider exception messages may contain credential fragments. Raw HTTP
        # evidence is retained privately by the adapter; console gets type/code.
        import sys
        print('Stopped:',getattr(e,'code',type(e).__name__),file=sys.stderr)
        raise SystemExit(1) from None

if __name__=='__main__':safe_main()
