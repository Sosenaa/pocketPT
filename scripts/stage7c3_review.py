"""Read-only benchmark evidence analysis. No provider, solver or prescription repair."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT/'backend'), str(ROOT/'scripts')]
from experiments.stage7c2.evidence import read, save, sha, OUT as READY, verify
from experiments.stage7c2.manifest import Manifest, authority, ORDER
from experiments.stage7c2.ledger import Ledger, LIVE
from experiments.stage7c1.evidence import OUT as PREVIOUS
from experiments.stage7c1.independent import assess
from experiments.stage7c1.prescription import raw_from_wire
from experiments.stage7b2.materialisation import interpreter
from experiments.stage7b2 import policy
from experiments.stage6d.contracts import canonical, fingerprint
from experiments.stage6e2.adapter import decode_envelope, response_text
from experiments.stage7b2.evaluate import guard
from experiments.stage6c import optimizer as base
from copy import deepcopy
from contextlib import ExitStack
from unittest.mock import patch
from decimal import Decimal
import json, shutil
import training_audit

OUT = ROOT/'.training-evaluation/stage7c3-live-benchmark'


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as f: f.write(value)


def preserve():
    b=read(OUT/'preservation-baseline.json')
    for group in ('tracked','readiness_evidence'):
        for n,h in b[group].items(): assert sha((ROOT/n).read_bytes())==h, n
    verify()
    return {g:len(b[g]) for g in ('tracked','readiness_evidence')}


def clinical(raw):
    # Exact selected order, reasons and every working value remain available.
    return {day:[{'exercise_key':e['exercise_key'],'role':e['role'],
                 'working':[{k:t[k] for k in ('repeat','reps_min','reps_max','rest_seconds','rir')} for t in e['sets'] if t['set_type']=='working']}
                for e in s['exercises']] for day,s in raw['workouts'].items()}


def calculate(a, wire, frozen_result):
    if wire['decision']!='programme':
        return {'performed':False,'reason':'No workout was submitted; do not manufacture a programme for a clarification/no-suitable outcome.'}
    raw,prep,calibration=raw_from_wire(a,wire)
    assert clinical(raw)=={d:[{k:e[k] for k in ('exercise_key','role','working')} for e in wire['sessions'].get(d,{}).get('exercises',[])] for d in base.DAYS}
    # Reporting projection ONLY: preserve invalid text/options as submitted. Do
    # not pass it through a constructor or claim it was an accepted block.
    sessions=[]
    for day,s in raw['workouts'].items():
        exercises=[]
        for e in s['exercises']:
            exercises.append({'exercise_key':e['exercise_key'],'name':base.BY_KEY[e['exercise_key']]['name'],
                              'kind':'resistance','optional':False,'role':e['role'],'selection_reason':e['selection_reason'],
                              'targets':[{**t,'seconds':None,'distance_m':None} for t in e['sets']],
                              'typed_prescription':{'schema':'resistance.sets','version':1,'sets':deepcopy(e['sets'])}})
        sessions.append({'day_name':day,'focus':s['focus'],'duration_minutes':s['duration_minutes'],
                         'session_type':'training' if exercises else 'rest','optional':False,'exercises':exercises})
    block={'weeks':[{'week':1,'workouts':sessions}]}
    groups=base.count_groups(sessions)
    muscles={m:{'direct_sets':0,'supporting_sets':0,'equivalent_sets':0,'direct_days':[]} for m in training_audit.MUSCLES}
    for session in sessions:
        seen=set()
        for e in session['exercises']:
            entry=base.BY_KEY[e['exercise_key']];n=sum(t['repeat'] for t in e['targets'] if t['set_type']=='working')
            for m in entry['primary']:muscles[m]['direct_sets']+=n;seen.add(m)
            for m in entry['supporting']:muscles[m]['supporting_sets']+=n
        for m in seen:muscles[m]['direct_days'].append(session['day_name'])
    for m in muscles.values():m['equivalent_sets']=m['direct_sets']+.5*m['supporting_sets']
    if frozen_result.get('audit'):
        for name, observed in frozen_result['audit']['weeks'][0]['muscles'].items():
            for k in ('direct_sets','supporting_sets','equivalent_sets'):assert muscles[name][k]==observed[k],(name,k)
            assert len(muscles[name]['direct_days'])==observed['frequency'],name
    audit={'scope':'Supplemental canonical muscle arithmetic only; NOT a full audit_programme acceptance result.',
           'weeks':[{'week':1,'muscles':muscles,'groups':groups}]}
    strategy=deepcopy(a.p['domain'].base)
    purposes={d:s['purpose'] for d,s in wire['sessions'].items()}
    quality=policy.findings(raw,block,a.context,strategy,a.data['matched_catalogue'],purposes,a.data['hard_time'])
    shared_quality={'performed':False,'reason':'Do not manufacture a strategy or edit invalid model text to get past an earlier frozen validation gate.',
                    'frozen_shared_strict_pass':frozen_result.get('shared_strict_pass'),
                    'frozen_shared_strict_rejection':frozen_result.get('shared_strict_rejection')}
    n=sum(t['repeat'] for s in raw['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working')
    perday={}
    for s in sessions:
        if not s['exercises']:continue
        day=s['day_name']; patterns=[base.BY_KEY[e['exercise_key']]['pattern'] for e in s['exercises']]
        working=lambda e:sum(t['repeat'] for t in e['targets'] if t['set_type']=='working')
        by_key={e['key']:e for e in a.data['matched_catalogue']}
        perday[day]={'purpose':purposes[day],'actual_minutes':base.session_seconds(s)/60,'hard_minutes':a.data['hard_time'][day]['hard_minutes'],
                    'working_sets':sum(working(e) for e in s['exercises']),'exercises':len(s['exercises']),
                    'single_working_set_keys':[e['exercise_key'] for e in s['exercises'] if working(e)==1],
                    'deadlift_sets':sum(working(e) for e in s['exercises'] if e['exercise_key']=='deadlift'),
                    'higher_lumbar_label_sets':sum(working(e) for e in s['exercises'] if by_key[e['exercise_key']]['lumbar_demand']=='higher'),
                    'higher_systemic_label_sets':sum(working(e) for e in s['exercises'] if by_key[e['exercise_key']]['systemic_demand']=='higher'),
                    'repeated_patterns':{p:patterns.count(p) for p in sorted(set(patterns)) if patterns.count(p)>1},
                    'session_reason_characters':len(wire['sessions'][day]['reason'])}
    budgets=a.context['workload_budget']['groups']
    shortfalls={g:{'actual':r['equivalent_sets'],'minimum':budgets[g]['target_sets']-.5,'maximum':budgets[g]['max_sets']}
                for g,r in groups.items() if r['equivalent_sets']+.5<budgets[g]['target_sets'] or r['equivalent_sets']>budgets[g]['max_sets']}
    if frozen_result.get('workload'):assert frozen_result['workload']==groups
    if frozen_result.get('actual_minutes'):assert frozen_result['actual_minutes']=={d:r['actual_minutes'] for d,r in perday.items()}|{d:0 for d in base.DAYS if d not in perday}
    # Independent measurements of mechanical warmups/credits/timing, with all
    # invalid reasons untouched. This does NOT run a cleaned-up validation pass.
    return {'performed':True,'status':'SUPPLEMENTAL_READ_ONLY_ARITHMETIC_NOT_FROZEN_ACCEPTANCE',
            'original_disposition':frozen_result['status'],'raw':raw,'preparation':prep,'calibration':calibration,
            'working_sets':n,'reference_cap':a.data['reference']['cap'],'reference_cap_pass':n<=a.data['reference']['cap'],
            'groups':groups,'regional_and_muscle_audit':audit,'contextual_findings':quality,'shared_quality_issues':shared_quality,
            'sessions':perday,'workload_violations':shortfalls,'accepted':False,'working_choices_changed':False,
            'clinical_fingerprint':fingerprint(clinical(raw))}


def render(a, wire, measured, title, *, identity=True):
    rows=['# '+title,'','Synthetic athlete; unaccepted and unpublished. Not a professional assessment.','',
          '## Athlete and authority','',f"Experience: {a.context['profile']['experience']}; focus: {a.context['profile'].get('specific_focus') or 'balanced'}; committed days: {', '.join(a.p['committed_days'])}.",
          '',f"Assessment: {wire['assessment']}",'',f"Decision: {wire['decision']}"]
    if wire['decision']!='programme':
        rows+=['','No training prescription was returned.']+['- '+q for q in wire['questions']]
        return '\n'.join(rows)+'\n'
    rows+=['','One original model-authored weekly template follows; all exercise order and working values are unchanged.',
           'Preparation/calibration are disclosed Python derivations, not additional model-authored working sets.',
           f"Current phase: {a.data['roadmap']['phases'][0]['horizon_weeks']} weeks. Each current-phase week repeats the template without automatic progression.",
           'Unknown loads remain unknown. Record actual repetitions, load/units, technique and recovery; incomplete actual results mean hold.',
           '',f"Working sets: {measured['working_sets']} / comparison cap {measured['reference_cap']}. These are comparison restrictions, not physiological minima/maxima."]
    for day in base.DAYS:
        s=wire['sessions'].get(day)
        if not s or not s['exercises']:
            rows+=['','## '+day,'','Rest.'];continue
        metrics=measured['sessions'][day]
        rows+=['','## '+day+' — '+s['purpose'],'',s['reason'],'',
               f"Calculated duration: {metrics['actual_minutes']:.2f} min; hard limit {metrics['hard_minutes']} min.",'',
               '| Order | Exercise / role | Working groups: sets × reps; RIR; rest | Derived warmup |','| --- | --- | --- | --- |']
        for i,e in enumerate(s['exercises'],1):
            prep=next(p for p in measured['preparation'] if p['day']==day and p['order']==i-1)
            group='; '.join(f"{t['repeat']} × {t['reps_min']}–{t['reps_max']}; RIR {t['rir']}; {t['rest_seconds']}s" for t in e['working'])
            warm=f"{prep['actual_ramp_sets']} × 5; RIR5; 60s" if prep['actual_ramp_sets'] else 'Prior preparation reused / none required'
            rows.append(f"| {i} | {base.BY_KEY[e['exercise_key']]['name']} (`{e['exercise_key']}`), {e['role']} | {group} | {warm} |")
        rows+=['','Original selection rationales:']+['- '+base.BY_KEY[e['exercise_key']]['name']+': '+e['reason'] for e in s['exercises']]
    rows+=['','## Broad workload','', '| Group | Direct | Supporting unweighted | Equivalent | Direct days |', '| --- | ---: | ---: | ---: | ---: |']
    rows += [f"| {g} | {v['direct_sets']} | {v['supporting_sets']} | {v['equivalent_sets']} | {v['frequency']} |" for g,v in measured['groups'].items()]
    rows+=['','Full regional/muscle ledgers, complete phase weeks and diagnostics are in the accompanying JSON. Working prescriptions were not repaired.']
    return '\n'.join(rows)+'\n'


def rejection_notes(a, wire, result, measured):
    notes=[]
    for d in result.get('diagnostics',[]):
        n=deepcopy(d); code=d['code']
        n['requirement_communicated']=True
        n['issue_kind']='contextual' if d['category']=='contextual_material_concern' else 'arithmetic' if code.startswith(('workload:','reference_cap','hard_duration')) else 'structural_or_semantic'
        n['feedback_revision_plausible']='Potentially, within unchanged authority; no revision executed and no guarantee of success.'
        if code=='shared_validation' and d['reason']=='Check session focus.':
            n.update(issue_kind='interface_contract_mismatch',requirement_communicated=False,
                     details={'actual_session_lengths':{day:len(s['reason']) for day,s in wire['sessions'].items()},
                              'wire_maximum':250,'prompt_disclosed_maximum':250,'shared_focus_maximum':120},
                     feedback_revision_plausible='Feedback could request <=120 characters, but owner review of the contradictory interface is needed. Do not silently shorten the original or misattribute this to coaching capability.')
        if code=='working_contract':
            n['details']={'short_reasons':[{'day':day,'exercise_key':e['exercise_key'],'characters':len(e['reason']),'required_minimum':20}
                                        for day,s in wire['sessions'].items() for e in s['exercises'] if len(e['reason'].strip())<20]}
            n['issue_kind']='structural_text'
        notes.append(n)
    return {'frozen_diagnostics':notes,'supplemental_not_acceptance':measured,
            'early_validation_exit_can_hide_additional_failures':bool(measured.get('performed')),
            'no_revision_executed':True}


def run():
    original=preserve(); ledger=Ledger(); state=ledger.inspect()
    assert len(state['runs'])==2 and all(r['status']=='complete_awaiting_review' for r in state['runs'].values())
    snapshot=OUT/'canonical-live-journal-snapshot'; shutil.copytree(LIVE,snapshot)
    measurements=[]; summaries=[]; mapping={}; clinical_audits=[]
    with ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('Review cannot solve')))
        for n,profile in enumerate(ORDER,1):
            m=Manifest(read(READY/'frozen/low-manifest.json'));row=m.row(profile);a=authority(row)
            A=read(PREVIOUS/'A'/(profile+'.json')); ar=A['benchmark_assessment']
            from experiments.stage7c1.prescription import from_control
            awire=from_control(a,A['construction']['raw'],A['construction']['purposes'])
            # from_control's authored provenance is not the control's original
            # clinical assessment. Restore the exact retained A text explicitly.
            awire['assessment']=A['construction']['raw']['assessment']
            am=calculate(a,awire,ar)
            candidates={'PYTHON_CONTROL':{'wire':awire,'measured':am,'frozen_result':ar,'original':A}}
            for effort in ('low','medium'):
                mm=Manifest(read(READY/'frozen'/(effort+'-manifest.json')))
                identity='stage7c2-owner-stage7c3-'+effort+'-20261212-01';s=state['runs'][identity]
                rr=next(q for q in s['requests'] if q['slot']==profile);folder=LIVE/identity
                raw=(folder/(profile+'-response.raw')).read_bytes(); value=decode_envelope(raw)
                text=response_text(value); result=read(folder/(profile+'-result.json')); wire=json.loads(text)
                assert sha(raw)==rr['raw_sha256'] and fingerprint(result)==rr['result_sha256']
                assert mm.row(profile)['prepared_request']==read(folder/(profile+'-request.json'))
                assert text==(folder/(profile+'-prescription.raw.txt')).read_text(encoding='utf-8')
                check=assess(a,text)
                for key in check:
                    if key!='paid_calls':assert fingerprint(check[key])==fingerprint(result[key]),(profile,effort,key)
                assert check['paid_calls']==0 and result['paid_calls']==1
                assert not result['accepted'] and result['publication'] is None
                u=value['usage'];details=u['input_tokens_details'];ttl=details['cache_write_tokens_details']
                standard=((u['input_tokens']-details['cached_tokens']-details['cache_write_tokens'])*Decimal('.10')+details['cached_tokens']*Decimal('.01')+ttl['ttl_30m_tokens']*Decimal('.125')+ttl['ttl_12h_tokens']*Decimal('.25')+u['output_tokens']*Decimal('.50'))/Decimal(1000000)
                assert int(standard*Decimal(1000000000))==rr['cost']['standard_usage_derived_nano']
                timing=read(OUT/(effort+'-external-timings.json'))
                def elapsed(kind):
                    found=[r['seconds'] for r in timing['measurements'] if r['slot']==profile and r['kind']==kind]
                    return sum(found) if found else None
                met={'profile':profile,'effort':effort,'status':result['status'],'provider_model':value['model'],
                     'provider_reasoning':value['reasoning'],'provider_response_id':value['id'],
                     'input_tokens':u['input_tokens'],'ordinary_input_tokens':u['input_tokens']-details['cached_tokens']-details['cache_write_tokens'],
                     'cached_read_tokens':details['cached_tokens'],'cache_write_tokens':details['cache_write_tokens'],
                     'ttl_30m_tokens':ttl['ttl_30m_tokens'],'ttl_12h_tokens':ttl['ttl_12h_tokens'],
                     'output_tokens':u['output_tokens'],'reasoning_tokens_included':u['output_tokens_details']['reasoning_tokens'],
                     'standard_usage_derived_nano':rr['cost']['standard_usage_derived_nano'],'accounted_upper_nano':rr['accounted_nano'],
                     'confirmed_invoice':None,'httpx_response_path_seconds':elapsed('httpx_response_path'),
                     'frozen_adapter_latency_seconds_including_local_checks':rr['latency_seconds'],
                     'assessment_including_materialisation_seconds':elapsed('independent_assessment_including_materialisation'),
                     'shared_materialisation_seconds':elapsed('shared_materialise'),'shared_validation_seconds':elapsed('shared_validate'),
                     'whole_dispatch_seconds':elapsed('whole_dispatch'),'raw_response_sha256':sha(raw),'raw_prescription_text_sha256':sha(text.encode()),
                     'request_sha256':rr['request_sha256'],'manifest_sha256':mm.hash,'repairs':0}
                measured=calculate(a,wire,result)
                record={'wire':wire,'measured':measured,'frozen_result':result,'measurement':met,'raw_response_file':str(folder/(profile+'-response.raw')),
                        'original_raw_text':text,'accepted':False}
                save(OUT/'review/full'/(profile+'-'+effort+'.json'),record)
                write(OUT/'review/programmes'/(profile+'-'+effort+'.md'),render(a,wire,measured,profile+' '+effort+' original response'))
                save(OUT/'review/rejections'/(profile+'-'+effort+'.json'),rejection_notes(a,wire,result,measured))
                candidates[effort.upper()]=record;measurements.append(met)
            save(OUT/'review/full'/(profile+'-complete-comparison.json'),{'profile':profile,'synthetic':True,'athlete':row['input'],'schedule':row['schedule'],
                 'authority':a.data,'candidates':candidates,'all_programmes_unaccepted':True,'qualified_review':None,
                 'control_is_retained_fresh_stage7c1_not_new_solve':True})
            write(OUT/'review/programmes'/(profile+'-python-control.md'),render(a,awire,am,profile+' retained Python control'))
            tag='N'+str(n).zfill(2);keys=list(candidates)
            # Stable counterbalanced assignment, unrelated to quality/outcomes.
            keys=keys[n%3:]+keys[:n%3];mapping[tag]=dict(zip(('X','Y','Z'),keys))
            nf=OUT/'review/neutral'/tag
            save(nf/'athlete-and-requirements.json',{'synthetic':True,'athlete':row['input'],'schedule':row['schedule'],'requirements':a.payload()['requirements']})
            for label,key in mapping[tag].items():
                rec=candidates[key];w=rec['wire'];mm=rec['measured']
                # Keep ALL clinical choices and selection rationale, including
                # inconvenient invalid text. Mask external model/source headers.
                view={'assessment':w['assessment'],'decision':w['decision'],'questions':w['questions'],'sessions':w['sessions']}
                save(nf/(label+'.json'),{'original_clinical_proposal':view,'derived_preparation':mm.get('preparation'),
                     'workload':mm.get('groups'),'regional_and_muscle_ledger':mm.get('regional_and_muscle_audit'),
                     'actual_timing':mm.get('sessions'),'original_disposition':rec['frozen_result']['status'],
                     'independent_diagnostics':rec['frozen_result']['diagnostics'],'supplemental_quality':mm.get('contextual_findings'),
                     'roadmap':a.data['roadmap'],'calibration':mm.get('calibration'),'accepted':False,'professional_review':None})
                write(nf/(label+'.md'),render(a,w,mm,'Candidate '+label,identity=False))
                clinical_audits.append({'packet':tag,'candidate':label,'session_choices_sha256':fingerprint(view['sessions']),
                     'equals_original_sessions':view['sessions']==w['sessions'],'rationales_preserved':True})
            save(nf/'qualified-review-blank.json',{'reviewer':None,'qualifications':None,'conflicts':None,'findings':[],
                 'preferred_candidate':None,'allowed_choices':['X','Y','Z','no_clear_preference','all_require_reconsideration','not_comparable_without_a_workout'],
                 'uncertainty':None,'professional_assessment_complete':False})
            summaries.append({'profile':profile,'reference_cap':a.data['reference']['cap'],'control_status':ar['status'],
                 'candidates':{k:{'status':v['frozen_result']['status'],'decision':v['wire']['decision'],
                    'working_sets':v['measured'].get('working_sets'),'sessions':v['measured'].get('sessions'),
                    'workload_violations':v['measured'].get('workload_violations'),'contextual_findings':v['measured'].get('contextual_findings'),
                    'clinical_fingerprint':v['measured'].get('clinical_fingerprint')} for k,v in candidates.items()}})
    save(OUT/'review/neutral-mapping-SEPARATE.json',mapping);save(OUT/'review/neutral-clinical-audit-SEPARATE.json',clinical_audits)
    save(OUT/'review/slot-measurements.json',measurements);save(OUT/'review/summary.json',summaries)
    assert len(measurements)==8 and all(m['repairs']==0 for m in measurements)
    preserve();save(OUT/'verification.json',{'exact_frozen_replay_matches':8,'raw_request_result_hash_checks':8,'independent_decimal_cost_checks':8,
         'neutral_candidates_clinical_choices_preserved':len(clinical_audits),'all_review_forms_blank':True,'historical_preservation':original,
         'actual_provider_requests':8,'additional_provider_requests':0,'optimiser_calls':0,'accepted_programmes':0,'gate':'CLOSED'})
    print('Eight actual live outputs verified and exported with complete unmodified proposals; all gates closed.')


if __name__=='__main__':run()
