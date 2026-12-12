"""Focused authored judgements over retained programmes; no new candidate cohort."""
from .evidence import OUT,read,save
from .study import authority,blank,concern,rec
from .adapter import rebuild,reference
from .contract import validate
from .revision import compile_recommendations,revise,model

def prepare():
    save(OUT/'variants-manifest.json',{'variants':[
        {'id':'fragmentation','source':'P01','decision':'no_clear_preference'},
        {'id':'overlap','source':'P01','decision':'revision_required'},
        {'id':'preference','source':'A01','decision':'prefer_candidate'},
        {'id':'purpose','source':'A03','decision':'revision_required'},
        {'id':'family','source':'A03','decision':'revision_required'},
        {'id':'explanation','source':'A03','decision':'revision_required'},
        {'id':'unrepresentable','source':'P04','decision':'revision_required'}],
        'new_constructions':0,'ground_truth':'None; authored contract/effect probes only.',
        'manifest_description_correction':{'P03':'Regional side-delt specialisation, not the initial manifest question text lower-body specialisation. P02 contains the actual Legs profile. Athlete inputs and programme evidence unchanged.'}})

def run():
    rows={r['id']:r for r in read(OUT/'manifest.json')['cases']}
    for spec in read(OUT/'variants-manifest.json')['variants']:
        row=rows[spec['source']];a=authority(row);b=rebuild(a);labels=list(b['candidates']);label='A' if 'A' in labels else labels[0]
        v=blank(b,spec['decision'],'L' if spec['id']=='preference' else '')
        if spec['id']=='fragmentation':
            found=next((lab,day,i,e) for lab,c in b['candidates'].items() for day,s in c['raw_prescription']['workouts'].items() for i,e in enumerate(s['exercises']) if sum(t['repeat'] for t in e['sets'] if t['set_type']=='working')==1)
            label,day,index,e=found
            concern(b,v,label,'exercise_dosage',classification='context_dependent_opportunity',day=day,key=e['exercise_key'],pointer='/raw_prescription/workouts/'+day+'/exercises/'+str(index)+'/sets')
        elif spec['id']=='overlap':
            found=None
            for lab,c in b['candidates'].items():
                metadata={e['key']:e for e in c['eligible_metadata']}
                for day,keys in c['day_exercises'].items():
                    patterns=[metadata[k]['pattern'] for k in keys]
                    repeated=next((p for p in patterns if patterns.count(p)>1),None)
                    if repeated:found=(lab,day,next(k for k in keys if metadata[k]['pattern']==repeated));break
                if found:break
            label,day,key=found;ident=concern(b,v,label,'redundancy',day=day,key=key)
            p=__import__('experiments.stage6e2.schedule',fromlist=['plan']).plan(row['records'][label]['input'],row['records'][label]['compiled']['schedule'])
            option=next(k for k,x in p['domain'].exercise_options.items() if x['exercise_key']==key)
            v['recommendations']=[rec(label,ident,'reconsider_overlap',option_id=option,rank=-3)]
        elif spec['id']=='preference':
            label='A';day=next(d for d,keys in b['candidates'][label]['day_exercises'].items() if 'deadlift' in keys)
            concern(b,v,label,'local_systemic_demand',day=day,key='deadlift')
        else:
            ident=concern(b,v,label,'regional_coverage',pointer='/regional_ledger/0/muscles/rear_delts')
            if spec['id']=='purpose':
                from experiments.stage6e2.schedule import plan
                p=plan(row['records'][label]['input'],row['records'][label]['compiled']['schedule']);day=p['committed_days'][0]
                current=row['records'][label]['compiled']['compiled']['original_response']['sessions'][day]['purpose']
                purpose=next(x for x in p['domain'].purposes[day] if x!=current)
                v['recommendations']=[rec(label,ident,'reconsider_purpose',day=day,purpose=purpose)]
            else:
                kind={'family':'prefer_family','explanation':'explain_tradeoff','unrepresentable':'review_regional_coverage'}[spec['id']]
                v['recommendations']=[rec(label,ident,kind,**({'family':'reverse_fly'} if kind=='prefer_family' else {}))]
        result={'id':spec['id'],'source':spec['source'],'authored_response':v,'validation':validate(a,v),'construction_attempts':0,'professional_assessment':None,'paid_calls':0,'accepted':False}
        if v['recommendations']:
            p,compiled,effects=compile_recommendations(a,result['validation'],label);result['effects']=effects
            cap=min(c['working_sets'] for c in b['candidates'].values() if c['eligible_for_favour']);version=row['versions'][label]
            result.update(before_model=model(p,row['records'][label]['compiled'],version,cap)['sha256'],after_model=model(p,compiled,version,cap)['sha256'],compiled=compiled)
            if spec['id'] in ('explanation','unrepresentable'):
                result['no_construction_probe']=revise(a,v,label,constructor=lambda *x,**kw:(_ for _ in ()).throw(AssertionError('Variant may not construct.')))
        target=OUT/'variants'/(spec['id']+'.json')
        if target.exists():
            from experiments.stage6d.contracts import fingerprint
            assert fingerprint(read(target)['authored_response'])==fingerprint(v)
            print('Reused retained authored variant',spec['id'],'no construction.',flush=True)
        else:save(target,result);print('Authored variant',spec['id'],'validated; no construction.',flush=True)
if __name__=='__main__':
    import sys
    prepare() if sys.argv[1]=='prepare' else run()
