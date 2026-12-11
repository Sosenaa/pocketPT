"""Subprocess lock/crash probes only: no SDK/network/database operations."""
import argparse,json,os
from pathlib import Path
from .manifest import Manifest
from .ledger import Ledger
from experiments.stage6d.contracts import SandboxError

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['crash','lock']);p.add_argument('root',type=Path);p.add_argument('approval',type=Path);a=p.parse_args();ledger=Ledger(a.root,offline=True)
    try:
        with ledger.begin(json.loads(a.approval.read_text()),Manifest()) as session:
            if a.mode=='crash':session.reserve('BALANCED-r1');os._exit(93)
            raise RuntimeError('Concurrent child should not acquire parent lock.')
    except SandboxError as e:
        print(e.code)
        if e.code!='execution_locked':raise

if __name__=='__main__':main()
