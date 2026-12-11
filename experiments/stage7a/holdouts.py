"""Predeclared new synthetic review cases; frozen engine, authored strategies only."""
from copy import deepcopy
from contextlib import ExitStack
from unittest.mock import patch
from pathlib import Path
import argparse,json,sys,time
from .baseline import ROOT,OUT,save,read,sha,verify
sys.path[:0]=[str(ROOT),str(ROOT/'backend')]

def cases():
    from experiments.stage6e1.fixtures import contexts
    bases=contexts();result=[]
    def add(identifier,category,focus='',*,base='BALANCED',days=None,minutes=None,experience=None,equipment=None,recovery=False,notes='',expectation='Context-dependent review; no exact-workout oracle.'):
        c=deepcopy(bases[base]);c['effective_from']='2026-12-11'
        c['profile']['specific_focus']=focus
        if days is not None:c['profile']['available_days']=days
        if minutes is not None:c['profile']['session_minutes']=minutes
        if experience is not None:c['profile']['experience']=experience
        c['profile']['weekly_minutes']=len(c['profile']['available_days'])*c['profile']['session_minutes']
        if equipment is not None:c['body_details']['trainingEnvironment']='home';c['profile']['equipment']=equipment
        if recovery:c['checkins']=[{'week_end':'2026-12-10','energy':'low','recovery':'poor','technique':'confident'}]
        result.append({'id':identifier,'category':category,'input':c,'synthetic':True,'predeclared_expectation':expectation,
            'review_question':notes,'strategy_method':'Existing V3 authored neutral upper-first; lower-first for leg priority; full-body if <=3 days. No AI recommendations simulated.'})
    add('Q01','balanced_intermediate_bodybuilding',notes='Does balanced broad coverage conceal lateral/posterior/arm choices?')
    add('Q02','chest_priority','Chest',notes='Prioritise chest while preserving practical complementary work; two press variants are not automatically redundant.')
    add('Q03','back_priority','Back',notes='Distinguish lat and upper-back coverage and repeated similar row variants.')
    add('Q04','lower_body_priority','Legs',notes='Inspect hinge-before-knee order, knee flexion and repeated sessions; no ban on repetition.')
    add('Q05','side_delt_priority','Side delts',notes='Inspect requested regional direct coverage; no automatic numeric isolation quota.')
    add('Q06','rear_delt_priority','Rear delts',notes='Test whether represented reverse-fly candidates preserve requested posterior coverage.')
    add('Q07','arm_priority','Arms',notes='Direct elbow work versus compound credits; inspect close-grip push-up role.')
    add('Q08','beginner_full_body',base='BEGINNER',notes='Repeatable skills, unknown loads and effort calibration; do not import intermediate accessory expectations.')
    add('Q09','limited_time',days=['Tuesday','Friday'],minutes=25,notes='Coverage versus genuine hard time; explicitly preserve conflicts/search limits.',expectation='May conflict with strict full-week targets. No time waiver or silent target reduction.')
    add('Q10','restricted_equipment',days=['Monday','Wednesday','Friday'],minutes=45,equipment='dumbbells only',notes='No assumed bench, cable or pull-up bar; anatomical coverage versus available domain.')
    add('Q11','established_preferences',notes='Recorded client choices are facts; distinguish them from optional authored coaching ranks.')
    result[-1]['input']['exercise_preferences']={'prefer':['dumbbell_bench','cable_row'],'avoid':['deadlift']}
    add('Q12','recovery_limitations',days=['Monday','Wednesday','Friday'],minutes=40,recovery=True,notes='No automatic volume inflation to fix missing accessories during poor recovery; repeated manageable exposure may be appropriate.')
    add('Q13','experienced_bodybuilding',experience='advanced',notes='Experience label alone is not demonstrated tolerance. Review proportionate regional intent without automatic volume escalation.')
    add('Q14','regional_time_conflict','Side delts',experience='advanced',days=['Tuesday','Friday'],minutes=25,notes='Requested regional emphasis competes with broad strict volume and hard time.',expectation='Preserve any finite-model conflict or search exhaustion; do not invent a universal feasibility claim.')
    add('Q15','regional_equipment_conflict','Rear delts',days=['Monday','Wednesday','Friday'],minutes=35,equipment='bodyweight only',notes='No represented direct posterior-delt/pulling option; request facilities/clarification rather than inventing exercise.',expectation='Clarification/domain conflict is appropriate; not proof that bodyweight hypertrophy is physiologically impossible.')
    add('Q16','incomplete_actuals_existing_prescription',notes='A complete historical prescription is not complete actual results. Preserve hold without solve/AI.',expectation='Existing prescription maintained; no progression, substitution or regeneration from missing logs alone.')
    prior=read(ROOT/'docs/fixtures/stage6e5-low-live-2026-12-11/BALANCED-r1-result.json')['construction']['block']
    result[-1]['input']['previous_programme']=deepcopy(prior)
    return result

def prepare():
    verify();rows=cases()
    save(OUT/'holdout-inputs.json',{'version':1,'predeclared_before_first_run':True,'historical_profiles_edited':False,
        'seconds_limit':12,'node_limit':1000,'preparation':'sequenced','option_domain':'standard','paid_calls':0,
        'purpose':'Evaluate frozen-policy outputs against proposed review questions; no new coaching policy or efficacy trial.','cases':rows})
    print('Predeclared16synthetic holdouts; no output inspected or solve/call performed.')
def run():
    verify();spec=read(OUT/'holdout-inputs.json');dest=OUT/'holdout-runs';dest.mkdir(exist_ok=False)
    def forbidden(*a,**k):raise AssertionError('Offline holdouts forbid actual SDK/network/DB access')
    from experiments.stage6e2.schedule import plan,compile_for_plan,construct_for_plan,frozen_contract
    from experiments.stage6e1.fixtures import authored
    with ExitStack() as guards:
        for target in ('openai.OpenAI.__init__','socket.socket.connect','socket.socket.connect_ex','sqlite3.connect'):guards.enter_context(patch(target,side_effect=forbidden))
        guards.enter_context(patch('dotenv.load_dotenv',return_value=False))
        for row in spec['cases']:
            started=time.perf_counter();c=deepcopy(row['input']);record={'id':row['id'],'synthetic':True,'input':c,'paid_calls':0,'mode':'OFFLINE authored strategy; frozen C2 baseline only','accepted':False,'ready_for_acceptance':False,'publication':None,'qualified_assessment':None}
            try:
                p=plan(c,frozen_contract(c));wire=authored(p['domain'],'lower_first' if row['category']=='lower_body_priority' else 'upper_first')
                compiled=compile_for_plan(p,wire);record.update(authored_strategy=wire,compiled=compiled)
                result=construct_for_plan(p,compiled);record.update(status=result['status'],result=result)
            except Exception as e:
                record.update(status=getattr(e,'code','review_tool_error'),failure={'type':type(e).__name__,'message':str(e)})
            record['wall_seconds']=time.perf_counter()-started;save(dest/(row['id']+'.json'),record)
            print(row['id'],record['status'],flush=True)
    save(OUT/'holdout-run-summary.json',{'input_sha256':sha((OUT/'holdout-inputs.json').read_bytes()),'rows':[{'id':p.stem,'status':read(p)['status'],'wall_seconds':read(p)['wall_seconds']} for p in sorted(dest.glob('*.json'))],
        'paid_calls':0,'policy_changes':False,'physiological_effectiveness_established':False,'gate':'CLOSED'})
    verify()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['prepare','run']);a=p.parse_args()
    prepare() if a.action=='prepare' else run()
