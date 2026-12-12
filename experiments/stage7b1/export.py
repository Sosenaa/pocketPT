"""Focused full-programme review, fixed authored contract fixtures and priority packets."""
from copy import deepcopy
from collections import Counter
from contextlib import ExitStack
from unittest.mock import patch
import json,statistics
from .evidence import ROOT,OUT,OLD,read,save,sha,verify
from .comparison import bundle,validate
from experiments.stage7a.audit import observations
from experiments.stage7b1.demand import observe
from experiments.stage6e2.schedule import plan
from export_stage6e5 import render

def run():
    verify();spec=read(OUT/'manifest.json');dest=OUT/'review';dest.mkdir(exist_ok=False);prog=dest/'programmes';prog.mkdir()
    rows=[];pairs=[];all_records={};mock=[];packet_map={}
    def forbidden(*a,**k):raise AssertionError('Review export cannot solve, connect or open DB')
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.getaddrinfo','sqlite3.connect','experiments.stage6c.optimizer.Model.solve'):g.enter_context(patch(n,side_effect=forbidden))
        for case in spec['cases']:
            records=[read(OUT/'runs'/(case['id']+'-'+kind+'.json')) for kind in 'KRT'];all_records[case['id']]=records;by={}
            for r in records:
                kind=r['kind'];c=r.get('result',{}).get('construction',{});reuse=c.get('equivalent_model_reuse')
                row={'id':r['id'],'kind':kind,'status':r['status'],'cap':r.get('cap'),'wall_seconds':r['wall_seconds'],'process_peak_working_set_bytes':r.get('process_peak_working_set_bytes'),
                    'actual_new_solver_call':bool(c.get('solver_called')) and not bool(reuse),'equivalent_model_reuse':reuse,
                    'inherited_solver_flag_in_v1':bool(c.get('solver_called')) if reuse else None,'accepted':False,'publication':None,'professional_assessment':None}
                attempt=c.get('attempts',[{}])[-1] if c.get('attempts') else {}
                row.update(model_sha256=c.get('named_model',{}).get('sha256'),solver_status=attempt.get('raw_status'),gap=attempt.get('gap'))
                if c.get('block'):
                    row['observations']=observations(c);row['demand']=c['demand_review'];row['coverage']=c['coverage_review'];row['programme_sha256']=c['programme_sha256']
                    text=render(c,r['id']+' '+kind+' complete offline candidate',r['compiled']['compiled']['authoritative_facts']['availability'],'Synthetic prescription; no qualified approval, no publication')
                    (prog/(r['id']+'-'+kind+'.md')).write_text(text,encoding='utf-8',newline='\n')
                else:(prog/(r['id']+'-'+kind+'.md')).write_text('# '+r['id']+' '+kind+' — '+r['status']+'\n\nNo validated numerical prescription; retained outcome is not replaced.\n',encoding='utf-8')
                save(dest/(r['id']+'-'+kind+'-observations.json'),row);rows.append(row);by[kind]=row
            differences=[]
            for a,b in (('K','R'),('K','T'),('R','T')):
                ra,rb=by[a],by[b];d={'before':a,'after':b,'before_status':ra['status'],'after_status':rb['status'],
                    'same_model':ra.get('model_sha256')==rb.get('model_sha256') if ra.get('model_sha256') else None,
                    'same_programme':ra.get('programme_sha256')==rb.get('programme_sha256') if ra.get('programme_sha256') else None}
                if ra.get('demand') and rb.get('demand'):
                    d.update(before_demand=ra['demand']['weekly'],after_demand=rb['demand']['weekly'],before_regions=ra['coverage']['regions'],after_regions=rb['coverage']['regions'],
                        before_workload=ra['coverage']['broad_workload'],after_workload=rb['coverage']['broad_workload'],
                        before_single_set_choices=[{'day':day,'key':e['key']} for day,s in ra['observations']['sessions'].items() for e in s['exercises'] if e['working_sets']==1],
                        after_single_set_choices=[{'day':day,'key':e['key']} for day,s in rb['observations']['sessions'].items() for e in s['exercises'] if e['working_sets']==1],
                        before_minutes=ra['observations']['metrics']['minutes'],after_minutes=rb['observations']['metrics']['minutes'],
                        quality_superiority=None,qualified_review=None)
                differences.append(d)
            pairs.append({'id':case['id'],'differences':differences,'distinct_valid_programmes':len({r.get('programme_sha256') for r in by.values() if r.get('programme_sha256')})})
            if case['id'] in spec['neutral_priority_ids']:
                tag='P'+str(spec['neutral_priority_ids'].index(case['id'])+1).zfill(2);folder=dest/'neutral'/tag
                order=['K','R','T'];offset=int(sha(tag.encode())[:2],16)%3;order=order[offset:]+order[:offset];packet_map[tag]={'case':case['id'],'labels':dict(zip('XYZ',order))}
                save(folder/'athlete.json',{'synthetic':True,'input':case['input'],'schedule':records[0].get('compiled',{}).get('schedule'),'no_measured_physiological_fatigue':True})
                for label,kind in zip('XYZ',order):
                    r=records['KRT'.index(kind)];c=r.get('result',{}).get('construction',{})
                    save(folder/(label+'.json'),{'status':r['status'],'prescription':c.get('block'),'roadmap':c.get('roadmap'),'calibration':c.get('calibration'),'independent_valid':c.get('independent_valid'),'accepted':False})
                    text=(prog/(case['id']+'-'+kind+'.md')).read_text(encoding='utf-8').replace(case['id']+' '+kind+' complete offline candidate','Neutral candidate '+label)
                    (folder/(label+'.md')).write_text(text,encoding='utf-8',newline='\n')
                save(folder/'qualified-review-blank.json',{'reviewer':None,'qualifications':None,'conflicts':None,'findings':[],'preferred_candidate':None,'alternative_recommendations':[],
                    'disagreement':None,'uncertainty':None,'acceptance':None,'professional_assessment_complete':False})
        # Four authored contract fixtures, NOT application selections or expert judgments.
        def example(name,records,decision,preferred=None):
            b=bundle(records);d={'version':1,'bundle_fingerprint':b['fingerprint'],'decision':decision,'preferred':preferred,'evidence':[],'concerns':[],'questions':[],
                'interpretation':{'prefer':'authored_tradeoff_for_review','no_clear_preference':'no_clear_dominance','needs_information':'missing_information','all_require_reconsideration':'all_need_reconsideration'}[decision]}
            if preferred:d['evidence']=[{'candidate':preferred,'path':['demand','weekly','higher_union_sets'],'value':b['facts'][preferred]['demand']['weekly']['higher_union_sets']}]
            if decision=='needs_information':d['questions']=[{'input_path':['recent_results'],'question':'What comparable actual exercise results are available for review?'}]
            if decision=='all_require_reconsideration':d['concerns']=[{'candidate':k,'class':'mandatory_constraint_violation','day':'','exercise_key':'','fact_path':['independent_revalidation_status'],'value':b['facts'][k]['independent_revalidation_status']} for k in b['valid']]
            out=validate(records,d);mock.append({'scenario':name,'fixture_source':'Authored contract demonstration, not an AI or qualified coaching result','task':b,'response':d,'validated_result':out})
        example('authored_preference_for_review',all_records['LOW_BALANCED-r1'],'prefer','T')
        example('no_clear_preference',all_records['LOW_LOWER-r1'],'no_clear_preference')
        example('actual_missing_observations',all_records['Q13'],'needs_information')
        invalid=deepcopy(all_records['LOW_BALANCED-r1'])
        for r in invalid:r['result']['construction']['raw']['workouts']['Monday']['exercises'][0]['role']='deliberately_invalid_fixture_role'
        example('all_invalid_adversarial_clones_require_reconsideration',invalid,'all_require_reconsideration')
    repeats=[]
    for p in sorted((OUT/'repeats').glob('*.json')):
        r=read(p);f=read(OUT/'runs'/p.name);a=f.get('result',{}).get('construction',{});b=r.get('result',{}).get('construction',{})
        repeats.append({'id':r['id'],'kind':r['kind'],'same_model':a.get('named_model',{}).get('sha256')==b.get('named_model',{}).get('sha256'),
            'same_programme':a.get('programme_sha256')==b.get('programme_sha256'),'first_status':f['status'],'repeat_status':r['status'],'first_wall_seconds':f['wall_seconds'],'repeat_wall_seconds':r['wall_seconds']})
        if b.get('block'):(prog/(r['id']+'-'+r['kind']+'-repeat.md')).write_text(render(b,r['id']+' '+r['kind']+' controlled repeat',r['compiled']['compiled']['authoritative_facts']['availability'],'Separate planned repeat; no replacement or qualified approval'),encoding='utf-8',newline='\n')
    save(dest/'comparisons.json',pairs);save(dest/'repeats.json',repeats);save(dest/'authored-contract-examples.json',mock);save(dest/'neutral-mapping-SEPARATE.json',packet_map)
    valid=[r for r in rows if 'demand' in r];perf={}
    for kind in 'KRT':
        rr=[r for r in rows if r['kind']==kind];times=[r['wall_seconds'] for r in rr];mem=[r['process_peak_working_set_bytes'] for r in rr if r['process_peak_working_set_bytes'] is not None]
        perf[kind]={'outcomes':dict(Counter(r['status'] for r in rr)),'worker_wall_sum':sum(times),'worker_wall_mean':statistics.mean(times),'worker_wall_max':max(times),
            'peak_working_set_bytes_max':max(mem) if mem else None,'real_first_solves':sum(r['actual_new_solver_call'] for r in rr),'reused_models':sum(bool(r['equivalent_model_reuse']) for r in rr)}
    save(dest/'performance.json',{'candidate_types':perf,'solver_seconds_limit_per_new_candidate':6,'nodes':1000,'max_new_solver_budget_per_triplet_seconds':18,
        'total_observed_worker_seconds_first':sum(r['wall_seconds'] for r in rows),'memory_method':'Windows GetProcessMemoryInfo PeakWorkingSetSize for each fresh worker; includes Python/imports/model, not isolated solver memory.',
        'no_parallel_study_solves':True,'production_runtime_guarantee':False})
    save(dest/'summary.json',{'contexts':len(spec['cases']),'first_outcomes':len(rows),'statuses':dict(Counter(r['status'] for r in rows)),
        'valid_outcomes_including_equivalent_model_reuse':len(valid),'equivalent_model_reuses':sum(bool(r['equivalent_model_reuse']) for r in rows),
        'distinct_programmes_within_context_total':sum(r['distinct_valid_programmes'] for r in pairs),'controlled_repeats':len(repeats),
        'neutral_packets':len(packet_map),'authored_contract_fixtures':len(mock),'paid_calls':0,'accepted':0,'professional_assessments':0,'gate':'CLOSED'})
    table=['# Stage7B.1 complete candidate index','','All synthetic/unaccepted. Duplicates and reference failures are retained. No metric is a coaching score.','','| Context | K | R | T | Distinct valid programmes |','| --- | --- | --- | --- | --- |']
    for case,p in zip(spec['cases'],pairs):table.append('| '+case['id']+' | '+' | '.join(next(r['status'] for r in rows if r['id']==case['id'] and r['kind']==k) for k in 'KRT')+' | '+str(p['distinct_valid_programmes'])+' |')
    (dest/'COMPARISON_INDEX.md').write_text('\n'.join(table)+'\n',encoding='utf-8',newline='\n')
    verify();print(json.dumps(read(dest/'summary.json'),indent=2))

if __name__=='__main__':run()
