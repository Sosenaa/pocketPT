"""Focused reporting and practical blinding; no provider, solver or acceptance."""
from stage7c3_review import *
from datetime import datetime, timezone
import csv, io


def run():
    preserve(); measurements=read(OUT/'review/slot-measurements.json'); summaries=read(OUT/'review/summary.json')
    mapping=read(OUT/'review/neutral-mapping-SEPARATE.json'); audits=[]
    for n,profile in enumerate(ORDER,1):
        comparison=read(OUT/'review/full'/(profile+'-complete-comparison.json'))
        a=authority(Manifest(read(READY/'frozen/low-manifest.json')).row(profile))
        tag='N'+str(n).zfill(2); old=OUT/'review/neutral'/tag; new=OUT/'review/neutral-final'/tag
        new.mkdir(parents=True,exist_ok=False)
        for name in ('athlete-and-requirements.json','qualified-review-blank.json'):
            shutil.copyfile(old/name,new/name)
        for label,key in mapping[tag].items():
            rec=comparison['candidates'][key];w=deepcopy(rec['wire']); original=w['assessment']
            prefix='OFFLINE constraint prototype; no AI or qualified-coach approval. '
            if w['assessment'].startswith(prefix):w['assessment']=w['assessment'][len(prefix):]
            data=read(old/(label+'.json')); data['clinical_proposal']=data.pop('original_clinical_proposal')
            data['clinical_proposal']['assessment']=w['assessment']
            assert data['clinical_proposal']['sessions']==rec['wire']['sessions']
            save(new/(label+'.json'),data)
            write(new/(label+'.md'),render(a,w,rec['measured'],'Candidate '+label,identity=False))
            audits.append({'packet':tag,'candidate':label,'original_assessment_sha256':fingerprint(original),
                           'display_assessment_sha256':fingerprint(w['assessment']),
                           'only_removed_text':prefix if original!=w['assessment'] else None,
                           'clinical_choices_and_rationales_unchanged':True,
                           'session_sha256':fingerprint(w['sessions'])})
        # Explicit phase projection without validated-block fabrication. Raw model
        # weekly prescriptions remain exact in full/; repeated weeks are DERIVED.
        for key,rec in comparison['candidates'].items():
            if rec['wire']['decision']!='programme': continue
            h=a.data['roadmap']['phases'][0]['horizon_weeks']
            save(OUT/'review/phase-projections'/(profile+'-'+key+'.json'),{
                 'status':'READ_ONLY_PHASE_PROJECTION_NOT_NEW_ACCEPTANCE', 'original_disposition':rec['frozen_result']['status'],
                 'horizon_weeks':h,'roadmap':a.data['roadmap'],'weeks':[{'week':i+1,'sessions':deepcopy(rec['wire']['sessions'])} for i in range(h)],
                 'mechanical_preparation':rec['measured']['preparation'],'calibration':rec['measured']['calibration'],
                 'progression':'Hold when actuals incomplete; changes need measured performance, technique and recovery evidence. No calendar progression.',
                 'accepted':False,'clinical_choices_changed':False})
    save(OUT/'review/neutral-mask-audit-SEPARATE.json',audits)
    write(OUT/'review/neutral-final/REVIEWER_READ_FIRST.txt', '''Independent coaching review -- synthetic athletes only.
Open N01..N04. Each has the exact same athlete requirements for candidates X/Y/Z.
Read the complete candidate weeks and independent findings; no validity label is
professional approval. Some candidates returned questions rather than a workout.
Do not manufacture their missing programmes. Prefer a candidate, no clear
preference, all requiring reconsideration, or not comparable without a workout.
Forms are blank; only an actual qualified reviewer may complete professional fields.
Source/model/effort headers and one nonclinical provenance prefix are masked.
All exercises, actual order, working groups, repetitions, rests, effort, clinical
rationales, screening questions and preparation remain unchanged. Writing style
can reveal provenance, so blinding is practical, not proved perfect. Avoid the
separate identity mapping/full source/measurement folders until review is recorded.
No programme is accepted, published or evidence of physiological effectiveness.
''')
    # Fully structured, ungranted future proposal, never dispatchable here.
    eligible=[]
    for m in measurements:
        if m['status']!='prescription_rejected':continue
        result=read(OUT/'review/full'/(m['profile']+'-'+m['effort']+'.json'))
        eligible.append({'profile':m['profile'],'effort':m['effort'],'exact_initial_request_sha256':m['request_sha256'],
                         'exact_initial_raw_provider_sha256':m['raw_response_sha256'],
                         'exact_initial_prescription_text_sha256':m['raw_prescription_text_sha256'],
                         'initial_wire_sha256':fingerprint(result['wire']),
                         'frozen_disposition':m['status'],'actionable_rejection_codes':[d['code'] for d in result['frozen_result']['diagnostics']],
                         'supplemental_feedback_file':'review/rejections/'+m['profile']+'-'+m['effort']+'.json',
                         'max_revisions':1,'new_initial_generation_forbidden':True})
    save(OUT/'revision-proposal-UNGRANTED.json',{'approved':False,'dispatchable':False,'architecture':'C exact retained B initial + at most one separately authorised feedback request',
         'candidate_initials':eligible,'maximum_requests':len(eligible),'model':'gpt-6-luna','output_limit_including_reasoning':25000,
         'proposed_independent_caps_nano':{'low':750000000,'medium':750000000},'maximum_combined_proposed_nano':1500000000,
         'reservation_nano':598125000,'cap_precedes_completion':True,'funding_transfer_forbidden':True,
         'blockers':['Owner review of actual evidence and session-text/readiness contract ambiguity.',
                     'No live C sender or newly frozen feedback requests are approved by this initial pilot.',
                     'If interface/source changes are approved, retain exact B input/raw/output identity and separately review new revision manifest.',
                     'New explicit numeric operation/effort/scope approval; no use of residual initial funds or historical USD5 proposal.'],
         'excluded':['REGIONAL-low clarification','BEGINNER-low clarification','BEGINNER-medium clarification',
                     'REGIONAL-medium clean numerical candidate without an established actionable qualified coaching concern'],
         'paid_revision_requests':0,'no_guarantee_of_correction':True})
    table=['# Stage 7C.3 — actual tokens, costs and latency','','All costs are usage-derived USD, not confirmed invoices. Reasoning is included in output once.','',
           '| Profile / effort | Input | Read cache | 30m / 12h writes | Output (reasoning included) | Standard USD | Accounted upper USD | HTTP path s | Independent assessment s |',
           '| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |']
    for m in sorted(measurements,key=lambda m:(('low','medium').index(m['effort']),ORDER.index(m['profile']))):
        table.append(f"| {m['profile']} / {m['effort']} | {m['input_tokens']} | {m['cached_read_tokens']} | {m['ttl_30m_tokens']} / {m['ttl_12h_tokens']} | {m['output_tokens']} ({m['reasoning_tokens_included']}) | {m['standard_usage_derived_nano']/1e9:.9f} | {m['accounted_upper_nano']/1e9:.9f} | {m['httpx_response_path_seconds']:.3f} | {m['assessment_including_materialisation_seconds']:.3f} |")
    table+=['','| Scope | Requests | Cap USD | Standard usage-derived USD | Conservative accounted USD | Disposition |',
            '| --- | ---: | ---: | ---: | ---: | --- |']
    for effort in ('low','medium'):
        r=[m for m in measurements if m['effort']==effort]
        table.append(f"| {effort} | {len(r)} | 0.75 | {sum(m['standard_usage_derived_nano'] for m in r)/1e9:.9f} | {sum(m['accounted_upper_nano'] for m in r)/1e9:.9f} | complete_awaiting_review; approval consumed |")
    table+=['',f"Combined standard: **USD{sum(m['standard_usage_derived_nano'] for m in measurements)/1e9:.9f}**; conservative upper: **USD{sum(m['accounted_upper_nano'] for m in measurements)/1e9:.9f}**; authorised maximum USD1.50.",
            '', 'All eight requests reported exactly 3 ordinary input tokens; the remaining input was 30-minute writes. No reads or 12-hour writes were billed in these recorded envelopes.',
            'Input total 90,906; output total 35,031, including 26,207 reasoning tokens. Independent Decimal arithmetic agrees with all eight frozen reconciliations.',
            'HTTP path timing observes httpx Client.send externally. The frozen adapter latency includes local identity checks, SDK setup and raw retention; both values are in JSON. These are not interchangeable server-only timings.',
            'Independent assessment timing includes parsing, materialisation when reached and frozen validation. Early text/dose rejection does not reach all later gates; absent shared-materialisation measurements are null, not zero-cost passes.',
            'External profiling observed call/return times only; it did not wrap/change the sender, requests, model, policies or validation. No provider content/credentials were recorded by the profiler.',
            'Low elapsed scope 56.270 s; Medium 166.615 s. Four-call average HTTP response paths: Low 8.403 s; Medium 36.956 s. These small samples do not establish repeat latency or production performance.',
            'All USD0.598125 pre-dispatch reservations were durably recorded and released only through valid usage reconciliation. No outstanding reservation, operational failure, retry, repair or transferred allowance. Residual caps are not reusable authority.']
    write(ROOT/'docs/STAGE7C3_COST_AND_LATENCY.md','\n'.join(table)+'\n')
    # Compact full comparison metrics, retaining per-muscle direct/support data.
    lines=['# Stage 7C.3 — complete-programme comparison guide','','Read every companion programme file; this guide is not a replacement for the actual workouts.','']
    for s in summaries:
        profile=s['profile'];comp=read(OUT/'review/full'/(profile+'-complete-comparison.json'))
        lines+=['## '+profile,'','| Candidate | Frozen disposition | Working sets / cap | Actual active-day minutes | Single-set exercise choices | Conventional deadlift sets |',
                '| --- | --- | ---: | --- | ---: | ---: |']
        for key,rec in comp['candidates'].items():
            m=rec['measured']
            if not m.get('performed'):
                lines.append(f"| {key} | {rec['frozen_result']['status']} | No workout | Not calculated | Not applicable | Not applicable |");continue
            mins=', '.join(d[:3]+':'+str(v['actual_minutes']) for d,v in m['sessions'].items())
            singles=sum(len(v['single_working_set_keys']) for v in m['sessions'].values());dead=sum(v['deadlift_sets'] for v in m['sessions'].values())
            lines.append(f"| {key} | {rec['frozen_result']['status']} | {m['working_sets']} / {m['reference_cap']} | {mins} | {singles} | {dead} |")
        lines+=['','| Candidate | Side / front / rear direct sets | Lats / upper back direct sets | Biceps / triceps direct sets |', '| --- | --- | --- | --- |']
        for key,rec in comp['candidates'].items():
            m=rec['measured']
            if not m.get('performed'):continue
            mu=m['regional_and_muscle_audit']['weeks'][0]['muscles']
            lines.append('| '+key+' | '+' / '.join(str(mu[g]['direct_sets']) for g in ('side_delts','front_delts','rear_delts'))+' | '+' / '.join(str(mu[g]['direct_sets']) for g in ('lats','upper_back'))+' | '+' / '.join(str(mu[g]['direct_sets']) for g in ('biceps','triceps'))+' |')
        lines+=['','Complete readable prescriptions:']+['- `review/programmes/'+profile+'-'+suffix+'.md`' for suffix in ('python-control','low','medium')]
        lines+=['','Full inputs, roadmap, actual orders, every working group, warmups, muscle ledgers and all findings: `review/full/'+profile+'-complete-comparison.json`.']
    lines+=['','Five complete AI weekly proposals were returned; four were rejected and one passed the frozen checks. Three other responses requested screening information and have no invented substitute workouts.',
            'Each complete wire is preserved exactly. Derived current-phase repetitions are separately labelled in review/phase-projections; no progression or extra model request is implied.',
            'The supplemental arithmetic deliberately preserves invalid text, dose and choices and does not constitute a repaired or revalidated programme. Original dispositions remain authoritative.',
            'All four controls are the retained fresh Stage7C.1 constructions, with original Low strategic choices and bounded feasible incumbents. No new control solve, selector tuning or claim of optimality.']
    write(ROOT/'docs/STAGE7C3_PROGRAMME_COMPARISON.md','\n'.join(lines)+'\n')
    preserve();save(OUT/'completion-receipt.json',{'utc':datetime.now(timezone.utc).isoformat(),'actual_provider_requests':8,
         'clean_numerical_candidates':1,'rejected_prescriptions':4,'clarifications':3,'paid_repairs_retries_critique':0,
         'standard_usage_derived_nano':sum(m['standard_usage_derived_nano'] for m in measurements),
         'accounted_upper_nano':sum(m['accounted_upper_nano'] for m in measurements),
         'neutral_whole_profile_packets':4,'neutral_forms_blank':True,'revision_proposal_approved':False,'gate':'CLOSED'})
    print('Focused cost/comparison reports, neutral final packets and ungranted exact-initial revision proposal prepared.')


if __name__=='__main__':run()
