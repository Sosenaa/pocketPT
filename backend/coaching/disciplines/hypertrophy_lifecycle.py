"""Bounded hypertrophy review policy, not a physiological response simulator.

All evidence-count thresholds below are configurable engineering review gates.
They are not universal progression schedules, optimal doses or clinical rules.
"""
from collections import defaultdict
from copy import deepcopy
from datetime import date,timedelta
import math
from ..contracts import CoachingError,Request
from ..resistance.observations import exposures,comparable,trend,matches_prescription
from ..resistance.prescriptions import sync_typed,working_sets,change_working_set,clone_block,expand_template,external_load_supported
from .hypertrophy_catalogue import candidates,enrich
from .hypertrophy_programming import quality_issues,validate_exceptions,useful_set_fits
from exercise_catalogue import BY_KEY
from resistance_policy import count_groups,credits,GROUPS,validate_budget
from resistance_structure import session_seconds
from training_review_policy import sufficient_results,exercise_preferences_changed

VERSION='hypertrophy-lifecycle-2.1'
RULES={'progress_exposures':2,'plateau_exposures':3,'tolerance_weeks':3,'reported_break_days':21}
DAYS=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')


def fresh_report(context):
    report=context.get('review_report')
    if not report:return None
    observed=date.fromisoformat(report['observed_on']);end=date.fromisoformat(context['effective_from'])
    return report if 0<(end-observed).days<=7 else None


def good_report(report):
    return bool(report and report['recovery']=='good' and report['technique']=='confident'
        and report['difficulty'] in ('easy','manageable') and report['energy']=='good'
        and report['limitations']['status']=='none')


def initial_phase_policy(block,roadmap):
    phase=block.get('strategy',{}).get('phase','calibration')
    roadmap.setdefault('current_phase_id',roadmap['phases'][0]['id'])
    roadmap.setdefault('lifecycle',{'version':VERSION,'current_kind':phase,'phase_history':[],
        'milestone':{'kind':'repeatable_comparable_performance','required_exposures':RULES['progress_exposures'],
                     'meaning':'Evidence review gate, not proof of hypertrophy or an automatic date transition.'}})
    return roadmap


