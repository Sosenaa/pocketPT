"""Package clearly synthetic Stage 5 evidence; no application data or network."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def package(simulation,output):
    data=json.loads(simulation.read_text(encoding='utf-8'))
    if not data['method'].startswith('SYNTHETIC') or not all(a.get('synthetic') is True for a in data['athletes']):
        raise ValueError('Only labelled synthetic evaluation artifacts can be packaged.')
    output.mkdir(parents=True,exist_ok=True);artifacts=[]
    def retain(path,name=None):
        target=output/(name or path.name)
        raw=path.read_bytes()
        source_hash=hashlib.sha256(raw).hexdigest()
        if path.suffix in ('.md','.txt'):raw=raw.replace(b'\r\n',b'\n').replace(b'\r',b'\n').rstrip(b'\n')+b'\n'
        if path.suffix=='.json':target=target.with_suffix('.json.gz');target.write_bytes(gzip.compress(raw,mtime=0))
        else:target.write_bytes(raw)
        artifacts.append({'file':target.name,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'bytes':target.stat().st_size,
            'source_sha256':source_hash,'text_normalisation':'LF line endings and one terminal newline; original retained in ignored results' if path.suffix in ('.md','.txt') else 'none'})
    for path in sorted((ROOT/'.training-evaluation').glob('stage5-attempt-*.json')):retain(path)
    retain(simulation,'longitudinal-complete.json')
    if not data['passed'] or len(data['athletes'])!=12 or data['weeks_per_athlete']<24:
        raise ValueError('Failed/incomplete evidence retained; complete matrix is not verified.')
    mismatches=[p for p,digest in data['source_sha256'].items() if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=digest]
    if mismatches:raise ValueError('Simulation source changed; rerun before packaging: '+str(mismatches))
    names=['stage5-baseline-tests.txt','stage5-backend-verified.txt','stage5-mobile-tests.txt','stage5-mobile-typecheck.txt',
        'stage5-web-build-final.txt','stage5-rowing-verified.txt','stage5-quality-adversarial.json','stage5-comparisons.json','stage5-comparisons.md',
        'stage5-dry-matrix-verified.json','stage5-pilot-estimate-final.json',
        'stage5-policy-first.txt','stage5-policy-third.txt','stage5-full-manifest-first.txt',
        'stage5-availability-debug2.json','stage5-targeted-replay.json']
    for name in names:retain(ROOT/'.training-evaluation'/name)
    dry=[]
    for path in sorted((ROOT/'.training-evaluation/cost-estimate').glob('*/outcome.json')):
        dry.append({'case':path.parent.name,'synthetic':True,'outcome':json.loads(path.read_text())})
    raw=json.dumps({'method':'OFFLINE FIXTURES, not live AI or professional validation','cases':dry},indent=2).encode()
    target=output/'dry-programme-examples.json.gz';target.write_bytes(gzip.compress(raw,mtime=0))
    artifacts.append({'file':target.name,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'bytes':target.stat().st_size})
    summary={'method':data['method'],'weeks_per_athlete':data['weeks_per_athlete'],'review_points':data['review_points'],
        'passed':data['passed'],'paid_calls':0,'qualified_coach_approval':False,
        'source_sha256':data['source_sha256'],'recorded_at_utc':data['recorded_at_utc'],
        'athletes':[{'case':a['case'],'weeks':len(a['reviews']),'actions':dict(Counter(r['action'] for r in a['reviews'])),
            'anchor_revisions':sum('anchor_revision' in r for r in a['reviews']),
            'history_preserved':a['history_preserved'],'retained_programmes':len(a['programme_examples'])} for a in data['athletes']],
        'artifacts':artifacts}
    (output/'summary.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    lines=['# Stage 5 synthetic longitudinal evidence','',
        '**Scripted software evaluation only. No physiological predictions, real athlete outcomes, live AI or qualified-coach approval.**','',
        f"{len(data['athletes'])} isolated athletes × {data['weeks_per_athlete']} weeks; {data['review_points']} review points; zero failures in this final matrix.",
        '', '| Scenario | Reviews | Decisions | Measured anchor revisions | Old dated history |','|---|---:|---|---:|---|']
    for a in summary['athletes']:
        lines.append(f"| {a['case']} | {a['weeks']} | {', '.join(f'{k}: {v}' for k,v in a['actions'].items())} | {a['anchor_revisions']} | {a['history_preserved']} |")
    lines+=['','Every review used real APIs, validators, owned storage, set logging and explicit future acceptance. Initial proposals used mock providers; adaptive reviews made zero provider tasks. Historical equality excludes only the compatibility API’s computed current-profile-status label, retaining every dated prescription and actual-set field.','',
        '## Decisions and complete programme examples','',
        'Below: initial full weeks for every athlete, plus the first accepted programme for each demonstrated action. Complete review histories, before/after targets, references, workload ledgers, roadmap phases and failures are in `longitudinal-complete.json.gz` and the retained attempt archives. No unsuccessful attempts were removed.','']
    for athlete in data['athletes']:
        p=athlete['initial_profile']
        lines += [f"## {athlete['case']}",'',f"Synthetic {p['experience']}; {', '.join(p['available_days'])}; {p['session_minutes']} minutes/day; priority {p['specific_focus'] or 'balanced'}. Reported baseline: {p['baseline']}",'']
        shown=set()
        for week,decision in enumerate(athlete['reviews'],1):
            key=decision.get('coaching_need') or decision['action']
            if key in shown:continue
            shown.add(key)
            lines += [f"- Week {week}, {key}: {decision['assessment']}"]
        lines+=['']
        for example in athlete['programme_examples']:
            block=example['programme'];roadmap=example['roadmap']
            lines += [f"### {example['when']} — {example.get('action','initial proposal')}",'',
                f"Block horizon: {len(block['weeks'])} weeks. Current phase: `{roadmap.get('current_phase_id','initial')}`. Future phases are provisional; repeated weeks are review windows, not guaranteed progression.",'',
                '| Day | Exercise / role | Working/warmup target | Load | Rest | Effort |','|---|---|---|---|---|---|']
            for session in block['weeks'][0]['workouts']:
                if not session['exercises']:lines.append(f"| {session['day_name']} | Rest | — | — | — | — |")
                for exercise in session['exercises']:
                    for target in exercise['targets']:
                        load='Unknown / calibrate' if target['load_kg'] is None else f"{target['load_kg']:g} kg (scripted evidence)"
                        lines.append(f"| {session['day_name']} ({session['duration_minutes']} min) | {exercise['name']} / {exercise['role']} | {target['repeat']} × {target['reps_min']}–{target['reps_max']} ({target['set_type']}) | {load} | {target['rest_seconds']} s | {target['effort']} |")
            lines += ['','Roadmap:','']
            for phase in roadmap['phases']:
                lines.append(f"- `{phase['id']}`: {phase['purpose']} Horizon {phase['horizon_weeks']} weeks — {phase['horizon_reason']} Milestones: {'; '.join(phase['milestones'])}")
            lines+=['']
    (output/'longitudinal-examples.md').write_text('\n'.join(lines).rstrip()+'\n',encoding='utf-8')
    print(json.dumps({'passed':True,'review_points':data['review_points'],'artifacts':len(artifacts),'bytes':sum(a['bytes'] for a in artifacts)}))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--simulation',type=Path,required=True)
    parser.add_argument('--output',type=Path,default=ROOT/'docs/fixtures/stage5');args=parser.parse_args()
    package(args.simulation,args.output)
