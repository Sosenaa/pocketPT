"""Provider-free reviewed import, explicit publication and manual-review lifecycle."""
from contextlib import closing
from copy import deepcopy
from datetime import date,timedelta
import json,re
from coaching.contracts import Owner,CoachingError
from coaching.adapters.lifecycle_store import LifecycleRepository
from coaching.roadmaps import validate_roadmap
from coaching.resistance.assessment import validate_report
from progress_storage import current_day
from tracking_dates import number,validate_date
from training_coach import validate_profile,save_programme,WEEKDAYS,week_index
from .authority import Authority,POLICY,units_for
from .wire import fingerprint,unpack
from .shared_store import SharedDatabaseStore
from .frozen import assess,VERSION
from .continuation import diary_targets
from . import concerns
from coaching.disciplines.hypertrophy_readiness import normalise,ABSENT
from mobile_setup import require_claim

def fail(code,message):raise CoachingError(code,message)
def text(value,label,low=1,high=2000):
    if not isinstance(value,str) or not low<=len(value.strip())<=high:fail('invalid_input','Check '+label+'.')
    return value.strip()
def project_profile_assessment(previous,body,profile):
    """Map the saved PocketPT training profile to the current assessment contract."""
    from .authority import programme_supported
    from .integrated import coaching_body
    if not programme_supported(profile):return None
    focus=[]
    for kind_key,priority_key,label in (
        ('primary_priority_kind','primary_priority','Primary'),
        ('secondary_priority_kind','secondary_priority','Secondary'),
    ):
        priority=str(profile.get(priority_key) or '').strip()
        kind=profile.get(kind_key)
        if priority:
            description='exercise performance' if kind=='exercise_performance' else 'muscle development' if kind=='muscle_development' else 'focus'
            focus.append(f'{label} {description}: {priority}')
    existing=str(profile.get('specific_focus') or '').strip()
    details='; '.join(focus)
    combined='; '.join(part for part in (existing,details) if part)
    if details and details.casefold() not in existing.casefold() and len(combined)<=1200:
        profile['specific_focus']=combined
    saved_minutes=(previous or {}).get('profile',{}).get('session_minutes')
    if 'session_minutes' not in profile and saved_minutes is not None:
        profile.update(session_minutes=saved_minutes,weekly_minutes=saved_minutes*len(profile['available_days']))
    flex=(previous or {}).get('allow_time_flexibility',False)
    limits=(previous or {}).get('session_time_limits',{})
    training_goal={'hypertrophy':'gain_muscle','strength':'increase_strength'}.get(profile['primary_goal'],'maintain_weight')
    return {'body_details':coaching_body({**body,'goal':body['goal'] if 'training_objective' in profile else training_goal}),
            'profile':profile,'allow_time_flexibility':flex,'session_time_limits':limits}
def completion_recorded(snapshot):
    """Whether a stored completion records the exercise as finished.

    Pre-Stage-8.4 diary rows never stored is_complete; only that recognised
    legacy shape may default to complete. Set-level and Stage 8.4 snapshots
    must state completion explicitly.
    """
    if not isinstance(snapshot,dict):return False
    if 'is_complete' in snapshot:return snapshot['is_complete'] is True
    return ('sets' not in snapshot and 'alpha_policy' not in snapshot
            and {'name','planned_sets','planned_reps'} <= snapshot.keys())

def weekly_volume(stored_plan):
    """Authoritative accepted-week working and preparation totals."""
    weeks=stored_plan.get('weeks') or []
    working=preparation=0
    for workout in weeks[0].get('workouts',[]) if weeks else ():
        for exercise in workout.get('exercises',[]):
            targets=exercise.get('targets') or (exercise.get('typed_prescription') or {}).get('sets') or []
            for target in targets:
                repeat=target.get('repeat',1) or 0
                if target.get('set_type')=='working':working+=repeat
                elif target.get('set_type')=='warmup':preparation+=repeat
    return {'working_sets':working,'preparation_sets':preparation}

class Repository(LifecycleRepository):
    def _state_token(self,con,user_id):
        state=dict(con.execute('SELECT * FROM alpha_state WHERE owner_id=?',(user_id,)).fetchone())
        return fingerprint({'legacy':super()._state_token(con,user_id),'alpha':state})

