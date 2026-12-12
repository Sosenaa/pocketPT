"""Freeze original four-profile cohort and ALL matching valid before references."""
from .evidence import ROOT,OUT,B,K,read,save,sha,verify
from experiments.stage6d.contracts import fingerprint
from experiments.stage6e2.schedule import plan,compile_for_plan
from experiments.stage6c2.engine import assess as legacy_assess
from experiments.stage6c import optimizer as base
KEYS=('LOW_BALANCED-r1','LOW_LOWER-r1','LOW_REGIONAL-r1','LOW_BEGINNER-r1')
def run():
    verify();old=read(B/'manifest.json')['cases'];krt=read(K/'manifest.json')['cases'];rows=[];allrefs=[]
    for label,key in zip(('BALANCED','LOWER','REGIONAL','BEGINNER'),KEYS):
        source=next(r for r in old if r['id']==key);p=plan(source['input'],source['schedule']);ctx=p['domain'].context;refs=[]
        def check(c,origin):
            if not c or not c.get('raw'):return
            judged=legacy_assess(c['raw'],ctx,c['strategy'],base.candidates(ctx),c['purposes'],c['roadmap'])
            valid=judged['status']=='awaiting_qualitative_review' and judged.get('block')==c.get('block')
            n=sum(t['repeat'] for s in c['raw']['workouts'].values() for e in s['exercises'] for t in e['sets'] if t['set_type']=='working')
            refs.append({'source':origin,'valid_independent_before':valid,'sets':n,'status':judged['status'],
                'failure':judged.get('failure'),'raw_sha256':fingerprint(c['raw']),'catalogue_version':'hypertrophy-candidates-2026-12-09.1'})
        for record in old:
            if fingerprint(record['input'])!=fingerprint(source['input']) or record['schedule']!=source['schedule']:continue
            check(record.get('retained'),'stage7b/manifest/'+record['id']+'/retained')
            for cfg in 'ABCDE':
                path=B/'runs'/(record['id']+'-'+cfg+'.json')
                if path.exists():check(read(path).get('result',{}).get('construction'),'stage7b/runs/'+path.name)
        for record in krt:
            if fingerprint(record['input'])!=fingerprint(source['input']) or record['schedule']!=source['schedule']:continue
            for cfg in 'KRT':
                path=K/'runs'/(record['id']+'-'+cfg+'.json')
                if path.exists():check(read(path).get('result',{}).get('construction'),'stage7b1/runs/'+path.name)
        valid=[r['sets'] for r in refs if r['valid_independent_before']]
        reference={'cap':min(valid) if valid else None,'verified_before':bool(valid),'valid_sources':len(valid),
            'sources_sha256':fingerprint(refs),'meaning':'Minimum over ALL independently valid same-input/same-day-contract before references in the declared retained7B/7B.1 corpus; comparative restriction, not physiological requirement.'}
        # Use exact retained strategy as A's decision, not as B's prompt label.
        retained=read(K/'runs'/(key+'-K.json'));compiled=retained['compiled']
        assert compiled==compile_for_plan(p,compiled['compiled']['original_response'])
        rows.append({'id':label,'input':source['input'],'schedule':source['schedule'],'source':source['source'],'input_sha256':fingerprint(source['input']),
            'compiled_A':compiled,'reference':reference,'synthetic':True})
        allrefs.append({'profile':label,'references':refs,'selected_cap':reference['cap']})
    save(OUT/'cohort.json',{'version':'stage7c1-cohort-1','profiles':rows,'catalogue':'hypertrophy-catalogue-stage7b2.1','domain':'matched',
        'architectures':['A','B','C'],'reasoning_scopes':['low','medium'],'initial_live_requests_maximum':8,'paid_approval_granted':False,
        'expanded_domain':'proposal only; qualified numerical policy review unresolved','gate':'CLOSED'})
    save(OUT/'reference-audit.json',allrefs)
    print('Frozen four original6E profiles and independently validated same-input before-reference minima.')
if __name__=='__main__':run()
