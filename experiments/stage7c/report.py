"""Read-only full-programme comparisons, effects, neutral retention and followups."""
from .evidence import ROOT,OUT,OLD,read,save,sha,verify
from .adapter import Authority,rebuild,reference
from .study import authority,blank,concern
from .contract import validate
from .revision import compile_recommendations,model
from experiments.stage7b2.evaluate import guard
from experiments.stage6d.contracts import fingerprint
from contextlib import ExitStack
from unittest.mock import patch
from copy import deepcopy
import shutil

def diagnostics(c):
    raw=c['raw_prescription'];meta={e['key']:e for e in c['eligible_metadata']};rows=[]
    for day,s in raw['workouts'].items():
        for index,e in enumerate(s['exercises']):
            n=sum(t['repeat'] for t in e['sets'] if t['set_type']=='working');entry=meta[e['exercise_key']]
            rows.append({'day':day,'order':index+1,'exercise_key':e['exercise_key'],'working_sets':n,'pattern':entry['pattern'],
                'categorical_lumbar':entry['lumbar_demand'],'categorical_systemic':entry['systemic_demand']})
    return {'working_sets':sum(r['working_sets'] for r in rows),'conventional_deadlift_sets':sum(r['working_sets'] for r in rows if r['exercise_key']=='deadlift'),
        'higher_demand_label_union_sets':sum(r['working_sets'] for r in rows if r['categorical_lumbar']=='higher' or r['categorical_systemic']=='higher'),
        'single_working_set_choices':sum(r['working_sets']==1 for r in rows),'exercise_order_and_allocation':rows,
        'durations':c['durations'],'workload':c['workload'],'regional':c['regional_ledger'],'physiological_effect':'not_established'}

def text(p,value):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(value)

