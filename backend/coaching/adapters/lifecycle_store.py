"""Generic owned report/decision/block storage. No discipline methodology."""
from contextlib import closing
from copy import deepcopy
from datetime import date,timedelta,datetime,timezone
import hashlib
import json
import re
from ..contracts import CoachingError
from .sqlite_store import SQLiteCoachingRepository,migrate

DDL=(
    '''CREATE TABLE IF NOT EXISTS coaching_review_reports(id INTEGER PRIMARY KEY,user_id INTEGER NOT NULL,
       request_key TEXT NOT NULL,report_hash TEXT NOT NULL,observed_on TEXT NOT NULL,schema_id TEXT NOT NULL,
       body_json TEXT NOT NULL,supersedes_id INTEGER,UNIQUE(user_id,request_key))''',
    '''CREATE TABLE IF NOT EXISTS coaching_decision_keys(user_id INTEGER NOT NULL,roadmap_id INTEGER NOT NULL,
       review_key TEXT NOT NULL,decision_id INTEGER NOT NULL,PRIMARY KEY(user_id,roadmap_id,review_key))''',
    '''CREATE TABLE IF NOT EXISTS coaching_block_revisions(id INTEGER PRIMARY KEY,user_id INTEGER NOT NULL,
       roadmap_id INTEGER NOT NULL,revision INTEGER NOT NULL,plan_id INTEGER NOT NULL,parent_plan_id INTEGER,
       decision_id INTEGER NOT NULL,UNIQUE(user_id,roadmap_id,revision))''',
)
CHECKSUM=hashlib.sha256('\n'.join(DDL).encode()).hexdigest()


def migrate_lifecycle(con):
    migrate(con)
    with con:
        con.execute('BEGIN IMMEDIATE')
        for statement in DDL:con.execute(statement)
        row=con.execute('SELECT checksum FROM coaching_schema_migrations WHERE version=2').fetchone()
        if row and row[0]!=CHECKSUM:raise CoachingError('migration_conflict','Lifecycle migration checksum differs.')
        con.execute('INSERT OR IGNORE INTO coaching_schema_migrations VALUES (2,?)',(CHECKSUM,))


