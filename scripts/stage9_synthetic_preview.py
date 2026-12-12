"""Disposable browser fixture only. Never accepts a real-owner store or calls AI.

Normal owner preview uses coaching.private_alpha.cli, whose activation stays locked.
The explicit --test-acceptance option is solely for synthetic browser verification.
"""
from pathlib import Path
import sys,json,gzip,secrets,argparse,socket
from datetime import date
from copy import deepcopy
from contextlib import ExitStack
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'backend'))
from coaching.private_alpha.store import Store,initialise
from coaching.private_alpha.service import Service
from coaching.private_alpha.http import create_preview
from coaching.private_alpha.authority import units_for,POLICY
from coaching.private_alpha.wire import fingerprint
P=ROOT/'.private-alpha/browser-synthetic/alpha.sqlite3'

def clock():
    day=P.parent/'synthetic-day.txt'
    return date.fromisoformat(day.read_text().strip()) if day.exists() else date(2026,12,12)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('action',choices=('init','serve','fixture'))
    parser.add_argument('--test-acceptance',action='store_true');args=parser.parse_args()
    if args.action=='init':
        initialise(P,'synthetic-owner','Synthetic-browser-only-123',synthetic=True)
        print('Empty synthetic account created. No personal assessment or programme.');return
    store=Store(P)
    if not store.synthetic:raise ValueError('Synthetic fixture refuses owner information.')
    with ExitStack() as guard:
        for name in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex'):
            guard.enter_context(patch(name,side_effect=AssertionError('Provider/outbound network blocked')))
        lookup=socket.getaddrinfo
        def local_lookup(host,*a,**kw):
            if host not in ('127.0.0.1','localhost'):raise AssertionError('External DNS blocked')
            return lookup(host,*a,**kw)
        guard.enter_context(patch('socket.getaddrinfo',side_effect=local_lookup))
        guard.enter_context(patch('coaching.private_alpha.service.current_day',side_effect=clock))
        guard.enter_context(patch('progress_storage.current_day',side_effect=clock))
        if args.action=='serve':
            app=create_preview(P,secret=secrets.token_urlsafe(48),enabled=True,acceptance_allowed=args.test_acceptance)
            app.run(host='127.0.0.1',port=5009,debug=False,use_reloader=False);return
        service=Service(store);fixture=json.loads(gzip.decompress((ROOT/'docs/fixtures/stage9/stage84-policy-parity.json.gz').read_bytes()))[1]
        start='2026-12-14';roadmap=deepcopy(fixture['base_data']['roadmap']);a,token,_=service.authority(roadmap,start)
        # Exact retained synthetic prescription, bound only to the same synthetic
        # assessment entered in-browser. Still independently validated on import.
        wire=deepcopy(fixture['wire']);wire.update(authority_fingerprint=a.token,catalogue_fingerprint=fingerprint(a.base.data['catalogue_contract']))
        keys={e['exercise_key'] for s in wire['sessions'].values() for e in s['exercises']}
        packet={'version':'alpha.reviewed-import.v1','policy_version':POLICY,'assessment_token':token,'start_date':start,
            'roadmap':roadmap,'prescription':wire,'units':{k:units_for(k)[0] for k in keys},
            'provenance':{'kind':'synthetic_fixture','reference':'Retained synthetic browser fixture, not an individually suitable owner prescription.'}}
        destination=P.parent/'synthetic-reviewed-import.json'
        with destination.open('x',encoding='utf-8') as f:json.dump(packet,f,indent=2)
        print(destination)
if __name__=='__main__':main()
