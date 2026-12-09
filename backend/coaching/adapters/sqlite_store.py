"""Explicit additive migration and owned transactional proposal publication.

Never migrated at app startup. Call migrate on a disposable/local database first.
"""
from contextlib import closing
from copy import deepcopy
from datetime import date
import hashlib
import json
import re
import sqlite3
from ..contracts import CoachingError, Owner

DDL=(
    'CREATE TABLE IF NOT EXISTS coaching_schema_migrations(version INTEGER PRIMARY KEY, checksum TEXT NOT NULL)',
    '''CREATE TABLE IF NOT EXISTS coaching_requests(
       id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, request_key TEXT NOT NULL,
       request_hash TEXT NOT NULL, discipline_id TEXT NOT NULL, state TEXT NOT NULL,
       context_token TEXT NOT NULL, active_revision INTEGER NOT NULL, assessment_json TEXT NOT NULL,
       outcome_json TEXT, error_code TEXT, UNIQUE(user_id,request_key))''',
    '''CREATE TABLE IF NOT EXISTS coaching_roadmaps(
       id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, request_id INTEGER NOT NULL UNIQUE,
       discipline_id TEXT NOT NULL, revision INTEGER NOT NULL, status TEXT NOT NULL,
       goal_json TEXT NOT NULL, roadmap_json TEXT NOT NULL, plan_id INTEGER,
       FOREIGN KEY(request_id) REFERENCES coaching_requests(id))''',
    '''CREATE TABLE IF NOT EXISTS coaching_decisions(
       id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, roadmap_id INTEGER NOT NULL,
       decision_json TEXT NOT NULL, FOREIGN KEY(roadmap_id) REFERENCES coaching_roadmaps(id))''',
    '''CREATE TABLE IF NOT EXISTS coaching_roadmap_revisions(
       id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, roadmap_id INTEGER NOT NULL,
       revision INTEGER NOT NULL, body_json TEXT NOT NULL, source_decision_id INTEGER,
       UNIQUE(roadmap_id,revision), FOREIGN KEY(roadmap_id) REFERENCES coaching_roadmaps(id))''',
    'CREATE UNIQUE INDEX IF NOT EXISTS coaching_one_active ON coaching_roadmaps(user_id) WHERE status="active"',
)
CHECKSUM=hashlib.sha256('\n'.join(DDL).encode()).hexdigest()


def migrate(con):
    """Explicit, idempotent, additive. No existing rows/tables are rewritten."""
    with con:
        con.execute('BEGIN IMMEDIATE')
        for statement in DDL: con.execute(statement)
        old=con.execute('SELECT checksum FROM coaching_schema_migrations WHERE version=1').fetchone()
        if old and old[0]!=CHECKSUM:
            raise CoachingError('migration_conflict','The migration checksum differs.')
        con.execute('INSERT OR IGNORE INTO coaching_schema_migrations VALUES (1,?)',(CHECKSUM,))


