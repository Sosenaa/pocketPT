"""Repeatable OFFLINE full-week comparisons; no provider, network or athlete DB.

Controlled proposals demonstrate mechanics, not live model/coach effectiveness.
The retained original baseline is read, never rewritten.
"""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'backend'))
sys.path.insert(0,str(ROOT))
from scripts.audit_coaching_baseline import context,report as original_report
from coaching.adapters.bootstrap import default_registry
from coaching.contracts import Request
from coaching.disciplines.hypertrophy_catalogue import candidates
from coaching.disciplines.hypertrophy_programming import materialise
from coaching_fixture_data import prescription_fixture
from test_coaching_roadmap import roadmap_fixture
from resistance_structure import session_seconds
import training_audit


def compare():
    baseline=json.loads((ROOT/'docs/baselines/coaching-2026-12-08.json').read_text(encoding='utf-8'))
    current=original_report()
    assert current['results']==baseline['results'], 'Legacy behavioural drift: investigate before comparison.'
    scenarios=[('intermediate_4x60',context()),
        ('advanced_chest_4x60',context(experience='advanced',specific_focus='Chest',
            baseline='Synthetic assumption: four lifting days, 12 chest sets per week, good recovery.')),
        ('beginner_3x45',context(experience='beginner',session_minutes=45,
            available_days=['Monday','Wednesday','Friday'],baseline='No lifting experience.')),
        ('short_2x25',context(session_minutes=25,available_days=['Monday','Thursday'])),
        ('dumbbells_only',context(environment='home',equipment='Dumbbells only; no bench, rack or machines.')),
        ('poor_recovery',{**context(),'checkins':[{'energy':'low','recovery':'poor'}]}),
        ('unknown_advanced',context(experience='advanced',baseline='not sure')),
        ('shoulder_priority',context(specific_focus='Shoulders'))]
    module=default_registry().resolve('hypertrophy'); results=[]
    for name,raw in scenarios:
        request=Request('hypertrophy',raw); constraints=module.constraints(request)
        phase=constraints['workload_budget']['phase']
        horizon=1 if phase in ('recovery','calibration') else 2 if raw['profile']['session_minutes']<30 else 6 if name.startswith('advanced') else 3
        roadmap=roadmap_fixture(horizon)
        roadmap['phases'][0].update(
            purpose=('Calibrate comparable technique, actual working loads and manageable tolerance.' if phase=='calibration' else
                     'Recover manageable training tolerance and review the reported low energy.' if phase=='recovery' else
                     'Develop '+(raw['profile']['specific_focus'] or 'balanced muscle development')+' using stable complementary exercises.'),
            horizon_reason=('An early evidence review is needed because baseline or recovery is uncertain.' if horizon==1 else
                            'Limited weekly time requires an early feasibility and adherence review.' if horizon==2 else
                            'A reported established baseline permits a longer stable block, subject to earlier concern-triggered review.' if horizon==6 else
                            'Three weeks provide repeated comparable sessions before an evidence-gated review.'))
        goal={'schema_version':1,'objective':'build_muscle','priority':'primary','target_date':None,'parameters':{}}
        module.validate_roadmap(request,goal,constraints,roadmap)
        supplied=prescription_fixture({'profile':raw['profile'],'budget':constraints['workload_budget'],
            'roadmap':roadmap,'candidates':candidates(constraints)})
        block=materialise(supplied,request,roadmap,constraints)
        audit=module.validate_block(request,roadmap,constraints,block)
        old=[{k:deepcopy(r[k]) for k in ('selection_policy','sessions','weekly_working_sets','groups','regions','budget','hard_issues')}
             for r in baseline['results'] if r['case']==name]
        quality={k:v for k,v in block['strategy']['quality_report'].items() if k!='regional_and_group_ledger'}
        results.append({'case':name,'input':raw,'before':old,'after':{
            'roadmap':roadmap,'goal':goal,'phase':phase,'budget':constraints['workload_budget'],
            'workouts':block['weeks'][0]['workouts'],'ledger':audit['weeks'][0],
            'quality':quality,
            'weekly_working_sets':sum(t['repeat'] for s in block['weeks'][0]['workouts'] for e in s['exercises'] for t in e['targets'] if t['set_type']=='working')}})
    return {'method':'OFFLINE deterministic proposals. No paid calls, live AI judgement, production data, physical-outcome evidence or qualified coach approval.',
        'original_reproduction':baseline['original_reproduction'],
        'legacy_semantic_cases_unchanged':len(baseline['results']),
        'source_hash_changes':[p for p,h in current['source_sha256'].items() if h!=baseline['source_sha256'][p]],
        'unsupported_new_path':['powerlifting: retained on legacy specialist pending Slice E',
                               'hybrid_two_runs: needs-information; no silent deletion of secondary goal'],
        'results':results}