class HypertrophyLifecycle:
    def __init__(self,specialist):self.specialist=specialist

    def review(self,request,current):
        ctx=deepcopy(dict(request.context));base=ctx.get('previous_programme')
        if not base or not base.get('weeks'):
            return self.decision('needs_information','recalibrate','No current compatible prescription is available.',
                questions=['Create and review an initial roadmap-first prescription.'])
        roadmap=initial_phase_policy(base,deepcopy(current['roadmap']));rows=exposures(ctx)
        report=fresh_report(ctx);complete=sufficient_results(ctx)
        by_key=defaultdict(list)
        for row in rows:by_key[row.exercise_key].append(row)
        evidence={'source':'recorded_actuals_and_user_reports','coverage_complete':complete,
            'report_reference':ctx.get('review_report_reference'),'references':[r.reference for r in rows],
            'preferences_reference':ctx.get('exercise_preferences_reference'),
            'trends':{k:trend(v) for k,v in by_key.items()},'physiological_effectiveness':'not inferred'}
        tolerance=self.demonstrated_tolerance(ctx,base,roadmap)
        if tolerance:
            evidence['demonstrated_tolerance']=tolerance
            ctx['_earned_tolerance']=tolerance
        previous=base.get('coaching_metadata',{}).get('profile',ctx['profile'])
        if ctx['profile']['primary_goal']!='hypertrophy' or ctx['profile']['sport']!='resistance':
            return self.decision('needs_information','revise_roadmap','The objective changed outside this specialist.',evidence,
                questions=['Review the new goal with its appropriate specialist; existing history is retained.'])
        from coaching.capabilities import limited, eligible
        if limited(ctx['profile']):
            allowed={entry['key'] for entry in eligible(ctx)}
            prescribed={exercise['exercise_key'] for week in base['weeks'] for workout in week['workouts']
                        for exercise in workout['exercises']}
            if prescribed-allowed:
                return self.decision('needs_information','recalibrate',
                    'Current capabilities no longer confirm every prescribed exercise.',evidence,
                    questions=['Review the changed movement and equipment limits before continuing this programme.'])
        if report and report['limitations']['status']=='active':
            return self.decision('needs_information','recalibrate','The reported limitation needs an assessed prescription constraint.',evidence,
                questions=['What assessed movement restrictions currently apply?'])
        horizon=next((p['horizon_weeks'] for p in roadmap['phases'] if p['id']==roadmap['current_phase_id']),roadmap['phases'][0]['horizon_weeks'])
        block=clone_block(base,horizon);changes=[];action=None;phase=None;reason=''
        if report and report['interruption_days']>=RULES['reported_break_days']:
            if roadmap['lifecycle']['current_kind']=='calibration':
                return self.continue_or_hold(request,current,ctx,base,roadmap,evidence,
                    'Keep the calibration prescription during the reported interruption; do not repeatedly reduce or restart the phase.')
            for s in block['weeks'][0]['workouts']:
                for e in s['exercises']:
                    old=deepcopy(e['targets']);change_working_set(e,-1)
                    for t in e['targets']:t['load_kg']=None
                    sync_typed(e);changes.append(self.change(e,old,'Explicit reported interruption; re-establish current tolerance.',[]))
            action='recalibrate';phase='calibration';reason='A reported interruption requires calibration; absence of logs alone would not imply a break.'
        else:
            changed=any(previous.get(k)!=ctx['profile'].get(k) for k in ('available_days','session_minutes','equipment'))
            environment_changed=base.get('coaching_metadata',{}).get('training_environment')!=ctx['body_details'].get('trainingEnvironment')
            preferences_changed=exercise_preferences_changed(ctx)
            if changed or environment_changed or preferences_changed:
                changes=self.fit_changed_constraints(block,ctx)
                action='substitute' if any(c.get('replacement_key') for c in changes) else 'revise_roadmap'
                reason='Changed facilities or availability require a feasible future prescription; no missed work is added as catch-up.'
            elif report and (report['recovery']=='poor' or report['energy']=='low' or report['technique']=='unsure'):
                if roadmap['lifecycle']['current_kind']=='recovery':
                    return self.continue_or_hold(request,current,ctx,base,roadmap,evidence,
                        'Remain at the manageable recovery prescription and clarify persistent concerns.')
                affected={k for k,v in by_key.items() if trend(v)['status']=='declining'}
                for s in block['weeks'][0]['workouts']:
                    for e in s['exercises']:
                        if affected and e['exercise_key'] not in affected:continue
                        old=deepcopy(e['targets'])
                        if change_working_set(e,-1):changes.append(self.change(e,old,'Reported recovery/technique concern; reduce working exposure.',evidence['references']))
                action='reduce';phase='recovery';reason='A reported recovery concern warrants a bounded reduction, not extra volume to solve a plateau.'
            elif not complete or not good_report(report):
                return self.continue_or_hold(request,current,ctx,base,roadmap,evidence,
                    'Maintain: missing measurements or uncertain recovery/technique do not earn progression.')
            elif previous.get('specific_focus')!=ctx['profile'].get('specific_focus'):
                action='revise_roadmap';reason='The muscle priority changed; revise the strategic emphasis before increasing workload.'
                self.revise_priority(roadmap,ctx['profile']['specific_focus'])
            elif self.conflicting_effort(by_key,report):
                return self.decision('needs_information','assess_conflict',
                    'High recorded effort conflicts with the reassuring report; hold targets until the report is clarified.',evidence,
                    questions=['Were the recorded effort ratings or the exercise effort report inaccurate, and how did technique/recovery feel?'])
            elif self.repeated_target_decline(block,by_key):
                return self.decision('needs_information','assess_performance',
                    'Repeated comparable performance declined below current targets despite reassuring recovery feedback; retain targets and clarify before changing demand.',evidence,
                    questions=['Did loading, technique, illness, sleep or session conditions change, and are the recorded reps accurate?'])
            elif self.phase_ready(ctx,roadmap,block,by_key,report,tolerance):
                before_phase=roadmap['current_phase_id'];self.complete_phase(roadmap,by_key,
                    'Comparable actual performance and reported recovery meet this phase\'s evidence-review milestone.')
                if before_phase==roadmap['current_phase_id']:
                    self.add_development_phase(roadmap,current['revision'],horizon)
                action='transition';reason='The phase evidence-review milestone is met; retain current useful exercises and workload during the strategic transition.'
            elif roadmap['lifecycle']['current_kind'] in ('recovery','calibration'):
                return self.continue_or_hold(request,current,ctx,base,roadmap,evidence,
                    'Retain the manageable current prescription until repeated current-phase evidence supports transition.')
            else:
                feedback={f['exercise_key']:f for f in report['exercise_feedback']}
                plateau=[]
                for s in block['weeks'][0]['workouts']:
                    for e in s['exercises']:
                        key=e['exercise_key'];history=by_key.get(key,[]);same=comparable(history)
                        if not history or not history[-1].complete or len(same)<RULES['progress_exposures']:continue
                        latest=same[-RULES['progress_exposures']:];f=feedback.get(key,{})
                        # Prior evidence cannot repeatedly earn edits after a new
                        # prescription is accepted. Different day/set contexts
                        # also must not inherit another exposure's progression.
                        if not matches_prescription(e,latest[-1]):continue
                        if not any(r.reference not in e.get('progression_evidence_refs',[]) for r in latest):continue
                        confident_effort=(f.get('effort') in ('too_easy','appropriate') or
                            all(r.rpe and all(v is not None and v<=8 for v in r.rpe) for r in latest))
                        achieved=all(all(rep>=target for rep,target in zip(r.reps,r.planned_max)) for r in latest)
                        old=deepcopy(e['targets'])
                        if achieved and confident_effort:
                            increment=f.get('load_increment_kg')
                            expanded=[];working_index=0
                            for t in e['targets']:
                                for _ in range(t['repeat']):
                                    updated=deepcopy(t);updated['repeat']=1;expanded.append(updated)
                                    if t.get('set_type')!='working':continue
                                    measured=latest[-1].loads_kg[working_index];working_index+=1
                                    if external_load_supported(key) and t['load_kg'] is None:updated['load_kg']=measured
                                    elif external_load_supported(key) and increment and measured>0 and increment<=measured*.1+1e-6:updated['load_kg']=measured+increment
                                    elif t['reps_min']<t['reps_max']:updated['reps_min']+=1
                            # Do not report regrouping alone as progression.
                            old_expanded=[{**t,'repeat':1} for t in old for _ in range(t['repeat'])]
                            if expanded!=old_expanded:e['targets']=expanded
                            if e['targets']!=old:
                                e['load_reference']=e['name'];sync_typed(e)
                                e['progression_evidence_refs']=[r.reference for r in latest]
                                changes.append(self.change(e,old,'Repeated measured upper-rep targets with manageable effort; use a declared increment only.',[r.reference for r in latest]))
                        elif len(same)>=RULES['plateau_exposures'] and trend(history)['status']=='unchanged':
                            plateau.append((e,f,history))
                if changes:action='progress';reason='Specific comparable results support these targeted edits; completion alone is insufficient.'
                elif plateau:
                    action,reason,changes=self.plateau(block,ctx,plateau)
                    if not changes:
                        continued=self.continue_or_hold(request,current,ctx,base,roadmap,evidence,reason)
                        if continued['status']=='adaptation_proposal':
                            continued['questions']=['Confirm effort, technique, comparable loading, nutrition consistency and recovery before adding work.']
                            continued['coaching_need']='assess_plateau';return continued
                        return self.decision('needs_information','assess_plateau',reason,evidence,
                            questions=['Confirm effort, technique, comparable loading, nutrition consistency and practical recovery before adding work.'])
                else:return self.continue_or_hold(request,current,ctx,base,roadmap,evidence,'Current performance supports maintaining useful training; no justified dose change is identified.')
        if phase:
            self.enter_phase(roadmap,phase,current['revision'],reason)
            roadmap['lifecycle']['phase_started_on']=ctx['effective_from']
        return self.proposal(request,current,ctx,block,roadmap,action,reason,changes,evidence,phase)

    def decision(self,status,action,reason,evidence=None,questions=None):
        return {'status':status,'action':action,'assessment':reason,'questions':questions or [],'changes':[],
            'evidence':evidence or {},'policy_version':VERSION,'rule_status':'configurable engineering review gates; qualified review pending'}

    def conflicting_effort(self,by_key,report):
        feedback={f['exercise_key']:f for f in report['exercise_feedback']}
        return any(v and any(x is not None and x>=9 for x in v[-1].rpe)
            and feedback.get(k,{}).get('effort') in ('too_easy','appropriate') for k,v in by_key.items())

    def repeated_target_decline(self,block,by_key):
        for session in block['weeks'][0]['workouts']:
            for exercise in session['exercises']:
                rows=comparable([r for r in by_key.get(exercise['exercise_key'],[]) if matches_prescription(exercise,r)])[-3:]
                if len(rows)==3 and sum(rows[0].reps)>sum(rows[1].reps)>sum(rows[2].reps) and any(
                    rep<minimum for rep,minimum in zip(rows[-1].reps,rows[-1].planned_min)):return True
        return False

    def change(self,e,old,reason,refs):
        return {'exercise_key':e['exercise_key'],'before_targets':old,'after_targets':deepcopy(e['targets']),
            'reason':reason,'evidence_refs':refs}

    def continue_or_hold(self,request,current,ctx,base,roadmap,evidence,reason):
        # Calendar expiry may renew the SAME prescription, never earn progression.
        start=(base.get('coaching_metadata') or {}).get('effective_from')
        tolerance=ctx.get('_earned_tolerance')
        anchors=base['strategy']['workload_budget'].get('anchor_groups',{})
        anchor_changed=bool(tolerance and any(value>0 and value!=anchors.get(g) for g,value in tolerance['groups'].items()))
        if anchor_changed or start and (date.fromisoformat(ctx['effective_from'])-date.fromisoformat(start)).days>=len(base['weeks'])*7:
            block=clone_block(base,len(base['weeks']))
            return self.proposal(request,current,ctx,block,roadmap,'maintain',reason+' Continue the same prescription after explicit acceptance.',[],evidence)
        return self.decision('hold','maintain',reason,evidence)

    def fit_changed_constraints(self,block,ctx):
        allowed={e['key']:e for e in candidates(ctx)};changes=[]
        for s in block['weeks'][0]['workouts']:
            for e in s['exercises']:
                if e['exercise_key'] in allowed:continue
                old_key=e['exercise_key'];old=deepcopy(e['targets']);entry=BY_KEY[old_key]
                occupied={other['exercise_key'] for other in s['exercises'] if other is not e}
                options=[a for a in allowed.values() if a['key'] not in occupied
                    and a['pattern']==entry['pattern'] and set(a['primary'])&set(entry['primary'])]
                if not options:raise CoachingError('needs_information',f'No suitable available replacement for {e["name"]}.')
                chosen=options[0];e.update(exercise_key=chosen['key'],name=chosen['name'],load_reference=None,role=chosen['role_options'][0],
                    selection_reason='Unavailable variant replaced by a compatible available pattern; load is unknown.')
                for t in e['targets']:t['load_kg']=None
                sync_typed(e);changes.append(self.change(e,old,'Equipment changed; do not transfer another variant\'s load.',[])|{'replaces_key':old_key,'replacement_key':chosen['key']})
        previous=ctx['previous_programme'].get('coaching_metadata',{}).get('profile',{})
        if (previous.get('available_days')==ctx['profile']['available_days']
            and previous.get('session_minutes')==ctx['profile']['session_minutes']):
            # A targeted alternative is not permission to rebuild the split.
            # Retain placement/dose; the complete independent validator still
            # checks the replacement's timing, coverage and adjacent fatigue.
            return changes
        sessions=[s for s in block['weeks'][0]['workouts'] if s['exercises']]
        days=ctx['profile']['available_days'];assigned=[{'day_name':day,'focus':'Adjusted available-day training',
            'duration_minutes':0,'optional':False,'session_type':'training','exercises':[]} for day in days]
        for source in sessions:
            for exercise in source['exercises']:
                options=[s for s in assigned if all(e['exercise_key']!=exercise['exercise_key'] for e in s['exercises'])]
                if not options:
                    target=min(assigned,key=session_seconds)
                    existing=next(e for e in target['exercises'] if e['exercise_key']==exercise['exercise_key'])
                    existing['targets'].extend(deepcopy(exercise['targets']));sync_typed(existing)
                else:min(options,key=session_seconds)['exercises'].append(deepcopy(exercise))
        for day in DAYS:
            if day not in days:assigned.append({'day_name':day,'focus':'Rest','duration_minutes':0,'optional':False,'session_type':'rest','exercises':[]})
        for s in assigned:
            while session_seconds(s)>ctx['profile']['session_minutes']*60:
                options=[e for e in s['exercises'] if working_sets(e)>1]
                if options:change_working_set(options[-1],-1)
                elif len(s['exercises'])>1:s['exercises'].pop()
                else:raise CoachingError('needs_information','Available time cannot fit one manageable activity.')
            s['duration_minutes']=math.ceil(session_seconds(s)/60) if s['exercises'] else 0
        block['weeks'][0]['workouts']=sorted(assigned,key=lambda s:DAYS.index(s['day_name']))
        # Redistribute material deficits after trimming; do not claim time prevents
        # useful work while an available direct set still fits. This is a bounded
        # constraint-change repair, not the initial programme dose constructor.
        budget=self.specialist.constraints(Request('hypertrophy',ctx))['workload_budget']
        workouts=block['weeks'][0]['workouts'];original_sets=sum(working_sets(e) for s in sessions for e in s['exercises'])
        for _ in range(original_sets):
            counts=count_groups(workouts)
            deficient=[g for g,spec in budget['groups'].items() if counts[g]['equivalent_sets']+.5<spec['target_sets']]
            deficient.sort(key=lambda g:not budget['groups'][g]['priority'])
            if not deficient:break
            repaired=False
            for group in deficient:
                for s in workouts:
                    if s['day_name'] not in days:continue
                    if sum(working_sets(e) for w in workouts for e in w['exercises'])>=original_sets:break
                    for e in s['exercises']:
                        if credits(e['exercise_key'])[group]<=0:continue
                        old=deepcopy(e['targets']);change_working_set(e,1)
                        if session_seconds(s)<=ctx['profile']['session_minutes']*60 and not validate_budget(workouts,budget)[0]:repaired=True;break
                        e['targets']=old;sync_typed(e)
                    if repaired:break
                    present={e['exercise_key'] for e in s['exercises']}
                    for entry in allowed.values():
                        if entry['key'] in present or credits(entry['key'])[group]!=1:continue
                        preferences=entry['prescription_preferences']
                        e={'exercise_key':entry['key'],'name':entry['name'],'kind':'resistance','optional':False,
                            'role':entry['role_options'][0],'selection_reason':'A compatible direct activity repairs coverage under changed availability.',
                            'instructions':'Use manageable controlled technique and record actual performance.','load_reference':None,
                            'targets':[{'repeat':1,'reps_min':preferences['rep_examples'][0],'reps_max':preferences['rep_examples'][1],
                                'load_kg':None,'seconds':None,'distance_m':None,'rest_seconds':preferences['rest_example_seconds'],
                                'effort':'Use manageable controlled technique; calibrate the new activity.','set_type':'working'}]}
                        sync_typed(e);s['exercises'].append(e)
                        if session_seconds(s)<=ctx['profile']['session_minutes']*60 and not validate_budget(workouts,budget)[0]:repaired=True;break
                        s['exercises'].pop()
                    if repaired:break
                if repaired:break
            if not repaired:break
        return changes

    def plateau(self,block,ctx,items):
        # First diagnose evidence/effort. A plateau never mandates more volume.
        for e,f,history in items:
            if f.get('effort')=='too_easy':
                old=deepcopy(e['targets'])
                for t in e['targets']:
                    if t.get('set_type')=='working' and t['reps_min']<t['reps_max']:t['reps_min']+=1
                if e['targets']!=old:
                    sync_typed(e)
                    if self.trial_fits(block,ctx):return 'progress','Reported insufficient challenge supports a small rep-target trial, not blanket volume.',[self.change(e,old,'Comparable plateau with explicitly reported easy effort.',[r.reference for r in history[-3:]])]
                    e['targets']=old;sync_typed(e)
            if f.get('plateau_reviewed') and f.get('effort')=='appropriate':
                old=deepcopy(e['targets'])
                if change_working_set(e,1):
                    if self.trial_fits(block,ctx):return 'progress','After explicit plateau assessment, trial one scoped working set within the independent envelope.',[self.change(e,old,'Reviewed plateau; retain exercise and monitor the bounded workload trial.',[r.reference for r in history[-3:]])]
                    e['targets']=old;sync_typed(e)
        return 'assess_plateau','Comparable performance plateau needs assessment; more work is not assumed to solve it.',[]

    def trial_fits(self,block,ctx):
        constraint_context,_=self.anchor_context(ctx)
        constraints=self.specialist.constraints(Request('hypertrophy',constraint_context))
        workouts=block['weeks'][0]['workouts']
        return not validate_budget(workouts,constraints['workload_budget'])[0] and all(
            session_seconds(s)<=ctx['profile']['session_minutes']*60 for s in workouts)

    def anchor_context(self,ctx):
        tolerance=ctx.get('_earned_tolerance')
        if not tolerance:return ctx,None
        prior=ctx['previous_programme']['strategy']['workload_budget']['anchor_groups']
        revised={g:(tolerance['groups'][g] if tolerance['groups'][g]>0 else prior[g]) for g in prior}
        if revised==prior:return ctx,None
        revision={'before':deepcopy(prior),'after':revised,'evidence':deepcopy(tolerance),
            'reason':'Revised only to sustained measured workload, never to proposed future work.'}
        result=deepcopy(ctx);result['previous_programme']['strategy']['workload_budget']['anchor_groups']=revised
        result['_review_has_evidence']=sufficient_results(result)
        return result,revision

    def demonstrated_tolerance(self,ctx,base,roadmap):
        if not good_report(fresh_report(ctx)):return None
        reports=sorted((r for r in ctx.get('review_report_history',[]) if good_report(r)),key=lambda r:r['observed_on'],reverse=True)
        selected=[]
        for r in reports:
            if r['observed_on']>=ctx['effective_from']:continue
            if selected and (date.fromisoformat(selected[-1]['observed_on'])-date.fromisoformat(r['observed_on'])).days<7:continue
            selected.append(r)
            if len(selected)==RULES['tolerance_weeks']:break
        if len(selected)<RULES['tolerance_weeks']:return None
        if selected[0]['observed_on']!=fresh_report(ctx)['observed_on']:return None
        all_rows=exposures(ctx,days=56);lookup={(r.observed_on,r.reference.split(':')[1],r.exercise_key):r for r in all_rows}
        windows=[];refs=[]
        for report in selected:
            end=date.fromisoformat(report['observed_on'])+timedelta(days=1);start=end-timedelta(days=7)
            # A contradictory report inside the evidence window vetoes a positive summary.
            if any(start.isoformat()<=r['observed_on']<end.isoformat() and not good_report(r) for r in ctx.get('review_report_history',[])):return None
            schedule=[s for s in ctx.get('scheduled_history',[]) if start.isoformat()<=s['date']<end.isoformat() and not s.get('optional')]
            if not schedule or any(not s.get('completed') for s in schedule):return None
            actual=[]
            for s in schedule:
                for exercise_id in s.get('required_exercise_ids',[]):
                    raw=next((r for r in ctx.get('recent_results',[]) if r.get('date')==s['date'] and r.get('exercise_id')==exercise_id),None)
                    if not raw:return None
                    p=raw.get('prescription',{});key=p.get('exercise_key')
                    if p.get('lifecycle_phase_id')!=roadmap['current_phase_id']:return None
                    measured=lookup.get((s['date'],str(exercise_id),key))
                    if not measured or not measured.complete:return None
                    if any(rep<minimum for rep,minimum in zip(measured.reps,measured.planned_min)):return None
                    if any(r is not None and r>=9 for r in measured.rpe):return None
                    actual.append({'exercises':[{'kind':'resistance','exercise_key':key,'targets':[{'repeat':measured.working_sets,'set_type':'working'}]}]})
                    refs.append(measured.reference)
            windows.append(count_groups(actual))
        values={g:min(w[g]['equivalent_sets'] for w in windows) for g in GROUPS}
        return {'groups':values,'references':refs,'report_dates':[r['observed_on'] for r in selected],
            'meaning':'Minimum demonstrated same-phase weekly workload in complete positively reported windows; not proof of physical adaptation.'}

    def phase_ready(self,ctx,roadmap,block,by_key,report,tolerance):
        kind=roadmap['lifecycle']['current_kind']
        if kind=='build':return bool(report.get('phase_review_requested') and tolerance)
        activities=[e for s in block['weeks'][0]['workouts'] for e in s['exercises']]
        for exercise in activities:
            key=exercise['exercise_key']
            rows=comparable([r for r in by_key.get(key,[]) if r.phase_id==roadmap['current_phase_id'] and matches_prescription(exercise,r)])[-RULES['progress_exposures']:]
            if len(rows)<RULES['progress_exposures'] or trend(by_key[key])['status']=='declining':return False
            if any(not all(rep>=lo for rep,lo in zip(r.reps,r.planned_min)) or any(v is None or v>8 for v in r.rpe) for r in rows):return False
        if kind=='recovery':
            started=roadmap['lifecycle'].get('phase_started_on',roadmap.get('effective_from',''))
            positives={r['observed_on'] for r in ctx.get('review_report_history',[]) if r['observed_on']>=started and good_report(r)}
            if len(positives)<2:return False
        return bool(activities)

    def add_development_phase(self,roadmap,revision,horizon):
        new=f'develop-{revision+1}'
        roadmap['phases'].append({'id':new,'purpose':'Continue the personalised development strategy after an evidence-based phase review.',
            'entry_criteria':['The previous phase review milestones were met with comparable actuals.'],
            'exit_criteria':['Request review when the next performance/tolerance milestone or constraints warrant it.'],
            'milestones':['Maintain comparable performance with manageable reported recovery.'],'horizon_weeks':horizon,
            'horizon_reason':'Retain the previously justified review horizon; this is not a calendar progression schedule.'})
        roadmap['current_phase_id']=new;roadmap['lifecycle']['current_kind']='build'

    def enter_phase(self,roadmap,kind,revision,reason):
        old=roadmap['current_phase_id'];new=f'{kind}-{revision+1}'
        roadmap['lifecycle']['phase_history'].append({'phase_id':old,'status':'interrupted','reason':reason})
        roadmap['phases'].append({'id':new,'purpose':f'{kind.title()} based on actual response and reported constraints.',
            'entry_criteria':[reason],'exit_criteria':['Review comparable actual sets, confident technique and restored recovery.'],
            'milestones':['Establish repeated manageable performance before changing demand.'],
            'horizon_weeks':1,'horizon_reason':'Use an early evidence review because tolerance or recovery changed.'})
        roadmap['current_phase_id']=new;roadmap['lifecycle']['current_kind']=kind

    def complete_phase(self,roadmap,by_key,reason):
        current=roadmap['current_phase_id'];history=roadmap['lifecycle']['phase_history']
        history.append({'phase_id':current,'status':'completed','reason':reason,
            'evidence_refs':[r.reference for rows in by_key.values() for r in comparable(rows)[-2:]]})
        following=next((p for p in roadmap['phases'] if p['id']!=current and p['id'] not in {h['phase_id'] for h in history}),None)
        if following:roadmap['current_phase_id']=following['id'];roadmap['lifecycle']['current_kind']='build'

    def revise_priority(self,roadmap,focus):
        roadmap['lifecycle']['priority_review']={'requested_focus':focus,'status':'accepted_strategy_emphasis_pending_response'}
        current=next(p for p in roadmap['phases'] if p['id']==roadmap['current_phase_id'])
        current['purpose']=f'Develop the reported {focus or "balanced"} muscle priority within demonstrated tolerance.'

    def proposal(self,request,current,ctx,block,roadmap,action,reason,changes,evidence,phase=None):
        # A later lower measurement may contradict an old known load after a
        # schedule/context change. Preserve the strict existing review bound;
        # clear unsupported loads for remeasurement, never silently clip or
        # carry them past validation. Missing measurements alone do not do this.
        rows=exposures(ctx);latest={r.exercise_key:r for r in rows}
        for session in block['weeks'][0]['workouts']:
            for exercise in session['exercises']:
                row=latest.get(exercise['exercise_key'])
                if not row or not row.complete or not row.loads_kg:continue
                ceiling=max(row.loads_kg)*1.1+.001
                old=deepcopy(exercise['targets'])
                for target in exercise['targets']:
                    if target.get('load_kg') is not None and target['load_kg']>ceiling:target['load_kg']=None
                if exercise['targets']!=old:
                    sync_typed(exercise)
                    changes.append(self.change(exercise,old,'The latest exact-variant measurement no longer supports the old suggested load; recalibrate this context.',[row.reference]))
                    if action=='maintain':action='recalibrate'
        ctx,anchor_revision=self.anchor_context(ctx)
        constraints=self.specialist.constraints(Request(request.discipline_id,ctx,request.owner))
        if phase:
            old_phase=constraints['workload_budget']['phase']
            constraints['workload_budget']['phase']=phase
            if phase=='recovery' and old_phase!='recovery':
                for spec in constraints['workload_budget']['groups'].values():spec['target_sets']=round(spec['target_sets']*.65,1)
            elif phase=='calibration':
                for spec in constraints['workload_budget']['groups'].values():spec['target_sets']=min(6,spec['target_sets'])
        prior=ctx['previous_programme']['strategy']['workload_budget']['groups']
        accepted=count_groups(ctx['previous_programme']['weeks'][0]['workouts'])
        # Changing phase/load does not automatically restore pre-recovery dose.
        # Keep the explicitly accepted target envelope on ordinary reviews. A
        # post-calibration/recovery transition establishes its next review target
        # at demonstrated current work; later dose trials require new evidence.
        for group,spec in constraints['workload_budget']['groups'].items():
            spec['target_sets']=min(spec['target_sets'],prior[group]['target_sets'])
            if action=='transition' and ctx['previous_programme']['strategy']['phase'] in ('recovery','calibration'):
                spec['target_sets']=min(spec['target_sets'],accepted[group]['equivalent_sets'])
                spec['source']+=';post_recovery_or_calibration_dose_not_automatically_restored'
        if action in ('revise_roadmap','maintain','transition','recalibrate'):
            for group,spec in constraints['workload_budget']['groups'].items():
                spec['max_sets']=max(spec['max_sets'],min(prior[group]['max_sets'],accepted[group]['equivalent_sets']))
                spec['source']+=';accepted_prescription_hold_floor_not_an_anchor_revision'
            if action=='maintain':constraints['workload_budget']['phase']=ctx['previous_programme']['strategy']['phase']
        if not phase and roadmap['lifecycle']['current_kind'] in ('calibration','recovery'):
            constraints['workload_budget']['phase']=roadmap['lifecycle']['current_kind']
            prior=ctx['previous_programme']['strategy']['workload_budget']['groups']
            for group,spec in constraints['workload_budget']['groups'].items():spec['target_sets']=min(spec['target_sets'],prior[group]['target_sets'])
        if roadmap['lifecycle']['current_kind']=='build' and not phase:
            constraints['workload_budget']['phase']='build'
        strategy=block['strategy'];strategy['phase']=constraints['workload_budget']['phase'];strategy['rationale']=reason
        strategy['workload_budget']=deepcopy(constraints['workload_budget'])
        for row in strategy['muscle_targets']:
            group=next(g for g,muscles in GROUPS.items() if row['muscle'] in muscles)
            row['max_sets']=math.ceil(constraints['workload_budget']['groups'][group]['max_sets'])
        strategy['sessions']=[{'day_name':s['day_name'],'focus':s['focus'],'exercise_keys':[e['exercise_key'] for e in s['exercises']]} for s in block['weeks'][0]['workouts']]
        for s in block['weeks'][0]['workouts']:
            s['duration_minutes']=math.ceil(session_seconds(s)/60) if s['exercises'] else 0
            for e in s['exercises']:e['lifecycle_phase_id']=roadmap['current_phase_id']
        current_phase=next(p for p in roadmap['phases'] if p['id']==roadmap['current_phase_id'])
        block['weeks']=[{'week':i+1,'intent':reason,'workouts':deepcopy(block['weeks'][0]['workouts'])} for i in range(current_phase['horizon_weeks'])]
        groups=count_groups(block['weeks'][0]['workouts']);budget=strategy['workload_budget']
        budget['achieved_groups']=groups
        if not budget.get('anchor_groups'):budget['anchor_groups']={g:r['equivalent_sets'] for g,r in groups.items()}
        _,issues=quality_issues(block,constraints);exceptions=[]
        old={e['issue_id']:e for e in strategy.get('quality_exceptions',[])}
        for issue in issues:
            if issue['id'].startswith(('fatigue:','adjacent:')) and issue['id'] in old:
                exceptions.append(old[issue['id']]);continue
            kind=strategy['phase'] if strategy['phase'] in ('recovery','calibration') else 'time'
            exceptions.append({'issue_id':issue['id'],'limitation':kind,'proposed_sets':issue['proposed_sets'],
                'reference_sets':issue['reference_sets'],'evidence_refs':['policy.phase' if kind!='time' else 'profile.session_minutes'],
                'reason':f'{issue["scope"]}: the {ctx["profile"]["session_minutes"]}-minute available sessions and {kind} evidence require this bounded prescription; review actual response.',
                'alternatives_considered':['reallocate_sets'],'review_trigger':'Review measured comparable results and recovery before adjusting the targeted work.'})
        strategy['quality_exceptions']=exceptions
        # Use the CURRENT phase horizon, not the original first phase.
        validation_roadmap={'phases':[current_phase]}
        self.specialist.validate_block(Request(request.discipline_id,ctx,request.owner),validation_roadmap,constraints,block)
        result=self.decision('adaptation_proposal',action,reason,evidence)
        result.update(changes=changes,proposed_block=block,proposed_roadmap=roadmap,
            effective_from=ctx['effective_from'],profile_snapshot=deepcopy(ctx['profile']),
            training_environment=ctx['body_details'].get('trainingEnvironment'),module_version=self.specialist.manifest.module_version,
            knowledge_version=self.specialist.manifest.knowledge_version)
        result['exercise_preferences']=deepcopy(ctx.get('exercise_preferences',{}))
        if anchor_revision:result['anchor_revision']=anchor_revision
        return result