class SQLiteCoachingRepository:
    def __init__(self,connection_factory): self.connect=connection_factory

    def _state_token(self,con,user_id):
        from training_coach import state_token
        return state_token(con,user_id)

    def installed(self):
        with closing(self.connect()) as con:
            return bool(con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='coaching_schema_migrations'").fetchone())

    def _ready(self,con):
        if not con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='coaching_schema_migrations'").fetchone():
            raise CoachingError('migration_required','Run the explicit local coaching migration before testing.')
        row=con.execute('SELECT checksum FROM coaching_schema_migrations WHERE version=1').fetchone()
        if not row or row[0]!=CHECKSUM:
            raise CoachingError('migration_conflict','The coaching migration does not match this code.')

    def claim(self,owner,key,digest,module_id,context):
        if not isinstance(owner,Owner) or not isinstance(key,str) or not re.fullmatch(r'[A-Za-z0-9_-]{16,100}',key):
            raise CoachingError('invalid_input','Provide a unique request key of 16–100 letters, digits, underscores or hyphens.')
        from training_coach import state_token
        with closing(self.connect()) as con,con:
            self._ready(con); con.execute('BEGIN IMMEDIATE')
            if not con.execute('SELECT 1 FROM users WHERE id=?',(owner.user_id,)).fetchone():
                raise CoachingError('forbidden','An authenticated owner is required.')
            old=con.execute('SELECT * FROM coaching_requests WHERE user_id=? AND request_key=?',(owner.user_id,key)).fetchone()
            if old:
                if old['request_hash']!=digest: raise CoachingError('idempotency_conflict','This request key belongs to different inputs.')
                result=json.loads(old['outcome_json']) if old['outcome_json'] else {'status':old['state'],'request_id':old['id'],'error_code':old['error_code']}
                return {'existing':True,'result':result}
            token=self._state_token(con,owner.user_id)
            if token!=context.get('_state_token'):
                raise CoachingError('stale_revision','Athlete data changed; refresh before requesting a proposal.')
            active=con.execute('SELECT COALESCE(MAX(revision),0) FROM coaching_roadmaps WHERE user_id=? AND status="active"',(owner.user_id,)).fetchone()[0]
            snapshot={'schema_version':1,'profile':context['profile'],'training_environment':context['body_details'].get('trainingEnvironment'),
                      'effective_from':context['effective_from'],'discipline_assessment':context.get('discipline_assessment',{}),
                      'assessment_version':context.get('assessment_version',1),
                      'exercise_preferences':deepcopy(context.get('exercise_preferences',{}))}
            cursor=con.execute('''INSERT INTO coaching_requests(user_id,request_key,request_hash,discipline_id,state,
                context_token,active_revision,assessment_json) VALUES (?,?,?,?,'pending',?,?,?)''',
                (owner.user_id,key,digest,module_id,token,active,json.dumps(snapshot)))
            return {'existing':False,'id':cursor.lastrowid}

    def save_roadmap(self,owner,request_id,goal,roadmap,context):
        with closing(self.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE')
            request=self._request(con,owner,request_id)
            if request['state']!='pending': raise CoachingError('stale_revision','This request is no longer pending.')
            body={**deepcopy(roadmap),'schema_version':1,'assessment_revision':request_id,
                  'goal_revision':request['active_revision']+1,'current_phase_id':roadmap['phases'][0]['id'],
                  'effective_from':context['effective_from'],'future_phases_provisional':True}
            cursor=con.execute('''INSERT INTO coaching_roadmaps(user_id,request_id,discipline_id,revision,status,goal_json,roadmap_json)
                VALUES (?,?,?,?,'validated',?,?)''',(owner.user_id,request_id,request['discipline_id'],request['active_revision']+1,
                json.dumps({**goal,'revision':request['active_revision']+1}),json.dumps(body)))
            con.execute('UPDATE coaching_requests SET state="roadmap_validated" WHERE id=?',(request_id,))
            con.execute('INSERT INTO coaching_roadmap_revisions(user_id,roadmap_id,revision,body_json) VALUES (?,?,?,?)',
                        (owner.user_id,cursor.lastrowid,request['active_revision']+1,json.dumps(body)))
            return cursor.lastrowid

    def _request(self,con,owner,request_id):
        row=con.execute('SELECT * FROM coaching_requests WHERE id=? AND user_id=?',(request_id,owner.user_id)).fetchone()
        if row is None: raise CoachingError('not_found','Coaching request not found.')
        return row

    def finish(self,owner,request_id,result):
        result={**deepcopy(result),'request_id':request_id,'schema_version':1}
        with closing(self.connect()) as con,con:
            self._request(con,owner,request_id)
            con.execute('UPDATE coaching_requests SET state=?,outcome_json=? WHERE id=?',
                        (result['status'],json.dumps(result),request_id))
        return result

    def fail(self,owner,request_id,code):
        with closing(self.connect()) as con,con:
            self._request(con,owner,request_id)
            con.execute('UPDATE coaching_requests SET state="failed",error_code=? WHERE id=?',(code,request_id))

    def accept(self,owner,roadmap_id,expected_revision,today):
        from training_coach import state_token,save_programme
        with closing(self.connect()) as con,con:
            self._ready(con); con.execute('BEGIN IMMEDIATE')
            row=con.execute('SELECT * FROM coaching_roadmaps WHERE id=? AND user_id=?',(roadmap_id,owner.user_id)).fetchone()
            if row is None: raise CoachingError('not_found','Roadmap proposal not found.')
            if row['status']=='active': return {'id':row['id'],'plan_id':row['plan_id'],'status':'active'}
            request=self._request(con,owner,row['request_id'])
            active=con.execute('SELECT COALESCE(MAX(revision),0) FROM coaching_roadmaps WHERE user_id=? AND status="active"',(owner.user_id,)).fetchone()[0]
            if (type(expected_revision) is not int or expected_revision!=request['active_revision'] or active!=expected_revision
                    or self._state_token(con,owner.user_id)!=request['context_token']):
                raise CoachingError('stale_revision','The proposal is stale; request a review of the latest results.')
            if request['state']!='proposal': raise CoachingError('invalid_state','Only a validated block proposal can be accepted.')
            result=json.loads(request['outcome_json']); snapshot=json.loads(request['assessment_json'])
            if date.fromisoformat(snapshot['effective_from'])<=today:
                raise CoachingError('stale_revision','The proposed start date has passed.')
            block=deepcopy(result['block'])
            block['coaching_metadata']={'engine_version':4,'schema_version':1,'roadmap_id':row['id'],
                'module_id':row['discipline_id'],'module_version':result['module_version'],
                'knowledge_version':result['knowledge_version'],'model_policy':'gpt-4o-mini-only',
                'prompt_versions':result['prompt_versions'],'provider_mode':result['provider_mode'],
                'profile':snapshot['profile'],'training_environment':snapshot['training_environment'],
                'exercise_preferences':snapshot.get('exercise_preferences',{}),
                'effective_from':snapshot['effective_from'],'block_horizon_weeks':len(block['weeks']),
                'repeat_stable_template':False}
            plan_id=save_programme(con,owner.user_id,block,snapshot['effective_from'])
            con.execute('UPDATE coaching_roadmaps SET status="superseded" WHERE user_id=? AND status="active"',(owner.user_id,))
            con.execute('UPDATE coaching_roadmaps SET status="active",plan_id=? WHERE id=?',(plan_id,row['id']))
            return {'id':row['id'],'plan_id':plan_id,'status':'active'}

    def current(self,owner):
        with closing(self.connect()) as con:
            self._ready(con)
            row=con.execute('SELECT * FROM coaching_roadmaps WHERE user_id=? AND status="active"',(owner.user_id,)).fetchone()
            if not row: return None
            plan=con.execute('SELECT effective_from FROM training_plans WHERE user_id=? AND id=?',(owner.user_id,row['plan_id'])).fetchone()
            return {'id':row['id'],'revision':row['revision'],'discipline_id':row['discipline_id'],
                    'status':row['status'],'goal':json.loads(row['goal_json']), 'roadmap':json.loads(row['roadmap_json']),
                    'plan_id':row['plan_id'],'block_effective_from':plan[0] if plan else None}

    def record_review(self,owner,roadmap_id,decision,context,expected_revision):
        from training_coach import state_token
        with closing(self.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE')
            row=con.execute('SELECT * FROM coaching_roadmaps WHERE id=? AND user_id=? AND status="active"',(roadmap_id,owner.user_id)).fetchone()
            if not row: raise CoachingError('not_found','Roadmap not found.')
            if row['revision']!=expected_revision or self._state_token(con,owner.user_id)!=context['_state_token']:
                raise CoachingError('stale_revision','The roadmap or actual results changed during review.')
            recorded={**decision,'expected_revision':row['revision'],'context_token':context['_state_token'],
                      'applied':False,'before_roadmap':json.loads(row['roadmap_json'])}
            cursor=con.execute('INSERT INTO coaching_decisions(user_id,roadmap_id,decision_json) VALUES (?,?,?)',
                        (owner.user_id,roadmap_id,json.dumps(recorded)))
            return {**decision,'decision_id':cursor.lastrowid,'expected_revision':row['revision']}

    def accept_review(self,owner,decision_id,expected_revision):
        from training_coach import state_token
        with closing(self.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE')
            saved=con.execute('SELECT * FROM coaching_decisions WHERE id=? AND user_id=?',(decision_id,owner.user_id)).fetchone()
            if not saved: raise CoachingError('not_found','Review not found.')
            decision=json.loads(saved['decision_json'])
            if decision['applied']: return {'status':'applied','decision_id':decision_id}
            row=con.execute('SELECT * FROM coaching_roadmaps WHERE id=? AND user_id=? AND status="active"',
                            (saved['roadmap_id'],owner.user_id)).fetchone()
            if (not row or type(expected_revision) is not int or expected_revision!=decision['expected_revision'] or
                    row['revision']!=expected_revision or self._state_token(con,owner.user_id)!=decision['context_token']):
                raise CoachingError('stale_revision','The strategy review is stale.')
            if decision['status']!='revision_proposal': raise CoachingError('invalid_state','Only proposed phase revisions may be accepted.')
            body=decision['proposed_roadmap']; revision=row['revision']+1
            con.execute('INSERT INTO coaching_roadmap_revisions(user_id,roadmap_id,revision,body_json,source_decision_id) VALUES (?,?,?,?,?)',
                        (owner.user_id,row['id'],revision,json.dumps(body),decision_id))
            con.execute('UPDATE coaching_roadmaps SET revision=?,roadmap_json=? WHERE id=?',(revision,json.dumps(body),row['id']))
            decision['applied']=True
            con.execute('UPDATE coaching_decisions SET decision_json=? WHERE id=?',(json.dumps(decision),decision_id))
            return {'status':'applied','decision_id':decision_id}
