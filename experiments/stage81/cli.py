"""Explicit future paid operator. Check does not read a key or create a client."""
import argparse,os
from pathlib import Path
from .binding import OUT,read,preserve
from .manifest import Manifest
from .ledger import Ledger
from .adapter import run_attempt

def main():
    p=argparse.ArgumentParser();p.add_argument('action',choices=('check','execute'));p.add_argument('--approval');p.add_argument('--confirm-paid-execution',action='store_true');args=p.parse_args()
    m=Manifest(read(OUT/'frozen/execution-manifest.json'))
    if args.action=='check':print({'manifest_sha256':m.hash,'approved':False,'key_checked':False,'gates':'CLOSED'});return
    if not args.approval or not args.confirm_paid_execution:p.error('New explicit owner scope/cap approval and paid-execution switch required.')
    with Ledger().claim(m,read(Path(args.approval)),key_available=bool(os.environ.get('OPENAI_API_KEY','').strip())) as s:
        for r in m.data['attempts']:print(r['slot'],run_attempt(s,r['slot'])['status'],flush=True)
        preserve()

if __name__=='__main__':main()
