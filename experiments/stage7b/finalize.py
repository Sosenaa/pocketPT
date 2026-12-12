"""Post-comparison consumer, runtime and trade-off observations; never new solves."""
from collections import Counter
from copy import deepcopy
import statistics,json
from .evidence import ROOT,OUT,read,save,verify
from .catalogue import enrich
from .engine import CONFIGS
from experiments.stage6c import optimizer as base
from experiments.stage6c2.policy import dose_envelope
from experiments.stage6e1.fixtures import contexts
from exercise_catalogue import BY_KEY
from experiments.stage7a.audit import observations
from export_stage6e5 import render

def run():
    verify();folder=OUT/'review';summary=read(folder/'summary.json')
    module=base.default_registry().resolve('hypertrophy');ctx=module.constraints(base.Request('hypertrophy',contexts()['BALANCED']))
    metadata=[]
    for key,canonical in BY_KEY.items():
        a=base.enrich(canonical);b=enrich(canonical)
        diff={k:{'before':a.get(k),'after':b.get(k)} for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
        if key in ('close_grip_push_up','chin_up','lying_leg_curl','seated_leg_curl'):
            consumers={}
            for phase in ('build','calibration','recovery'):
                context=deepcopy(ctx);context['workload_budget']['phase']=phase
                consumers[phase]={}
                for name,e in (('before',a),('after',b)):
                    option=base.prescription_options(e,phase)[0]
                    consumers[phase][name]={'option':option,'warmup_reservation':base.warmup_reservation(e,context['profile']),
                        'dose_envelope':dose_envelope(e,context,option),'roles':e['role_options'],'pattern':e['pattern'],
                        'primary':e['primary'],'supporting':e['supporting'],'equipment':e['equipment']}
            metadata.append({'key':key,'changes':diff,'consumers':consumers,'credits_unchanged':a['primary']==b['primary'] and a['supporting']==b['supporting']})
    save(folder/'metadata-and-consumers.json',{'version':'stage7b-catalogue-1','entries':metadata,
        'limitations':'CAT01 corrected roles rejected by unchanged materialiser; quarantined. Consumer differences are local proposals, not integrated accepted prescriptions.'})
    rows=[read(p) for p in folder.glob('*-observations.json')]
    perf={}
    for cfg in CONFIGS:
        values=[r for r in rows if r['configuration']==cfg];times=[r['wall_seconds'] for r in values];counts=[len(r['candidate_keys']) for r in values if r.get('candidate_keys')]
        perf[cfg]={'contexts':len(values),'statuses':dict(Counter(r['status'] for r in values)),
            'worker_wall_mean':statistics.mean(times),'worker_wall_median':statistics.median(times),'worker_wall_max':max(times),
            'candidate_count_range':[min(counts),max(counts)] if counts else None,'solver_raw_statuses':dict(Counter(str(r.get('solver_status')) for r in values)),
            'gap_values':[{'id':r['id'],'gap':r['gap']} for r in values if r.get('gap') is not None]}
    save(folder/'performance.json',{'configurations':perf,'fresh_search_seconds_limit':6,'node_limit':1000,
        'parallel_solver_processes':False,'backend_regressions_overlap_some_wall_measurements':True,
        'peak_memory_profiled':False,'production_latency_guarantee':False,
        'note':'Worker time includes cold imports, repeated source checks, compilation, solve and validation. Existing backend tests overlapped part of the serial study; system load/finite incumbent variability remain. No optimality inferred from validity.'})
    changes=[]
    indexed={(r['id'],r['configuration']):r for r in rows}
    for case in read(OUT/'manifest.json')['cases']:
        a=indexed[case['id'],'A'];e=indexed[case['id'],'E']
        if 'observations' not in a or 'observations' not in e:continue
        def represented(r):return {k:(v['direct_sets']>0 or k=='front_delts' and v['supporting_sets']>0) for k,v in r['coverage']['regions'].items()}
        ar=represented(a);er=represented(e)
        changes.append({'id':case['id'],'coverage_presence_before':ar,'coverage_presence_after':er,
            'newly_represented':[k for k in ar if not ar[k] and er[k]],'lost_representation':[k for k in ar if ar[k] and not er[k]],
            'working_sets_before':a['observations']['metrics']['working_sets'],'working_sets_after':e['observations']['metrics']['working_sets'],
            'deadlift_sets_before':a['deadlift_sets'],'deadlift_sets_after':e['deadlift_sets'],
            'higher_lumbar_sets_before':a['lumbar_higher_sets'],'higher_lumbar_sets_after':e['lumbar_higher_sets'],
            'single_set_choices_after':[x for x in e['concerns'] if x['kind']=='single_working_set_choices'],
            'whole_programme_superiority':None,'qualified_assessment':None})
    save(folder/'coverage-and-fatigue-tradeoffs.json',changes)
    dispositions=[]
    for change in changes:
        findings=[]
        if change['deadlift_sets_after']>change['deadlift_sets_before'] or change['higher_lumbar_sets_after']>change['higher_lumbar_sets_before']:
            findings.append({'class':'material_coaching_concern','provisional_engineering_review':True,
                'observation':'Higher conventional-deadlift/shared-lumbar allocation than matched fresh A, without new tolerance evidence.',
                'decision':'Reconsider the full stimulus/fatigue trade-off; qualified assessment required, not an automatic scientific fatigue limit or proof of harm.'})
        if change['single_set_choices_after']:
            findings.append({'class':'context_dependent_opportunity','observation':'Small exposure may satisfy presence preference without demonstrating useful individual dose.','decision':'Review full dosage/effort and alternatives; no universal set minimum inferred.'})
        if change['lost_representation']:
            findings.append({'class':'context_dependent_opportunity','observation':'Previously represented optional domains lost: '+', '.join(change['lost_representation']),
                'decision':'Examine priorities and feasible alternatives; do not assume loss is always illegitimate.'})
        dispositions.append({'id':change['id'],'assessment_source':'Engineering application of Stage7A rubric, NOT a qualified coach',
            'whole_programme_disposition':'reconsideration_and_qualified_review_required' if any(f['class']=='material_coaching_concern' for f in findings) else 'qualified_review_pending',
            'findings':findings,'professional_assessment':None,'accepted':False,'independent_validation_overridden':False})
    save(folder/'engineering-review-dispositions.json',dispositions)
    # Directly compare against original retained programmes as well as fresh A.
    # Fresh6s A is not substituted for the original12s before prescription.
    retained_rows=[];prior_folder=folder/'retained-before-programmes';prior_folder.mkdir(exist_ok=False)
    for case in read(OUT/'manifest.json')['cases']:
        old=case.get('retained');after=indexed[case['id'],'E']
        if not old or not old.get('block'):continue
        before=observations(old);record={'id':case['id'],'source':case['source'],'before':before,
            'after_status':after['status'],'after':after.get('observations'),'original_before_modified':False,
            'old_programme_independent_valid':old.get('independent_valid'),'qualified_assessment':None}
        if after.get('observations'):
            record['working_set_change_from_retained']=after['observations']['metrics']['working_sets']-before['metrics']['working_sets']
            record['volume_reference_note']='D/E cap uses matched fresh A/C, with retained fallback; actual sets can differ from the older incumbent despite unchanged targets. Report positive differences, never call every original comparison volume-preserving.'
        retained_rows.append(record)
        run=read(OUT/'runs'/(case['id']+'-A.json'));times=run['compiled']['compiled']['authoritative_facts']['availability']
        (prior_folder/(case['id']+'.md')).write_text(render(old,case['id']+' ORIGINAL retained before programme',times,'Exact original prescription, not regenerated or replaced by fresh6s baseline'),encoding='utf-8',newline='\n')
    save(folder/'original-retained-comparisons.json',retained_rows)
    cases={r['id']:r for r in read(OUT/'manifest.json')['cases']}
    table=['# Stage7B — complete comparison index','',
        'All synthetic, unaccepted. Presence metrics are diagnostic, not a quality score. Read complete programmes and independent/contextual findings.',
        '', '| Case | A | B | C | D | E |','| --- | --- | --- | --- | --- | --- |']
    for key in cases:
        cells=[]
        for cfg in CONFIGS:
            r=indexed[key,cfg];n=r.get('observations',{}).get('metrics',{}).get('working_sets')
            cells.append(r['status']+(f' ({n} sets)' if n is not None else ''))
        table.append('| '+key+' | '+' | '.join(cells)+' |')
    (folder/'COMPARISON_INDEX.md').write_text('\n'.join(table)+'\n',encoding='utf-8',newline='\n')
    verify();print('Consumer effects, performance, complete matrix index and whole-programme trade-offs exported; no solve/call.')

if __name__=='__main__':run()
