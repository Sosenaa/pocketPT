"""Synthetic input/strategy definitions. No real-user or provider access."""
from copy import deepcopy
import json
from pathlib import Path
import tarfile
from experiments.stage6c.evaluate import scenarios
from experiments.stage6c1.evaluate import inputs as old_inputs


def historical(case):
    root=Path(__file__).resolve().parents[2];name='stage6c1-final-holdouts/'+case+'/result.json';p=root/'.training-evaluation'/name
    if p.exists():return json.loads(p.read_text(encoding='utf-8'))
    with tarfile.open(root/'docs/fixtures/stage6c1/complete-evaluation-evidence.tar.gz') as t:return json.load(t.extractfile(name))


def measured(source):
    from exercise_catalogue import BY_KEY
    c=deepcopy(source);c['checkins']=[{'week_end':'2026-12-07','recovery':'good','technique':'confident','energy':'normal','difficulty':'manageable'}]
    c['recent_results']=[{'exercise_id':9001,'date':'2026-12-06','name':BY_KEY['barbell_bench']['name'],'is_complete':True,
        'prescription':{'kind':'resistance','exercise_key':'barbell_bench','optional':False,'targets':[{'repeat':3,'reps_min':6,'reps_max':10,'set_type':'working'}]},
        'sets':[{'weight':35,'reps':8,'rpe':8,'completed':True} for _ in range(3)]}]
    return c


def rows(suite):
    if suite=='frozen':return scenarios()
    if suite=='regression':return deepcopy(old_inputs('holdout'))
    if suite=='holdout':return json.loads(Path(__file__).with_name('holdouts.json').read_text(encoding='utf-8'))
    base={r['case']:r['input'] for r in scenarios()};old={r['case']:r['input'] for r in old_inputs('holdout')};result=[]
    if suite=='hybrid':
        profiles=[('BALANCED',base['H02'],'balanced'),('LOWER',base['H06'],'lower_emphasis'),('REGIONAL',old['HO_POSTERIOR_3DAY'],'regional_emphasis'),
            ('SHORT',base['H08'],'time_constrained'),('CALIBRATION',base['H01'],'calibration'),('ESTABLISHED',measured(base['H02']),'established_tolerance')]
        for name,ctx,intent in profiles:
            days=ctx['profile']['available_days']
            for variant in ('joint','authored'):
                strategy={'version':2,'objective':'hypertrophy','weekly_intent':intent}
                if variant=='authored':
                    choices=([['lower'],['upper']] if intent=='lower_emphasis' else [['regional'],['full']] if intent=='regional_emphasis' else [['restricted']] if intent=='time_constrained' else [['full']] if len(days)<=3 else [['upper'],['lower']])
                    strategy['session_purposes']={d:choices[i%len(choices)] for i,d in enumerate(days)}
                result.append({'case':name+'_'+variant.upper(),'operation':'propose','input':deepcopy(ctx),'strategy':strategy,'manually_authored_synthetic':True})
        c=measured(base['H02']);c['session_time_limits']={'Monday':20}
        from coaching.resistance.observations import exposures
        ref=exposures(c)[-1].reference
        result.append({'case':'EXACT_SINGLE_CALIBRATION','operation':'propose','input':c,'strategy':{'version':2,'objective':'hypertrophy',
            'single_sessions':{'Monday':{'exercise_key':'barbell_bench','purpose':'exact_variant_calibration','evidence_ref':ref}},'session_purposes':{'Monday':['calibration']}}})
        for kind in ('outdated','incomplete','related'):
            c=measured(base['H02'])
            if kind=='outdated':c['recent_results'][0]['date']='2026-11-10'
            if kind=='incomplete':c['recent_results'][0]['sets'][0]['completed']=False
            if kind=='related':c['recent_results'][0]['prescription']['exercise_key']='dumbbell_bench'
            result.append({'case':'LOAD_'+kind.upper(),'operation':'propose','input':c})
        return result
    if suite=='invalid':
        for name,change in [('NUMERIC',{'sets':12}),('CEILING',{'budget':{'max_sets':100}}),('RECOVERY',{'recovery':'ignore'}),('SINGLE',{'single_sessions':{'Monday':'This is a long unverified explanation which must not waive quality.'}}),('PHASE',{'phase_objective':'automatic_deload'}),('UNSUPPORTED_MINIMUM',{'minimum_dose':True})]:
            result.append({'case':name,'operation':'propose','input':deepcopy(base['H02']),'strategy':{'version':2,'objective':'hypertrophy',**change}})
        return result
    raise ValueError('Explicit evaluation suite required.')
