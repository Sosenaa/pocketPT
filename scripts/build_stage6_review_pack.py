"""Neutral review packet from retained synthetic evaluation artifacts.

Does not grade programmes, invent credentials, contact reviewers or call AI.
Full original outcomes stay retained; mapping is separate from reviewer files.
"""
import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import random

ROOT=Path(__file__).resolve().parents[1]
DIMENSIONS=('goal_specificity','selection_and_patterns','individualised_dose','regional_coverage','working_sets',
    'reps_rest_effort','fatigue_distribution','recovery','progression','roadmap','adaptation','duration','explanations')


def build(details,estimate,output):
    details=details.resolve();estimate=estimate.resolve();output=output.resolve()
    if output.exists() and any(output.iterdir()):raise FileExistsError('Use a new packet directory; existing reviews and mappings are immutable.')
    manifest=json.loads((ROOT/'docs/fixtures/stage5-live-profile-manifest.json').read_text())
    profiles={p['case']:p for p in manifest['profiles']}
    report=json.loads(estimate.read_text());runs=list(report.get('cases',report.get('outcomes',[])));random.Random(6).shuffle(runs)
    output.mkdir(parents=True,exist_ok=True);reviewers=output/'reviewer';reviewers.mkdir(exist_ok=True)
    mapping=[];metrics=[];index=['# Anonymised programme and coaching review packet','',
        '**No qualified review or physical outcomes have been established. Each packet states whether its initial programme is a live output or an offline fixture.**',
        'Neutral packet IDs reduce product/profile labelling bias; masking is not guaranteed. Keep the separate mapping away from blinded assessment.',
        'Use pass / needs explanation / revise / critical failure / not applicable for each dimension. Pending fields are not passes. Record evidence, session/group, rationale and correction.','']
    def write(path,data):path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n')
    for ordinal,run in enumerate(runs,1):
        identifier=f'P{ordinal:03d}';folder=details/run['evaluation_id'];path=folder/'outcome.json'
        event_path=folder/'events.json';events=json.loads(event_path.read_text()) if event_path.exists() else []
        if path.exists():outcome=json.loads(path.read_text())
        else:
            outcome={'status':'failed','assessment':'Rejected or unfinished attempt; not an accepted prescription.',
                'block':deepcopy(next((e['block'] for e in reversed(events) if e['stage']=='block_proposed'),None)),
                'roadmap':deepcopy(next((e['roadmap'] for e in reversed(events) if e['stage']=='roadmap_validated'),None))}
        case=profiles[run['case']]
        live=outcome.get('provider_mode')=='openai' or (report.get('model')=='gpt-4o-mini' and bool(run.get('usage')))
        # Only assessment facts are sent to the blinded reviewer; no contact,
        # source IDs, provider name, context fingerprint or fake reviewer rating.
        packet={'packet_id':identifier,'synthetic':True,'generation_kind':'live AI' if live else 'offline fixture',
            'run_failure':run.get('error_type') or run.get('offline_failure'),
            'athlete':{'body_details':case['input']['body_details'],'profile':case['input']['profile'],
                'reported_checkins':case['input'].get('checkins',[]),'exercise_preferences':case['input'].get('exercise_preferences',{})},
            'outcome':deepcopy(outcome),'coaching_reviews':[]}
        packet['initial_review_evidence']={key:deepcopy(case['input'].get(key)) for key in
            ('previous_programme','recent_results','scheduled_history','review_report','review_report_history')}
        packet['prior_roadmap']=deepcopy(case.get('current',{}).get('roadmap'))
        packet['outcome'].pop('provider_mode',None)
        block=packet['outcome'].get('block') or packet['outcome'].get('proposed_block')
        roadmap=outcome.get('roadmap') or outcome.get('proposed_roadmap') or case.get('current',{}).get('roadmap')
        if block:block['plan_name']='Programme '+identifier
        packet['draft_and_validation_history']=events
        for p in sorted((folder/'coaching-reviews').glob('*/outcome.json')):
            decision=json.loads(p.read_text());scenario=json.loads((p.parent/'input.json').read_text())
            packet['coaching_reviews'].append({'scenario':p.parent.name,'synthetic_observations':True,
                'actual_input':scenario['context']['recent_results'],'reported_feedback':scenario['context']['review_report'],
                'changed_profile':scenario['context']['profile'],'decision':decision})
            packet['coaching_reviews'][-1]['changed_exercise_preferences']=scenario['context'].get('exercise_preferences',{})
        write(reviewers/(identifier+'.json'),packet)
        form={'packet_id':identifier,'reviewer_id':None,'qualification_verified_by_owner':False,'reviewed_on':None,
            'overall_disposition':None,'findings':[{'dimension':d,'judgement':None,'affected_session_or_group':None,
                'evidence_reference':None,'rationale':None,'proposed_correction':None} for d in DIMENSIONS],
            'disagreements':[],'adjudication':None,'professional_validation_claimed':False}
        write(reviewers/(identifier+'-assessment.json'),form)
        source=path if path.exists() else event_path if event_path.exists() else estimate
        mapping.append({'packet_id':identifier,'case':run['case'],'replicate':run.get('replicate'),'input_sha256':run.get('input_sha256'),
            'source':source.relative_to(details).as_posix() if source.is_relative_to(details) else source.name,
            'original_outcome_sha256':hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None,
            'original_source_sha256':hashlib.sha256(source.read_bytes()).hexdigest()})
        index += [f'## {identifier}','',f"Experience: {case['input']['profile']['experience']}; available days: {', '.join(case['input']['profile']['available_days'])}; requested minutes/day: {case['input']['profile']['session_minutes']}.",'',
            f"Outcome: {outcome['status']}. Full exact block/roadmap and review inputs: `{identifier}.json`. Categorical findings remain blank in `{identifier}-assessment.json`.",'']
        metric={'packet':identifier,'case':run['case'],'replicate':run.get('replicate'),'input_sha256':run.get('input_sha256'),'status':outcome['status']}
        if block:
            week=block['weeks'][0];ledger=block['strategy'].get('quality_report',{}).get('regional_and_group_ledger',{'groups':{}})
            metric.update(working_sets=sum(t['repeat'] for s in week['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working'),
                phase=block['strategy']['phase'],horizon=len(block['weeks']),group_ledger=ledger['groups'],
                session_minutes={s['day_name']:s['duration_minutes'] for s in week['workouts']},
                prescription_sha256=hashlib.sha256(json.dumps(week['workouts'],sort_keys=True).encode()).hexdigest())
            index += ['| Day | Exercise / role | Sets × reps | Load | Rest / effort |','|---|---|---|---|---|']
            for s in week['workouts']:
                if not s['exercises']:index.append(f"| {s['day_name']} | Rest | — | — | — |")
                for e in s['exercises']:
                    for t in e['targets']:index.append(f"| {s['day_name']} ({s['duration_minutes']} min) | {e['name']} / {e['role']} | {t['repeat']} × {t['reps_min']}–{t['reps_max']} ({t['set_type']}) | {t['load_kg'] if t['load_kg'] is not None else 'unknown'} | {t['rest_seconds']}s; {t['effort']} |")
            stable=all(w['workouts']==week['workouts'] for w in block['weeks'])
            index += ['',f"Horizon {len(block['weeks'])} weeks; identical weekly prescription: {stable}. Every expanded week and phase criterion is retained in the JSON; differing weeks must be assessed there.",'',
                '| Group | Direct | Supporting | Equivalent |','|---|---:|---:|---:|']
            for group,row in ledger['groups'].items():index.append(f"| {group} | {row['direct_sets']} | {row['supporting_sets']} | {row['equivalent_sets']} |")
            index += ['','Roadmap purposes and review milestones:','']
            for phase in (roadmap or {}).get('phases',[]):index.append(f"- {phase['purpose']} ({phase['horizon_weeks']} weeks): {'; '.join(phase['milestones'])}")
        else:index += [outcome.get('assessment','No unconditional prescription.'),*outcome.get('questions',[])]
        index+=[''];metrics.append(metric)
    write(output/'mapping-do-not-send-to-blinded-reviewer.json',mapping)
    write(output/'descriptive-metrics.json',{'method':'Software bookkeeping from retained synthetic evaluation outputs; generation kind is labelled per packet. Not quality ratings or biological outcomes.','runs':metrics})
    (reviewers/'PROGRAMMES.md').write_text('\n'.join(index).rstrip()+'\n',encoding='utf-8',newline='\n')
    write(output/'status.json',{'packets':len(mapping),'independent_assessments_completed':0,'live_ai_runs':sum(r.get('usage') is not None and bool(r['usage']) for r in runs),
        'gate_passed':False,'strength_implementation_authorised':False})
    print(json.dumps({'packets':len(mapping),'professional_reviews':0,'paid_calls':0}))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--details',type=Path,required=True)
    p.add_argument('--estimate',type=Path,required=True);p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    build(args.details,args.estimate,args.output)
