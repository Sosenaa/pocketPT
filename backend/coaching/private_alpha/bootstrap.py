"""Explicit operator bootstrap/upgrade for a dedicated persistent alpha store.

No production database defaults. Actual exported facts are used as supplied; no
screening, personal preference or programme is fabricated. Never overwrite a store.
"""
from pathlib import Path
from contextlib import closing
import os,json,secrets,argparse
from .store import initialise,Store
from .generation import upgrade,require_tables,recover_interrupted
from .service import Service

def install():
    root=Path(os.environ['POCKETPT_ALPHA_ROOT']).resolve()
    path=Path(os.environ['POCKETPT_ALPHA_STORE']).resolve()
    if path.exists():
        store=Store(path,root=root)
        if store.synthetic:raise ValueError('Owner mobile hosting cannot reuse a synthetic store.')
        require_tables(store)
        recover_interrupted(store)
        return store
    username=os.environ['POCKETPT_ALPHA_OWNER_USERNAME'];hashed=os.environ['POCKETPT_ALPHA_OWNER_PASSWORD_HASH']
    if not hashed.startswith(('scrypt:','pbkdf2:')) or len(hashed)<80:raise ValueError('Supply the actual exported preview password hash, never plaintext.')
    store=initialise(path,username,secrets.token_urlsafe(48),root=root)
    with closing(store.connect()) as con,con:con.execute('UPDATE users SET password=? WHERE id=?',(hashed,store.owner_id))
    upgrade(store);service=Service(store)
    assessment=os.environ.get('POCKETPT_ALPHA_INITIAL_ASSESSMENT')
    screen=os.environ.get('POCKETPT_ALPHA_INITIAL_SCREENING')
    with store.scope():
        if assessment:service.save_assessment(json.loads(assessment),0)
        if screen:service.save_screen(json.loads(screen),service.status()['state']['revision'])
    return store

def export_environment(store,destination):
    if store.synthetic:raise ValueError('Never promote synthetic facts into an owner environment.')
    with closing(store.connect()) as con:
        owner=con.execute('SELECT username,password FROM users WHERE id=?',(store.owner_id,)).fetchone()
    status=Service(store).status()
    values={'POCKETPT_ALPHA_ROOT':'/var/data/.private-alpha','POCKETPT_ALPHA_STORE':'/var/data/.private-alpha/owner/alpha.sqlite3',
        'POCKETPT_ALPHA_SECRET':secrets.token_urlsafe(48),'POCKETPT_ALPHA_OPERATOR_SECRET':secrets.token_urlsafe(48),
        'POCKETPT_ALPHA_OWNER_USERNAME':owner['username'],'POCKETPT_ALPHA_OWNER_PASSWORD_HASH':owner['password'],
        'POCKETPT_PRIVATE_ALPHA_ENABLED':'1','POCKETPT_ALPHA_GENERATION_ENABLED':'0','POCKETPT_ALPHA_ACCEPTANCE_ENABLED':'1',
        'TZ':'Europe/London'}
    # Activation stays locked until the remote environment has been verified.
    values['POCKETPT_ALPHA_ACCEPTANCE_ENABLED']='0'
    if status['assessment']:values['POCKETPT_ALPHA_INITIAL_ASSESSMENT']=json.dumps({k:v for k,v in status['assessment'].items() if k in ('body_details','profile','allow_time_flexibility','session_time_limits')},separators=(',',':'))
    if status['screening']:values['POCKETPT_ALPHA_INITIAL_SCREENING']=json.dumps({k:v for k,v in status['screening'].items() if k in ('answers','restrictions','attested','observed_on')},separators=(',',':'))
    p=Path(destination).resolve()
    if not p.is_relative_to(store.path.parent) or p.exists():raise ValueError('Write only a new private environment file inside this isolated preview directory.')
    # JSON string escaping preserves newlines/quotes in actual assessment text.
    with p.open('x',encoding='utf-8') as f:
        for key,value in values.items():f.write(key+'='+json.dumps(value)+'\n')
    print('Private deployment environment prepared inside the isolated store directory; no values printed.')

def main():
    parser=argparse.ArgumentParser();parser.add_argument('action',choices=('install','upgrade','export-environment'));parser.add_argument('--store');parser.add_argument('--output');args=parser.parse_args()
    if args.action=='install':install();print('Isolated persistent alpha bootstrap complete. No programme generated or activated.')
    elif args.action=='upgrade':upgrade(Store(args.store));print('Explicit isolated generation schema upgrade complete.')
    else:export_environment(Store(args.store),args.output)
if __name__=='__main__':main()