def markdown(data):
    lines=['# Slice C controlled full-week comparisons','',data['method'],'',
        'These are identical labelled inputs for retained baseline cases. New extra cases have no fabricated before output. The original screenshot cannot be exactly replayed without its authorised saved profile, complete week and generator provenance.',
        '',f"Legacy semantic cases unchanged: **{data['legacy_semantic_cases_unchanged']}**. Changed legacy source hash: `training_coach.py` (adapter/horizon compatibility).",'',
        'RIR is a requested target, not measured effort. Group and region ledgers use supporting × 0.5 as an accounting convention; they do not measure stimulus. Timing is a software estimate. Full numeric ledgers and exception records are in the adjacent JSON.','']
    for case in data['results']:
        after=case['after']; lines += ['## '+case['case'],'',
            f"Phase: **{after['phase']}**, current horizon **{after['roadmap']['phases'][0]['horizon_weeks']} weeks**; ongoing goal has no deadline. {after['roadmap']['phases'][0]['horizon_reason']}",'']
        for before in case['before']:
            lines += ['### Before: '+before['selection_policy'],'','| Day | Exercise | Sets × reps | Rest | Effort |','|---|---|---|---|---|']
            for s in before['sessions']:
                for e in s['exercises']:
                    for t in e['targets']:
                        lines.append(f"| {s['day']} ({s['estimated_minutes']} min) | {e['name']} | {t['repeat']} × {t['reps_min']}–{t['reps_max']} | {t['rest_seconds']} s | {t['effort']} |")
            lines+=['',f"Working sets: **{before['weekly_working_sets']}**.",'']
        if not case['before']: lines+=['No retained before case for this additional scenario.','']
        lines+=['### After: controlled proposal','','| Day | Exercise / role | Sets × reps | Rest | RIR |','|---|---|---|---|---|']
        for s in after['workouts']:
            if not s['exercises']: lines.append(f"| {s['day_name']} | Rest | — | — | — |")
            for e in s['exercises']:
                for t in e['typed_prescription']['sets']:
                    lines.append(f"| {s['day_name']} ({round(session_seconds(s)/60,1)} min) | {e['name']} / {e['role']} | {t['repeat']} × {t['reps_min']}–{t['reps_max']} | {t['rest_seconds']} s | {t['rir']} |")
        lines+=['',f"Working sets: **{after['weekly_working_sets']}**.",'',
            '| Group | Direct | Supporting | Equivalent | Independent target / ceiling |','|---|---|---|---|---|']
        for group,row in after['ledger']['groups'].items():
            spec=after['budget']['groups'][group]
            lines.append(f"| {group} | {row['direct_sets']} | {row['supporting_sets']} | {row['equivalent_sets']} | {spec['target_sets']} / {spec['max_sets']} |")
        lines+=['','| Region | Direct | Supporting | Equivalent |','|---|---|---|---|']
        for region,row in after['ledger']['muscles'].items():lines.append(f"| {region} | {row['direct_sets']} | {row['supporting_sets']} | {row['equivalent_sets']} |")
        lines+=['','Fatigue rationale: controlled fixture compares supported rows and hack/split options with RDL/curl exposure rather than using conventional deadlifts to fill several accounting deficits. This is a test input, not evidence of universal equipment superiority. All categorical fatigue flags still require individual review.','']
        exceptions=after['quality']['accepted_exceptions']
        if not exceptions: lines+=['No material shortfall exception in this controlled case.','']
        for e in exceptions:lines += [f"- `{e['issue_id']}` ({e['proposed_sets']} vs {e['reference_sets']}): {e['limitation']}. {e['reason']} Alternatives: {', '.join(e['alternatives_considered'])}. {e['review_trigger']}"]
        lines+=['','Roadmap example:','']
        for i,p in enumerate(after['roadmap']['phases']):
            lines += [f"- {'Current' if i==0 else 'Provisional'} `{p['id']}`: {p['purpose']} Horizon {p['horizon_weeks']} weeks, justified by: {p['horizon_reason']} Milestone: {'; '.join(p['milestones'])} Exit gate: {'; '.join(p['exit_criteria'])}"]
        lines+=['']
    return '\n'.join(lines)+'\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--output',type=Path,required=True); args=parser.parse_args()
    with (patch('sqlite3.connect',side_effect=AssertionError('No athlete DB')),
          patch('socket.socket.connect',side_effect=AssertionError('No network')),
          patch('socket.socket.connect_ex',side_effect=AssertionError('No network'))):
        data=compare()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    args.output.with_suffix('.md').write_text(markdown(data),encoding='utf-8')
    print(json.dumps({'legacy_cases_unchanged':data['legacy_semantic_cases_unchanged'],'new_examples':len(data['results']),'paid_calls':0}))


if __name__=='__main__':main()
