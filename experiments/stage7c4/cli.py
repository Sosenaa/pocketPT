"""Future operator entry point; preparation supplies no grant or API key."""
import argparse,os
from pathlib import Path
from .evidence import OUT,read,verify
from .manifest import Manifest
from .ledger import Ledger
from .adapter import run_attempt

def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=('check','execute'));p.add_argument('--effort',required=True,choices=('low','medium'))
    p.add_argument('--approval');p.add_argument('--confirm-paid-execution',action='store_true');args=p.parse_args()
    m=Manifest(read(OUT/'frozen'/(args.effort+'-manifest.json')))
    if args.action=='check':print({'manifest_sha256':m.hash,'approved':False,'key_checked':False,'gate':'CLOSED'});return
    if not args.approval or not args.confirm_paid_execution:p.error('New explicit scope/cap approval and paid-execution switch required.')
    with Ledger().claim(m,read(Path(args.approval)),key_available=bool(os.environ.get('OPENAI_API_KEY','').strip())) as s:
        for row in m.data['attempts']:print(row['slot'],run_attempt(s,row['slot'])['status'])
        verify()

if __name__=='__main__':main()
