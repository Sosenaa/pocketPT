"""Read-only comparisons and supplements to the SAME seven existing packets."""
from .evidence import ROOT,OUT,PREVIOUS,read,save,sha,verify
from . import catalogue
from .engine import assess
from .materialisation import interpreter
from .evaluate import guard
from contextlib import ExitStack
from copy import deepcopy
from unittest.mock import patch
import json,shutil

def text(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x',encoding='utf-8',newline='\n') as f:f.write(value)

def activities(c):
    return {s['day_name']:[{'key':e['exercise_key'],'role':e['role'],'sets':e['typed_prescription']['sets']} for e in s['exercises']] for s in c.get('block',{}).get('weeks',[{'workouts':[]}])[0]['workouts']}

def run():
    verify()
    with ExitStack() as g:
        guard(g)
        g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('Export cannot solve')))
        from experiments.stage6e2.schedule import plan,frozen_contract
        from experiments.stage6c2.strategy import availability
        from experiments.stage6c2.calibration import reuse
        from experiments.stage6c import optimizer as base
        from experiments.stage6c.roadmap import make_roadmap
        from export_stage6e5 import render
        pairs=[]
        for row in read(OUT/'manifest-v3.json')['cases']:
            outcomes={v:read(OUT/'final-runs'/(row['id']+'-'+v+'.json'))['result'] for v in ('legacy','aligned')}
            p=plan(row['input'],frozen_contract(row['input']));ctx=p['domain'].context
            rechecks={}
            for label,c in outcomes.items():
                if c.get('raw'):
                    expected_version=catalogue.LEGACY if label=='legacy' else catalogue.ALIGNED
                    judged=assess(c['raw'],ctx,c['strategy'],c['purposes'],expected_version,c['catalogue_contract'],c['roadmap'],cap=read(OUT/'manifest-v3.json')['references'][row['id']]['cap'] if label=='aligned' else None)
                    rechecks[label]={'status':judged['status'],'block_equal':judged.get('block')==c.get('block'),'failure':judged.get('failure')}
                    if c.get('block'):
                        assert judged['block']==c['block']
                        displayed={**c,'calibration':reuse(deepcopy(c['raw']),ctx)}
                        text(OUT/'final-review/complete-programmes'/(row['id']+'-'+label+'.md'),render(displayed,row['id']+' '+label,availability(ctx),'Offline catalogue-contract comparison'))
                else:rechecks[label]={'status':c['status'],'block_equal':None}
            a,b=outcomes['legacy'],outcomes['aligned']
            assert a['budget']==b['budget'];assert a['compiled']==b['compiled']
            pairs.append({'id':row['id'],'question':row['question'],'statuses':{k:c['status'] for k,c in outcomes.items()},
                'complete_programme_changed':activities(a)!=activities(b),'before':activities(a),'after':activities(b),
                'minutes':{k:c.get('actual_minutes') for k,c in outcomes.items()},'unchanged_budget':True,'unchanged_compiled_v3':True,
                'independent_rechecks':rechecks,'coaching_superiority':None,'accepted':False})
        save(OUT/'final-review/complete-comparisons.json',pairs)

        # Reuse labels, original documents, and blank forms exactly. Add only missing
        # independently derived constraint/coverage facts; never model preferences.
        mapping=read(PREVIOUS/'review/neutral-mapping-SEPARATE.json');audits=[]
        for tag,meta in mapping.items():
            src=PREVIOUS/'review/neutral'/tag;dst=OUT/'final-review/neutral'/tag
            shutil.copytree(src,dst)
            original_hashes={p.name:sha(p.read_bytes()) for p in src.iterdir() if p.is_file()}
            assert all(sha((dst/n).read_bytes())==h for n,h in original_hashes.items())
            athlete=read(src/'athlete.json');p=plan(athlete['input'],athlete['schedule']);ctx=p['domain'].context
            facts={'synthetic':True,'exact_athlete':athlete,'derived_workload_budget':ctx['workload_budget'],
                'hard_time_and_target_minutes':availability(ctx),'committed_days':p['committed_days'],
                'catalogue_interpretation':catalogue.LEGACY,'professional_review':None,'candidates':{}}
            replay=[]
            for label,kind in meta['labels'].items():
                oldrecord=read(PREVIOUS/'runs'/(meta['case']+'-'+kind+'.json'));c=oldrecord.get('result',{}).get('construction',{})
                packet=read(src/(label+'.json'))
                if not c.get('raw'):
                    facts['candidates'][label]={'status':packet['status'],'prescription_available':False,'explanation':'Retained non-prescription outcome; no invented candidate.'};continue
                judged=assess(c['raw'],ctx,c['strategy'],c['purposes'],catalogue.LEGACY,catalogue.contract(ctx,catalogue.LEGACY),c['roadmap'])
                equal=judged.get('block')==packet['prescription']
                replay.append({'label':label,'status':judged['status'],'historical_block_exact':equal,'failure':judged.get('failure')})
                if not equal:raise AssertionError('Historical packet replay changed: '+tag+label+str(judged.get('failure')))
                facts['candidates'][label]={'status':packet['status'],'prescription_available':True,'historical_block_exact':True,
                    'regional_coverage':judged['audit']['weeks'][0],'group_coverage':base.count_groups(judged['block']['weeks'][0]['workouts']),
                    'actual_minutes':judged['actual_minutes'],'preparation_recalculated':judged['preparation_verification'],
                    'progression':judged['block']['strategy']['progression'],'calibration':packet['calibration'],
                    'missing_evidence':['No observed physiological response in these synthetic profiles.','No genuine qualified-coach assessment supplied.']}
            form=read(src/'qualified-review-blank.json')
            assert form['reviewer'] is None and form['qualifications'] is None and form['findings']==[] and form['professional_assessment_complete'] is False
            save(dst/'constraints-and-coverage-supplement.json',facts)
            audits.append({'packet':tag,'original_files_sha256':original_hashes,'original_files_byte_identical':True,'complete_replays':replay,
                'neutral_form_unchanged_and_unassessed':True,'readiness':'Ready for human review of retained candidates; not professional approval.'})
        save(OUT/'final-review/reviewer-packet-audit.json',audits)
        save(OUT/'final-review/neutral-mapping-SEPARATE.json',mapping)

        # Component probes show downstream semantics even when an eligible variant
        # is legitimately not selected. They are NOT full programme validation.
        first=read(OUT/'corrected-runs/C01-legacy.json')['result'];ctx=plan(read(OUT/'manifest-v3.json')['cases'][0]['input'],frozen_contract(read(OUT/'manifest-v3.json')['cases'][0]['input']))['domain'].context
        probes=[]
        for key in ('close_grip_push_up','chin_up','seated_leg_curl','lying_leg_curl','incline_barbell_press','incline_dumbbell_press','incline_push_up'):
            pair={'key':key,'component_probe_only':True,'complete_programme_approval':False,'versions':{}}
            for version in catalogue.VERSIONS:
                e=catalogue.enrich(base.BY_KEY[key],version);eligible={e['key'] for e in catalogue.candidates(ctx,version)}
                from experiments.stage6c2.policy import dose_envelope
                option=base.prescription_options(e,ctx['workload_budget']['phase'])[0];w=base.warmup_reservation(e,ctx['profile'])
                data={'metadata':e,'eligible':key in eligible,'options':option,'warmup_reservation':w,'dose':dose_envelope(e,ctx,option),
                    'credits':base.credits(key),'unit_policy':'Unchanged exact-variant calibration; bodyweight/assistance/band kg not inferred.'}
                if key in eligible:
                    raw=deepcopy(first['raw']);raw.pop('allocation',None)
                    for s in raw['workouts'].values():s.update(exercises=[],duration_minutes=0)
                    t={'repeat':1,'reps_min':option[0],'reps_max':option[1],'rest_seconds':option[2],'rir':option[3],'load_kg':None,'effort':'Component probe; record exact technique and actuals.','set_type':'working'}
                    sets=([{**t,'repeat':w,'reps_min':5,'reps_max':5,'rest_seconds':60,'rir':5,'set_type':'warmup'}] if w else [])+[t]
                    raw['workouts']['Monday'].update(duration_minutes=60,exercises=[{'exercise_key':key,'role':e['role_options'][0],'selection_reason':'Component-only materialisation probe; not a complete programme.','load_reference':None,'sets':sets}])
                    block=interpreter(ctx,version,catalogue.contract(ctx,version)).materialise(raw,base.Request('hypertrophy',ctx),make_roadmap(ctx),ctx)
                    data.update(materialised_role=block['weeks'][0]['workouts'][0]['exercises'][0]['role'],component_seconds=base.session_seconds(block['weeks'][0]['workouts'][0]),
                        counted_groups=base.count_groups(block['weeks'][0]['workouts']))
                pair['versions'][version]=data
            probes.append(pair)
        save(OUT/'final-review/metadata-and-consumer-differences.json',probes)
    verify();print('Full matched programme comparisons, seven original packet supplements, 21 historical replays and seven component probes retained.')
if __name__=='__main__':run()
