"""Reconstruct actual old models/incumbents; no optimisation or transport."""
from copy import deepcopy
from collections import defaultdict
from contextlib import ExitStack
from unittest.mock import patch
import sys,os,subprocess,math,json
from .evidence import ROOT,OUT,OLD,read,save,verify,sha
from experiments.stage7b import engine as old
from experiments.stage7b.coverage import intent,add_preferences
from experiments.stage7b.catalogue import pool
from experiments.stage6c import optimizer as base
from experiments.stage6c2 import engine as c2
from experiments.stage6c2.strategy import validate
from experiments.stage6c1.suitability import reduce_candidates
from resistance_policy import GROUPS

def model(record,cfg):
    inp=record['input'];module=base.default_registry().resolve('hypertrophy');ctx=module.constraints(base.Request('hypertrophy',deepcopy(inp)))
    if '_experimental_availability' in inp:ctx['_experimental_availability']=deepcopy(inp['_experimental_availability'])
    strategy=validate(record['compiled']['compiled']['raw_strategy_v2'],ctx,base.candidates(ctx));contract=intent(inp,ctx)
    if cfg=='A':entries,reduction=reduce_candidates(base.candidates(ctx),ctx,strategy['focus'])
    else:entries,reduction=pool(ctx,strategy['focus'],cfg in ('C','D','E'))
    ordering=cfg=='E' and contract['coverage_preference_active']
    m,choices,obj,info=c2.build(ctx,entries,strategy,preparation='conservative' if ordering else 'sequenced')
    if ordering:old.ordered_preparation(m,choices,ctx,entries,contract);obj += [0]*(len(m.names)-len(obj))
    if cfg in ('D','E'):
        effect=add_preferences(m,choices,obj,entries,contract,record['set_cap'])
        if not effect['active'] and record['set_cap'] is not None:m.add({s:1 for s,z,o,w in choices.values()},hi=record['set_cap'])
    return m,choices,obj,ctx,entries

def run():
    verify();rows=[]
    def forbidden(*a,**k):raise AssertionError('Objective audit forbids solve,SDK,DB,network')
    with ExitStack() as g:
        for n in ('openai.OpenAI.__init__','socket.socket.connect','socket.getaddrinfo','sqlite3.connect','experiments.stage6c.optimizer.Model.solve'):g.enter_context(patch(n,side_effect=forbidden))
        for key in ('LOW_BALANCED-r1','LOW_LOWER-r1','LOW_REGIONAL-r1','Q06'):
            for cfg in 'ABCDE':
                r=read(OLD/'runs'/(key+'-'+cfg+'.json'));c=r['result']['construction'];m,ch,obj,ctx,entries=model(r,cfg);a=c['attempts'][-1]
                named={tuple(n):v for n,v in zip(a['variable_names'],a['values'])};values=[named[tuple(n)] for n in m.names]
                assert m.exact_incumbent(__import__('types').SimpleNamespace(x=values)) is not None,(key,cfg)
                identity=old.named_model(m,obj);assert identity['sha256']==c['named_model']['sha256'],(key,cfg,'exact old named model changed')
                contribution=defaultdict(float)
                for i,n in enumerate(m.names):contribution[n[0]]+=obj[i]*values[i]
                costs=[{'name':n,'coefficient':obj[i],'value':values[i],'contribution':obj[i]*values[i]} for i,n in enumerate(m.names) if n[0] in ('sets','selected','single','stage7b_coverage_missing')]
                counter=[]
                for (day,k,o),(s,z,opt,w) in ch.items():
                    if not values[z] or values[s]!=1:continue
                    v=list(values);v[s]+=1
                    for i,n in enumerate(m.names):
                        if n==('single',day,k,o):v[i]=0
                        elif n[0]=='exercise_dose_peak':v[i]=max(v[x] for x,y,p,q in ch.values())
                        elif n[0]=='deviation':
                            achieved=sum(v[x]*int(base.credits(q)[n[1]]*10) for (d,q,t),(x,y,p,w) in ch.items())
                            v[i]=int(abs(achieved-ctx['workload_budget']['groups'][n[1]]['target_sets']*10))
                        elif n[0]=='peak':v[i]=max(sum(v[x]*int(base.credits(q)[n[1]]*10) for (d,q,t),(x,y,p,w) in ch.items() if d==dd) for dd in ctx['profile']['available_days'])
                    violated=[]
                    for index,(coeff,(lo,hi)) in enumerate(zip(m.rows,m.bounds)):
                        actual=sum(value*v[i] for i,value in coeff.items())
                        if not lo<=actual<=hi:violated.append({'row_index':index,'actual':actual,'lower':lo if math.isfinite(lo) else str(lo),'upper':hi if math.isfinite(hi) else str(hi),
                            'named_terms':[[m.names[i],value] for i,value in coeff.items()]})
                    counter.append({'day':day,'key':k,'move':'One additional working set; other selections fixed, single/deviation/peak auxiliaries recomputed.',
                        'objective_delta':sum(obj[i]*(v[i]-values[i]) for i in range(len(v))),
                        'coverage_bonus_change':0,'violated_rows':violated,
                        'interpretation':'Local feasible-move diagnostic only. Does not prove no better redistribution or establish a useful-dose minimum.'})
                rows.append({'case':key,'configuration':cfg,'model_sha256':identity['sha256'],'exact_incumbent_rechecked':True,'candidate_count':len(entries),
                    'objective_total':sum(obj[i]*values[i] for i in range(len(values))),'objective_by_variable_kind':dict(contribution),
                    'actual_coefficients':costs,'one_more_set_counterfactuals':counter,
                    'group_credit_vectors':{k:base.credits(k) for k in ('deadlift','dumbbell_rdl','barbell_rdl','lying_leg_curl','leg_press')},
                    'whole_programme_quality_inferred':False})
    save(OUT/'objective-interaction-audit.json',{'rows':rows,'new_solves':0,'paid_calls':0,'scope':'20 exact reconstructed Stage7B models, actual coefficients/values and local counterfactuals; not causal physiology or proved weighted optima.'})
    verify();print('20 historical models exactly matched and incumbents rechecked; no solve. Objective terms and local set-move violations retained.')

if __name__=='__main__':
    if os.environ.get('PYTHONHASHSEED')!='0':raise SystemExit(subprocess.call([sys.executable,'-B','-m','experiments.stage7b1.audit'],cwd=ROOT,env={**os.environ,'PYTHONHASHSEED':'0','PYTHONDONTWRITEBYTECODE':'1'}))
    run()
