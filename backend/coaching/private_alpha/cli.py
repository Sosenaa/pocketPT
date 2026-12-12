"""Local operator only. No generation and no owner activation command."""
from pathlib import Path
from contextlib import closing
from datetime import datetime,timezone
import argparse,getpass,os,json
from .store import initialise,Store,restore_snapshot
from .http import create_preview
from .service import Service

def main():
    p=argparse.ArgumentParser(description='Isolated private-alpha store and loopback preview; no provider calls.')
    p.add_argument('action',choices=('init','serve','backup','restore','deactivate','export-authority'))
    p.add_argument('--store',required=True);p.add_argument('--username');p.add_argument('--synthetic',action='store_true')
    p.add_argument('--snapshot');p.add_argument('--roadmap');p.add_argument('--start');p.add_argument('--output');p.add_argument('--port',type=int,default=5009)
    a=p.parse_args()
    if a.action=='init':
        username=a.username or input('New isolated preview username: ')
        initialise(a.store,username,getpass.getpass('New preview password (at least12characters): '),synthetic=a.synthetic)
        print('Isolated store initialised. No assessment, programme, screening clearance or activation created.');return
    if a.action=='restore':
        if not a.snapshot:p.error('--snapshot is required')
        restore_snapshot(a.snapshot,a.store);print('Snapshot restored to a new isolated preview. Old store/history unchanged.');return
    store=Store(a.store);service=Service(store)
    if a.action=='serve':
        secret=os.environ.get('POCKETPT_ALPHA_SECRET','')
        # Activation remains locked in this Stage9 owner-preview CLI. The factory's
        # separate acceptance flag is exercised only by synthetic test fixtures.
        app=create_preview(a.store,secret=secret,enabled=os.environ.get('POCKETPT_PRIVATE_ALPHA_ENABLED')=='1',acceptance_allowed=False)
        app.run(host='127.0.0.1',port=a.port,debug=False,use_reloader=False);return
    with store.scope():
        if a.action=='backup':
            path=store.path.parent/('snapshot-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'.sqlite3')
            print(store.backup(path));return
        if a.action=='deactivate':
            service.rollback(service.status()['state']['revision'],None)
            print('Active routing removed; every programme and actual remains in history.');return
        if a.action=='export-authority':
            if not all((a.roadmap,a.start,a.output)):p.error('--roadmap, --start and --output are required')
            authority,token,state=service.authority(json.loads(Path(a.roadmap).read_text(encoding='utf-8')),a.start)
            target=Path(a.output).resolve()
            if not target.is_relative_to(store.path.parent) or target.exists():p.error('Write a new request file inside this isolated preview directory.')
            target.write_text(json.dumps({**authority.export(),'assessment_token':token,'state_revision':state['revision']},indent=2)+'\n',encoding='utf-8')
            print('Provider-free review request written; no programme generated.');return

if __name__=='__main__':main()