class Service:
    def __init__(self,store):self.store=store;self.owner=Owner(store.owner_id);self.repo=Repository(store.connect)
    def state(self,con):return dict(con.execute('SELECT * FROM alpha_state WHERE owner_id=?',(self.owner.user_id,)).fetchone())
    def writable(self,state):
        if state['paused']:fail('engine_disabled','Programme changes are paused for this account.')
    def _row(self,con,table,identity):
        if table not in ('alpha_assessments','alpha_screens','alpha_candidates'):raise ValueError('Unknown alpha record.')
        row=con.execute('SELECT * FROM '+table+' WHERE id=? AND owner_id=?',(identity,self.owner.user_id)).fetchone()
        if not row:fail('not_found','Owned alpha record not found.')
        return dict(row)
    def event(self,con,kind,body,before=None,after=None):
        con.execute('INSERT INTO alpha_events(owner_id,kind,from_candidate,to_candidate,body_json) VALUES (?,?,?,?,?)',
            (self.owner.user_id,kind,before,after,json.dumps(body)))
    def save_assessment(self,raw,expected,*,setup_attempt=None):
        required={'body_details','profile'}
        if not isinstance(raw,dict) or not required<=set(raw)<=required|{'allow_time_flexibility','session_time_limits'}:
            fail('invalid_input','Complete the declared alpha assessment.')
        body=raw['body_details'];profile=validate_profile(raw['profile'])
        supplied=raw['profile'];frequency=supplied.get('requested_sessions_per_week')
        committed=supplied.get('committed_days',[])
        if frequency is not None and (type(frequency) is not int or not 1<=frequency<=len(profile['available_days'])):
            fail('invalid_input','Requested weekly sessions must fit available days.')
        if (not isinstance(committed,list) or any(not isinstance(day,str) for day in committed) or
            len(set(committed))!=len(committed) or any(day not in profile['available_days'] for day in committed) or
            frequency is not None and len(committed)>frequency):
            fail('invalid_input','Committed days must be distinct available days within the requested frequency.')
        if frequency is not None:profile['requested_sessions_per_week']=frequency
        if committed:profile['committed_days']=[day for day in WEEKDAYS if day in committed]
        from .authority import programme_supported
        if not programme_supported(profile):fail('invalid_input','Choose a compatible training goal and activity.')
        if not isinstance(body,dict) or set(body)!={'age','weight','height','gender','goal','trainingEnvironment','activity'}:fail('invalid_input','Complete your body and facility details.')
        if body['trainingEnvironment'] not in ('full_gym','home','limited_gym'):fail('invalid_input','Confirm your training facilities.')
        for key in ('age','weight','height'):number(body[key],key,minimum=1,integer=key=='age')
        for key in ('gender','activity'):text(body[key],key,1,50)
        if 'allow_time_flexibility' in raw and type(raw['allow_time_flexibility']) is not bool:
            fail('invalid_input','Invalid session time flexibility.')
        if 'session_time_limits' in raw:
            limits=raw['session_time_limits']
            if not isinstance(limits,dict) or set(limits)-set(WEEKDAYS):
                fail('invalid_input','Use a valid weekday for each explicit time limit.')
            for v in limits.values():number(v,'day time limit',minimum=1)
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE');state=self.state(con)
            require_claim(con,self.owner.user_id,setup_attempt)
            self.writable(state)
            if type(expected) is not int or expected!=state['revision']:fail('stale_revision','Assessment changed. Reload before saving.')
            saved=self._row(con,'alpha_assessments',state['assessment_id']) if state['assessment_id'] else None
            previous=json.loads(saved['body_json']) if saved else {}
            saved_minutes=previous.get('profile',{}).get('session_minutes')
            if 'session_minutes' not in profile and saved_minutes is not None:
                profile.update(session_minutes=saved_minutes,weekly_minutes=saved_minutes*len(profile['available_days']))
            limits=dict(previous.get('session_time_limits',{}))
            limits.update(raw.get('session_time_limits',{}))
            value={'body_details':body,'profile':profile,'session_time_limits':limits,
                'allow_time_flexibility':raw.get('allow_time_flexibility',previous.get('allow_time_flexibility',False)),
                'source':'synthetic_test' if self.store.synthetic else 'owner_report'}
            cur=con.execute('INSERT INTO alpha_assessments(owner_id,body_json,digest) VALUES (?,?,?)',(self.owner.user_id,json.dumps(value),fingerprint(value)))
            con.execute('UPDATE alpha_state SET assessment_id=?,screen_id=NULL,revision=revision+1 WHERE owner_id=?',(cur.lastrowid,self.owner.user_id))
            self.event(con,'assessment_saved',{'assessment_id':cur.lastrowid,'previous':state['assessment_id']})
        return self.status()
    def sync_profile_assessment(self,con,*,setup_attempt=None):
        """Bring the saved assessment in line with the current PocketPT profile."""
        state=self.state(con)
        require_claim(con,self.owner.user_id,setup_attempt)
        self.writable(state)
        return self.project_saved_profile(con,state)

    def project_saved_profile(self,con,state):
        """Reflect saved preferences in the caller's transaction, including while paused."""
        import training_coach as coach
        row=con.execute('SELECT age,weight,height,gender,goal,trainingEnvironment,activity FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1',(self.owner.user_id,)).fetchone()
        body=dict(row) if row else None
        if not body:return False
        profile=coach.profile_in_transaction(con,self.owner.user_id,body)
        saved=self._row(con,'alpha_assessments',state['assessment_id']) if state['assessment_id'] else None
        previous=json.loads(saved['body_json']) if saved else {}
        value=project_profile_assessment(previous,body,profile)
        if value is None or (previous and {k:previous.get(k) for k in value}==value):return False
        cur=con.execute('INSERT INTO alpha_assessments(owner_id,body_json,digest) VALUES (?,?,?)',
                        (self.owner.user_id,json.dumps(value),fingerprint(value)))
        con.execute('UPDATE alpha_state SET assessment_id=?,screen_id=NULL,revision=revision+1 WHERE owner_id=?',
                    (cur.lastrowid,self.owner.user_id))
        self.event(con,'assessment_saved',{'assessment_id':cur.lastrowid,'previous':state['assessment_id']})
        return True
    def save_screen(self,raw,expected,*,setup_attempt=None,replay=False,replay_only=False):
        fields={'answers','restrictions','attested','observed_on'}
        if not isinstance(raw,dict) or set(raw) not in (fields,fields|{'capabilities'}) or raw['attested'] is not True:fail('invalid_input','Complete and attest the readiness questions.')
        answers=raw['answers'];keys={'symptoms','clinician_limits','pain_injury_illness','other_uncertainty'}
        if not isinstance(answers,dict) or set(answers)!=keys or any(v not in ('no','yes','unknown') for v in answers.values()):fail('invalid_input','Answer each readiness question.')
        observed=validate_date(raw['observed_on'])
        if observed>current_day():fail('invalid_input','Readiness is a dated observation, not a future prediction.')
        restrictions=raw['restrictions']
        if not isinstance(restrictions,str) or len(restrictions)>2000:fail('invalid_input','Keep restrictions concise.')
        concern=any(v!='no' for v in answers.values()) or normalise(restrictions) not in ABSENT
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE');state=self.state(con)
            require_claim(con,self.owner.user_id,setup_attempt)
            self.writable(state)
            if not state['assessment_id']:fail('invalid_input','Save the actual athlete assessment first.')
            if type(expected) is not int or expected!=state['revision']:fail('stale_revision','Assessment or screening changed. Reload first.')
            if self.sync_profile_assessment(con,setup_attempt=setup_attempt):state=self.state(con)
            prior=self._row(con,'alpha_screens',state['screen_id']) if replay and state['screen_id'] else None
            if prior and prior['assessment_id']==state['assessment_id']:
                previous=json.loads(prior['body_json'])
                if all(previous.get(key)==raw.get(key) for key in fields|{'capabilities'}):
                    return self.status()
            if replay_only:
                fail('stale_revision','Setup is already complete. Open Train to update your readiness answers.')
            a=json.loads(self._row(con,'alpha_assessments',state['assessment_id'])['body_json'])
            from coaching.capabilities import limited, validate as validate_capabilities
            capabilities=raw.get('capabilities')
            if capabilities is not None:
                validate_capabilities(capabilities)
                if not limited(a['profile']):fail('invalid_input','Capability restrictions require a matching current assessment.')
            from coaching.disciplines.hypertrophy_readiness import readiness_concern
            concern=concern or readiness_concern({'profile':a['profile'],'body_details':a['body_details'],
                'capabilities':capabilities,'readiness_answers':answers,'checkins':[]}) is not None
            value={**deepcopy(raw),'source':'synthetic_test' if self.store.synthetic else 'owner_self_report',
                'schema_version':'alpha.readiness.v1','assessment_id':state['assessment_id'],
                'status':'requires_review' if concern else 'completed_no_reported_concerns',
                'medical_certification':False,'external_professional_clearance_verified':False,
                'guidance_source':'https://www.gha.gi/public-health/physical-activity-guidelines/safety/'}
            cur=con.execute('INSERT INTO alpha_screens(owner_id,assessment_id,body_json,digest) VALUES (?,?,?,?)',
                (self.owner.user_id,state['assessment_id'],json.dumps(value),fingerprint(value)))
            con.execute('UPDATE alpha_state SET screen_id=?,revision=revision+1 WHERE owner_id=?',(cur.lastrowid,self.owner.user_id))
            self.event(con,'readiness_saved',{'screen_id':cur.lastrowid,'status':value['status']})
        return self.status()
    def _restriction_evidence(self,con,state,body):
        """Keep relevant legacy safety evidence when training preferences change."""
        screen_id=state['screen_id']
        if screen_id:
            return self._row(con,'alpha_screens',screen_id)
        latest=con.execute('SELECT * FROM alpha_screens WHERE owner_id=? ORDER BY id DESC LIMIT 1',
                           (self.owner.user_id,)).fetchone()
        if latest:
            screen=json.loads(latest['body_json'])
            if screen['status']=='requires_review':
                return dict(latest)
            if screen.get('capabilities'):
                prior=json.loads(self._row(con,'alpha_assessments',latest['assessment_id'])['body_json'])
                if prior['profile'].get('limitations')==body['profile'].get('limitations'):
                    return dict(latest)
        return None

    def has_training_restrictions(self,con,state):
        if not state['assessment_id']:
            return True
        body=json.loads(self._row(con,'alpha_assessments',state['assessment_id'])['body_json'])
        evidence=self._restriction_evidence(con,state,body)
        screen=json.loads(evidence['body_json']) if evidence else {}
        from coaching.disciplines.hypertrophy_readiness import readiness_concern
        return screen.get('status')=='requires_review' or readiness_concern({
            'profile':body['profile'],'body_details':body['body_details'],
            'capabilities':screen.get('capabilities'),'readiness_answers':screen.get('answers'),
        }) is not None

    def _context(self,con,start,*,require_resolved_concerns=False):
        state=self.state(con)
        if not state['assessment_id']:fail('invalid_input','Save your training preferences first.')
        if not state['screen_id'] and not isinstance(self.store,SharedDatabaseStore):
            fail('invalid_input','The isolated preview requires its historical screening record.')
        a=self._row(con,'alpha_assessments',state['assessment_id'])
        body=json.loads(a['body_json'])
        s=self._restriction_evidence(con,state,body)
        screen=json.loads(s['body_json']) if s else {}
        today=current_day()
        actuals=self._logs(con)
        reports=concerns.load_reports(con,self.owner.user_id)
        unresolved=concerns.unresolved(con,self.owner.user_id,today,reports)
        if require_resolved_concerns and unresolved:
            fail('review_required',concerns.HOLD_MESSAGE)
        structured_restriction=any('limitations' in report['fields'] for report in unresolved)
        context={'body_details':body['body_details'],'profile':body['profile'],'effective_from':start,
            'session_time_limits':body['session_time_limits'],'recent_results':actuals,'checkins':[{**r,'week_end':r['observed_on']} for _,r in reports],
            'feedback':'','previous_programme':None,'replaces_plan_id':None}
        if 'capabilities' in screen:
            context['capabilities']=screen['capabilities']
        if 'training_objective' in body['profile']:
            from nutrition_preferences import preferences_row
            targets=preferences_row(con,self.owner.user_id,start)
            nutrition={'goal':body['body_details']['goal']}
            if targets:
                value=json.loads(targets['preferences_json'])
                nutrition.update(targets=value.get('targets'),target_mode=value['target_calculation']['mode'])
            context['nutrition_context']=nutrition
        if screen:
            context['readiness_answers']=screen['answers']
        checkins = con.execute('SELECT week_end,feedback_json FROM weekly_checkins WHERE user_id=? AND week_end<=? '
                               'ORDER BY week_end DESC LIMIT 4', (self.owner.user_id,today.isoformat()))
        context['checkins'].extend({**json.loads(row['feedback_json']), 'week_end':row['week_end']} for row in checkins)
        superseded = concerns.superseded_reports(con,self.owner.user_id)
        preferred = max(((report['observed_on'], identity, report['preferences']) for identity,report in reports
                         if identity not in superseded and report['observed_on']<=today.isoformat() and 'preferences' in report),
                        default=None)
        if preferred:
            context['exercise_preferences'] = preferred[2]
        from coaching.disciplines.hypertrophy_readiness import readiness_concern
        concern=readiness_concern(context)
        restricted=bool(concern or structured_restriction or screen.get('status')=='requires_review')
        if screen and state['screen_id']:
            status='reported_restrictions' if restricted else 'completed_passed'
            source='Persisted alpha owner readiness self-report; not medical certification.'
            reference=f'alpha_screen:{s["id"]}:{s["digest"]}'
        else:
            status='reported_restrictions' if restricted else 'incomplete'
            source='Saved training preferences and reported restrictions.'
            reference=f'alpha_assessment:{a["id"]}:{a["digest"]}'
        receipt={'version':1,'status':status,'source':source,'evidence_ref':reference,
            'reported_restrictions':(screen.get('restrictions') or 'Unresolved symptom or movement restriction') if restricted else ''}
        token=fingerprint({'assessment':a['digest'],'screen':s['digest'] if s else None,
                           'ids':[a['id'],s['id'] if s else None]})
        return state,body,context,receipt,token
    def authority(self,roadmap,start,*,full_catalogue=False,initial_contract=False):
        if initial_contract:
            allowed_roadmap = {'assessment','phases','review_cadence_weeks','event_timing','goal','sport'}
            allowed_phase = {'id','purpose','horizon_weeks','start_date','end_date','horizon_reason','entry_criteria','exit_criteria','milestones','measurements','provisional'}
            phases = roadmap.get('phases') if isinstance(roadmap,dict) else None
            seen_ids = set()
            valid = (isinstance(roadmap,dict) and {'assessment','phases'} <= set(roadmap) <= allowed_roadmap
                and isinstance(roadmap['assessment'],str) and roadmap['assessment'].strip()
                and isinstance(phases,list) and 1<=len(phases)<=5)
            if valid:
                for idx, phase in enumerate(phases):
                    max_weeks = 104 if (idx > 0 and phase.get('provisional') is True) else 6
                    if (not isinstance(phase,dict) or not {'id','purpose','horizon_weeks'} <= set(phase) <= allowed_phase
                        or not all(isinstance(phase[key],str) and phase[key].strip() for key in ('id','purpose'))
                        or phase['id'] in seen_ids
                        or type(phase['horizon_weeks']) is not int or not 1<=phase['horizon_weeks']<=max_weeks):
                        valid = False
                        break
                    seen_ids.add(phase['id'])
            if not valid:
                fail('invalid_input','Invalid initial workout storage metadata.')
        else:
            validate_roadmap(roadmap)
            if roadmap['feasibility']!='supported':fail('invalid_input','Import requires a reviewed supported roadmap.')
        start=validate_date(start).isoformat()
        with closing(self.store.connect()) as con:
            state,body,ctx,receipt,token=self._context(con,start)
            authority=Authority(ctx,roadmap,receipt,flexibility=body['allow_time_flexibility'],full_catalogue=full_catalogue,initial_contract=initial_contract)
            return authority,token,state
    def _repeat_source(self,con,identity,start,*,candidate_id=None):
        from .continuation import assess as assess_continuation
        state=self.state(con)
        self.writable(state)
        job=con.execute('SELECT * FROM alpha_generation_jobs WHERE id=? AND owner_id=?',
                        (identity,self.owner.user_id)).fetchone()
        if (not job or job['status']!=('running' if candidate_id is None else 'awaiting_review')
                or job['candidate_id']!=candidate_id
                or job['context_token']!=self.repo._state_token(con,self.owner.user_id)):
            fail('stale_revision','Training evidence changed or the repeat request is unavailable. Request a fresh review.')
        data=json.loads(job['input_json'])
        today=current_day()
        if (not data.get('continuation') or data['start_date']!=start or validate_date(start)<=today
                or data['continuation']!=assess_continuation(self,con,state,today)):
            fail('stale_revision','The repeat no longer matches the current training evidence. Request a fresh review.')
        source=self._row(con,'alpha_candidates',state['active_candidate'])
        return self._plan(con),json.loads(source['bundle_json'])

    def import_programme(self,key,raw,*,generated_by=None,continuation_job=None):
        if not isinstance(key,str) or not re.fullmatch(r'[A-Za-z0-9_-]{16,100}',key):fail('invalid_input','Use an immutable16–100character import key.')
        packet=unpack(raw)
        required={'version','policy_version','assessment_token','start_date','roadmap','prescription','units','provenance'}
        if not isinstance(packet,dict) or set(packet)!=required or packet['version']!='alpha.reviewed-import.v1' or packet['policy_version']!=POLICY:
            fail('invalid_input','Use the explicitly versioned Stage8.4 alpha import contract.')
        provenance=packet['provenance']
        if not isinstance(provenance,dict) or set(provenance)!={'kind','reference'}:fail('invalid_input','Supply reviewed programme provenance.')
        allowed=(('synthetic_fixture',) if self.store.synthetic else ('individual_programme','stage84_ai_generated'))
        if continuation_job is not None and generated_by is None:
            allowed=('reviewed_repeat',)
        if provenance['kind'] not in allowed:
            fail('invalid_input','Synthetic benchmark programmes cannot be imported as an owner programme.')
        activity = (generated_by or {}).get('generation_contract') == 'activity-block.1'
        if activity and provenance['kind'] not in ('stage84_ai_generated', 'synthetic_fixture'):
            fail('invalid_input','Activity prescriptions require a completed generation job.')
        if provenance['kind']=='stage84_ai_generated':
            contract=generated_by.get('generation_contract') if isinstance(generated_by,dict) else None
            ids=generated_by.get('request_ids') if isinstance(generated_by,dict) else None
            count_valid=(contract in ('initial-prescription.2','initial-prescription.3','initial-prescription.4','activity-block.1') and isinstance(ids,list) and 1<=len(ids)<=2) or (contract is None and isinstance(ids,list) and len(ids)==3)
            if not isinstance(generated_by,dict) or not count_valid or generated_by.get('model')!='gpt-6-luna' or generated_by.get('reasoning_effort')!='low' or generated_by.get('validation_status')!='valid_awaiting_qualitative_review' or any(not isinstance(v,str) or not v for v in ids):
                fail('invalid_input','AI provenance can only be assigned by a completed, independently validated Stage 8.4 generation job.')
        elif generated_by is not None and not (self.store.synthetic and provenance['kind']=='synthetic_fixture'):
            fail('invalid_input','Generation provenance is reserved for the integrated generation service.')
        if generated_by is not None:
            # Store execution evidence inside the immutable candidate packet;
            # it cannot be supplied through the public import route.
            packet['provenance']={**provenance,**deepcopy(generated_by)}
        text(provenance['reference'],'programme source',10,500)
        generation_contract=(generated_by or provenance).get('generation_contract')
        repeat_plan = None
        if continuation_job is not None:
            with closing(self.store.connect()) as con:
                repeat_plan,source=self._repeat_source(con,continuation_job,packet['start_date'])
            generation_contract=source['provenance'].get('generation_contract')
            packet['provenance']={**provenance,'job_id':continuation_job}
            if generation_contract is not None:
                packet['provenance']['generation_contract']=generation_contract
        full_catalogue=generation_contract in ('initial-prescription.2','initial-prescription.3','initial-prescription.4')
        initial_contract=generation_contract in ('initial-prescription.3','initial-prescription.4')
        if activity:
            with closing(self.store.connect()) as con:
                state,_,context,receipt,token=self._context(con,packet['start_date'],require_resolved_concerns=True)
                job=con.execute('SELECT context_token,status FROM alpha_generation_jobs WHERE owner_id=? AND id=?',
                    (self.owner.user_id,generated_by['job_id'])).fetchone()
                if not job or job['status']!='running' or job['context_token']!=self.repo._state_token(con,self.owner.user_id):
                    fail('stale_revision','Training evidence changed. Request a fresh programme.')
        else:
            a,token,state=self.authority(packet['roadmap'],packet['start_date'],full_catalogue=full_catalogue,initial_contract=initial_contract)
            context=a.base.context
        if token!=packet['assessment_token']:fail('stale_revision','The programme was not prepared for this exact assessment and screening.')
        units=packet['units']
        if not isinstance(units,dict):fail('invalid_input','Review the measurement convention for every exact exercise variant.')
        if activity:
            from .generation import assess_activity
            result=assess_activity(packet['prescription'],context)
        elif initial_contract:
            from .generation import assess_initial
            result=assess_initial(a,packet['prescription'],units,repeat_plan=repeat_plan)
        else:result=assess(a,packet['prescription'],units,repeat_plan=repeat_plan)
        keys={e['exercise_key'] for s in packet['prescription'].get('sessions',{}).values() for e in s.get('exercises',[])}
        from coaching.capabilities import limited, eligible as capability_eligible
        if limited(context['profile']) and not keys <= {e['key'] for e in capability_eligible(context)}:
            fail('validation_failed','A proposed exercise is outside the confirmed individual capability set.')
        if set(units)!=keys or any(unit not in units_for(k) for k,unit in units.items()):fail('invalid_input','Review the measurement convention for every exact exercise variant.')
        digest=fingerprint(packet)
        with closing(self.store.connect()) as con:
            existing=con.execute('SELECT id,digest FROM alpha_candidates WHERE owner_id=? AND request_key=?',(self.owner.user_id,key)).fetchone()
            if existing:
                if existing['digest']!=digest:fail('idempotency_conflict','Import key belongs to different programme data.')
                return self.candidate(existing['id'])
        roadmap_id=None
        if result['status']=='valid_awaiting_qualitative_review':
            context={**context,'_state_token':None}
            with closing(self.store.connect()) as con,con:
                con.execute('BEGIN')
                context['_state_token']=self.repo._state_token(con,self.owner.user_id)
                if activity and context['_state_token']!=job['context_token']:
                    fail('stale_revision','Training evidence changed during validation.')
                if continuation_job is not None:
                    from .continuation import verify_repeat
                    source_plan,source=self._repeat_source(con,continuation_job,packet['start_date'])
                    if packet['roadmap']!=source['roadmap'] or units!=source['units']:
                        fail('validation_failed','A repeat must retain the reviewed roadmap and measurement units.')
                    verify_repeat(source_plan,result['block'],units)
            discipline=context['profile']['sport'] if activity else 'hypertrophy-private-alpha'
            claim=self.repo.claim(self.owner,key,digest,discipline,context)
            if claim['existing']:fail('invalid_state','An earlier import was interrupted; retain it and review before using a new key.')
            try:
                primary = context['profile']['primary_goal']
                goal={'schema_version':1,'objective':'build_muscle' if primary=='hypertrophy' else primary,
                      'priority':'primary','target_date':context['profile'].get('event_date'),
                      'parameters':{'focus':context['profile']['specific_focus']}}
                if 'training_objective' in context['profile']:
                    goal['parameters'].update(training_objective=context['profile']['training_objective'],
                                              body_composition_goal=context['profile']['body_composition_goal'])
                roadmap_id=self.repo.save_roadmap(self.owner,claim['id'],goal,packet['roadmap'],context)
                self.repo.finish(self.owner,claim['id'],{'status':'proposal','block':result['block'],'policy_version':POLICY,'provider_mode':'disabled-reviewed-import'})
            except BaseException:
                self.repo.fail(self.owner,claim['id'],'interrupted_import');raise
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE');now=self.state(con)
            self.writable(now)
            if now!=state:fail('stale_revision','Assessment, screening or active routing changed during import; nothing was activated.')
            job_id=(generated_by or {}).get('job_id') or continuation_job
            if job_id and con.execute("SELECT 1 FROM alpha_generation_jobs WHERE id=? AND owner_id=? AND phase='cancel_requested'",
                                      (job_id,self.owner.user_id)).fetchone():
                fail('invalid_state','Programme generation was cancelled.')
            if continuation_job is not None:
                self._repeat_source(con,continuation_job,packet['start_date'])
            # Zero preserves the existing NOT NULL candidate contract without fabricating a screen row.
            cur=con.execute('INSERT INTO alpha_candidates(owner_id,request_key,digest,assessment_id,screen_id,state_revision,roadmap_id,status,bundle_json,validation_json) VALUES (?,?,?,?,?,?,?,?,?,?)',
                (self.owner.user_id,key,digest,state['assessment_id'],state['screen_id'] or 0,state['revision'],roadmap_id,
                 'validated_pending_human_review' if roadmap_id else 'validation_rejected',json.dumps(packet),json.dumps(result)))
            self.event(con,'programme_imported',{'candidate':cur.lastrowid,'digest':digest,'policy':POLICY,'mandatory_status':result['status']})
        return self.candidate(cur.lastrowid)
    def discard(self,identity):
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE')
            self.writable(self.state(con))
            row=self._row(con,'alpha_candidates',identity)
            if row['status']=='discarded':
                return {'discarded':True}
            if row['status'] not in ('validated_pending_human_review','reviewed_pending_acceptance'):
                fail('invalid_state','Only an unaccepted programme can be discarded.')
            con.execute("UPDATE alpha_candidates SET status='discarded' WHERE id=? AND owner_id=?",
                        (identity,self.owner.user_id))
            con.execute("UPDATE alpha_generation_jobs SET status='cancelled' WHERE candidate_id=? AND owner_id=? AND status='awaiting_review'",
                        (identity,self.owner.user_id))
            self.event(con,'programme_discarded',{'candidate_id':identity})
        return {'discarded':True}

    def candidate(self,identity):
        with closing(self.store.connect()) as con:
            row=self._row(con,'alpha_candidates',identity)
            reviews=[{**dict(r),'body':json.loads(r['body_json'])} for r in con.execute('SELECT * FROM alpha_human_reviews WHERE owner_id=? AND candidate_id=? ORDER BY id',(self.owner.user_id,identity))]
        packet=json.loads(row['bundle_json'])
        repeat=packet['provenance']['kind']=='reviewed_repeat'
        return {**row,'bundle':packet,'validation':json.loads(row['validation_json']),'human_reviews':reviews,
            'unit_options':{k:[unit] if repeat else list(units_for(k)) for k,unit in packet['units'].items()}}
    def select_units(self,identity,raw):
        if not isinstance(raw,dict) or set(raw)!={'candidate_digest','request_key','units'}:fail('invalid_input','Declare the exact candidate and measurement choices.')
        candidate=self.candidate(identity)
        if candidate['status']!='validated_pending_human_review' or candidate['digest']!=raw['candidate_digest']:fail('invalid_state','Choose measurement conventions before individual review and acceptance.')
        if raw['units']==candidate['bundle']['units']:return candidate
        if candidate['bundle']['provenance']['kind']=='reviewed_repeat':
            fail('invalid_input','A reviewed repeat retains the existing measurement units.')
        packet=deepcopy(candidate['bundle']);packet['units']=raw['units']
        source=packet['provenance']
        generated={key:value for key,value in source.items() if key not in ('kind','reference')}
        packet['provenance']={key:source[key] for key in ('kind','reference')}
        # A new independently validated candidate preserves the original and
        # cannot inherit its human review or accepted history.
        return self.import_programme(raw['request_key'],json.dumps(packet),generated_by=generated or None)
    def review(self,identity,raw):
        if not isinstance(raw,dict) or set(raw)!={'candidate_digest','reviewer_name','reviewer_role','source_reference','notes','whole_programme_reviewed','matches_current_athlete'}:
            fail('invalid_input','Provide the complete individual human-review receipt.')
        if raw['whole_programme_reviewed'] is not True or raw['matches_current_athlete'] is not True:fail('invalid_input','Explicitly review the full programme for this athlete.')
        for field in ('reviewer_name','reviewer_role','source_reference'):text(raw[field],field,3,500)
        text(raw['notes'],'review notes',10)
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE');row=self._row(con,'alpha_candidates',identity);state=self.state(con)
            self.writable(state)
            if row['status']!='validated_pending_human_review' or row['digest']!=raw['candidate_digest']:fail('invalid_state','Review the exact validated pending candidate.')
            if (row['assessment_id'],row['screen_id'],row['state_revision'])!=(state['assessment_id'],state['screen_id'] or 0,state['revision']):fail('stale_revision','The programme requires review for the latest assessment.')
            body={**raw,'schema_version':'alpha.human-review.v1','source':'synthetic_fixture' if self.store.synthetic else 'owner-attested_individual_human_review',
                  'professional_credentials_independently_verified':False}
            con.execute('INSERT INTO alpha_human_reviews(owner_id,candidate_id,digest,body_json) VALUES (?,?,?,?)',(self.owner.user_id,identity,row['digest'],json.dumps(body)))
            con.execute('UPDATE alpha_candidates SET status="reviewed_pending_acceptance" WHERE id=?',(identity,))
            self.event(con,'human_review_recorded',{'candidate':identity,'digest':row['digest']})
        return self.candidate(identity)
    def accept(self,identity,expected,confirmed):
        if confirmed is not True:fail('invalid_input','Explicit programme acceptance is required.')
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE');row=self._row(con,'alpha_candidates',identity);state=self.state(con)
            self.writable(state)
            if row['status']!='reviewed_pending_acceptance':fail('invalid_state','Only an individually reviewed, unaccepted candidate can be accepted.')
            if type(expected) is not int or expected!=state['revision'] or row['state_revision']!=expected or row['assessment_id']!=state['assessment_id'] or row['screen_id']!=(state['screen_id'] or 0):
                fail('stale_revision','The current assessment, screening or programme changed.')
            review=con.execute('SELECT * FROM alpha_human_reviews WHERE owner_id=? AND candidate_id=? AND digest=?',(self.owner.user_id,identity,row['digest'])).fetchone()
            if not review:fail('review_required','Individual human review is required.')
            roadmap=con.execute('SELECT request_id FROM coaching_roadmaps WHERE user_id=? AND id=?',(self.owner.user_id,row['roadmap_id'])).fetchone()
            request=self.repo._request(con,self.owner,roadmap['request_id'])
            if request['context_token']!=self.repo._state_token(con,self.owner.user_id):
                fail('stale_revision','Actual results or recovery reports changed after import; individual review is required.')
            packet=json.loads(row['bundle_json']);start=validate_date(packet['start_date'])
            if any(unit not in units_for(key) for key,unit in packet['units'].items()):
                fail('invalid_input','Measurement conventions need a fresh import and individual review. Existing history is unchanged.')
            if start<=current_day():fail('stale_revision','Choose a future start, then prepare and review a fresh import.')
            # Rebuild trusted authority within the publication transaction; no provider.
            _,body,ctx,receipt,token=self._context(con,start.isoformat(),require_resolved_concerns=True)
            if receipt['status']=='reported_restrictions':
                fail('screening_required','Resolve reported training restrictions before accepting a programme.')
            if token!=packet['assessment_token']:fail('stale_revision','Assessment identity changed.')
            provenance=packet['provenance']
            if provenance.get('job_id') and con.execute("""SELECT 1 FROM alpha_generation_jobs
                    WHERE id=? AND owner_id=? AND (phase='cancel_requested' OR status='cancelled')""",
                    (provenance['job_id'],self.owner.user_id)).fetchone():
                fail('invalid_state','Programme generation was cancelled.')
            generation_contract=provenance.get('generation_contract')
            repeat_plan = None
            if provenance['kind']=='reviewed_repeat':
                repeat_plan,source=self._repeat_source(con,provenance['job_id'],start.isoformat(),candidate_id=identity)
                source_contract=source['provenance'].get('generation_contract')
                if 'generation_contract' in provenance and generation_contract!=source_contract:
                    fail('validation_failed','The repeat validation contract does not match the reviewed source programme.')
                # Pending repeats created before the contract was stored retain their original source authority.
                generation_contract=source_contract
            initial_contract=generation_contract in ('initial-prescription.3','initial-prescription.4')
            activity=generation_contract=='activity-block.1'
            if activity:
                from .generation import assess_activity
                valid=assess_activity(packet['prescription'],ctx)
            else:
                a=Authority(ctx,packet['roadmap'],receipt,flexibility=body['allow_time_flexibility'],
                            full_catalogue=generation_contract in ('initial-prescription.2','initial-prescription.3','initial-prescription.4'),initial_contract=initial_contract)
            if initial_contract:
                from .generation import assess_initial
                valid=assess_initial(a,packet['prescription'],packet['units'],repeat_plan=repeat_plan)
            elif not activity:valid=assess(a,packet['prescription'],packet['units'],repeat_plan=repeat_plan)
            if valid['status']!='valid_awaiting_qualitative_review':fail('validation_failed','The complete imported programme no longer passes independent validation.')
            from coaching.capabilities import limited, eligible as capability_eligible
            if limited(ctx['profile']):
                keys={e['exercise_key'] for s in packet['prescription'].get('sessions',{}).values() for e in s.get('exercises',[])}
                if not keys <= {e['key'] for e in capability_eligible(ctx)}:
                    fail('validation_failed','A reviewed exercise is outside the current individual capability set.')
            reviewed_block = json.loads(row['validation_json'])['block']
            if fingerprint(valid['block']) != fingerprint(reviewed_block):
                fail('stale_revision','The projected prescription changed. Import a fresh candidate for individual review.')
            from coaching.resistance.prescriptions import clone_block
            if activity:
                block=valid['block']
            else:
                block=clone_block(valid['block'],packet['roadmap']['phases'][0]['horizon_weeks'])
                block['plan_name']={'hypertrophy':'Build muscle', 'strength':'Strength', 'maintenance':'Maintain fitness',
                                    'mixed':'Mixed resistance training'}[ctx['profile']['primary_goal']]
            if provenance['kind']=='reviewed_repeat':
                from .continuation import verify_repeat
                verify_repeat(repeat_plan,valid['block'],packet['units'])
                provider_mode='provider_free_repeat';model=None;reasoning=None;origin='reviewed_repeat'
                generation_job_id=provenance['job_id'];request_ids=[];generated_at=None
            elif provenance['kind']=='stage84_ai_generated':
                provider_mode='responses_api';model=provenance['model'];reasoning=provenance['reasoning_effort'];origin='stage84_ai_generated'
                generation_job_id=provenance['job_id'];request_ids=provenance['request_ids'];generated_at=provenance['generated_at']
            elif provenance['kind']=='synthetic_fixture':
                provider_mode='synthetic_fixture';model=provenance.get('model');reasoning=provenance.get('reasoning_effort');origin='synthetic_test';generation_job_id=provenance.get('job_id');request_ids=provenance.get('request_ids',[]);generated_at=provenance.get('generated_at')
            else:
                provider_mode='disabled';model=None;reasoning=None;origin='manual_reviewed_import';generation_job_id=None;request_ids=[];generated_at=None
            block['coaching_metadata']={'engine_version':4,'module_id':'hypertrophy-private-alpha','module_version':POLICY,'policy_version':VERSION,
                'effective_from':start.isoformat(),'block_horizon_weeks':len(block['weeks']),'repeat_stable_template':False,
                'origin':origin,'generation_job_id':generation_job_id,'provider_request_ids':request_ids,
                'provider_request_count':len(request_ids),'generation_contract':generation_contract,
                'model_identifier':model,'reasoning_effort':reasoning,'provider_mode':provider_mode,
                'independent_validation':'valid_awaiting_qualitative_review','generated_at':generated_at,
                'human_review_id':None,'accepted_at':None,'roadmap_id':row['roadmap_id'],
                'profile':ctx['profile'],'training_environment':ctx['body_details']['trainingEnvironment']}
            if activity:
                block['coaching_metadata']['module_id']=ctx['profile']['sport']
            else:
                for week in block['weeks']:
                    for workout in week['workouts']:
                        for e in workout['exercises']:
                            e.update(alpha_policy=POLICY,measurement_unit=packet['units'][e['exercise_key']])
                            e['targets']=diary_targets(e)
            plan_id=save_programme(con,self.owner.user_id,block,start.isoformat())
            if block['coaching_metadata']['origin']=='stage84_ai_generated':
                # Acceptance is the durable human-review event, distinct from generation.
                metadata=json.loads(con.execute('SELECT coaching_json FROM training_plans WHERE id=? AND user_id=?',(plan_id,self.owner.user_id)).fetchone()[0])
                metadata['coaching_metadata']['human_review_id']=review['id']
                metadata['coaching_metadata']['accepted_at']=current_day().isoformat()
                con.execute('UPDATE training_plans SET coaching_json=? WHERE id=? AND user_id=?',(json.dumps(metadata),plan_id,self.owner.user_id))
            legacy_fallback=con.execute('''SELECT id FROM training_plans WHERE user_id=? AND (effective_from IS NULL OR effective_from<=?)
                AND id NOT IN (SELECT plan_id FROM alpha_candidates WHERE owner_id=? AND plan_id IS NOT NULL) ORDER BY id DESC LIMIT 1''',
                (self.owner.user_id,start.isoformat(),self.owner.user_id)).fetchone()
            if legacy_fallback:
                con.execute('UPDATE alpha_state SET legacy_fallback_plan_id=COALESCE(legacy_fallback_plan_id,?) WHERE owner_id=?',(legacy_fallback['id'],self.owner.user_id))
            con.execute('UPDATE coaching_roadmaps SET status="superseded" WHERE user_id=? AND status="active"',(self.owner.user_id,))
            con.execute('UPDATE coaching_roadmaps SET status="active",plan_id=? WHERE id=? AND user_id=?',(plan_id,row['roadmap_id'],self.owner.user_id))
            con.execute('UPDATE alpha_candidates SET status="accepted",plan_id=? WHERE id=?',(plan_id,identity))
            con.execute('UPDATE alpha_state SET active_candidate=?,revision=revision+1 WHERE owner_id=?',(identity,self.owner.user_id))
            self.event(con,'explicit_acceptance',{'candidate':identity,'plan_id':plan_id,'review_id':review['id'],'expected_revision':expected},state['active_candidate'],identity)
        return self.status()
    def rollback(self,expected,target=None):
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE');state=self.state(con)
            if type(expected) is not int or expected!=state['revision']:fail('stale_revision','Reload current routing before rollback.')
            row=self._row(con,'alpha_candidates',target) if target is not None else None
            if row:self.writable(state)
            if row and (row['status']!='accepted' or not row['plan_id']):fail('invalid_input','Rollback can only restore an already reviewed and accepted version.')
            if row and (row['assessment_id'],row['screen_id'])!=(state['assessment_id'],state['screen_id'] or 0):
                fail('stale_revision','The previous programme needs review against the current assessment before restoring routing.')
            if row and concerns.unresolved(con,self.owner.user_id,current_day()):
                fail('review_required','Reported concerns require individual review before restoring a programme.')
            con.execute('UPDATE coaching_roadmaps SET status="superseded" WHERE user_id=? AND status="active"',(self.owner.user_id,))
            if row:con.execute('UPDATE coaching_roadmaps SET status="active" WHERE id=?',(row['roadmap_id'],))
            con.execute('UPDATE alpha_state SET active_candidate=?,revision=revision+1 WHERE owner_id=?',(target,self.owner.user_id))
            self.event(con,'rollback',{'preserved_all_history':True},state['active_candidate'],target)
        return self.status()
    def status(self):
        from coaching.capabilities import limited
        from coaching.disciplines.hypertrophy_readiness import readiness_concern
        from exercise_catalogue import available
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN')
            state=self.state(con)
            assessment=json.loads(self._row(con,'alpha_assessments',state['assessment_id'])['body_json']) if state['assessment_id'] else None
            screen=json.loads(self._row(con,'alpha_screens',state['screen_id'])['body_json']) if state['screen_id'] else None
            replacement=False
            if assessment and state['active_candidate']:
                accepted=self._row(con,'alpha_candidates',state['active_candidate'])
                if accepted['screen_id']!=(state['screen_id'] or 0) and state['screen_id']:
                    replacement=True
                if accepted['assessment_id']!=state['assessment_id']:
                    from .continuation import replacement_needed
                    previous=self._row(con,'alpha_assessments',accepted['assessment_id'])
                    replacement=replacement or replacement_needed(json.loads(previous['body_json']),assessment)
            candidates=[]
            token=None
            for row in con.execute('''SELECT id,digest,status,plan_id,created_at,state_revision,
                    CASE WHEN status IN ('validated_pending_human_review','reviewed_pending_acceptance')
                        THEN bundle_json END AS pending_bundle
                    FROM alpha_candidates WHERE owner_id=? ORDER BY id DESC''',(self.owner.user_id,)):
                candidate=dict(row)
                pending=candidate.pop('pending_bundle')
                if pending and candidate['state_revision']==state['revision']:
                    provenance=json.loads(pending)['provenance']
                    if provenance['kind']=='reviewed_repeat':
                        token=token or self.repo._state_token(con,self.owner.user_id)
                        job=con.execute('''SELECT status,context_token FROM alpha_generation_jobs
                            WHERE id=? AND owner_id=? AND candidate_id=?''',
                            (provenance['job_id'],self.owner.user_id,candidate['id'])).fetchone()
                        if not job or job['status']!='awaiting_review' or job['context_token']!=token:
                            candidate['status']='stale'
                candidates.append(candidate)
        concern=readiness_concern({'profile':assessment['profile'],'body_details':assessment['body_details'],
            'capabilities':screen.get('capabilities') if screen else None,
            'readiness_answers':screen.get('answers') if screen else None,'checkins':[]}) if assessment else None
        followups=list(concern['questions']) if concern else []
        if screen and any(answer!='no' for answer in screen['answers'].values()):
            followups.append('Review reported symptoms, uncertainty or clinician advice before requesting training.')
        return {'policy_version':POLICY,'synthetic':self.store.synthetic,'state':state,'assessment':assessment,'screening':screen,
            'capability_questions':followups,
            'capability_required':bool(assessment and limited(assessment['profile'])),
            'capability_exercises':([{'key':e['key'],'name':e['name'],'equipment':e['equipment']} for e in available(assessment)]
                                    if assessment and limited(assessment['profile']) else []),
            'candidates':candidates,'replacement_needed':replacement,
            'autonomous_generation':False,'automatic_progression':False,'public_gate':'CLOSED'}
    def plan(self,identity=None):
        with closing(self.store.connect()) as con:
            return self._plan(con,identity)
    def _plan(self,con,identity=None):
        state=self.state(con);identity=identity if identity is not None else state['active_candidate']
        if identity is None:return None
        row=self._row(con,'alpha_candidates',identity)
        if not row['plan_id']:fail('invalid_state','This candidate has no accepted workout history.')
        p=con.execute('SELECT * FROM training_plans WHERE user_id=? AND id=?',(self.owner.user_id,row['plan_id'])).fetchone()
        start=validate_date(p['effective_from']);workouts=[]
        stored_plan=json.loads(p['coaching_json'] or '{}')
        stored_metadata=stored_plan.get('coaching_metadata',{})
        provenance={key:stored_metadata.get(key) for key in (
            'origin','model_identifier','reasoning_effort','provider_mode','generated_at','generation_contract','provider_request_count',
            'accepted_at','independent_validation','block_horizon_weeks') if key in stored_metadata}
        for w in con.execute('SELECT * FROM workouts WHERE plan_id=? ORDER BY id',(p['id'],)):
            day=start+timedelta(days=(w['week_index']-1)*7+(WEEKDAYS.index(w['day_name'])-start.weekday())%7)
            from training_adjustments import effective_exercise
            exercises=[]
            for original in con.execute('SELECT * FROM exercises WHERE workout_id=? ORDER BY id',(w['id'],)):
                e=effective_exercise(con,self.owner.user_id,day.isoformat(),original)
                exercises.append({'exercise_id':e['id'],'name':e['exercise_name'],'sets':e['sets'],'reps':e['reps'],
                    'prescription':json.loads(e['prescription_json']),
                    'replacement_revision':e.get('replacement_revision',0)})
            workouts.append({'id':w['id'],'day_name':w['day_name'],'date':day.isoformat(),'focus':w['focus'],'duration':w['exercise_duration'],'exercises':exercises})
        last_week = con.execute('SELECT MAX(week_index) FROM workouts WHERE plan_id=?',(p['id'],)).fetchone()[0]
        horizon = stored_metadata.get('block_horizon_weeks') or last_week or 1
        volume = weekly_volume(stored_plan)
        return {'plan_id':p['id'],'candidate_id':identity,'active':identity==state['active_candidate'],'name':p['plan_name'],
            'training_goal':stored_metadata.get('profile',{}).get('primary_goal'),
            **{key:stored_metadata['profile'][key] for key in ('training_objective','body_composition_goal')
               if key in stored_metadata.get('profile',{})},
            'effective_from':start.isoformat(),'effective_until':(start + timedelta(days=7*horizon-1)).isoformat(),
            'assessment':stored_plan.get('assessment'),'working_sets':volume['working_sets'],'preparation_sets':volume['preparation_sets'],
            'roadmap':json.loads(row['bundle_json'])['roadmap'],'workouts':workouts,
            'provenance':provenance}
    def save_observation(self,raw,key):
        report=validate_report(raw,current_day());return self.repo.save_report(self.owner,key,report)
    def resolve_concern(self,identity,raw):
        if (not isinstance(raw,dict) or set(raw)!={'evidence_report_id','confirm_resolution','review_reference'}
                or raw['confirm_resolution'] is not True or type(raw['evidence_report_id']) is not int
                or raw['evidence_report_id']<1):
            fail('invalid_input','Confirm individual review of this concern and identify the follow-up observation.')
        reference=text(raw['review_reference'],'individual review reference',10,500)
        evidence_id=raw['evidence_report_id']
        owner=self.owner.user_id
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE');self.writable(self.state(con))
            today=current_day()
            reports=dict(concerns.load_reports(con,owner))
            report=reports.get(identity);evidence=reports.get(evidence_id)
            if not report or not evidence:
                fail('not_found','Owned concern and follow-up observations are required.')
            superseded=concerns.superseded_reports(con,owner)
            if evidence_id in superseded:
                fail('stale_revision','The follow-up observation was superseded. Review the current evidence.')
            prior=concerns.resolutions(con,owner,today,superseded).get(identity)
            if prior:
                if (prior['evidence_report_id'],prior['review_reference'])==(evidence_id,reference):
                    return prior
                fail('invalid_state','This concern already has a recorded resolution.')
            fields=concerns.flagged_fields(report)
            if (not fields or evidence_id<=identity or not report['observed_on']<=evidence['observed_on']<=today.isoformat()
                    or not concerns.addresses(fields,evidence)):
                fail('invalid_input','The later owned observation must explicitly address every flagged field in this concern.')
            receipt={'schema_version':1,'report_id':identity,'evidence_report_id':evidence_id,'fields':fields,
                'review_reference':reference,'resolved_on':today.isoformat(),'actor_user_id':owner,
                'source':'owner_attested_individual_review','confirmed':True,'medical_certification':False}
            self.event(con,concerns.RESOLUTION_EVENT,receipt)
            con.execute('UPDATE alpha_state SET revision=revision+1 WHERE owner_id=?',(owner,))
        return receipt
    def paused(self):
        with closing(self.store.connect()) as con:return bool(self.state(con)['paused'])
    def pause(self):
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE')
            con.execute('UPDATE alpha_state SET paused=1,revision=revision+1 WHERE owner_id=?',(self.owner.user_id,))
            self.event(con,'kill_switch',{'history_preserved':True,'operator_required_to_resume':True})
    def manual_review(self):
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN')
            return self._manual_review(con)

    def _manual_review(self,con):
        from .continuation import workout_evidence
        owner=self.owner.user_id
        today=current_day()
        logs=self._logs(con)
        reports=concerns.load_reports(con,owner)
        unresolved=concerns.unresolved(con,owner,today,reports)
        events=[dict(r) for r in con.execute('SELECT * FROM alpha_events WHERE owner_id=? ORDER BY id',(owner,))]
        active=self._plan(con)
        # Only required exercises due in the active programme define its
        # performance-evidence gate. Earlier programmes and optional work stay
        # in the returned history but cannot hold or satisfy this programme.
        outcomes=workout_evidence(active, logs, today)
        incomplete=not outcomes or any(w['status']!='recorded_complete' for w in outcomes)
        block_end=max(today,validate_date(active['effective_until'])) if active and active.get('effective_until') else today
        block_outcomes=workout_evidence(active, logs, block_end)
        block_complete=bool(block_outcomes) and all(w['status']=='recorded_complete' for w in block_outcomes)
        return {'action':'manual_review_required' if unresolved else 'hold','incomplete_performance_evidence':incomplete,
            'block_complete':block_complete,
            'automatic_progression':False,'provider_calls':0,'reason':'Reported concern needs individual review.' if unresolved else 'Keep the reviewed prescription. Completion or missing logs alone never authorise progression.',
            'logs':logs,'reports':[dict(report,report_id=identity) for identity,report in reports],
            'unresolved_concerns':unresolved,'decision_history':events,'workout_evidence':outcomes}

    def _logs(self,con):
        return [{**json.loads(r['snapshot_json']),'date':r['entry_date'],'exercise_id':r['exercise_id'],'workout_id':r['workout_id']}
            for r in con.execute('SELECT entry_date,exercise_id,workout_id,snapshot_json FROM exercise_completions WHERE user_id=? ORDER BY entry_date,exercise_id',(self.owner.user_id,))]

    def propose_adjustment(self,raw):
        """A human-authored, evidence-bound note; never changes a prescription."""
        if not isinstance(raw,dict) or set(raw)!={'kind','reason','proposed_change'}:fail('invalid_input','Declare the adjustment kind, observed reason and proposed change.')
        if raw['kind'] not in ('maintain','reduce','substitute','progress'):fail('invalid_input','Choose a supported manual-review proposal kind.')
        reason=text(raw['reason'],'observed reason',10,2000);change=text(raw['proposed_change'],'proposed change',10,2000)
        with closing(self.store.connect()) as con,con:
            con.execute('BEGIN IMMEDIATE');state=self.state(con);self.writable(state)
            evidence=self._manual_review(con)
            if not evidence['logs'] and not evidence['reports']:fail('invalid_state','Save actual training or recovery observations before proposing an adjustment.')
            if raw['kind']=='progress' and (evidence['incomplete_performance_evidence'] or evidence['action']=='manual_review_required'):
                fail('invalid_state','Incomplete performance or unresolved concerns hold progression. Record and review the evidence first.')
            if not state['active_candidate']:fail('invalid_state','An accepted programme is required for an adjustment proposal.')
            note={'kind':raw['kind'],'reason':reason,'proposed_change':change,'candidate_id':state['active_candidate'],
                'source':'owner_manual_proposal','status':'awaiting_individual_review','applied':False,
                'evidence':{'logs':evidence['logs'],'reports':evidence['reports']},'automatic_progression':False}
            self.event(con,'manual_adjustment_proposed',note)
        return {'status':'awaiting_individual_review','applied':False,'prescription_unchanged':True}
