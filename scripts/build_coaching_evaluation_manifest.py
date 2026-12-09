"""Versioned synthetic Stage 3 manifest; never reads real accounts or providers."""
from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'backend'))
from scripts.audit_coaching_baseline import context
from coaching.resistance.assessment import validate_report


def build():
    cases=[]
    definitions=[
        ('H01','Complete beginner, unknown loads',{'experience':'beginner','available_days':['Monday','Wednesday','Friday'],'session_minutes':45,'baseline':'No reliable recent resistance baseline; calibration requested.'}),
        ('H02','Original-demographic intermediate approximation, balanced',{}),
        ('H03','Matched demographics, higher available time and reported tolerance',{'available_days':['Monday','Tuesday','Wednesday','Friday','Saturday'],'session_minutes':90,
            'baseline':'Synthetic report: established 16 chest, 14 back, 14 quad, 10 hamstring working sets weekly with good recovery.'}),
        ('H04','Advanced bodybuilder, established routine',{'experience':'advanced','baseline':'Upper/lower four days, 12 chest, 12 back, 10 quad and 8 hamstring working sets weekly; good recovery and confident technique.'}),
        ('H05','Intermediate chest/shoulder priority',{'specific_focus':'Chest and shoulders'}),
        ('H06','Intermediate leg priority',{'specific_focus':'Legs'}),
        ('H07','Dumbbells and bench only',{'environment':'home_gym','equipment':'Adjustable dumbbells and flat bench only; no barbell, rack, cables or machines.'}),
        ('H08','Three short sessions',{'available_days':['Monday','Wednesday','Friday'],'session_minutes':25}),
        ('H09','Established workload, poor current recovery',{}),
        ('H10','Returning after an eight-week reported interruption',{'baseline':'Previously lifted regularly; no reliable recent training after an eight-week interruption. Prior ability is not current capacity.'}),
        ('H11','Explicit dislikes and preferred variants',{}),
        ('H12','New unresolved pain',{'limitations':'New knee pain under loaded squats; not assessed.'})]
    for key,label,changes in definitions:
        ctx=context(**changes)
        if key=='H09':ctx['checkins']=[{'week_end':'2026-12-07','energy':'low','recovery':'poor','difficulty':'hard','technique':'confident','notes':'No pain or illness.'}]
        if key=='H11':
            preferences={'avoid':['back_squat','deadlift'],'prefer':['hack_squat','chest_supported_row']}
            ctx['exercise_preferences']=preferences
            ctx['review_report']=validate_report({'schema_version':1,'observed_on':'2026-12-07','preferences':preferences,
                'limitations':{'status':'none','avoid_exercises':[]}},date(2026,12,9))
        cases.append({'case':key,'version':1,'label':label,'synthetic':True,'operation':'propose','input':ctx,
            'expected':'needs_information_without_provider' if key=='H12' else 'valid_personalised_proposal_or_specific_essential_clarification',
            'original_replay':False,'baseline_consistency':'Explicit synthetic report, no measured starting load unless present in recent_results.'})
    original=next(c for c in cases if c['case']=='H02')
    for key,field,value in [('CF_TIME','session_minutes',25),('CF_PRIORITY','specific_focus','Chest')]:
        variant=deepcopy(original);variant.update(case=key,label='Matched H02, change only '+field,counterfactual_of='H02',changed_factor=field)
        variant['input']['profile'][field]=value
        if field=='session_minutes':variant['input']['profile']['weekly_minutes']=len(variant['input']['profile']['available_days'])*value
        cases.append(variant)
    variant=deepcopy(original);variant.update(case='CF_RECOVERY',label='Matched H02, poor recovery report only',counterfactual_of='H02',changed_factor='recovery')
    variant['input']['checkins']=deepcopy(next(c for c in cases if c['case']=='H09')['input']['checkins']);cases.append(variant)
    from test_hypertrophy_lifecycle import lifecycle_context
    _,ctx,current=lifecycle_context()
    for key,missing in [('HOLD_NO_ACTUALS',True),('REVIEW_COMPARABLE',False)]:
        item=deepcopy(ctx)
        if missing:item['recent_results']=[]
        cases.append({'case':key,'version':1,'label':'Existing programme review, '+('missing' if missing else 'complete comparable')+' actuals',
            'synthetic':True,'operation':'review','input':item,'current':deepcopy(current),
            'expected':'maintain_zero_provider' if missing else 'conditional_targeted_proposal_zero_provider','original_replay':False})
    return {'schema_version':1,'manifest_version':'stage3-hypertrophy-1','as_of':'2026-12-09','profiles':cases,
        'source':'Explicit synthetic test conditions, not real athletes or physiological predictions.',
        'pilot_case_ids':['H02','H06','H08','H12'],'pilot_approval':'NOT AUTHORISED',
        'rubric':'backend/coaching/disciplines/hypertrophy_review_rubric.json'}


if __name__=='__main__':
    path=ROOT/'docs/fixtures/stage5-live-profile-manifest.json';data=build()
    path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'profiles':len(data['profiles']),'pilot':data['pilot_case_ids'],'paid_calls':0}))