def run():
    verify();summary=[];programme_index=[];seen={};followups=[];effects=[]
    with ExitStack() as g:
        guard(g);g.enter_context(patch('scipy.optimize.milp',side_effect=AssertionError('Read-only report cannot solve')))
        from export_stage6e5 import render
        from experiments.stage6c2.strategy import availability
        from experiments.stage6c2.calibration import reuse
        for row in read(OUT/'manifest.json')['cases']:
            run=read(OUT/'runs'/(row['id']+'.json'));auth=authority(row);facts=rebuild(auth)
            summary.append({'case':row['id'],'status':run['status'],'authored_decision':run['validated_review']['review']['decision'],
                'candidate_statuses':{k:v['independent_status'] for k,v in facts['candidates'].items()},'professional_review':None,'accepted':False})
            for label,c in facts['candidates'].items():
                if not c['complete_programme']:continue
                identity=c['programme_fingerprint'];path=seen.get(identity)
                if not path:
                    path='programmes/'+row['id']+'-'+label+'.md';seen[identity]=path
                    source=auth.snapshot()['records'][label]['candidate'];ctx=facts['athlete']['assessed_context']
                    display={**source,'block':c['complete_programme'],'roadmap':c['roadmap'],'quality':c['quality_findings'],
                        'calibration':c['calibration'],'actual_minutes':c['durations']}
                    text(OUT/'review'/path,render(display,row['id']+' '+label,availability(ctx),'Authored/mock Stage7C review control'))
                programme_index.append({'case':row['id'],'candidate':label,'programme_fingerprint':identity,'readable':path,'original_preserved':True})
            revision=run.get('revision')
            if not revision:continue
            pair=revision['comparison'];before,after=[pair['candidates'][v] for v in ('original','revised')]
            comparison={'case':row['id'],'before':diagnostics(before),'after':diagnostics(after),
                'cap':revision['trusted_reference_cap'],'improvement_established':False,'original_retained':True,
                'changed_prescription':revision['prescription_changed'],'complete_comparison':pair}
            save(OUT/'review'/(row['id']+'-complete-comparison.json'),comparison)
            checked=revision['independent_revalidation'];source=revision['constructed_candidate'];ctx=pair['athlete']['assessed_context']
            display={**source,**checked,'calibration':reuse(deepcopy(checked['raw']),ctx)}
            text(OUT/'review/programmes'/(row['id']+'-revised.md'),render(display,row['id']+' revised',availability(ctx),'Experimental revision; original retained'))
            v=run['raw_authored_response'];p,compiled,mapped=compile_recommendations(auth,validate(auth,v),'A')
            assert compiled==revision['compiled'],'Post-construction string-parser correction changed an already constructed aligned strategy.'
            original=auth.snapshot()['records']['A'];version=row['versions']['A'];cap=revision['trusted_reference_cap']
            old=model(p,original['compiled'],version,cap);new=model(p,compiled,version,cap)
            assert old['sha256']==revision['original_model'] and new['sha256']==revision['revised_model']
            effects.append({'case':row['id'],'strategic_choices_changed':revision['strategic_choices_changed'],
                'objective_changed':{k:x['cost'] for k,x in old['named_data']['variables'].items()}!={k:x['cost'] for k,x in new['named_data']['variables'].items()},
                'constraint_rows_changed':old['named_data']['row_hash_multiset']!=new['named_data']['row_hash_multiset'],
                'programme_changed':revision['prescription_changed'],'sets_before':before['working_sets'],'sets_after':after['working_sets'],
                'deadlift_before':comparison['before']['conventional_deadlift_sets'],'deadlift_after':comparison['after']['conventional_deadlift_sets'],
                'higher_union_before':comparison['before']['higher_demand_label_union_sets'],'higher_union_after':comparison['after']['higher_demand_label_union_sets'],
                'model_effect_is_not_coaching_improvement':True,'original_retained':True})
            revised_record={'input':original['input'],'compiled':revision['compiled'],'candidate':{**source,**checked}}
            review_authority=Authority(row['id']+'-followup',{'original':original,'revised':revised_record},{'original':version,'revised':version},
                {'original':row['caps']['A'],'revised':cap})
            b=rebuild(review_authority);response=blank(b,'no_clear_preference')
            if comparison['after']['conventional_deadlift_sets']>comparison['before']['conventional_deadlift_sets']:
                day=next(d for d,x in b['candidates']['revised']['day_exercises'].items() if 'deadlift' in x)
                response.update(decision='prefer_candidate',selected_candidate='original')
                concern(b,response,'revised','local_systemic_demand',day=day,key='deadlift')
            followups.append({'case':row['id'],'authored_followup_only':True,'raw_response':response,'validated':validate(review_authority,response),
                'new_revision_constructions':0,'professional_assessment':None,'activation':None})
        # Preserve the existing seven folders verbatim. No new neutral cohort.
        src=OLD/'final-review/neutral';dst=OUT/'review/neutral';shutil.copytree(src,dst)
        packet_hashes={p.relative_to(src).as_posix():sha(p.read_bytes()) for p in src.rglob('*') if p.is_file()}
        assert all(sha((dst/n).read_bytes())==h for n,h in packet_hashes.items())
        for folder in dst.iterdir():
            f=read(folder/'qualified-review-blank.json');assert f['reviewer'] is None and not f['findings'] and f['professional_assessment_complete'] is False
        save(OUT/'review/neutral-retention.json',{'packet_count':7,'sha256':packet_hashes,'all_byte_identical':True,'human_assessments':0})
        shutil.copyfile(OLD/'final-review/neutral-mapping-SEPARATE.json',OUT/'review/neutral-mapping-SEPARATE.json')
    save(OUT/'review/case-results.json',summary);save(OUT/'review/programme-index.json',programme_index)
    save(OUT/'review/recommendation-effectiveness.json',effects);save(OUT/'review/authored-followups.json',followups)
    verify();print('Full programmes/comparisons and effects retained; seven original packets unchanged; authored followups cannot activate or revise again.')
if __name__=='__main__':run()
