"""Explicit isolated bootstrap; no production/default DB or startup migration."""
from pathlib import Path
from contextlib import closing
import sqlite3,json
import database
from werkzeug.security import generate_password_hash

ROOT=Path(__file__).resolve().parents[3]/'.private-alpha'
DDL='''
CREATE TABLE alpha_meta(singleton INTEGER PRIMARY KEY CHECK(singleton=1),version TEXT NOT NULL,owner_id INTEGER NOT NULL,synthetic INTEGER NOT NULL);
CREATE TABLE alpha_state(owner_id INTEGER PRIMARY KEY,revision INTEGER NOT NULL DEFAULT 0,assessment_id INTEGER,screen_id INTEGER,active_candidate INTEGER,paused INTEGER NOT NULL DEFAULT 0,legacy_fallback_plan_id INTEGER);
CREATE TABLE alpha_assessments(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,body_json TEXT NOT NULL,digest TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE alpha_screens(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,assessment_id INTEGER NOT NULL,body_json TEXT NOT NULL,digest TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE alpha_candidates(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,request_key TEXT NOT NULL,digest TEXT NOT NULL,assessment_id INTEGER NOT NULL,screen_id INTEGER NOT NULL,state_revision INTEGER NOT NULL,roadmap_id INTEGER,plan_id INTEGER,status TEXT NOT NULL,bundle_json TEXT NOT NULL,validation_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,UNIQUE(owner_id,request_key));
CREATE TABLE alpha_human_reviews(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,candidate_id INTEGER NOT NULL,digest TEXT NOT NULL,body_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE alpha_events(id INTEGER PRIMARY KEY,owner_id INTEGER NOT NULL,kind TEXT NOT NULL,from_candidate INTEGER,to_candidate INTEGER,body_json TEXT NOT NULL,created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
'''

def target(path,root=ROOT):
    root=Path(root).resolve();p=Path(path).resolve()
    if root.name!='.private-alpha' or p.name!='alpha.sqlite3' or not p.is_relative_to(root) or p.parent==root:
        raise ValueError('Use a dedicated <root>/.private-alpha/<preview>/alpha.sqlite3 store.')
    return p

class Store:
    def __init__(self,path,root=ROOT):
        self.path=target(path,root)
        if not self.path.is_file():raise ValueError('Initialise the isolated store explicitly before starting the preview.')
        with closing(self.connect()) as con:
            row=con.execute('SELECT * FROM alpha_meta WHERE singleton=1').fetchone()
            if row is None or row['version']!='stage9.alpha.1':raise ValueError('Not a compatible isolated alpha store.')
            self.owner_id=row['owner_id'];self.synthetic=bool(row['synthetic'])
    def connect(self):
        if self.path.resolve()!=self.path or not self.path.is_file():raise ValueError('Isolated store target changed or is missing.')
        con=sqlite3.connect(self.path.as_uri()+'?mode=rw',uri=True,timeout=10)
        con.row_factory=sqlite3.Row;con.execute('PRAGMA foreign_keys=ON');return con
    def scope(self):return database.connection_scope(self.connect)
    def backup(self,destination):
        p=Path(destination).resolve()
        if p.parent!=self.path.parent or p.exists() or p.suffix!='.sqlite3':raise ValueError('Choose a new snapshot in this isolated preview directory.')
        with closing(self.connect()) as src,closing(sqlite3.connect(p)) as dst:src.backup(dst)
        return p

def initialise(path,username,password,*,owner_id=1,synthetic=False,root=ROOT):
    p=target(path,root)
    if p.exists():raise ValueError('Never bootstrap or overwrite an existing database.')
    if type(owner_id) is not int or owner_id<1 or not isinstance(username,str) or not 1<=len(username)<=80 or not isinstance(password,str) or len(password)<12:
        raise ValueError('Provide a preview username and password of at least12characters.')
    p.parent.mkdir(parents=True,exist_ok=True)
    con=sqlite3.connect(p);con.close()
    def connection():
        c=sqlite3.connect(p);c.row_factory=sqlite3.Row;return c
    with database.connection_scope(connection):database.create_tables()
    from coaching.adapters.lifecycle_store import migrate_lifecycle
    with closing(connection()) as con:
        migrate_lifecycle(con)
        con.executescript(DDL)
        with con:
            con.execute('INSERT INTO users(id,username,name,lastname,email,password) VALUES (?,?,?,?,?,?)',
                (owner_id,username,'Preview owner','','',generate_password_hash(password)))
            con.execute('INSERT INTO alpha_meta VALUES (1,?,?,?)',('stage9.alpha.1',owner_id,int(synthetic)))
            con.execute('INSERT INTO alpha_state(owner_id) VALUES (?)',(owner_id,))
    return Store(p,root)

def restore_snapshot(snapshot,destination,*,root=ROOT):
    source=Path(snapshot).resolve();dest=target(destination,root)
    if not source.is_relative_to(Path(root).resolve()) or dest.exists():raise ValueError('Restore only an isolated snapshot to a new preview; never overwrite history.')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with closing(sqlite3.connect(source.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(dest)) as dst:src.backup(dst)
    return Store(dest,root)
