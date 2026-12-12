"""Complete read-only programme/model comparisons and unfilled neutral packets."""
from collections import Counter
from contextlib import ExitStack
from unittest.mock import patch
from copy import deepcopy
import json
from .evidence import ROOT,OUT,read,save,sha,verify
from .catalogue import pool,enrich
from .coverage import intent,review
from experiments.stage7a.audit import observations
from export_stage6e5 import render
from experiments.stage6c import optimizer as base
from experiments.stage6c2.strategy import default
from coaching.disciplines.hypertrophy_catalogue import candidates as old_candidates
from exercise_catalogue import BY_KEY

def count(block):return sum(t['repeat'] for s in block['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working')
def model_diff(a,b):
    if not a or not b:return {'comparison':'unavailable'}
    av=a['named_data']['variables'];bv=b['named_data']['variables'];ar=Counter(a['named_data']['row_hash_multiset']);br=Counter(b['named_data']['row_hash_multiset'])
    return {'identical':a['sha256']==b['sha256'],'variables_added':sorted(set(bv)-set(av)),
        'variables_removed':sorted(set(av)-set(bv)),'variable_bounds_or_cost_changes':{k:{'before':av[k],'after':bv[k]} for k in av.keys()&bv.keys() if av[k]!=bv[k]},
        'row_hashes_added':dict(br-ar),'row_hashes_removed':dict(ar-br),'before_sha256':a['sha256'],'after_sha256':b['sha256']}

def run():
    verify();spec=read(OUT/'manifest.json');dest=OUT/'review';dest.mkdir(exist_ok=False)
    programme=dest/'programmes';programme.mkdir();comparisons=[];allrows=[];neutral=dest/'neutral';neutral.mkdir();mapping={}
    forbidden=lambda *a,**k:(_ for _ in ()).throw(AssertionError('No transport,DB or solve during export'))
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.getaddrinfo','sqlite3.connect','experiments.stage6c1.solver.solve','experiments.stage6c.optimizer.Model.solve'):g.enter_context(patch(n,side_effect=forbidden))
        for case in spec['cases']:
            records={c:read(OUT/'runs'/(case['id']+'-'+c+'.json')) for c in spec['configurations']};metrics={}
            for config,r in records.items():
                c=r.get('result',{}).get('construction',{});item={'id':case['id'],'configuration':config,'status':r['status'],'wall_seconds':r['wall_seconds'],
                    'working_set_cap':r.get('set_cap'),'accepted':False,'professional_assessment':None,'concerns':[]}
                if c:
                    item.update(solver_status=c['attempts'][-1].get('raw_status') if c.get('attempts') else None,gap=c['attempts'][-1].get('gap') if c.get('attempts') else None,
                        constructor_seconds=c.get('runtime_seconds'),model_identity=c.get('named_model',{}).get('sha256'),
                        candidate_keys=c.get('candidate_reduction',{}).get('modelled_keys'),
                        independent_valid=c.get('independent_valid'),existing_quality=c.get('quality'),
                        post_bridge_status=r['result'].get('independent_revalidation',{}).get('status'))
                if c.get('block'):
                    o=observations(c);item['observations']=o
                    p=r['compiled']['compiled'];context=deepcopy(case['input'])
                    module=base.default_registry().resolve('hypertrophy');context=module.constraints(base.Request('hypertrophy',context))
                    contract=intent(case['input'],context)
                    if config=='A':entries=old_candidates(context)
                    else:entries,_=pool(context,contract['focus'],config in ('C','D','E'))
                    coverage=review(c['block'],context,entries,contract);item['coverage']=coverage
                    item['concerns'] += [{'class':x['review_class'],'kind':'omission','detail':x} for x in coverage['omissions']]
                    for d,s in o['sessions'].items():
                        if s['repeated_patterns']:item['concerns'].append({'class':'context_dependent_opportunity','kind':'overlap','day':d,'detail':s['repeated_patterns'],'note':'Same pattern is not proof of redundant stimulus.'})
                        if s['core_before_later_work']:item['concerns'].append({'class':'context_dependent_opportunity','kind':'order','day':d,'detail':s['core_before_later_work']})
                    single=[{'day':d,'key':e['key']} for d,s in o['sessions'].items() for e in s['exercises'] if e['working_sets']==1]
                    if single:item['concerns'].append({'class':'context_dependent_opportunity','kind':'single_working_set_choices','detail':single,'note':'Presence objective can reward a small exposure; useful dose is unestablished. No universal minimum adopted.'})
                    item['lumbar_higher_sets']=sum(e['working_sets'] for s in o['sessions'].values() for e in s['exercises'] if e['lumbar_demand']=='higher')
                    item['deadlift_sets']=sum(e['working_sets'] for s in o['sessions'].values() for e in s['exercises'] if e['key']=='deadlift')
                    if config in ('D','E') and r.get('set_cap') is not None:assert count(c['block'])<=r['set_cap']
                    text=render(c,case['id']+' '+config+' complete OFFLINE proposal',p['authoritative_facts']['availability'],'Engineering experiment; independently checked, unaccepted; no qualified/physiological validation')
                    (programme/(case['id']+'-'+config+'.md')).write_text(text,encoding='utf-8',newline='\n')
                else:(programme/(case['id']+'-'+config+'.md')).write_text('# '+case['id']+' '+config+' — '+r['status']+'\n\nNo independently valid prescription in this outcome. See exact retained run/attempts/failure; no fabricated programme.\n',encoding='utf-8')
                save(dest/(case['id']+'-'+config+'-observations.json'),item);allrows.append(item);metrics[config]=item
            changes=[]
            for a,b in (('A','B'),('B','C'),('C','D'),('D','E'),('A','E')):
                ca=records[a].get('result',{}).get('construction',{});cb=records[b].get('result',{}).get('construction',{})
                diff={'before':a,'after':b,'model':model_diff(ca.get('named_model'),cb.get('named_model')),
                    'candidate_added':sorted(set(metrics[b].get('candidate_keys') or [])-set(metrics[a].get('candidate_keys') or [])),
                    'candidate_removed':sorted(set(metrics[a].get('candidate_keys') or [])-set(metrics[b].get('candidate_keys') or []))}
                if ca.get('block') and cb.get('block'):
                    ma=metrics[a]['observations']['metrics'];mb=metrics[b]['observations']['metrics']
                    diff.update(working_sets_before=ma['working_sets'],working_sets_after=mb['working_sets'],group_workload_before=ma['groups'],group_workload_after=mb['groups'],
                        direct_regions_before=metrics[a]['coverage']['regions'],direct_regions_after=metrics[b]['coverage']['regions'],
                        minutes_before=ma['minutes'],minutes_after=mb['minutes'],deadlift_sets_before=metrics[a]['deadlift_sets'],deadlift_sets_after=metrics[b]['deadlift_sets'],
                        changed_workouts=ca['block']['weeks'][0]['workouts']!=cb['block']['weeks'][0]['workouts'])
                    if diff['deadlift_sets_after']>diff['deadlift_sets_before']:diff['fatigue_review']='More conventional-deadlift sets; independent pass does not establish preferable fatigue/stimulus trade-off.'
                    if a=='A' and b=='E' or b=='D':assert ma['working_sets']>=mb['working_sets'] or a!='A' # exact matched cap checked separately
                changes.append(diff)
            comparisons.append({'id':case['id'],'changes':changes})
            # Deterministic neutral position mapping; exact blocks retained, not perfect blinding.
            pair_id='P'+str(len(comparisons)).zfill(2);order=['A','E'] if int(sha(case['id'].encode())[:2],16)%2 else ['E','A'];mapping[pair_id]={'case':case['id'],'variants':dict(zip(('X','Y'),order))}
            folder=neutral/pair_id;folder.mkdir()
            save(folder/'athlete.json',{'synthetic':True,'input':case['input'],'schedule':case['schedule'],'professional_assessment':None})
            for label,cfg in zip(('X','Y'),order):
                c=records[cfg].get('result',{}).get('construction',{})
                save(folder/(label+'.json'),{'status':records[cfg]['status'],'prescription':c.get('block'),'raw_proposal':c.get('raw'),'roadmap':c.get('roadmap'),'calibration':c.get('calibration'),'independent_valid':c.get('independent_valid'),'accepted':False})
                (folder/(label+'.md')).write_bytes((programme/(case['id']+'-'+cfg+'.md')).read_bytes().replace((case['id']+' '+cfg+' complete OFFLINE proposal').encode(),('Neutral variant '+label).encode()))
            save(folder/'qualified-review-blank.json',{'reviewer':None,'credentials':None,'findings':[],'preferred_variant':None,'uncertainty':None,'alternative_recommendations':[],'acceptance':None,'professional_assessment_complete':False})
    repeats=[];repeat_programmes=0
    for f in sorted((OUT/'repeats').glob('*.json')):
        r=read(f);first=read(OUT/'runs'/f.name);a=first.get('result',{}).get('construction',{});b=r.get('result',{}).get('construction',{})
        if b.get('block'):
            repeat_programmes+=1
            times=r['compiled']['compiled']['authoritative_facts']['availability']
            (programme/(r['id']+'-'+r['configuration']+'-repeat.md')).write_text(render(b,r['id']+' '+r['configuration']+' complete CONTROLLED repeat',times,'Separate predeclared repeated construction; no replacement of first outcome or qualified approval'),encoding='utf-8',newline='\n')
        repeats.append({'id':r['id'],'configuration':r['configuration'],'first_status':first['status'],'repeat_status':r['status'],
            'first_wall_seconds':first['wall_seconds'],'repeat_wall_seconds':r['wall_seconds'],
            'model':model_diff(a.get('named_model'),b.get('named_model')),'same_raw_programme':a.get('programme_sha256')==b.get('programme_sha256') if a.get('raw') and b.get('raw') else None,
            'first_gap':a.get('attempts',[{}])[-1].get('gap'),'repeat_gap':b.get('attempts',[{}])[-1].get('gap')})
    save(dest/'comparisons.json',comparisons);save(dest/'repeat-comparisons.json',repeats);save(dest/'neutral-mapping-SEPARATE.json',mapping)
    summary={'counts_by_configuration':{cfg:dict(Counter(r['status'] for r in allrows if r['configuration']==cfg)) for cfg in 'ABCDE'},
        'first_contexts':len(spec['cases']),'first_outcomes':len(allrows),'repeats':len(repeats),'paid_calls':0,'accepted':0,'professional_assessments':0,'gate':'CLOSED',
        'sum_worker_wall_seconds':sum(r['wall_seconds'] for r in allrows),'full_programmes':sum('observations' in r for r in allrows),
        'repeat_full_programmes':repeat_programmes,'all_full_programmes':sum('observations' in r for r in allrows)+repeat_programmes}
    save(dest/'summary.json',summary);verify();print(json.dumps(summary,indent=2))

if __name__=='__main__':run()