class LifecycleRepository(SQLiteCoachingRepository):
    def lifecycle_installed(self,con):
        return bool(con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='coaching_review_reports'").fetchone())

    def ready_lifecycle(self,con):
        self._ready(con)
        row=con.execute('SELECT checksum FROM coaching_schema_migrations WHERE version=2').fetchone()
        if not row:raise CoachingError('migration_required','Run the explicit isolated lifecycle migration before testing.')
        if row[0]!=CHECKSUM:raise CoachingError('migration_conflict','Lifecycle migration checksum differs.')

    def _state_token(self,con,user_id):
        token=super()._state_token(con,user_id)
        if not self.lifecycle_installed(con):return token
        rows=[tuple(r) for r in con.execute('SELECT id,report_hash,supersedes_id FROM coaching_review_reports WHERE user_id=? ORDER BY id',(user_id,))]
        return hashlib.sha256((token+json.dumps(rows)).encode()).hexdigest() if rows else token

    def save_report(self,owner,key,report,supersedes=None):
        if not isinstance(key,str) or not re.fullmatch(r'[A-Za-z0-9_-]{16,100}',key):
            raise CoachingError('invalid_input','Provide an immutable report request key.')
        body=json.dumps(report,sort_keys=True);digest=hashlib.sha256(body.encode()).hexdigest()
        with closing(self.connect()) as con,con:
            self.ready_lifecycle(con);con.execute('BEGIN IMMEDIATE')
            old=con.execute('SELECT * FROM coaching_review_reports WHERE user_id=? AND request_key=?',(owner.user_id,key)).fetchone()
            if old:
                if old['report_hash']!=digest or old['supersedes_id']!=supersedes:raise CoachingError('idempotency_conflict','Report key belongs to other input.')
                return {'id':old['id'],'report':json.loads(old['body_json'])}
            if supersedes is not None:
                if type(supersedes) is not int or not con.execute('SELECT id FROM coaching_review_reports WHERE user_id=? AND id=?',(owner.user_id,supersedes)).fetchone():
                    raise CoachingError('not_found','Original report not found.')
            cursor=con.execute('INSERT INTO coaching_review_reports(user_id,request_key,report_hash,observed_on,schema_id,body_json,supersedes_id) VALUES (?,?,?,?,?,?,?)',
                (owner.user_id,key,digest,report['observed_on'],'resistance.review.v1',body,supersedes))
            return {'id':cursor.lastrowid,'report':deepcopy(report)}

    def augment_context(self,owner,context):
        from training_coach import state_token
        with closing(self.connect()) as con:
            if state_token(con,owner.user_id)!=context['_state_token']:
                raise CoachingError('stale_revision','Athlete data changed while collecting the review context.')
            if not self.lifecycle_installed(con):return context
            start=(date.fromisoformat(context['effective_from'])-timedelta(days=56)).isoformat()
            rows=con.execute('''SELECT r.* FROM coaching_review_reports r WHERE r.user_id=? AND r.observed_on>=? AND r.observed_on<?
                AND NOT EXISTS(SELECT 1 FROM coaching_review_reports c WHERE c.user_id=r.user_id AND c.supersedes_id=r.id)
                ORDER BY r.observed_on,r.id''',(owner.user_id,start,context['effective_from'])).fetchall()
            reports=[{**json.loads(r['body_json']),'reference':f'review_report:{r["id"]}'} for r in rows]
            result={**context,'_state_token':self._state_token(con,owner.user_id),'review_report_history':reports}
            if reports:
                result.update(review_report=reports[-1],review_report_reference=reports[-1]['reference'])
                result['checkins']=[{**reports[-1],'week_end':reports[-1]['observed_on']},*context.get('checkins',[])]
            # Preferences are durable constraints, not recovery observations.
            # Do not expire them with the bounded performance-report window.
            preference_rows=con.execute('''SELECT r.id,r.body_json FROM coaching_review_reports r WHERE r.user_id=? AND r.observed_on<?
                AND NOT EXISTS(SELECT 1 FROM coaching_review_reports c WHERE c.user_id=r.user_id AND c.supersedes_id=r.id)
                ORDER BY r.observed_on DESC,r.id DESC''',(owner.user_id,context['effective_from']))
            for row in preference_rows:
                saved=json.loads(row['body_json'])
                if 'preferences' in saved:
                    result['exercise_preferences']=saved['preferences'];result['exercise_preferences_reference']=f'review_report:{row["id"]}'
                    break
            return result

    def record_review(self,owner,roadmap_id,decision,context,expected_revision):
        if not context.get('_lifecycle_enabled'):return super().record_review(owner,roadmap_id,decision,context,expected_revision)
        key=hashlib.sha256(json.dumps({'context':context['_state_token'],'revision':expected_revision,
            'effective_from':context['effective_from'],'feedback':context.get('feedback',''),
            'policy':decision.get('policy_version')},sort_keys=True).encode()).hexdigest()
        with closing(self.connect()) as con,con:
            self.ready_lifecycle(con);con.execute('BEGIN IMMEDIATE')
            row=con.execute('SELECT * FROM coaching_roadmaps WHERE user_id=? AND id=? AND status="active"',(owner.user_id,roadmap_id)).fetchone()
            if not row:raise CoachingError('not_found','Active roadmap not found.')
            if row['revision']!=expected_revision or self._state_token(con,owner.user_id)!=context['_state_token']:
                raise CoachingError('stale_revision','Review observations or strategy changed.')
            old=con.execute('SELECT decision_id FROM coaching_decision_keys WHERE user_id=? AND roadmap_id=? AND review_key=?',(owner.user_id,roadmap_id,key)).fetchone()
            if old:
                saved=json.loads(con.execute('SELECT decision_json FROM coaching_decisions WHERE id=? AND user_id=?',(old[0],owner.user_id)).fetchone()[0])
                return {**saved,'decision_id':old[0]}
            recorded={**deepcopy(decision),'expected_revision':expected_revision,'context_token':context['_state_token'],
                'applied':False,'before_roadmap':json.loads(row['roadmap_json']),
                'recorded_at':datetime.now(timezone.utc).isoformat(),'review_effective_from':context['effective_from'],
                'review_inputs':{'report_reference':context.get('review_report_reference'),
                    'actual_result_count':len(context.get('recent_results',[])),
                    'scheduled_session_count':len(context.get('scheduled_history',[]))}}
            cursor=con.execute('INSERT INTO coaching_decisions(user_id,roadmap_id,decision_json) VALUES (?,?,?)',(owner.user_id,roadmap_id,json.dumps(recorded)))
            con.execute('INSERT INTO coaching_decision_keys VALUES (?,?,?,?)',(owner.user_id,roadmap_id,key,cursor.lastrowid))
            return {**recorded,'decision_id':cursor.lastrowid}

    def accept_review(self,owner,decision_id,expected_revision,today=None,*,allow_lifecycle=False):
        with closing(self.connect()) as con:
            saved=con.execute('SELECT decision_json FROM coaching_decisions WHERE user_id=? AND id=?',(owner.user_id,decision_id)).fetchone()
            if not saved:raise CoachingError('not_found','Review not found.')
            if json.loads(saved[0])['status']!='adaptation_proposal':return super().accept_review(owner,decision_id,expected_revision)
        if allow_lifecycle is not True:raise CoachingError('engine_disabled','Adaptive publication is disabled pending review.')
        from training_coach import save_programme
        today=today or date.today()
        with closing(self.connect()) as con,con:
            self.ready_lifecycle(con);con.execute('BEGIN IMMEDIATE')
            saved=con.execute('SELECT * FROM coaching_decisions WHERE user_id=? AND id=?',(owner.user_id,decision_id)).fetchone();decision=json.loads(saved['decision_json'])
            if decision['applied']:return {'status':'applied','decision_id':decision_id,'plan_id':decision['published_plan_id']}
            row=con.execute('SELECT * FROM coaching_roadmaps WHERE user_id=? AND id=? AND status="active"',(owner.user_id,saved['roadmap_id'])).fetchone()
            if (not row or type(expected_revision) is not int or expected_revision!=decision['expected_revision']
                or row['revision']!=expected_revision or self._state_token(con,owner.user_id)!=decision['context_token']):
                raise CoachingError('stale_revision','The proposal is stale; collect the latest observations.')
            start=date.fromisoformat(decision['effective_from'])
            if not today<start<=today+timedelta(days=90):raise CoachingError('stale_revision','The proposed future start is no longer valid.')
            block=deepcopy(decision['proposed_block']);roadmap=deepcopy(decision['proposed_roadmap']);revision=row['revision']+1
            block['coaching_metadata']={'engine_version':4,'schema_version':1,'module_id':row['discipline_id'],
                'module_version':decision['module_version'],'knowledge_version':decision['knowledge_version'],
                'model_policy':'gpt-4o-mini-only','provider_mode':'deterministic-policy','policy_version':decision['policy_version'],
                'roadmap_id':row['id'],'phase_id':roadmap['current_phase_id'],'decision_id':decision_id,'parent_plan_id':row['plan_id'],
                'profile':decision['profile_snapshot'],'training_environment':decision['training_environment'],
                'exercise_preferences':decision.get('exercise_preferences',{}),
                'effective_from':start.isoformat(),'block_horizon_weeks':len(block['weeks']),'repeat_stable_template':False}
            plan_id=save_programme(con,owner.user_id,block,start.isoformat())
            con.execute('INSERT INTO coaching_block_revisions(user_id,roadmap_id,revision,plan_id,parent_plan_id,decision_id) VALUES (?,?,?,?,?,?)',
                (owner.user_id,row['id'],revision,plan_id,row['plan_id'],decision_id))
            con.execute('INSERT INTO coaching_roadmap_revisions(user_id,roadmap_id,revision,body_json,source_decision_id) VALUES (?,?,?,?,?)',
                (owner.user_id,row['id'],revision,json.dumps(roadmap),decision_id))
            con.execute('UPDATE coaching_roadmaps SET revision=?,roadmap_json=?,plan_id=? WHERE id=?',(revision,json.dumps(roadmap),plan_id,row['id']))
            decision.update(applied=True,published_plan_id=plan_id)
            con.execute('UPDATE coaching_decisions SET decision_json=? WHERE id=?',(json.dumps(decision),decision_id))
            return {'status':'applied','decision_id':decision_id,'plan_id':plan_id}

    def history(self,owner,limit=30):
        with closing(self.connect()) as con:
            self._ready(con)
            rows=con.execute('SELECT id,roadmap_id,decision_json FROM coaching_decisions WHERE user_id=? ORDER BY id DESC LIMIT ?',(owner.user_id,limit)).fetchall()
            return [{'id':r['id'],'roadmap_id':r['roadmap_id'],**{k:v for k,v in json.loads(r['decision_json']).items()
                if k not in ('proposed_block','before_roadmap','context_token','profile_snapshot')}} for r in rows]

    def latest_report(self,owner,today):
        with closing(self.connect()) as con:
            if not self.lifecycle_installed(con):return None
            row=con.execute('''SELECT r.* FROM coaching_review_reports r WHERE r.user_id=? AND r.observed_on<=?
                AND NOT EXISTS(SELECT 1 FROM coaching_review_reports c WHERE c.user_id=r.user_id AND c.supersedes_id=r.id)
                ORDER BY r.observed_on DESC,r.id DESC LIMIT 1''',(owner.user_id,today.isoformat())).fetchone()
            return {'id':row['id'],'report':json.loads(row['body_json'])} if row else None
