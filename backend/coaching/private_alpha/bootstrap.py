"""Explicit operator bootstrap/upgrade for a dedicated persistent alpha store.

No production database defaults. Actual exported facts are used as supplied; no
screening, personal preference or programme is fabricated. Never overwrite a store.
"""
from pathlib import Path
from contextlib import closing
import os,json,secrets,argparse,base64,hashlib,sqlite3,tempfile,shlex,sys
from .store import initialise,Store
from .generation import upgrade,require_tables,recover_interrupted
from .service import Service

SEED_VERSION='stage10.1.operator-seed.v1'

def _load_seed(seed_path):
    """Load the operator seed without ever printing its sensitive values."""
    if not seed_path:
        return None
    p=Path(seed_path).resolve()
    if not p.is_file():
        raise ValueError('Configured private-alpha bootstrap seed is missing.')
    try:
        seed=json.loads(p.read_text(encoding='utf-8'))
    except (OSError,ValueError) as exc:
        raise ValueError('Configured private-alpha bootstrap seed is unreadable.') from exc
    if seed.get('version')!=SEED_VERSION:
        raise ValueError('Unsupported private-alpha bootstrap seed version.')
    env=seed.get('alpha_environment')
    if not isinstance(env,dict) or not env.get('POCKETPT_ALPHA_ROOT') or not env.get('POCKETPT_ALPHA_STORE'):
        raise ValueError('Private-alpha bootstrap seed has incomplete environment data.')
    return seed

def _restore_production_backup(seed):
    """Restore the approved production copy only when the persistent target is absent."""
    target=Path('/var/data/production/users.db')
    expected=str(seed.get('production_sha256',''))
    encoded=seed.get('production_backup_base64')
    if len(expected)!=64 or not isinstance(encoded,str) or not encoded:
        raise ValueError('Private-alpha bootstrap seed has incomplete database backup data.')
    target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists():
        if not target.is_file() or target.stat().st_size==0:
            raise ValueError('Persistent production database path is invalid.')
        marker=target.parent/'approved-backup-origin.sha256'
        with sqlite3.connect(target) as con:
            if con.execute('PRAGMA integrity_check').fetchone()[0]!='ok':
                raise ValueError('Persistent production database failed SQLite integrity verification.')
        if marker.exists():
            if marker.read_text(encoding='ascii').strip()!=expected:
                raise ValueError('Persistent database restore marker does not match the approved backup.')
        elif hashlib.sha256(target.read_bytes()).hexdigest()==expected:
            _write_restore_marker(marker,expected)
        else:
            raise ValueError('Existing database has no verified-backup origin marker; refusing to assume its provenance.')
        return False
    try:
        raw=base64.b64decode(encoded,validate=True)
    except (ValueError,TypeError) as exc:
        raise ValueError('Private-alpha backup encoding is invalid.') from exc
    if hashlib.sha256(raw).hexdigest()!=expected:
        raise ValueError('Private-alpha backup checksum does not match its manifest.')
    fd,tmp=tempfile.mkstemp(prefix='users.db.',suffix='.restore',dir=target.parent)
    try:
        with os.fdopen(fd,'wb') as handle:
            handle.write(raw);handle.flush();os.fsync(handle.fileno())
        with sqlite3.connect(tmp) as con:
            result=con.execute('PRAGMA integrity_check').fetchone()[0]
        if result!='ok':
            raise ValueError('Approved production backup failed SQLite integrity verification.')
        os.chmod(tmp,0o600)
        os.replace(tmp,target)
        _write_restore_marker(target.parent/'approved-backup-origin.sha256',expected)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
    return True

def _write_restore_marker(path,expected):
    fd,tmp=tempfile.mkstemp(prefix='backup-origin.',suffix='.tmp',dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='ascii') as handle:
            handle.write(expected+'\n');handle.flush();os.fsync(handle.fileno())
        os.chmod(tmp,0o600);os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

def _print_seed_environment(seed_path):
    seed=_load_seed(seed_path)
    if not seed:return
    for key,value in seed['alpha_environment'].items():
        if key.replace('_','').isalnum() and key.upper()==key:
            print('export '+key+'='+shlex.quote(str(value)))

def install(seed_path=None):
    seed=_load_seed(seed_path)
    if seed:
        # Environment variables supplied directly by the operator take precedence;
        # the seed supplies only values intentionally omitted from Render settings.
        for key,value in seed['alpha_environment'].items():
            os.environ.setdefault(key,str(value))
        _restore_production_backup(seed)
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
    parser=argparse.ArgumentParser();parser.add_argument('action',choices=('install','upgrade','export-environment','restore-seed','print-seed-environment'));parser.add_argument('--store');parser.add_argument('--output');parser.add_argument('--seed');args=parser.parse_args()
    if args.action=='install':install(args.seed);print('Isolated persistent alpha bootstrap complete. No programme generated or activated.')
    elif args.action=='upgrade':upgrade(Store(args.store));print('Explicit isolated generation schema upgrade complete.')
    elif args.action=='restore-seed':_restore_production_backup(_load_seed(args.seed));print('Approved production backup restored or already verified.')
    elif args.action=='print-seed-environment':_print_seed_environment(args.seed)
    else:export_environment(Store(args.store),args.output)
if __name__=='__main__':main()
